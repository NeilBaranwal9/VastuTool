"""Shared PDF text, adaptive OCR, and manifest helpers for scripts/extract_bk*.py."""

from __future__ import annotations

import json
import pathlib
import re
import time
from typing import Any, Callable, Dict, List, Optional, Tuple

import fitz

MIN_NON_WS_CHARS = 30
OCR_GUARD_FRACTION = 0.20
LANDSCAPE_RATIO = 1.15


def normalize_text(text: str) -> str:
    return text.replace("\r\n", "\n").replace("\r", "\n")


def norm_cmp(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip().lower()


def non_ws_len(text: str) -> int:
    return sum(1 for ch in text if not ch.isspace())


def clear_output_dir(out_dir: pathlib.Path) -> None:
    out_dir.mkdir(parents=True, exist_ok=True)
    for child in out_dir.iterdir():
        if child.is_file():
            child.unlink()


def _ocr_entry_tuple(entry: Any) -> Optional[Tuple[float, float, str]]:
    if len(entry) < 2 or not entry[1]:
        return None
    box, text = entry[0], str(entry[1]).strip()
    if not text:
        return None
    ys = [pt[1] for pt in box]
    return (sum(ys) / len(ys), min(pt[0] for pt in box), text)


def sort_ocr_results(result: Any, row_bin: float = 12.0) -> List[str]:
    """Sort RapidOCR (box, text, score) detections into reading-order lines."""
    items = [t for entry in (result or ()) if (t := _ocr_entry_tuple(entry)) is not None]
    items.sort(key=lambda t: (round(t[0] / row_bin), t[1]))
    return [t[2] for t in items]


def _lazy_rapidocr(engine_box: List[Any]) -> Any:
    if engine_box[0] is None:
        from rapidocr_onnxruntime import RapidOCR

        engine_box[0] = RapidOCR()
    return engine_box[0]


def _page_clips(page: fitz.Page, nws: int, has_images: bool, split_spreads: bool) -> List[Tuple[str, fitz.Rect]]:
    rect = page.rect
    if split_spreads and rect.width > rect.height * LANDSCAPE_RATIO and nws == 0 and has_images:
        mid = rect.x0 + rect.width / 2.0
        return [("LEFT", fitz.Rect(rect.x0, rect.y0, mid, rect.y1)), ("RIGHT", fitz.Rect(mid, rect.y0, rect.x1, rect.y1))]
    return [("FULL", rect)]


def _iter_large_xrefs(page: fitz.Page, min_bbox: Tuple[float, float]) -> List[int]:
    xrefs: List[int] = []
    seen: set[int] = set()
    for info in page.get_image_info(xrefs=True):
        xref = int(info.get("xref", 0) or 0)
        bbox = info.get("bbox", (0, 0, 0, 0))
        bw, bh = float(bbox[2]) - float(bbox[0]), float(bbox[3]) - float(bbox[1])
        if xref and xref not in seen and bw >= min_bbox[0] and bh >= min_bbox[1]:
            seen.add(xref)
            xrefs.append(xref)
    return xrefs


def _extract_embedded_ocr(
    doc: fitz.Document,
    page: fitz.Page,
    native_norm: str,
    engine_box: List[Any],
    ocr_cache: Dict[int, List[str]],
    min_bbox: Tuple[float, float],
    min_px: Tuple[int, int],
) -> List[str]:
    sections: List[str] = []
    img_idx = 0
    for xref in _iter_large_xrefs(page, min_bbox):
        lines, dims = _ocr_xref_image(doc, xref, engine_box, ocr_cache, min_px)
        if not dims:
            continue
        img_idx += 1
        unique = [ln for ln in lines if norm_cmp(ln) and norm_cmp(ln) not in native_norm]
        if unique:
            sections.append(f"[IMAGE_OCR #{img_idx} {dims[0]}x{dims[1]}]\n" + "\n".join(unique))
    return sections


def _ocr_xref_image(
    doc: fitz.Document,
    xref: int,
    engine_box: List[Any],
    ocr_cache: Dict[int, List[str]],
    min_px: Tuple[int, int],
) -> Tuple[List[str], Optional[Tuple[int, int]]]:
    try:
        raw_img = doc.extract_image(xref)
    except (RuntimeError, ValueError, KeyError, OSError):
        return [], None
    pw, ph = int(raw_img.get("width", 0)), int(raw_img.get("height", 0))
    if pw < min_px[0] or ph < min_px[1]:
        return [], None
    if xref not in ocr_cache:
        res, _ = _lazy_rapidocr(engine_box)(raw_img["image"])
        ocr_cache[xref] = sort_ocr_results(res)
    return ocr_cache[xref], (pw, ph)


def _process_single_clip(
    doc: fitz.Document,
    page: fitz.Page,
    side: str,
    clip: fitz.Rect,
    native_text: str,
    engine_box: List[Any],
    ocr_cache: Dict[int, List[str]],
    cfg: Dict[str, Any],
) -> Tuple[str, str, int]:
    nws = non_ws_len(native_text)
    has_images = len(page.get_images(full=False)) > 0
    if side == "FULL" and (nws >= MIN_NON_WS_CHARS or not has_images):
        if cfg.get("embedded_ocr"):
            sections = _extract_embedded_ocr(
                doc, page, norm_cmp(native_text), engine_box, ocr_cache,
                cfg["min_bbox"], cfg["min_px"],
            )
            if sections:
                return native_text.rstrip() + "\n\n" + "\n\n".join(sections) + "\n", "native+image_ocr", len(sections)
        return native_text, "native", 0

    pix = page.get_pixmap(matrix=fitz.Matrix(cfg["render_scale"], cfg["render_scale"]), clip=clip)
    res, _ = _lazy_rapidocr(engine_box)(pix.tobytes("png"))
    return normalize_text("\n".join(sort_ocr_results(res))), "ocr", 0


def run_book_extraction(cfg: Dict[str, Any]) -> int:
    """Extract a PDF into sequential page_XXX.txt files and manifest.json with OCR guard."""
    start = time.time()
    pdf_path: pathlib.Path = cfg["pdf_path"]
    out_dir: pathlib.Path = cfg["out_dir"]
    if not pdf_path.exists():
        print(f"ERROR: Missing source PDF: {pdf_path}")
        return 1

    clear_output_dir(out_dir)
    doc = fitz.open(pdf_path)
    engine_box: List[Any] = [None]
    ocr_cache: Dict[int, List[str]] = {}
    counts = {"native": 0, "ocr": 0, "native+image_ocr": 0}
    low_pages: List[int] = []
    page_map: List[Dict[str, object]] = []
    seq = 0

    for pdf_idx in range(1, len(doc) + 1):
        page = doc[pdf_idx - 1]
        native_text = normalize_text(page.get_text("text"))
        nws = non_ws_len(native_text)
        img_count = len(page.get_images(full=False))
        for side, clip in _page_clips(page, nws, img_count > 0, bool(cfg.get("split_spreads", True))):
            seq += 1
            text, method, blocks = _process_single_clip(doc, page, side, clip, native_text, engine_box, ocr_cache, cfg)
            counts[method] += 1
            (out_dir / f"page_{seq:03d}.txt").write_text(text, encoding="utf-8", newline="\n")
            chars = non_ws_len(text)
            if chars < MIN_NON_WS_CHARS:
                low_pages.append(seq)
            page_map.append({
                "seq_page": seq, "pdf_page": pdf_idx, "side": side, "extraction_method": method,
                "char_count": chars, "native_char_count": nws, "image_count": img_count, "image_ocr_blocks": blocks,
            })

    return write_manifest_and_guard(cfg, len(doc), seq, counts, low_pages, page_map, time.time() - start)


def write_manifest_and_guard(
    cfg: Dict[str, Any],
    source_pages: int,
    total_pages: int,
    counts: Dict[str, int],
    low_pages: List[int],
    page_map: List[Dict[str, object]],
    elapsed: float,
    extra: Optional[Dict[str, Any]] = None,
) -> int:
    """Persist manifest.json and apply the <20% low-text OCR guard."""
    low_fraction = (len(low_pages) / total_pages) if total_pages else 1.0
    manifest: Dict[str, Any] = {
        "book_id": cfg["book_id"],
        "source_pdf": str(cfg["pdf_path"].relative_to(cfg["root"])).replace("\\", "/"),
        "source_pdf_pages": source_pages,
        "total_pages": total_pages,
        "native_pages": counts.get("native", 0),
        "ocr_pages": counts.get("ocr", 0),
        "empty_or_low_text_pages": low_pages,
        "empty_or_low_text_count": len(low_pages),
        "empty_or_low_text_fraction": round(low_fraction, 4),
        "elapsed_seconds": round(elapsed, 2),
        "page_map": page_map,
    }
    if extra:
        manifest.update(extra)
    (cfg["out_dir"] / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(f"{cfg['book_id']} done in {manifest['elapsed_seconds']}s: pages={total_pages} low={len(low_pages)} ({low_fraction:.2%})")
    if low_fraction >= OCR_GUARD_FRACTION:
        print(f"BLOCKED: {cfg['book_id']} exceeded 20% low-text guard.")
        return 1
    print(f"{cfg['book_id']} EXTRACTION GUARD PASSED.")
    return 0


def run_if_main(fn: Callable[[], int]) -> None:
    raise SystemExit(fn())
