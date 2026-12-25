"""Extract BK-01 (Handbook of Vastu) scanned PDF with adaptive gutter spread-splitting and OCR."""

from __future__ import annotations

import io
import os
import pathlib
import sys
import time
from concurrent.futures import ProcessPoolExecutor, as_completed
from typing import Any, Dict, List, Tuple

from _extract_common import (
    LANDSCAPE_RATIO,
    MIN_NON_WS_CHARS,
    clear_output_dir,
    non_ws_len,
    normalize_text,
    run_if_main,
    write_manifest_and_guard,
)
import fitz
import numpy as np

ROOT = pathlib.Path(__file__).resolve().parent.parent
PDF_PATH = ROOT / "books" / "BK-01_handbook_of_vastu.pdf"
OUT_DIR = ROOT / "workspace" / "bk01_pages"
RENDER_SCALE = 3.0
NUM_WORKERS = 4

_WORKER_ENGINE: Any = None
_WORKER_ENGINE_NAME = ""
_WORKER_DOC: Any = None


def _init_worker(pdf_path_str: str) -> None:
    global _WORKER_ENGINE, _WORKER_ENGINE_NAME, _WORKER_DOC
    os.environ.setdefault("OMP_NUM_THREADS", "2")
    os.environ.setdefault("MKL_NUM_THREADS", "2")
    _WORKER_DOC = fitz.open(pdf_path_str)
    try:
        from rapidocr_onnxruntime import RapidOCR

        _WORKER_ENGINE = RapidOCR()
        _WORKER_ENGINE_NAME = "rapidocr-onnxruntime"
    except ImportError:
        import pytesseract

        exe = pathlib.Path(r"C:\Program Files\Tesseract-OCR\tesseract.exe")
        if exe.is_file():
            pytesseract.pytesseract.tesseract_cmd = str(exe)
        _WORKER_ENGINE = pytesseract
        _WORKER_ENGINE_NAME = "tesseract-pytesseract"


def _pick_split_px(best: np.ndarray, start: int, end: int) -> float:
    if int(best[0]) == start and int(best[-1]) < end - 1:
        return max(float(start), float(best[-1]) - 6.0)
    if int(best[-1]) == end - 1 and int(best[0]) > start:
        return min(float(end), float(best[0]) + 6.0)
    return (float(best[0]) + float(best[-1])) / 2.0


