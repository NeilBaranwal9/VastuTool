"""Extract BK-01 (Handbook of Vastu) scanned PDF with adaptive spread-splitting and local OCR.

Splits landscape two-page spreads (width > height * 1.15) into LEFT and RIGHT pages
using adaptive gutter detection (falling back to width / 2 if no clear gutter exists),
renders each page clip at 216 DPI (fitz.Matrix(3.0, 3.0)), runs local OCR (RapidOCR
preferred, Tesseract fallback), writes sequential page_XXX.txt files and manifest.json,
and enforces the <20% low-text OCR guard.
"""

from __future__ import annotations

import io
import json
import os
import sys
import time
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path

import fitz  # pymupdf
import numpy as np


PDF_PATH = Path("books/BK-01_handbook_of_vastu.pdf")
OUT_DIR = Path("workspace/bk01_pages")
MANIFEST_PATH = OUT_DIR / "manifest.json"
LOW_TEXT_CHAR_THRESHOLD = 30
OCR_GUARD_MAX_FRACTION = 0.20
LANDSCAPE_RATIO = 1.15
RENDER_SCALE = 3.0  # 72 DPI * 3.0 = 216 DPI
NUM_WORKERS = 4

_WORKER_ENGINE = None
_WORKER_ENGINE_NAME = ""
_WORKER_DOC = None


def _init_worker(pdf_path_str: str) -> None:
    """Initialize PDF handle and OCR engine once per worker process."""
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

        tesseract_exe = Path(r"C:\Program Files\Tesseract-OCR\tesseract.exe")
        if tesseract_exe.is_file():
            pytesseract.pytesseract.tesseract_cmd = str(tesseract_exe)
        _WORKER_ENGINE = pytesseract
        _WORKER_ENGINE_NAME = "tesseract-pytesseract"


def _detect_gutter_ratio(page: fitz.Page) -> float:
    """Detect normalized x-coordinate (0..1) of the spine/gutter in a landscape spread."""
    pix = page.get_pixmap(matrix=fitz.Matrix(1.0, 1.0), colorspace=fitz.csGRAY, alpha=False)
    arr = np.frombuffer(pix.samples, dtype=np.uint8).reshape(pix.height, pix.width)
    y0 = int(pix.height * 0.05)
    y1 = int(pix.height * 0.95)
    body = arr[y0:y1, :]
    col_dark = (body < 200).mean(axis=0)

    w = pix.width
    s = int(w * 0.35)
    e = int(w * 0.65)
    lows = np.where(col_dark[s:e] < 0.01)[0] + s
    if len(lows) > 0:
        runs = np.split(lows, np.where(np.diff(lows) > 1)[0] + 1)

        def run_score(r: np.ndarray) -> float:
            mid = (float(r[0]) + float(r[-1])) / 2.0
            return float(len(r)) - abs(mid / w - 0.5) * w * 0.4

        best = max(runs, key=run_score)
        if int(best[0]) == s and int(best[-1]) < e - 1:
            split_px = max(float(s), float(best[-1]) - 6.0)
        elif int(best[-1]) == e - 1 and int(best[0]) > s:
            split_px = min(float(e), float(best[0]) + 6.0)
        else:
            split_px = (float(best[0]) + float(best[-1])) / 2.0
        return split_px / w

    # Fallback: minimum smoothed darkness in central band
    ms = int(w * 0.40)
    me = int(w * 0.60)
    win = 15
    sm = np.convolve(col_dark[ms:me], np.ones(win) / win, mode="valid")
    if len(sm) > 0:
        best_px = ms + int(np.argmin(sm)) + win // 2
        return best_px / w
    return 0.5


def _sort_rapidocr_lines(result: list) -> str:
    """Group OCR boxes into horizontal rows and return top-to-bottom, left-to-right text."""
    entries: list[tuple[float, float, float, str]] = []
    heights: list[float] = []
    for item in result:
        if len(item) < 2 or not item[1]:
            continue
        box, text = item[0], str(item[1]).strip()
        if not text:
            continue
        ys = [pt[1] for pt in box]
        xs = [pt[0] for pt in box]
        y_min, y_max = min(ys), max(ys)
        y_center = (y_min + y_max) / 2.0
        x_min = min(xs)
        heights.append(max(1.0, y_max - y_min))
        entries.append((y_center, x_min, max(1.0, y_max - y_min), text))

    if not entries:
        return ""

    entries.sort(key=lambda t: t[0])
    median_h = float(np.median(heights)) if heights else 12.0
    row_tol = max(6.0, median_h * 0.55)

    rows: list[list[tuple[float, float, float, str]]] = []
    row_centers: list[float] = []
    for entry in entries:
        yc = entry[0]
        if rows and abs(yc - row_centers[-1]) <= row_tol:
            rows[-1].append(entry)
            row_centers[-1] = sum(e[0] for e in rows[-1]) / len(rows[-1])
        else:
            rows.append([entry])
            row_centers.append(yc)

    lines: list[str] = []
    for row in rows:
        row.sort(key=lambda t: t[1])
        lines.append(" ".join(e[3] for e in row))
    return "\n".join(lines)


def _ocr_png(png_bytes: bytes) -> str:
    if _WORKER_ENGINE_NAME == "rapidocr-onnxruntime":
        result, _ = _WORKER_ENGINE(png_bytes)
        if not result:
            return ""
        return _sort_rapidocr_lines(result)

    from PIL import Image

    with Image.open(io.BytesIO(png_bytes)) as img:
        return _WORKER_ENGINE.image_to_string(img)


