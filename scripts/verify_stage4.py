#!/usr/bin/env python3
"""Stage 4 Verification Gate (BK-01..BK-04)."""

from __future__ import annotations

from _verify_corpus import verify_stage_corpus


def main() -> int:
    return verify_stage_corpus(
        "STAGE 4",
        {"BK01": 201, "BK02": 27, "BK03": 22, "BK04": 7},
        {"BK-01": 160, "BK-02": 83, "BK-03": 10, "BK-04": 5},
        {"BK04"},
    )


if __name__ == "__main__":
    raise SystemExit(main())
