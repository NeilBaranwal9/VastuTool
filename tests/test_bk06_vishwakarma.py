"""Comprehensive BK-06 (The Vishwakarma Prakash Retold) & 319/319 rule suite."""

from __future__ import annotations

import json
import pathlib

from vastu_core.ayadi.navapadartha import compute_navapadartha, evaluate_vkp_bed_proportions
from vastu_core.ayadi.units import VKP_ANGULA_CM, VKP_HASTA_CM, resolve_hasta_spec
from vastu_core.compare import compare_profiles
from vastu_core.engine import run_audit
from vastu_core.evaluators import ALL_RULE_HANDLERS
from vastu_core.evaluators.bk06 import BK06_HANDLERS
from vastu_core.geometry.marma import build_equal_81_home_grid, compute_marma_metrics
from vastu_core.registry import load_registry

FIXTURES = pathlib.Path(__file__).resolve().parent / "fixtures"
GOLDEN = pathlib.Path(__file__).resolve().parent / "golden"


def _load(name: str) -> dict:
    return json.loads((FIXTURES / name).read_text(encoding="utf-8"))


def test_registry_and_handler_counts_319_total() -> None:
    reg = load_registry()
    assert reg.total_rules == 319
    assert reg.per_book_counts == {
        "BK01": 201,
        "BK02": 27,
        "BK03": 22,
        "BK04": 7,
        "BK05": 7,
        "BK06": 55,
    }
    assert len(BK06_HANDLERS) == 55
    assert len(ALL_RULE_HANDLERS) == 319
    assert set(ALL_RULE_HANDLERS.keys()) == set(reg.rules_by_id.keys())


def test_adr010_vkp_24in_unit_standard() -> None:
    assert VKP_ANGULA_CM == 2.54
    assert VKP_HASTA_CM == 60.96
    spec = resolve_hasta_spec({"hasta_standard": "VKP_24IN"})
    assert spec["hasta_cm"] == 60.96
    assert spec["angula_cm"] == 2.54
    assert spec["citation"] == "[BK-06 | p.538]"


def test_navapadartha_worked_example_and_adr009_toggle() -> None:
    # [BK-06 | p.302-305] worked example: 31 x 21 = 651
    r_x9 = compute_navapadartha(31, 21, "HASTA", {"vkp_aay_formula_mode": "PIND_TIMES_9_MOD_8"})
    assert r_x9["pind"] == 651
    assert r_x9["aay"] == 3 and r_x9["aay_name"] == "Simha"
    assert r_x9["vaar"] == 0 and r_x9["vaar_day"] == "Saturday"
    assert r_x9["ansh"] == 0 and r_x9["dravya"] == 0
    assert r_x9["rinh"] == 1 and r_x9["nakshatra"] == 24
    assert r_x9["tithi"] == 3 and r_x9["yog"] == 12 and r_x9["aayu"] == 48
    assert r_x9["core_pass"] is False  # Saturday Vaar=0 is inauspicious

    # ADR-009 switches citation and formula branch (PIND_MOD_8 vs PIND_TIMES_9_MOD_8; algebraically congruent mod 8)
    r_mod = compute_navapadartha(31, 21, "HASTA", {"vkp_aay_formula_mode": "PIND_MOD_8"})
    assert r_mod["vkp_aay_formula_mode"] == "PIND_MOD_8"
    assert r_mod["aay_citation"] == "[BK-06 | p.282]"
    assert r_mod["aay"] == 651 % 8


def test_adr011_bed_proportion_modes() -> None:
    b_std = evaluate_vkp_bed_proportions(81.0, 40.5, 20.25, "STANDARD_HALF_QUARTER")
    assert b_std["aligned"] is True and b_std["expected_height_in"] == 20.25
    b_h3 = evaluate_vkp_bed_proportions(81.0, 40.5, 27.0, "HEIGHT_ONE_THIRD")
    assert b_h3["aligned"] is True and b_h3["expected_height_in"] == 27.0
    assert evaluate_vkp_bed_proportions(81.0, 40.5, 20.25, "HEIGHT_ONE_THIRD")["aligned"] is False
    b_roy = evaluate_vkp_bed_proportions(80.0, 35.0, 26.67, "ROYAL_MINUS_EIGHTH")
    assert b_roy["expected_width_in"] == 35.0 and b_roy["aligned"] is True


