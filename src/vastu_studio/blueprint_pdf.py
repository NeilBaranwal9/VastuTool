"""Offline in-memory PDF blueprint rasterizer using PyMuPDF."""

from __future__ import annotations

import base64
from typing import Any, Dict

import pymupdf

MAX_PDF_BYTES = 15 * 1024 * 1024
BASE_DPI = 180.0
MAX_LONG_EDGE_PX = 2400.0


def _compute_render_scale(page: pymupdf.Page) -> float:
    rect = page.rect
    base_scale = BASE_DPI / 72.0
    longest_pt = max(float(rect.width), float(rect.height), 1.0)
    return min(base_scale, MAX_LONG_EDGE_PX / longest_pt)


def _validate_pdf_bytes(pdf_bytes: bytes) -> None:
    if not pdf_bytes:
        raise ValueError("PDF payload is empty")
    if len(pdf_bytes) > MAX_PDF_BYTES:
        raise ValueError(f"PDF exceeds maximum allowed size of {MAX_PDF_BYTES // (1024 * 1024)} MB")
    if not pdf_bytes.lstrip().startswith(b"%PDF"):
        raise ValueError("File does not have a valid PDF header")


def render_pdf_blueprint(pdf_bytes: bytes, page_number: int = 1) -> Dict[str, Any]:
    """Rasterize one page of a PDF blueprint cleanly in memory to a PNG data URL."""
    _validate_pdf_bytes(pdf_bytes)
    try:
        with pymupdf.open(stream=pdf_bytes, filetype="pdf") as doc:
            page_count = int(doc.page_count)
            if page_count < 1:
                raise ValueError("PDF contains zero pages")
            if page_number < 1 or page_number > page_count:
                raise ValueError(f"Requested page {page_number} is out of range (1..{page_count})")
            page = doc.load_page(page_number - 1)
            scale = _compute_render_scale(page)
            pix = page.get_pixmap(matrix=pymupdf.Matrix(scale, scale), alpha=False)
            png_bytes = pix.tobytes("png")
            b64 = base64.b64encode(png_bytes).decode("ascii")
            return {
                "data_url": f"data:image/png;base64,{b64}",
                "width_px": int(pix.width),
                "height_px": int(pix.height),
                "page": int(page_number),
                "page_count": page_count,
            }
    except (pymupdf.FileDataError, RuntimeError) as exc:
        raise ValueError(f"Invalid or unreadable PDF: {exc}") from exc


def render_pdf_blueprint_base64(pdf_base64: str, page_number: int = 1) -> Dict[str, Any]:
    """Decode base64 PDF payload (accepting optional data URL prefix) and render PNG."""
    cleaned = pdf_base64.strip()
    if "," in cleaned and cleaned.lower().startswith("data:"):
        cleaned = cleaned.split(",", 1)[1]
    try:
        raw = base64.b64decode(cleaned, validate=True)
    except ValueError as exc:
        raise ValueError(f"Invalid base64 PDF encoding: {exc}") from exc
    return render_pdf_blueprint(raw, page_number)
