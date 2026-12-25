#!/usr/bin/env python3
"""Extract BK-04 (Correct Vastu Energy Zone Gridding Methodology) via shared extractor."""

from __future__ import annotations

import pathlib

from _extract_common import run_book_extraction, run_if_main

ROOT = pathlib.Path(__file__).resolve().parent.parent
CONFIG = {
    "book_id": "BK-04",
    "root": ROOT,
    "pdf_path": ROOT / "books" / "BK-04_gridding_methodology.pdf",
    "out_dir": ROOT / "workspace" / "bk04_pages",
    "render_scale": 3.0,
    "split_spreads": False,
    "embedded_ocr": True,
    "min_bbox": (0.0, 0.0),
    "min_px": (100, 100),
}


def main() -> int:
    return run_book_extraction(CONFIG)


if __name__ == "__main__":
    run_if_main(main)
