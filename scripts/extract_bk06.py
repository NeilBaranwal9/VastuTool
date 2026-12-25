#!/usr/bin/env python3
"""Extract BK-06 (The Vishwakarma Prakash Retold) to per-page text files.

Uses PyMuPDF native text extraction preserving clean block reading order, plus
selective RapidOCR on low-text image pages and embedded diagram/table images
(PDF bbox >= 120x100 pt and pixel size >= 150x120 px) appended under [IMAGE_OCR]
when they contain non-duplicate text labels.
"""

from __future__ import annotations

import json
import pathlib
import re
import sys
import time
from typing import Dict, List

import fitz  # pymupdf

ROOT = pathlib.Path(__file__).resolve().parent.parent
PDF_PATH = ROOT / "books" / "BK-06_vishwakarma_prakash.pdf"
OUT_DIR = ROOT / "workspace" / "bk06_pages"
MIN_NON_WS_CHARS = 30
MIN_BBOX_W = 120.0
MIN_BBOX_H = 100.0
MIN_IMG_PX_W = 150
MIN_IMG_PX_H = 120
RENDER_SCALE = 2.5


def normalize_text(text: str) -> str:
    return text.replace("\r\n", "\n").replace("\r", "\n")


def norm_cmp(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip().lower()


def non_ws_len(text: str) -> int:
    return sum(1 for ch in text if not ch.isspace())


def sort_ocr_results(result) -> List[str]:
    if not result:
        return []
    items = []
    for box, text, _score in result:
        ys = [pt[1] for pt in box]
        xs = [pt[0] for pt in box]
        items.append((sum(ys) / len(ys), min(xs), text))
    items.sort(key=lambda t: (round(t[0] / 12.0), t[1]))
    return [t[2].strip() for t in items if t[2].strip()]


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
    ocr_cache: Dict[int, List[str]] = {}

    for seq, page in enumerate(doc, 1):
        native_text = normalize_text(page.get_text("text"))
        native_norm = norm_cmp(native_text)
        nws = non_ws_len(native_text)
        img_infos = page.get_image_info(xrefs=True)

        img_ocr_sections: List[str] = []
        method = "native"

        if nws < MIN_NON_WS_CHARS and img_infos:
            if ocr_engine is None:
                from rapidocr_onnxruntime import RapidOCR

                ocr_engine = RapidOCR()
            pix = page.get_pixmap(matrix=fitz.Matrix(RENDER_SCALE, RENDER_SCALE))
            ocr_lines = sort_ocr_results(ocr_engine(pix.tobytes("png"))[0])
            final_text = normalize_text("\n".join(ocr_lines))
            method = "ocr"
            ocr_pages += 1
        else:
            seen_xrefs = set()
            img_idx = 0
            for info in img_infos:
                xref = int(info.get("xref", 0) or 0)
                if not xref or xref in seen_xrefs:
                    continue
                bbox = info.get("bbox", (0, 0, 0, 0))
                bw = float(bbox[2]) - float(bbox[0])
                bh = float(bbox[3]) - float(bbox[1])
                if bw < MIN_BBOX_W or bh < MIN_BBOX_H:
                    continue
                seen_xrefs.add(xref)
                try:
                    raw_img = doc.extract_image(xref)
                except Exception:
                    continue
                pw, ph = int(raw_img.get("width", 0)), int(raw_img.get("height", 0))
                if pw < MIN_IMG_PX_W or ph < MIN_IMG_PX_H:
                    continue
                if xref in ocr_cache:
                    ocr_lines = ocr_cache[xref]
                else:
                    if ocr_engine is None:
                        from rapidocr_onnxruntime import RapidOCR

                        ocr_engine = RapidOCR()
                    res, _ = ocr_engine(raw_img["image"])
                    ocr_lines = sort_ocr_results(res)
                    ocr_cache[xref] = ocr_lines
                img_idx += 1
                unique_lines = [
                    ln for ln in ocr_lines if norm_cmp(ln) and norm_cmp(ln) not in native_norm
                ]
                if unique_lines:
                    ocr_txt = normalize_text("\n".join(unique_lines)).strip()
                    img_ocr_sections.append(f"[IMAGE_OCR #{img_idx} {pw}x{ph}]\n{ocr_txt}")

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
                "image_count": len(img_infos),
                "image_ocr_blocks": len(img_ocr_sections),
            }
        )

    total_pages = len(doc)
    low_fraction = (len(empty_or_low_text_pages) / total_pages) if total_pages else 1.0
    manifest = {
        "book_id": "BK-06",
        "title": "The Vishwakarma Prakash Retold (Ancient Science of Vastu)",
        "authors": "Siddharth Borad & Dr. Jayshree Om",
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

    print(f"BK-06 extraction done in {manifest['elapsed_seconds']}s")
    print(
        f"total_pages={total_pages} native={native_pages} native+image_ocr={native_plus_img_ocr} "
        f"ocr={ocr_pages} low_text={len(empty_or_low_text_pages)} ({low_fraction * 100:.2f}%)"
    )
    if low_fraction >= 0.20:
        print("BLOCKED: 20% or more of BK-06 pages remain empty.")
        return 1
    print("BK-06 EXTRACTION GUARD PASSED.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
