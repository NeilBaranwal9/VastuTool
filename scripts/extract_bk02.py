#!/usr/bin/env python3
"""Extract BK-02 (16-Zone Vastu Shastra & Remedial Audit Reference) to per-page text files.

Uses native PyMuPDF text extraction first, with automatic selective RapidOCR
fallback ONLY for pages that have fewer than 30 non-whitespace characters AND
contain embedded images. Keeps native-text landscape pages unsplit (`FULL`).
"""

from __future__ import annotations

import json
import pathlib
import sys
import time
from typing import Dict, List

import fitz  # pymupdf

ROOT = pathlib.Path(__file__).resolve().parent.parent
PDF_PATH = ROOT / "books" / "BK-02_16zone_vastu_reference.pdf"
OUT_DIR = ROOT / "workspace" / "bk02_pages"
MIN_NON_WS_CHARS = 30
RENDER_SCALE = 3.0  # 216 DPI


def normalize_text(text: str) -> str:
    return text.replace("\r\n", "\n").replace("\r", "\n")


def non_ws_len(text: str) -> int:
    return sum(1 for ch in text if not ch.isspace())


def ocr_image_bytes(png_bytes: bytes, engine) -> str:
    result, _ = engine(png_bytes)
    if not result:
        return ""
    # Sort lines top-to-bottom then left-to-right
    items = []
    for box, text, _score in result:
        ys = [pt[1] for pt in box]
        xs = [pt[0] for pt in box]
        items.append((sum(ys) / len(ys), min(xs), text))
    items.sort(key=lambda t: (round(t[0] / 12.0), t[1]))
    return "\n".join(t[2] for t in items if t[2].strip())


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

    seq = 0
    native_pages = 0
    ocr_pages = 0
    empty_or_low_text_pages: List[int] = []
    page_map: List[Dict[str, object]] = []

    for pdf_idx in range(1, len(doc) + 1):
        page = doc[pdf_idx - 1]
        rect = page.rect
        native_text = normalize_text(page.get_text("text"))
        nws = non_ws_len(native_text)
        has_images = len(page.get_images(full=False)) > 0

        is_spread_candidate = (rect.width > rect.height * 1.15) and (nws == 0) and has_images
        clips = (
            [
                ("LEFT", fitz.Rect(rect.x0, rect.y0, rect.x0 + rect.width / 2.0, rect.y1)),
                ("RIGHT", fitz.Rect(rect.x0 + rect.width / 2.0, rect.y0, rect.x1, rect.y1)),
            ]
            if is_spread_candidate
            else [("FULL", rect)]
        )

        for side, clip in clips:
            seq += 1
            if side == "FULL" and (nws >= MIN_NON_WS_CHARS or not has_images):
                text = native_text
                method = "native"
                native_pages += 1
            else:
                if ocr_engine is None:
                    from rapidocr_onnxruntime import RapidOCR

                    ocr_engine = RapidOCR()
                pix = page.get_pixmap(matrix=fitz.Matrix(RENDER_SCALE, RENDER_SCALE), clip=clip)
                text = normalize_text(ocr_image_bytes(pix.tobytes("png"), ocr_engine))
                method = "ocr"
                ocr_pages += 1

            out_path = OUT_DIR / f"page_{seq:03d}.txt"
            out_path.write_text(text, encoding="utf-8", newline="\n")

            char_count = non_ws_len(text)
            if char_count < MIN_NON_WS_CHARS:
                empty_or_low_text_pages.append(seq)

            page_map.append(
                {
                    "seq_page": seq,
                    "pdf_page": pdf_idx,
                    "side": side,
                    "extraction_method": method,
                    "char_count": char_count,
                    "image_count": len(page.get_images(full=False)),
                }
            )

    total_pages = seq
    low_fraction = (len(empty_or_low_text_pages) / total_pages) if total_pages else 1.0
    manifest = {
        "book_id": "BK-02",
        "source_pdf": str(PDF_PATH.relative_to(ROOT)).replace("\\", "/"),
        "source_pdf_pages": len(doc),
        "total_pages": total_pages,
        "native_pages": native_pages,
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

    print(f"BK-02 extraction done in {manifest['elapsed_seconds']}s")
    print(
        f"total_pages={total_pages} native={native_pages} ocr={ocr_pages} "
        f"low_text={len(empty_or_low_text_pages)} ({low_fraction * 100:.2f}%)"
    )
    if low_fraction > 0.20:
        print("BLOCKED: More than 20% of BK-02 pages remain empty after native + selective OCR fallback.")
        return 1
    print("BK-02 EXTRACTION GUARD PASSED.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
