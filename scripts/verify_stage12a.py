#!/usr/bin/env python3
"""Stage 12A Verification Gate (BK-01..BK-06, SRS v1.1, Registry v1.1.0)."""

from __future__ import annotations

import json

from _verify_corpus import PAGE_DIRS, verify_active_blockers_zero, verify_stage_corpus


def main() -> int:
    errors: list[str] = []
    verify_active_blockers_zero(errors)
    if errors:
        for err in errors:
            print(f"FAIL: {err}")
        return 1
    bk06_total = int(json.loads((PAGE_DIRS["BK-06"] / "manifest.json").read_text(encoding="utf-8"))["total_pages"])
    return verify_stage_corpus(
        "STAGE 12A",
        {"BK01": 201, "BK02": 27, "BK03": 22, "BK04": 7, "BK05": 7, "BK06": 55},
        {"BK-01": 160, "BK-02": 83, "BK-03": 10, "BK-04": 5, "BK-05": 37, "BK-06": bk06_total},
        {"BK06"},
        require_registry=True,
    )


if __name__ == "__main__":
    raise SystemExit(main())
