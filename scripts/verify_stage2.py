#!/usr/bin/env python3
"""Stage 2 Verification Gate (BK-01..BK-02)."""

from __future__ import annotations

from _verify_corpus import verify_stage_corpus


def main() -> int:
    return verify_stage_corpus("STAGE 2", {"BK01": 201, "BK02": 27}, {"BK-01": 160, "BK-02": 83}, {"BK02"})


if __name__ == "__main__":
    raise SystemExit(main())
