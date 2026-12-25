#!/usr/bin/env python3
"""Stage 6 Verification Gate (SRS v1.0 freeze, 264 rules, compiled registry)."""

from __future__ import annotations

from _verify_corpus import verify_active_blockers_zero, verify_stage_corpus


def main() -> int:
    errors: list[str] = []
    verify_active_blockers_zero(errors)
    if errors:
        for err in errors:
            print(f"FAIL: {err}")
        return 1
    return verify_stage_corpus(
        "STAGE 6",
        {"BK01": 201, "BK02": 27, "BK03": 22, "BK04": 7, "BK05": 7},
        {"BK-01": 160, "BK-02": 83, "BK-03": 10, "BK-04": 5, "BK-05": 37},
        {"BK05"},
        require_registry=True,
    )


if __name__ == "__main__":
    raise SystemExit(main())
