#!/usr/bin/env python3
"""Stage 9 Verification Gate (Core + FastAPI Studio + Offline Playwright E2E)."""

from __future__ import annotations

from _verify_corpus import verify_stage_release


def main() -> int:
    return verify_stage_release(
        "STAGE 9", "v1.0-srs-freeze",
        "fe7ed992b2a02173cd3b02d5585f779bc4fc1376acd5f681ab162b72a5be6ea1",
        264, {"BK01": 201, "BK02": 27, "BK03": 22, "BK04": 7, "BK05": 7},
        None, ("studio_1440.png", "compare_view.png", "ayadi_view.png"),
    )


if __name__ == "__main__":
    raise SystemExit(main())
