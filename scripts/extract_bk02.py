#!/usr/bin/env python3
"""Extract BK-02 (16-Zone Vastu Shastra & Remedial Audit Reference) via shared extractor."""

from __future__ import annotations

import pathlib

from _extract_common import run_book_extraction, run_if_main

ROOT = pathlib.Path(__file__).resolve().parent.parent
CONFIG = {
    "book_id": "BK-02",
    "root": ROOT,
    "pdf_path": ROOT / "books" / "BK-02_16zone_vastu_reference.pdf",
    "out_dir": ROOT / "workspace" / "bk02_pages",
    "render_scale": 3.0,
    "split_spreads": True,
    "embedded_ocr": False,
}


def main() -> int:
    return run_book_extraction(CONFIG)


if __name__ == "__main__":
    run_if_main(main)
