#!/usr/bin/env python3
"""Stage 10 Verification Gate (Obsidian Studio, CAD, Grounded Explainer)."""

from __future__ import annotations

from _verify_corpus import verify_stage_release

SHOTS = ("studio_1440.png", "studio_1280.png", "explain_tab.png", "guide_view.png", "settings_drawer.png", "compare_view.png", "ayadi_view.png")


def main() -> int:
    return verify_stage_release(
        "STAGE 10", "v1.0-srs-freeze",
        "fe7ed992b2a02173cd3b02d5585f779bc4fc1376acd5f681ab162b72a5be6ea1",
        264, {"BK01": 201, "BK02": 27, "BK03": 22, "BK04": 7, "BK05": 7},
        None, SHOTS,
    )


if __name__ == "__main__":
    raise SystemExit(main())
