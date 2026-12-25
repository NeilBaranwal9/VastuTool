"""Performance benchmark tests (NFR-PRF: < 200ms median on 50 rooms / 200 fixtures)."""

from __future__ import annotations

import json
import pathlib
import statistics
import time

import pytest

from vastu_core.engine import run_audit

FIXTURE = pathlib.Path(__file__).resolve().parent / "fixtures" / "stress_50_rooms_200_fixtures.json"


@pytest.mark.parametrize(
    ("preset", "override"),
    [
        ("MODERN_16ZONE_DEFAULT", None),
        ("DUAL_GRID_COMPARE", {"tradition_profile": "MULTI_PROFILE_COMPARE"}),
    ],
)
def test_stress_50_rooms_200_fixtures_under_200ms(preset: str, override: dict | None) -> None:
    prop = json.loads(FIXTURE.read_text(encoding="utf-8"))
    run_audit(prop, override, preset=preset)

    samples_ms: list[float] = []
    for _ in range(5):
        t0 = time.perf_counter()
        report = run_audit(prop, override, preset=preset)
        dt_ms = (time.perf_counter() - t0) * 1000.0
        samples_ms.append(dt_ms)
        assert len(report["room_color_recommendations"]) == 50
        if override is not None:
            assert len(report["rule_verdicts"]) == 264

    median_ms = statistics.median(samples_ms)
    assert median_ms < 200.0, f"{preset} median {median_ms:.2f}ms exceeded 200.0ms budget (samples={samples_ms})"
