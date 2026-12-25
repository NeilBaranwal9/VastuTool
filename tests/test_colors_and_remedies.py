"""Tests for color recommendation modes and cross-rule remedy safety checks."""

from __future__ import annotations

import json
import pathlib

from vastu_core.engine import run_audit
from vastu_core.remedies import build_remedy_plan
from vastu_core.registry import load_registry

FIXTURES = pathlib.Path(__file__).resolve().parent / "fixtures"


def _load(name: str) -> dict:
    return json.loads((FIXTURES / name).read_text(encoding="utf-8"))


def _kitchen_colors(prop: dict, preset: str, mode: str) -> dict:
    report = run_audit(prop, {"preset": preset, "color_precedence_mode": mode})
    return next(r for r in report["room_color_recommendations"] if r["room_id"] == "r_kitchen")


def test_color_precedence_modes_switch_correctly() -> None:
    prop = _load("square_10x10_north0.json")
    kit_e = _kitchen_colors(prop, "ELEMENTAL_COLOR_STRICT", "ELEMENT_OVERRIDES_ROOM")
    assert "BLUE" in kit_e["forbidden_colors"] and "BLACK" in kit_e["forbidden_colors"]
    assert any("wall_colors=BLUE" in d for d in kit_e["active_defects"])

    kit_w = _kitchen_colors(prop, "APPLIEDVASTU_APARTMENT", "NEUTRAL_FALLBACK_WHITE")
    assert "WHITE" in kit_w["allowed_colors"] and "WHITE" not in kit_w["forbidden_colors"]

    kit_c = _kitchen_colors(prop, "ELEMENTAL_COLOR_STRICT", "NEUTRAL_FALLBACK_CREAM")
    assert "CREAM" in kit_c["allowed_colors"] and "WHITE" in kit_c["forbidden_colors"]

    kit_f = _kitchen_colors(prop, "MODERN_16ZONE_DEFAULT", "ROOM_FUNCTION_FIRST")
    assert "ORANGE" in kit_f["allowed_colors"]


def test_remedy_filter_and_cross_rule_anti_color_flag() -> None:
    prop = _load("square_10x10_north0.json")
    r_no_zd = run_audit(prop, {"preset": "MODERN_16ZONE_DEFAULT", "allow_zero_demolition_remedies": False})
    assert all(item["remedy_type"] != "ZERO_DEMOLITION" for item in r_no_zd["remedy_plan"])

    # Synthetic cross-rule safety check: blue-colored remedy suggested in Fire zone SE
    reg = load_registry()
    fake_rule = {
        "RULE-BK02-0011": {
            "citation": "[BK-02 | p.009]",
            "domain": "COLOR",
            "recommendations": {"remedies": ["Place blue glass bowl"]},
        }
    }
    fake_verdict = [
        {
            "rule_id": "RULE-BK02-0011",
            "status": "DEFECT",
            "severity": "HIGH",
            "computed_evidence": {"clashes": [{"room_id": "r_kitchen", "zone_16": "SE"}]},
        }
    ]
    assert reg.total_rules == 319
    plan = build_remedy_plan(fake_verdict, fake_rule, {"allow_zero_demolition_remedies": True, "remedy_mode": "BOTH"})
    assert len(plan) == 1
    assert plan[0]["cross_rule_conflict_flag"] is True
