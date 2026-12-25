"""Unit tests for Stage 16 45-object RES/COM CAD catalog and deterministic placement solver."""

from __future__ import annotations

import json
import math
import pathlib
import time

import pytest

from vastu_core.geometry.polygon import point_in_polygon, polygon_area_and_centroid
from vastu_core.placement import (
    CATALOG_ITEMS,
    COMMERCIAL_PACK,
    ESSENTIAL_HOME_PACK,
    auto_place_objects,
    evaluate_object_zones,
    list_catalog_items,
)
from vastu_core.registry import load_registry
from vastu_core.validation import validate_property_input

FIXTURES = pathlib.Path(__file__).resolve().parent / "fixtures"
SQUARE_FIX = FIXTURES / "square_10x10_north0.json"
L_SHAPE_FIX = FIXTURES / "l_shaped_concave_cut.json"


def _load(path: pathlib.Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def test_catalog_45_items_schema_and_registry_citations() -> None:
    cat = list_catalog_items()
    assert cat["total"] == 45
    assert cat["res_count"] == 33
    assert cat["com_count"] == 12
    assert len({it["code"] for it in cat["items"]}) == 45

    reg = load_registry()
    base = _load(SQUARE_FIX)
    for item in CATALOG_ITEMS:
        rec = evaluate_object_zones(base, item.code, {"preset": "MODERN_16ZONE_DEFAULT"})
        assert len(rec["zone_rankings"]) == 16
        assert rec["recommended_placement"]["rule_ids"]
        for rid in rec["recommended_placement"]["rule_ids"]:
            assert rid in reg.rules_by_id, f"Missing rule {rid} for {item.code}"
        res = auto_place_objects(base, [item.code], {"preset": "MODERN_16ZONE_DEFAULT"})
        validate_property_input(res["updated_property_input"])


def test_tradition_sensitivity_toilet_and_washer() -> None:
    prop = _load(SQUARE_FIX)
    tlt_mod = evaluate_object_zones(prop, "TLT", {"preset": "MODERN_16ZONE_DEFAULT"})["recommended_placement"]
    tlt_bk1 = evaluate_object_zones(prop, "TLT", {"preset": "CLASSICAL_NIRANJAN_BABU"})["recommended_placement"]
    tlt_bk6 = evaluate_object_zones(prop, "TLT", {"preset": "CLASSICAL_NORTH_VISHWAKARMA"})["recommended_placement"]
    assert tlt_mod["zone_16"] in ("SSW", "WNW")
    assert tlt_bk1["zone_16"] == "NW"
    assert tlt_bk6["zone_16"] == "SSW"
    assert "RULE-BK01-0135" in tlt_bk1["rule_ids"]
    assert "RULE-BK06-0041" in tlt_bk6["rule_ids"]

    wsh_mod = evaluate_object_zones(prop, "WSH", {"preset": "MODERN_16ZONE_DEFAULT"})["recommended_placement"]
    wsh_bk1 = evaluate_object_zones(prop, "WSH", {"preset": "CLASSICAL_NIRANJAN_BABU"})["recommended_placement"]
    assert wsh_mod["zone_16"] in ("ESE", "WNW")
    assert wsh_bk1["zone_16"] in ("SE", "NW")
    assert wsh_mod["zone_16"] != wsh_bk1["zone_16"]


def test_key_res_and_com_rankings_have_citations() -> None:
    prop = _load(SQUARE_FIX)
    for code in ("STV", "TLT", "TMP", "BED", "SAF", "GAT", "WSH", "DGN", "TRF", "HTP", "SOL", "REG", "CNF"):
        out = evaluate_object_zones(prop, code, {"preset": "MODERN_16ZONE_DEFAULT"})
        best = out["recommended_placement"]
        assert best["best_xy"] is not None
        assert best["tier"] == "IDEAL"
        assert len(best["citations"]) >= 1
        assert best["reason"]


@pytest.mark.parametrize("fixture_path", [SQUARE_FIX, L_SHAPE_FIX])
@pytest.mark.parametrize("pack", [ESSENTIAL_HOME_PACK, COMMERCIAL_PACK])
def test_auto_place_inside_clear_non_overlapping_and_deterministic(fixture_path: pathlib.Path, pack: tuple[str, ...]) -> None:
    prop = _load(fixture_path)
    original_json = json.dumps(prop, sort_keys=True)
    r1 = auto_place_objects(prop, pack, {"preset": "MODERN_16ZONE_DEFAULT"})
    r2 = auto_place_objects(prop, pack, {"preset": "MODERN_16ZONE_DEFAULT"})
    assert json.dumps(r1, sort_keys=True) == json.dumps(r2, sort_keys=True)
    assert json.dumps(prop, sort_keys=True) == original_json
    validate_property_input(r1["updated_property_input"])

    verts = prop["plot"]["polygon_vertices"]
    _, centroid = polygon_area_and_centroid(verts)
    pts = [tuple(p["position_xy"]) for p in r1["placements"]]
    for p, pt in zip(r1["placements"], pts):
        assert point_in_polygon(pt, verts), f"{p['code']} placed outside plot: {pt}"
        if p["code"] != "GAT":
            assert math.hypot(pt[0] - centroid[0], pt[1] - centroid[1]) >= 0.4
    for i in range(len(pts)):
        for j in range(i + 1, len(pts)):
            assert math.hypot(pts[i][0] - pts[j][0], pts[i][1] - pts[j][1]) >= 0.2


def test_auto_place_performance_under_100ms_and_unknown_code_raises() -> None:
    prop = _load(SQUARE_FIX)
    auto_place_objects(prop, ESSENTIAL_HOME_PACK, {"preset": "MODERN_16ZONE_DEFAULT"})
    t0 = time.perf_counter()
    auto_place_objects(prop, ESSENTIAL_HOME_PACK, {"preset": "MODERN_16ZONE_DEFAULT"})
    dt_ms = (time.perf_counter() - t0) * 1000.0
    assert dt_ms < 100.0
    with pytest.raises(ValueError, match="Unknown catalog item code"):
        evaluate_object_zones(prop, "XYZ_BAD")