def _process_pdf_page(pdf_page_num: int) -> tuple[int, str, list[dict[str, object]]]:
    """Process one PDF page into 1 (FULL) or 2 (LEFT, RIGHT) OCR text payloads."""
    page = _WORKER_DOC[pdf_page_num - 1]
    rect = page.rect
    mat = fitz.Matrix(RENDER_SCALE, RENDER_SCALE)

    if rect.width > rect.height * LANDSCAPE_RATIO:
        ratio = _detect_gutter_ratio(page)
        split_x = rect.x0 + rect.width * ratio
        clips = [
            ("LEFT", fitz.Rect(rect.x0, rect.y0, split_x, rect.y1), round(ratio, 4)),
            ("RIGHT", fitz.Rect(split_x, rect.y0, rect.x1, rect.y1), round(ratio, 4)),
        ]
    else:
        clips = [("FULL", rect, None)]

    outputs: list[dict[str, object]] = []
    for side, clip, ratio in clips:
        pix = page.get_pixmap(matrix=mat, clip=clip, alpha=False)
        text = _ocr_png(pix.tobytes("png"))
        text = text.replace("\r\n", "\n").replace("\r", "\n")
        outputs.append(
            {
                "pdf_page": pdf_page_num,
                "side": side,
                "split_ratio": ratio,
                "text": text,
            }
        )
    return pdf_page_num, _WORKER_ENGINE_NAME, outputs


def clear_output_dir(out_dir: Path) -> None:
    out_dir.mkdir(parents=True, exist_ok=True)
    for child in out_dir.iterdir():
        if child.is_file():
            child.unlink()


def main() -> int:
    if not PDF_PATH.is_file():
        print(f"ERROR: Source PDF not found: {PDF_PATH}", file=sys.stderr)
        return 1

    t0 = time.time()
    clear_output_dir(OUT_DIR)

    doc = fitz.open(PDF_PATH)
    source_pdf_pages = len(doc)
    doc.close()

    print(
        f"Starting OCR extraction on {source_pdf_pages} PDF pages with "
        f"{NUM_WORKERS} workers at {int(72 * RENDER_SCALE)} DPI...",
        flush=True,
    )

    results_by_pdf_page: dict[int, list[dict[str, object]]] = {}
    engine_name = "unknown"
    completed = 0

    with ProcessPoolExecutor(
        max_workers=NUM_WORKERS,
        initializer=_init_worker,
        initargs=(str(PDF_PATH),),
    ) as executor:
        futures = {
            executor.submit(_process_pdf_page, pdf_page_num): pdf_page_num
            for pdf_page_num in range(1, source_pdf_pages + 1)
        }
        for future in as_completed(futures):
            pdf_page_num, eng, outputs = future.result()
            engine_name = eng
            results_by_pdf_page[pdf_page_num] = outputs
            completed += 1
            if completed % 10 == 0 or completed == source_pdf_pages:
                print(
                    f"Completed {completed}/{source_pdf_pages} PDF pages "
                    f"({time.time() - t0:.1f}s elapsed, engine={engine_name})",
                    flush=True,
                )

    page_map: list[dict[str, object]] = []
    empty_or_low_text_pages: list[int] = []
    seq = 0

    for pdf_page_num in range(1, source_pdf_pages + 1):
        for entry in results_by_pdf_page[pdf_page_num]:
            seq += 1
            text = str(entry["text"])
            out_file = OUT_DIR / f"page_{seq:03d}.txt"
            out_file.write_text(text, encoding="utf-8", newline="\n")

            non_ws_chars = sum(1 for ch in text if not ch.isspace())
            row: dict[str, object] = {
                "seq_page": seq,
                "pdf_page": pdf_page_num,
                "side": entry["side"],
                "char_count": non_ws_chars,
            }
            if entry["split_ratio"] is not None:
                row["split_ratio"] = entry["split_ratio"]
            page_map.append(row)

            if non_ws_chars < LOW_TEXT_CHAR_THRESHOLD:
                empty_or_low_text_pages.append(seq)

    total_pages = seq
    low_fraction = (len(empty_or_low_text_pages) / total_pages) if total_pages > 0 else 1.0
    manifest = {
        "book_id": "BK-01",
        "title": "Handbook of Vastu",
        "author": "B. Niranjan Babu",
        "source_pdf": str(PDF_PATH.as_posix()),
        "ocr_engine": engine_name,
        "render_dpi": int(72 * RENDER_SCALE),
        "landscape_ratio_threshold": LANDSCAPE_RATIO,
        "adaptive_gutter_detection": True,
        "source_pdf_pages": source_pdf_pages,
        "total_pages": total_pages,
        "low_text_char_threshold": LOW_TEXT_CHAR_THRESHOLD,
        "page_map": page_map,
        "empty_or_low_text_pages": empty_or_low_text_pages,
        "empty_or_low_text_count": len(empty_or_low_text_pages),
        "empty_or_low_text_fraction": round(low_fraction, 4),
    }

    MANIFEST_PATH.write_text(
        json.dumps(manifest, indent=2) + "\n",
        encoding="utf-8",
        newline="\n",
    )

    elapsed = time.time() - t0
    print(
        f"Extracted {total_pages} split pages from {source_pdf_pages} PDF pages "
        f"in {elapsed:.1f}s to {OUT_DIR.as_posix()}",
        flush=True,
    )
    print(
        f"Low-text pages (<{LOW_TEXT_CHAR_THRESHOLD} non-ws chars): "
        f"{len(empty_or_low_text_pages)} ({low_fraction:.2%})",
        flush=True,
    )

    if low_fraction >= OCR_GUARD_MAX_FRACTION:
        print(
            "BLOCKED: PDF appears to be a scanned image without selectable text. "
            "Run OCR before Stage 1.",
            flush=True,
        )
        return 2

    print("OCR GUARD PASSED.", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
