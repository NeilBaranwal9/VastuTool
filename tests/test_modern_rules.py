"""Tests covering all 63/63 modern rules across BK-02, BK-03, BK-04, and BK-05."""

from __future__ import annotations

import json
import pathlib

from vastu_core.engine import run_audit
from vastu_core.evaluators import MODERN_RULE_HANDLERS
from vastu_core.registry import load_registry

FIXTURES = pathlib.Path(__file__).resolve().parent / "fixtures"


def _load(name: str) -> dict:
    return json.loads((FIXTURES / name).read_text(encoding="utf-8"))


def test_exact_63_of_63_modern_rules_registered() -> None:
    reg = load_registry()
    expected = set(reg.modern_rule_ids())
    actual = set(MODERN_RULE_HANDLERS.keys())
    assert len(expected) == 63
    assert actual == expected


def test_multi_profile_compare_executes_all_264_rules_with_zero_deferred() -> None:
    prop = _load("square_10x10_north0.json")
    report = run_audit(prop, preset="DUAL_GRID_COMPARE")
    emitted_ids = {v["rule_id"] for v in report["rule_verdicts"]}
    reg = load_registry()
    assert emitted_ids == set(reg.rules_by_id.keys())
    assert len(emitted_ids) == 264
    assert "deferred_to_stage_8" not in report["summary_metrics"]
    conflict_ids = {c["conflict_id"] for c in report["active_conflicts"]}
    assert {"CONFLICT-014", "CONFLICT-015", "CONFLICT-016", "CONFLICT-017", "CONFLICT-018", "CONFLICT-019"}.issubset(conflict_ids)


def test_classical_preset_executes_all_201_bk01_rules() -> None:
    prop = _load("square_10x10_north0.json")
    report = run_audit(prop, preset="CLASSICAL_NIRANJAN_BABU")
    bk01_ids = {v["rule_id"] for v in report["rule_verdicts"] if v["rule_id"].startswith("RULE-BK01-")}
    assert len(bk01_ids) == 201
    assert "deferred_to_stage_8" not in report["summary_metrics"]
    assert report["ayadi_summary"] is not None


def test_square_fixture_catches_se_blue_kitchen_and_ne_toilet() -> None:
    prop = _load("square_10x10_north0.json")
    report = run_audit(prop, preset="MODERN_16ZONE_DEFAULT")
    verdicts = {v["rule_id"]: v for v in report["rule_verdicts"]}
    assert verdicts["RULE-BK02-0005"]["status"] == "DEFECT"
    assert verdicts["RULE-BK03-0016"]["status"] == "DEFECT"
    assert verdicts["RULE-BK03-0013"]["status"] == "IDEAL"


def test_apartment_bk05_rules_and_conflicts() -> None:
    prop = _load("apartment_flat_bk05.json")
    report = run_audit(prop, preset="APPLIEDVASTU_APARTMENT")
    verdicts = {v["rule_id"]: v for v in report["rule_verdicts"]}
    assert verdicts["RULE-BK05-0001"]["status"] == "DEFECT"
    assert verdicts["RULE-BK05-0003"]["status"] == "DEFECT"
    assert verdicts["RULE-BK05-0004"]["status"] == "DEFECT"
    assert verdicts["RULE-BK05-0007"]["evaluation_mode"] == "USER_ASSERTED_QUALITATIVE"
    assert report["geometry_summary"]["devta_45_mappings"][0]["name"] == "Surya"

    # Compare BK-02 devta numbering toggle (CONFLICT-017)
    r_bk02 = run_audit(prop, preset="MODERN_16ZONE_DEFAULT")
    assert r_bk02["geometry_summary"]["devta_45_mappings"][0]["name"] == "Roga"


def test_advisory_toggle_excludes_advisory_rules() -> None:
    prop = _load("square_10x10_north0.json")
    report_off = run_audit(prop, {"preset": "DUAL_GRID_COMPARE", "include_advisory_rules": False})
    modes = {v["evaluation_mode"] for v in report_off["rule_verdicts"]}
    assert "ADVISORY_NEEDS_QUANTIFICATION" not in modes


def test_adr001_scoring_modes_weighted_and_tie() -> None:
    prop = _load("square_10x10_north0.json")
    r_tier = run_audit(prop, preset="MODERN_16ZONE_DEFAULT")
    assert r_tier["summary_metrics"]["weighted_score"] is None
    r_wt = run_audit(prop, {"preset": "MODERN_16ZONE_DEFAULT", "scoring_mode": "CONFIGURABLE_WEIGHTED"})
    assert isinstance(r_wt["summary_metrics"]["weighted_score"], (int, float))
    assert "ADR-001" in r_wt["summary_metrics"]["weighted_score_disclaimer"]
