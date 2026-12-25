#!/usr/bin/env python3
"""Stage 1 Verification Gate (BK-01 Handbook of Vastu)."""

from __future__ import annotations

from _verify_corpus import verify_stage_corpus


def main() -> int:
    return verify_stage_corpus("STAGE 1", {"BK01": 201}, {"BK-01": 160}, {"BK01"})


if __name__ == "__main__":
    raise SystemExit(main())