def _detect_gutter_ratio(page: fitz.Page) -> float:
    pix = page.get_pixmap(matrix=fitz.Matrix(1.0, 1.0), colorspace=fitz.csGRAY, alpha=False)
    arr = np.frombuffer(pix.samples, dtype=np.uint8).reshape(pix.height, pix.width)
    body = arr[int(pix.height * 0.05) : int(pix.height * 0.95), :]
    col_dark = (body < 200).mean(axis=0)
    w, s, e = pix.width, int(pix.width * 0.35), int(pix.width * 0.65)
    lows = np.where(col_dark[s:e] < 0.01)[0] + s
    if len(lows) > 0:
        runs = np.split(lows, np.where(np.diff(lows) > 1)[0] + 1)
        best = max(runs, key=lambda r: float(len(r)) - abs(((float(r[0]) + float(r[-1])) / 2.0) / w - 0.5) * w * 0.4)
        return _pick_split_px(best, s, e) / w
    ms, me, win = int(w * 0.40), int(w * 0.60), 15
    sm = np.convolve(col_dark[ms:me], np.ones(win) / win, mode="valid")
    return (ms + int(np.argmin(sm)) + win // 2) / w if len(sm) > 0 else 0.5


def _group_ocr_rows(entries: List[Tuple[float, float, str]], row_tol: float) -> str:
    rows: List[List[Tuple[float, float, str]]] = []
    centers: List[float] = []
    for entry in entries:
        if rows and abs(entry[0] - centers[-1]) <= row_tol:
            rows[-1].append(entry)
            centers[-1] = sum(e[0] for e in rows[-1]) / len(rows[-1])
        else:
            rows.append([entry])
            centers.append(entry[0])
    return "\n".join(" ".join(e[2] for e in sorted(r, key=lambda t: t[1])) for r in rows)


def _sort_rapidocr_lines(result: list) -> str:
    entries: List[Tuple[float, float, str]] = []
    heights: List[float] = []
    for item in result:
        text = str(item[1]).strip() if len(item) >= 2 and item[1] else ""
        if not text:
            continue
        ys = [pt[1] for pt in item[0]]
        xs = [pt[0] for pt in item[0]]
        heights.append(max(1.0, max(ys) - min(ys)))
        entries.append(((min(ys) + max(ys)) / 2.0, min(xs), text))
    if not entries:
        return ""
    entries.sort(key=lambda t: t[0])
    row_tol = max(6.0, float(np.median(heights)) * 0.55)
    return _group_ocr_rows(entries, row_tol)


def _ocr_png(png_bytes: bytes) -> str:
    if _WORKER_ENGINE_NAME == "rapidocr-onnxruntime":
        result, _ = _WORKER_ENGINE(png_bytes)
        return _sort_rapidocr_lines(result) if result else ""
    from PIL import Image

    with Image.open(io.BytesIO(png_bytes)) as img:
        return _WORKER_ENGINE.image_to_string(img)


def _process_pdf_page(pdf_page_num: int) -> Tuple[int, str, List[Dict[str, object]]]:
    page = _WORKER_DOC[pdf_page_num - 1]
    rect = page.rect
    mat = fitz.Matrix(RENDER_SCALE, RENDER_SCALE)
    if rect.width > rect.height * LANDSCAPE_RATIO:
        ratio = _detect_gutter_ratio(page)
        sx = rect.x0 + rect.width * ratio
        clips = [("LEFT", fitz.Rect(rect.x0, rect.y0, sx, rect.y1), round(ratio, 4)), ("RIGHT", fitz.Rect(sx, rect.y0, rect.x1, rect.y1), round(ratio, 4))]
    else:
        clips = [("FULL", rect, None)]
    outputs: List[Dict[str, object]] = []
    for side, clip, ratio in clips:
        text = normalize_text(_ocr_png(page.get_pixmap(matrix=mat, clip=clip, alpha=False).tobytes("png")))
        outputs.append({"pdf_page": pdf_page_num, "side": side, "split_ratio": ratio, "text": text})
    return pdf_page_num, _WORKER_ENGINE_NAME, outputs


def _persist_outputs(results: Dict[int, List[Dict[str, object]]], source_pages: int) -> Tuple[int, List[int], List[Dict[str, object]]]:
    page_map: List[Dict[str, object]] = []
    low_pages: List[int] = []
    seq = 0
    for pdf_num in range(1, source_pages + 1):
        for entry in results[pdf_num]:
            seq += 1
            text = str(entry["text"])
            (OUT_DIR / f"page_{seq:03d}.txt").write_text(text, encoding="utf-8", newline="\n")
            chars = non_ws_len(text)
            if chars < MIN_NON_WS_CHARS:
                low_pages.append(seq)
            row: Dict[str, object] = {"seq_page": seq, "pdf_page": pdf_num, "side": entry["side"], "char_count": chars}
            if entry["split_ratio"] is not None:
                row["split_ratio"] = entry["split_ratio"]
            page_map.append(row)
    return seq, low_pages, page_map


def main() -> int:
    if not PDF_PATH.is_file():
        print(f"ERROR: Source PDF not found: {PDF_PATH}", file=sys.stderr)
        return 1
    t0 = time.time()
    clear_output_dir(OUT_DIR)
    with fitz.open(PDF_PATH) as doc:
        source_pages = len(doc)
    results: Dict[int, List[Dict[str, object]]] = {}
    engine_name = "unknown"
    with ProcessPoolExecutor(max_workers=NUM_WORKERS, initializer=_init_worker, initargs=(str(PDF_PATH),)) as pool:
        futs = [pool.submit(_process_pdf_page, n) for n in range(1, source_pages + 1)]
        for fut in as_completed(futs):
            pdf_num, engine_name, outputs = fut.result()
            results[pdf_num] = outputs
    total, low_pages, page_map = _persist_outputs(results, source_pages)
    cfg = {"book_id": "BK-01", "root": ROOT, "pdf_path": PDF_PATH, "out_dir": OUT_DIR}
    extra = {"title": "Handbook of Vastu", "author": "B. Niranjan Babu", "ocr_engine": engine_name, "render_dpi": int(72 * RENDER_SCALE), "adaptive_gutter_detection": True}
    return write_manifest_and_guard(cfg, source_pages, total, {"ocr": total}, low_pages, page_map, time.time() - t0, extra)


if __name__ == "__main__":
    run_if_main(main)
