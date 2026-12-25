"""Tests covering all 319/319 rules, BK-01 classical house, and all 6 ADR toggles."""

from __future__ import annotations

import json
import pathlib

from vastu_core.engine import run_audit
from vastu_core.evaluators import ALL_RULE_HANDLERS, BK01_HANDLERS
from vastu_core.registry import load_registry

FIXTURES = pathlib.Path(__file__).resolve().parent / "fixtures"
GOLDEN = pathlib.Path(__file__).resolve().parent / "golden"


def _load(name: str) -> dict:
    return json.loads((FIXTURES / name).read_text(encoding="utf-8"))


def test_full_319_of_319_rules_registered() -> None:
    reg = load_registry()
    assert len(BK01_HANDLERS) == 201
    assert len(ALL_RULE_HANDLERS) == 319
    assert set(ALL_RULE_HANDLERS.keys()) == set(reg.rules_by_id.keys())


def test_adr002_hasta_standard_changes_ayadi_verdicts() -> None:
    prop = _load("classical_house_bk01.json")
    prop["plot"]["unit"] = "FEET"
    prop["plot"]["length"] = 60.0
    prop["plot"]["width"] = 40.0
    prop["plot"]["polygon_vertices"] = [[0, 0], [40, 0], [40, 60], [0, 60]]

    r_ach = run_audit(prop, {"hasta_standard": "ACHARYA_18IN"}, preset="CLASSICAL_NIRANJAN_BABU")
    r_may = run_audit(prop, {"hasta_standard": "MAYAMATA_72CM"}, preset="CLASSICAL_NIRANJAN_BABU")
    assert r_ach["ayadi_summary"]["length_hasta"] != r_may["ayadi_summary"]["length_hasta"]
    assert r_ach["ayadi_summary"]["hasta_cm"] == 45.72
    assert r_may["ayadi_summary"]["hasta_cm"] == 72.0


def test_adr003_c_parameter_alters_vara_tithi_verdicts() -> None:
    prop = _load("classical_house_bk01.json")
    r_circ = run_audit(prop, {"ayadi_c_parameter": "CIRCUMFERENCE"}, preset="CLASSICAL_NIRANJAN_BABU")
    r_hgt = run_audit(prop, {"ayadi_c_parameter": "HEIGHT"}, preset="CLASSICAL_NIRANJAN_BABU")
    v_circ = {v["rule_id"]: v for v in r_circ["rule_verdicts"]}
    v_hgt = {v["rule_id"]: v for v in r_hgt["rule_verdicts"]}
    assert v_circ["RULE-BK01-0059"]["computed_evidence"]["c_parameter_used"] == "CIRCUMFERENCE"
    assert v_hgt["RULE-BK01-0059"]["computed_evidence"]["c_parameter_used"] == "HEIGHT"
    assert v_circ["RULE-BK01-0060"]["computed_evidence"]["tithi"] != v_hgt["RULE-BK01-0060"]["computed_evidence"]["tithi"]


def test_adr004_well_authority_brihat_vs_mayamata() -> None:
    prop = _load("classical_house_bk01.json")  # well in E
    r_bs = run_audit(prop, {"well_authority": "BRIHAT_SAMHITA"}, preset="CLASSICAL_NIRANJAN_BABU")
    r_mm = run_audit(prop, {"well_authority": "MAYAMATA"}, preset="CLASSICAL_NIRANJAN_BABU")
    v_bs = {v["rule_id"]: v for v in r_bs["rule_verdicts"]}
    v_mm = {v["rule_id"]: v for v in r_mm["rule_verdicts"]}
    assert v_bs["RULE-BK01-0074"]["status"] == "DEFECT"
    assert "OQ-025" in v_bs["RULE-BK01-0074"]["open_questions"]
    assert v_mm["RULE-BK01-0075"]["status"] == "IDEAL"
    assert "OQ-025" in v_mm["RULE-BK01-0075"]["open_questions"]


