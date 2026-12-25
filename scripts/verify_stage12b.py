#!/usr/bin/env python3
"""Stage 12B Release Verification Gate (BK-06, 319/319 rules, v1.1-srs-freeze)."""

from __future__ import annotations

from _verify_corpus import verify_stage_release

SHOTS = ("studio_1440.png", "studio_1280.png", "explain_tab.png", "guide_view.png", "settings_drawer.png", "compare_view.png", "ayadi_view.png")
CURATED = ("studio_1440.png", "explain_tab.png", "compare_view.png", "ayadi_view.png", "settings_drawer.png")


def main() -> int:
    return verify_stage_release(
        "STAGE 12B", "v1.1-srs-freeze",
        "e721bef74c4b6bb8d7bbca7e845d98d02cdd8c518addd9f802e43d618b87e67f",
        319, {"BK01": 201, "BK02": 27, "BK03": 22, "BK04": 7, "BK05": 7, "BK06": 55},
        "scripts/verify_stage12b.py", SHOTS, CURATED,
    )


if __name__ == "__main__":
    raise SystemExit(main())
