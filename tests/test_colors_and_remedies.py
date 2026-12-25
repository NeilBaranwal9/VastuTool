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


def test_color_precedence_modes_switch_correctly() -> None:
    prop = _load("square_10x10_north0.json")

    r_elem = run_audit(prop, {"preset": "ELEMENTAL_COLOR_STRICT", "color_precedence_mode": "ELEMENT_OVERRIDES_ROOM"})
    kit_e = next(r for r in r_elem["room_color_recommendations"] if r["room_id"] == "r_kitchen")
    assert "BLUE" in kit_e["forbidden_colors"]
    assert "BLACK" in kit_e["forbidden_colors"]
    assert any("wall_colors=BLUE" in d for d in kit_e["active_defects"])

    r_white = run_audit(prop, {"preset": "APPLIEDVASTU_APARTMENT", "color_precedence_mode": "NEUTRAL_FALLBACK_WHITE"})
    kit_w = next(r for r in r_white["room_color_recommendations"] if r["room_id"] == "r_kitchen")
    assert "WHITE" in kit_w["allowed_colors"]
    assert "WHITE" not in kit_w["forbidden_colors"]

    r_cream = run_audit(prop, {"preset": "ELEMENTAL_COLOR_STRICT", "color_precedence_mode": "NEUTRAL_FALLBACK_CREAM"})
    kit_c = next(r for r in r_cream["room_color_recommendations"] if r["room_id"] == "r_kitchen")
    assert "CREAM" in kit_c["allowed_colors"]
    assert "WHITE" in kit_c["forbidden_colors"]

    r_func = run_audit(prop, {"preset": "MODERN_16ZONE_DEFAULT", "color_precedence_mode": "ROOM_FUNCTION_FIRST"})
    kit_f = next(r for r in r_func["room_color_recommendations"] if r["room_id"] == "r_kitchen")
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
    assert reg.total_rules == 264
    plan = build_remedy_plan(fake_verdict, fake_rule, {"allow_zero_demolition_remedies": True, "remedy_mode": "BOTH"})
    assert len(plan) == 1
    assert plan[0]["cross_rule_conflict_flag"] is True
