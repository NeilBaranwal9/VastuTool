"""Tests for Ayadi Shadvarga math, BK-01 worked examples, and ADR-002/ADR-003 toggles."""

from __future__ import annotations

import pytest

from vastu_core.ayadi import compute_ayadi_shadvarga, convert_length, resolve_hasta_spec
from vastu_core.ayadi.units import ACHARYA_HASTA_CM, MAYAMATA_HASTA_CM


def test_unit_standards_and_oq013_ratio() -> None:
    ach = resolve_hasta_spec({"hasta_standard": "ACHARYA_18IN"})
    may = resolve_hasta_spec({"hasta_standard": "MAYAMATA_72CM"})
    cst = resolve_hasta_spec({"hasta_standard": "CUSTOM_CM", "custom_hasta_cm": 50.0})

    assert ach["hasta_cm"] == pytest.approx(45.72)
    assert ach["angula_cm"] == pytest.approx(1.905)
    assert may["hasta_cm"] == pytest.approx(72.0)
    assert may["angula_cm"] == pytest.approx(3.0)
    assert cst["hasta_cm"] == pytest.approx(50.0)
    # OQ-013 scale factor (~1.5748x)
    assert (may["hasta_cm"] / ach["hasta_cm"]) == pytest.approx(1.5748, abs=1e-3)

    # 1 raju = 832 angula = 52 ft under Acharya 18in [BK-01 | p.045]
    raju = convert_length(1.0, "RAJU", ACHARYA_HASTA_CM)
    assert raju["angula"] == pytest.approx(832.0)
    assert raju["feet"] == pytest.approx(52.0)

    # Same 10m length converts differently under Mayamata vs Acharya
    h_ach = convert_length(10.0, "METERS", ACHARYA_HASTA_CM)["hasta"]
    h_may = convert_length(10.0, "METERS", MAYAMATA_HASTA_CM)["hasta"]
    assert h_ach > h_may
    assert (h_ach / h_may) == pytest.approx(72.0 / 45.72, rel=1e-4)


def test_bk01_p053_p054_worked_example_table_1006() -> None:
    # Worked example [BK-01 | p.053-054]: 40 hasta x 27 hasta, c=8 (height printed 13, computed 8)
    res = compute_ayadi_shadvarga(40, 27, "HASTA", {"ayadi_c_parameter": "HEIGHT"}, height=8)
    assert res["aya"] == 8
    assert res["aya_meaning"] == "Enjoys the good things of life"
    assert res["vyaya"] == 3
    assert res["vyaya_meaning"] == "Moderate"
    assert res["aya_vs_vyaya_status"] == "IDEAL"
    assert res["rksa"] == 23
    assert res["rksa_status"] == "IDEAL"
    assert res["yoni"] == 1
    assert res["yoni_name"] == "Dhwaja"
    assert res["yoni_direction"] == "E"
    assert res["vara"] == 2
    assert res["vara_day"] == "Monday"
    assert res["tithi"] == 12
    assert res["tithi_name"] == "Dvadasi"
    assert res["vayas"] == 60
    assert res["core_pass"] is True
    assert res["c_citation"] == "[BK-01 | p.051]"


def test_zero_remainder_and_brihat_samhita_yoni() -> None:
    # l=12 -> (12*8)%12 = 0 (religious merits); b=8 -> (8*3)%8 = 0 (Kaaka/NE bad)
    res = compute_ayadi_shadvarga(12, 8, "HASTA", {"ayadi_variant": "MANASARA"})
    assert res["aya"] == 0
    assert res["aya_status"] == "IDEAL"
    assert res["yoni"] == 0
    assert res["yoni_name"] == "Kaaka"
    assert res["yoni_status"] == "DEFECT"

    # Brihat Samhita Yoni: (l * b) % 8
    res_bs = compute_ayadi_shadvarga(11, 7, "HASTA", {"ayadi_variant": "BRIHAT_SAMHITA"})
    assert res_bs["yoni_brihat_samhita"] == (11 * 7) % 8
    assert res_bs["yoni"] == 5
    assert res_bs["yoni_name"] == "Vrishabha"


def test_adr003_c_parameter_changes_vara_and_tithi() -> None:
    # CIRCUMFERENCE = 2*(40+27) = 134 vs HEIGHT = 8
    r_circ = compute_ayadi_shadvarga(40, 27, "HASTA", {"ayadi_c_parameter": "CIRCUMFERENCE"}, height=8)
    r_hgt = compute_ayadi_shadvarga(40, 27, "HASTA", {"ayadi_c_parameter": "HEIGHT"}, height=8)
    assert r_circ["c_value_int"] == 134
    assert r_hgt["c_value_int"] == 8
    assert (r_circ["vara"], r_circ["tithi"]) != (r_hgt["vara"], r_hgt["tithi"])
    assert r_circ["c_parameter_used"] == "CIRCUMFERENCE"
    assert r_hgt["c_parameter_used"] == "HEIGHT"

    # Missing optional HEIGHT yields None instead of silently substituting circumference
    r_miss = compute_ayadi_shadvarga(40, 27, "HASTA", {"ayadi_c_parameter": "HEIGHT"})
    assert r_miss["vara"] is None
    assert r_miss["tithi"] is None
    assert r_miss["vara_status"] == "MISSING_OPTIONAL_INPUT"
