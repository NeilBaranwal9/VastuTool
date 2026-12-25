#!/usr/bin/env python3
"""Extract BK-03 (Elemental Balancing Through Colours in Vastu Shastra) to per-page text files.

Uses PyMuPDF native text extraction preserving block/column reading order, plus
selective RapidOCR on embedded images (>= 120x120 px) appended under [IMAGE_OCR]
so text inside embedded element-cycle or color diagrams is captured faithfully.
"""

from __future__ import annotations

import json
import pathlib
import sys
import time
from typing import Dict, List

import fitz  # pymupdf

ROOT = pathlib.Path(__file__).resolve().parent.parent
PDF_PATH = ROOT / "books" / "BK-03_elemental_color_balancing.pdf"
OUT_DIR = ROOT / "workspace" / "bk03_pages"
MIN_NON_WS_CHARS = 30
MIN_IMAGE_DIM = 120
RENDER_SCALE = 3.0  # 216 DPI fallback for low-text pages


def normalize_text(text: str) -> str:
    return text.replace("\r\n", "\n").replace("\r", "\n")


def non_ws_len(text: str) -> int:
    return sum(1 for ch in text if not ch.isspace())


def sort_ocr_results(result) -> str:
    if not result:
        return ""
    items = []
    for box, text, _score in result:
        ys = [pt[1] for pt in box]
        xs = [pt[0] for pt in box]
        items.append((sum(ys) / len(ys), min(xs), text))
    items.sort(key=lambda t: (round(t[0] / 12.0), t[1]))
    return "\n".join(t[2].strip() for t in items if t[2].strip())


def main() -> int:
    start = time.time()
    if not PDF_PATH.exists():
        print(f"ERROR: Missing source PDF: {PDF_PATH}", file=sys.stderr)
        return 1

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    for old_file in OUT_DIR.iterdir():
        if old_file.is_file():
            old_file.unlink()

    doc = fitz.open(PDF_PATH)
    ocr_engine = None

    native_pages = 0
    ocr_pages = 0
    native_plus_img_ocr = 0
    empty_or_low_text_pages: List[int] = []
    page_map: List[Dict[str, object]] = []

    for seq, page in enumerate(doc, 1):
        # Default PyMuPDF block extraction preserves multi-column reading flow
        # without interleaving left and right columns on the same horizontal line.
        native_text = normalize_text(page.get_text("text"))
        nws = non_ws_len(native_text)
        images = page.get_images(full=True)

        img_ocr_sections: List[str] = []
        method = "native"

        if nws < MIN_NON_WS_CHARS and images:
            if ocr_engine is None:
                from rapidocr_onnxruntime import RapidOCR

                ocr_engine = RapidOCR()
            pix = page.get_pixmap(matrix=fitz.Matrix(RENDER_SCALE, RENDER_SCALE))
            ocr_txt = normalize_text(sort_ocr_results(ocr_engine(pix.tobytes("png"))[0]))
            final_text = ocr_txt
            method = "ocr"
            ocr_pages += 1
        else:
            # Also OCR significant embedded images so diagram labels are captured
            seen_xrefs = set()
            img_idx = 0
            for img in images:
                xref = img[0]
                if xref in seen_xrefs:
                    continue
                seen_xrefs.add(xref)
                try:
                    info = doc.extract_image(xref)
                except Exception:
                    continue
                w, h = info.get("width", 0), info.get("height", 0)
                if w < MIN_IMAGE_DIM or h < MIN_IMAGE_DIM:
                    continue
                if ocr_engine is None:
                    from rapidocr_onnxruntime import RapidOCR

                    ocr_engine = RapidOCR()
                img_idx += 1
                res, _ = ocr_engine(info["image"])
                ocr_txt = normalize_text(sort_ocr_results(res)).strip()
                if ocr_txt:
                    img_ocr_sections.append(f"[IMAGE_OCR #{img_idx} {w}x{h}]\n{ocr_txt}")

            if img_ocr_sections:
                final_text = native_text.rstrip() + "\n\n" + "\n\n".join(img_ocr_sections) + "\n"
                method = "native+image_ocr"
                native_plus_img_ocr += 1
            else:
                final_text = native_text
                native_pages += 1

        out_path = OUT_DIR / f"page_{seq:03d}.txt"
        out_path.write_text(final_text, encoding="utf-8", newline="\n")

        char_count = non_ws_len(final_text)
        if char_count < MIN_NON_WS_CHARS:
            empty_or_low_text_pages.append(seq)

        page_map.append(
            {
                "seq_page": seq,
                "pdf_page": seq,
                "side": "FULL",
                "extraction_method": method,
                "char_count": char_count,
                "native_char_count": nws,
                "image_count": len(images),
                "image_ocr_blocks": len(img_ocr_sections),
            }
        )

    total_pages = len(doc)
    low_fraction = (len(empty_or_low_text_pages) / total_pages) if total_pages else 1.0
    manifest = {
        "book_id": "BK-03",
        "source_pdf": str(PDF_PATH.relative_to(ROOT)).replace("\\", "/"),
        "source_pdf_pages": total_pages,
        "total_pages": total_pages,
        "native_pages": native_pages,
        "native_plus_image_ocr_pages": native_plus_img_ocr,
        "ocr_pages": ocr_pages,
        "empty_or_low_text_pages": empty_or_low_text_pages,
        "empty_or_low_text_count": len(empty_or_low_text_pages),
        "empty_or_low_text_fraction": round(low_fraction, 4),
        "elapsed_seconds": round(time.time() - start, 2),
        "page_map": page_map,
    }
    (OUT_DIR / "manifest.json").write_text(
        json.dumps(manifest, indent=2) + "\n", encoding="utf-8", newline="\n"
    )

    print(f"BK-03 extraction done in {manifest['elapsed_seconds']}s")
    print(
        f"total_pages={total_pages} native={native_pages} native+image_ocr={native_plus_img_ocr} "
        f"ocr={ocr_pages} low_text={len(empty_or_low_text_pages)} ({low_fraction * 100:.2f}%)"
    )
    if low_fraction > 0.20:
        print("BLOCKED: More than 20% of BK-03 pages remain empty.")
        return 1
    print("BK-03 EXTRACTION GUARD PASSED.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
