#!/usr/bin/env python3
"""Extract BK-06 (The Vishwakarma Prakash Retold) via shared extractor."""

from __future__ import annotations

import pathlib

from _extract_common import run_book_extraction, run_if_main

ROOT = pathlib.Path(__file__).resolve().parent.parent
CONFIG = {
    "book_id": "BK-06",
    "root": ROOT,
    "pdf_path": ROOT / "books" / "BK-06_vishwakarma_prakash.pdf",
    "out_dir": ROOT / "workspace" / "bk06_pages",
    "render_scale": 2.5,
    "split_spreads": False,
    "embedded_ocr": True,
    "min_bbox": (120.0, 100.0),
    "min_px": (150, 120),
}


def main() -> int:
    return run_book_extraction(CONFIG)


if __name__ == "__main__":
    run_if_main(main)
