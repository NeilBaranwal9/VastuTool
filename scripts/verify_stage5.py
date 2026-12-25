#!/usr/bin/env python3
"""Stage 5 Verification Gate (BK-01..BK-05)."""

from __future__ import annotations

from _verify_corpus import verify_stage_corpus


def main() -> int:
    return verify_stage_corpus(
        "STAGE 5",
        {"BK01": 201, "BK02": 27, "BK03": 22, "BK04": 7, "BK05": 7},
        {"BK-01": 160, "BK-02": 83, "BK-03": 10, "BK-04": 5, "BK-05": 37},
        {"BK05"},
    )


if __name__ == "__main__":
    raise SystemExit(main())