def test_marma_metrics_and_equal_81_home_grid() -> None:
    mm = compute_marma_metrics(54, 54, "HASTA", {"hasta_standard": "VKP_24IN"})
    assert mm["pad_length_hasta"] == 6.0
    assert mm["marma_size_in"] == 18.0
    assert mm["vansh_width_in"] == 6.0
    assert mm["shira_width_in"] == 9.0
    assert mm["grid_cells"] == 81

    grid = build_equal_81_home_grid([[0, 0], [54, 0], [54, 54], [0, 54]])
    assert grid["grid_cells"] == 81
    assert grid["cell_width"] == 6.0 and grid["cell_height"] == 6.0


def test_vishwakarma_house_vedh_shailya_and_toggles() -> None:
    prop = _load("vishwakarma_house_bk06.json")
    rep = run_audit(prop, preset="CLASSICAL_NORTH_VISHWAKARMA")
    verds = {v["rule_id"]: v for v in rep["rule_verdicts"]}
    assert len(rep["rule_verdicts"]) == 55
    assert verds["RULE-BK06-0020"]["status"] == "DEFECT"  # Sanghat Vedh
    assert verds["RULE-BK06-0021"]["status"] == "DEFECT"  # Dand 25 <= 30 on N
    assert verds["RULE-BK06-0022"]["status"] == "DEFECT"  # Peepal on E
    assert verds["RULE-BK06-0033"]["status"] == "IDEAL"   # E2/E3 North ideal door
    assert verds["RULE-BK06-0037"]["status"] == "DEFECT"  # 3:1 vs default RATIO_2_TO_1
    assert verds["RULE-BK06-0041"]["status"] == "IDEAL"   # SSW toilet, N store, NE pooja
    assert verds["RULE-BK06-0047"]["status"] == "DEFECT"  # E well under BRIHAT_SAMHITA
    assert verds["RULE-BK06-0054"]["status"] == "DEFECT"  # Shailya bones < 7 ft

    # Clearing Shailya to >= 7 ft transitions RULE-BK06-0054 to REMEDY
    prop_clean = json.loads(json.dumps(prop))
    prop_clean["plot"]["shailya_profile"]["excavation_depth_ft"] = 7.5
    prop_clean["plot"]["shailya_profile"]["shailyodwar_completed"] = True
    rep_clean = run_audit(prop_clean, preset="CLASSICAL_NORTH_VISHWAKARMA")
    v_clean = {v["rule_id"]: v for v in rep_clean["rule_verdicts"]}
    assert v_clean["RULE-BK06-0054"]["status"] == "REMEDY"

    # Flip door_ratio_authority & well_authority
    rep_flip = run_audit(
        prop,
        {"door_ratio_authority": "RATIO_3_TO_1", "well_authority": "MAYAMATA"},
        preset="CLASSICAL_NORTH_VISHWAKARMA",
    )
    v_flip = {v["rule_id"]: v for v in rep_flip["rule_verdicts"]}
    assert v_flip["RULE-BK06-0037"]["status"] == "IDEAL"
    assert v_flip["RULE-BK06-0047"]["status"] == "IDEAL"


def test_vishwakarma_golden_snapshot_and_cross_book_compare() -> None:
    prop = _load("vishwakarma_house_bk06.json")
    rep = run_audit(prop, preset="CLASSICAL_NORTH_VISHWAKARMA")
    golden_path = GOLDEN / "vishwakarma_north_bk06_default.json"
    assert golden_path.exists()
    rendered = json.dumps(rep, indent=2, sort_keys=True, ensure_ascii=False) + "\n"
    assert rendered == golden_path.read_text(encoding="utf-8")

    cmp_res = compare_profiles(
        prop,
        ["CLASSICAL_NORTH_VISHWAKARMA", "CLASSICAL_NIRANJAN_BABU", "MODERN_16ZONE_DEFAULT"],
    )
    cids = {d.get("conflict_id") for d in cmp_res["divergent_verdicts"] if d.get("conflict_id")}
    assert {"CONFLICT-020", "CONFLICT-021", "CONFLICT-023", "CONFLICT-024", "CONFLICT-025", "CONFLICT-026", "CONFLICT-029"}.issubset(cids)
