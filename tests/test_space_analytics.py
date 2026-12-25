"""Unit tests for Stage 15 pure-Python compute_space_analytics()."""

from __future__ import annotations

import copy
import json
import pathlib
from typing import Any, Dict

from vastu_core.geometry.analytics import compute_space_analytics

FIXTURES = pathlib.Path(__file__).resolve().parent / "fixtures"


def _load(name: str) -> Dict[str, Any]:
    return json.loads((FIXTURES / name).read_text(encoding="utf-8"))


def _sum_pct(rows: list[Dict[str, Any]]) -> float:
    return sum(float(r["area_share_pct"]) for r in rows)


def test_sector_and_element_sums_across_shapes() -> None:
    sq = _load("square_10x10_north0.json")
    rot = copy.deepcopy(sq)
    rot["orientation"]["north_angle_deg"] = 355.0
    rect = copy.deepcopy(sq)
    rect["plot"]["polygon_vertices"] = [[0, 0], [10, 0], [10, 20], [0, 20]]
    vkp = _load("vishwakarma_house_bk06.json")
    for prop in (sq, rot, rect, vkp):
        an = compute_space_analytics(prop, {"preset": "MODERN_16ZONE_DEFAULT"})
        assert abs(_sum_pct(an["zones_8"]) - 100.0) <= 0.02
        assert abs(_sum_pct(an["zones_16"]) - 100.0) <= 0.02
        assert abs(_sum_pct(an["padas_32"]) - 100.0) <= 0.02
        assert abs(_sum_pct(an["elements_5"]) - 100.0) <= 0.02
        assert len(an["zones_8"]) == 8 and len(an["zones_16"]) == 16
        assert len(an["padas_32"]) == 32 and len(an["elements_5"]) == 5


def test_concave_dual_center_offset_and_determinism() -> None:
    l_shape = copy.deepcopy(_load("square_10x10_north0.json"))
    l_shape["plot"]["polygon_vertices"] = [[0, 0], [10, 0], [10, 4], [4, 4], [4, 10], [0, 10]]
    a1 = compute_space_analytics(l_shape, {"preset": "MODERN_16ZONE_DEFAULT"})
    a2 = compute_space_analytics(l_shape, {"preset": "MODERN_16ZONE_DEFAULT"})
    assert json.dumps(a1, sort_keys=True) == json.dumps(a2, sort_keys=True)
    ca = a1["center_analysis"]
    assert ca["center_offset_units"] > 0.5 and ca["offset_pct_of_diagonal"] > 3.0


def test_grids_devtas_numbering_and_marma_collisions() -> None:
    prop = copy.deepcopy(_load("square_10x10_north0.json"))
    prop["fixtures"].append({"id": "fx_center_wc", "type": "TOILET", "position_xy": [5.0, 5.0]})
    an_bk02 = compute_space_analytics(prop, {"preset": "MODERN_16ZONE_DEFAULT"})
    an_bk05 = compute_space_analytics(prop, {"preset": "APPLIEDVASTU_APARTMENT"})
    an_bk06 = compute_space_analytics(prop, {"preset": "CLASSICAL_NORTH_VISHWAKARMA"})

    assert len(an_bk02["grids"]["grid_3x3"]) == 9
    assert len(an_bk02["grids"]["grid_64"]) == 64
    assert len(an_bk02["grids"]["grid_81"]) == 81
    assert len(an_bk02["devtas_45"]) == 45 and an_bk02["devtas_45"][0]["name"] == "Roga"
    assert len(an_bk05["devtas_45"]) == 45 and an_bk05["devtas_45"][0]["name"] == "Surya"
    assert any(h["entity_id"] == "fx_center_wc" and h["marma_id"] == "M-C" for h in an_bk02["marmsthan"]["marma_impacts"])
    assert an_bk06["padas_32"][0]["rule_id"] == "RULE-BK06-0033"
    assert set(an_bk02["vpm_anchors"].keys()) == {"head_ne", "feet_sw", "left_hand_nw", "right_hand_se", "navel_center"}
