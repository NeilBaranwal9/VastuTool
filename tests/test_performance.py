"""Performance benchmark test (NFR-PRF: < 200ms median on 50 rooms / 200 fixtures)."""

from __future__ import annotations

import json
import pathlib
import statistics
import time

from vastu_core.engine import run_audit

FIXTURE = pathlib.Path(__file__).resolve().parent / "fixtures" / "stress_50_rooms_200_fixtures.json"


def test_stress_50_rooms_200_fixtures_under_200ms() -> None:
    prop = json.loads(FIXTURE.read_text(encoding="utf-8"))
    # Warm caches (schema validators + rule registry)
    run_audit(prop, preset="DUAL_GRID_COMPARE")

    samples_ms: list[float] = []
    for _ in range(5):
        t0 = time.perf_counter()
        report = run_audit(prop, preset="DUAL_GRID_COMPARE")
        dt_ms = (time.perf_counter() - t0) * 1000.0
        samples_ms.append(dt_ms)
        assert len(report["room_color_recommendations"]) == 50

    median_ms = statistics.median(samples_ms)
    assert median_ms < 200.0, f"Median runtime {median_ms:.2f}ms exceeded 200.0ms budget (samples={samples_ms})"