def test_adr005_mahadwara_counting_flip_changes_entrance_verdict() -> None:
    prop = _load("classical_house_bk01.json")  # E main door wall_division_9 = 4
    r_cw = run_audit(prop, {"mahadwara_counting_order": "CLOCKWISE_PERIMETER"}, preset="CLASSICAL_NIRANJAN_BABU")
    r_ccw = run_audit(prop, {"mahadwara_counting_order": "COUNTERCLOCKWISE_PERIMETER"}, preset="CLASSICAL_NIRANJAN_BABU")
    v_cw = {v["rule_id"]: v for v in r_cw["rule_verdicts"]}["RULE-BK01-0094"]
    v_ccw = {v["rule_id"]: v for v in r_ccw["rule_verdicts"]}["RULE-BK01-0094"]
    assert v_cw["status"] == "IDEAL"
    assert v_ccw["status"] == "CONDITIONAL"


def test_adr006_kusumadanta_north_wall_precedence_toggle() -> None:
    prop = _load("classical_house_bk01.json")
    prop["openings"][0]["wall_side"] = "N"
    prop["openings"][0]["wall_division_9"] = 4
    prop["openings"][0]["attributes"]["mandala_square"] = "KUSUMADANTA"

    r_ch16 = run_audit(prop, {"bk01_ch16_precedence": "CHAPTER_16_CANON"}, preset="CLASSICAL_NIRANJAN_BABU")
    r_s5 = run_audit(prop, {"bk01_ch16_precedence": "SEC_V_SAMPLE_PLANS"}, preset="CLASSICAL_NIRANJAN_BABU")
    v_ch16 = {v["rule_id"]: v for v in r_ch16["rule_verdicts"]}["RULE-BK01-0199"]
    v_s5 = {v["rule_id"]: v for v in r_s5["rule_verdicts"]}["RULE-BK01-0199"]
    assert v_ch16["status"] == "DEFECT"
    assert v_s5["status"] == "CONDITIONAL"
    assert "OQ-047" in v_ch16["open_questions"] and "OQ-047" in v_s5["open_questions"]


def test_adr001_balanced_tie_and_adr007_advisory_toggle() -> None:
    prop = _load("classical_house_bk01.json")
    r_off = run_audit(prop, {"include_advisory_rules": False}, preset="CLASSICAL_NIRANJAN_BABU")
    modes_off = {v["evaluation_mode"] for v in r_off["rule_verdicts"]}
    assert "ADVISORY_NEEDS_QUANTIFICATION" not in modes_off

    r_on = run_audit(prop, {"include_advisory_rules": True}, preset="CLASSICAL_NIRANJAN_BABU")
    v_on = {v["rule_id"]: v for v in r_on["rule_verdicts"]}
    assert v_on["RULE-BK01-0027"]["evaluation_mode"] == "USER_ASSERTED_QUALITATIVE"
    assert v_on["RULE-BK01-0004"]["evaluation_mode"] == "ADVISORY_NEEDS_QUANTIFICATION"

    r_wt = run_audit(prop, {"scoring_mode": "CONFIGURABLE_WEIGHTED"}, preset="CLASSICAL_NIRANJAN_BABU")
    assert r_wt["summary_metrics"]["weighted_score"] is not None


def test_golden_snapshots_classical_and_multi_profile() -> None:
    classical_prop = _load("classical_house_bk01.json")
    r_cl = run_audit(classical_prop, preset="CLASSICAL_NIRANJAN_BABU")
    bk01_ids = {v["rule_id"] for v in r_cl["rule_verdicts"] if v["rule_id"].startswith("RULE-BK01-")}
    assert bk01_ids == set(BK01_HANDLERS.keys())
    assert len(r_cl["rule_verdicts"]) == 208  # 201 BK-01 + 7 BK-04 projected gridding rules
    golden_cl = GOLDEN / "classical_house_bk01_default.json"
    if golden_cl.exists():
        rendered = json.dumps(r_cl, indent=2, sort_keys=True, ensure_ascii=False) + "\n"
        assert rendered == golden_cl.read_text(encoding="utf-8")

    sq_prop = _load("square_10x10_north0.json")
    r_mp = run_audit(sq_prop, {"tradition_profile": "MULTI_PROFILE_COMPARE"}, preset="DUAL_GRID_COMPARE")
    assert len(r_mp["rule_verdicts"]) == 319
    golden_mp = GOLDEN / "multi_profile_compare_square.json"
    if golden_mp.exists():
        rendered_mp = json.dumps(r_mp, indent=2, sort_keys=True, ensure_ascii=False) + "\n"
        assert rendered_mp == golden_mp.read_text(encoding="utf-8")
