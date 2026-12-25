"""Unit tests for pure-Python 2D computational geometry engine."""

from __future__ import annotations

import json
import math
import pathlib

import pytest

from vastu_core.geometry import (
    azimuth_from_north_deg,
    build_geometry_result,
    build_pada_boundaries,
    build_zone_boundaries,
    clip_polygon_to_wedge,
    compute_aspect_ratio,
    compute_building_prakriti,
    normalize_angle_deg,
    point_in_polygon,
    polygon_area_and_centroid,
)
from vastu_core.config import resolve_config

FIXTURES = pathlib.Path(__file__).resolve().parent / "fixtures"


def _load(name: str) -> dict:
    return json.loads((FIXTURES / name).read_text(encoding="utf-8"))


def test_normalize_angle_wraparound() -> None:
    assert normalize_angle_deg(0.0) == 0.0
    assert normalize_angle_deg(360.0) == 0.0
    assert normalize_angle_deg(-5.0) == pytest.approx(355.0)
    assert normalize_angle_deg(725.5) == pytest.approx(5.5)


def test_shoelace_area_and_centroid_cw_ccw() -> None:
    ccw = [[0, 0], [10, 0], [10, 10], [0, 10]]
    cw = list(reversed(ccw))
    a1, c1 = polygon_area_and_centroid(ccw)
    a2, c2 = polygon_area_and_centroid(cw)
    assert a1 == pytest.approx(100.0)
    assert a2 == pytest.approx(100.0)
    assert c1 == pytest.approx((5.0, 5.0))
    assert c2 == pytest.approx((5.0, 5.0))


def test_rejects_self_intersecting_and_degenerate_polygons() -> None:
    with pytest.raises(ValueError):
        polygon_area_and_centroid([[0, 0], [10, 10], [10, 0], [0, 10]])
    with pytest.raises(ValueError):
        polygon_area_and_centroid([[0, 0], [5, 0], [10, 0]])


def test_square_10x10_exact_analytical_wedge_shares_and_sum() -> None:
    prop = _load("square_10x10_north0.json")
    cfg = resolve_config(preset_override="MODERN_16ZONE_DEFAULT")
    geo = build_geometry_result(prop, cfg)

    assert geo.plot_area == pytest.approx(100.0)
    assert geo.centroid_xy == pytest.approx((5.0, 5.0))
    assert geo.centroid_inside_polygon is True
    assert sum(geo.zone_area_shares_pct.values()) == pytest.approx(100.0, abs=0.01)

    # Exact analytical square-clipped equal-angle areas (explaining BK-04 distortion vs 6.25% circle mean)
    exp_cardinal = 25.0 * math.tan(math.radians(11.25))
    exp_inter = 12.5 * (math.tan(math.radians(33.75)) - math.tan(math.radians(11.25)))
    exp_corner = 25.0 * (1.0 - math.tan(math.radians(33.75)))
    assert geo.zone_area_shares_pct["N"] == pytest.approx(exp_cardinal, abs=0.02)
    assert geo.zone_area_shares_pct["NNE"] == pytest.approx(exp_inter, abs=0.02)
    assert geo.zone_area_shares_pct["NE"] == pytest.approx(exp_corner, abs=0.02)
    assert geo.entrance_projections[0].pada_32 == "N4"


def test_circle_polygon_gives_exact_6_25_pct_all_16_zones() -> None:
    n = 360
    circle = [[5.0 * math.cos(2 * math.pi * i / n), 5.0 * math.sin(2 * math.pi * i / n)] for i in range(n)]
    area, centroid = polygon_area_and_centroid(circle)
    bounds = build_zone_boundaries("SHAKTI_CHAKRA_EQUAL_ANGLE", "BOUNDARY_N4_N5")
    for _z, st, _en, sp in bounds:
        w_area = clip_polygon_to_wedge(circle, centroid, st, sp, 0.0)
        assert (w_area / area) * 100.0 == pytest.approx(6.25, abs=0.02)


def test_rotation_355_and_35_wraparound() -> None:
    prop = _load("rotated_north_wraparound.json")
    cfg = resolve_config(preset_override="MODERN_16ZONE_DEFAULT")
    g355 = build_geometry_result(prop, cfg)
    assert g355.true_north_deg == pytest.approx(355.0)
    assert sum(g355.zone_area_shares_pct.values()) == pytest.approx(100.0, abs=0.01)
    assert g355.entrance_projections[0].pada_32 == "N5"
    assert azimuth_from_north_deg((0.0, 0.0), (0.0, 5.0), 355.0) == pytest.approx(5.0)

    prop35 = json.loads(json.dumps(prop))
    prop35["orientation"]["north_angle_deg"] = 35.0
    prop35["orientation"]["compass_top_edge_deg"] = 35.0
    g35 = build_geometry_result(prop35, cfg)
    assert g35.true_north_deg == pytest.approx(35.0)
    assert sum(g35.zone_area_shares_pct.values()) == pytest.approx(100.0, abs=0.01)
    assert azimuth_from_north_deg((0.0, 0.0), (0.0, 5.0), 35.0) == pytest.approx(325.0)


def test_rect_10x20_dual_grid_and_north_anchor_modes() -> None:
    prop = _load("rect_10x20_dual_grid.json")
    cfg_both = resolve_config({"preset": "DUAL_GRID_COMPARE"})
    g_both = build_geometry_result(prop, cfg_both)
    assert g_both.aspect_ratio == pytest.approx(2.0, abs=0.01)
    assert g_both.compare_diff is not None
    assert g_both.compare_diff["N"]["padvinyaas_81_pct"] != g_both.compare_diff["N"]["equal_angle_pct"]

    p_b = dict((code, (st, en)) for code, st, en, _sp in build_pada_boundaries("BOUNDARY_N4_N5"))
    p_s = dict((code, (st, en)) for code, st, en, _sp in build_pada_boundaries("BISECT_N5_SOMA"))
    assert p_b["N5"] == (0.0, 11.25)
    assert p_s["N5"] == (354.375, 5.625)


def test_concave_l_shape_centroid_check_and_sum() -> None:
    prop = _load("l_shaped_concave_cut.json")
    cfg = resolve_config(preset_override="MODERN_16ZONE_DEFAULT")
    geo = build_geometry_result(prop, cfg)
    assert geo.plot_area == pytest.approx(63.0)
    assert geo.centroid_inside_polygon is False
    assert "CONCAVE_PLOT_CENTROID_OUTSIDE_POLYGON" in geo.extra_notes
    assert sum(geo.zone_area_shares_pct.values()) == pytest.approx(100.0, abs=0.02)
    assert point_in_polygon((1.0, 1.0), prop["plot"]["polygon_vertices"]) is True
    assert point_in_polygon((8.0, 8.0), prop["plot"]["polygon_vertices"]) is False
    assert compute_aspect_ratio([[0, 0], [10, 0], [10, 20], [0, 20]], 0.0) == pytest.approx(2.0)
    assert compute_building_prakriti({z: 6.25 for z in geo.zone_area_shares_pct}) in ("FIRE_AIR", "FIRE_WATER")
