"""Sutherland-Hodgman wedge clipping, 16-zone area shares, 32-pada angles, and Prakriti."""

from __future__ import annotations

import math
from typing import Any, Dict, Mapping, Sequence, Tuple

from ..models import GeometryResult, PADA_32, Point2D, ZONE_16, ZoneSlice
from .devtas import map_devtas_to_zones
from .polygon import (
    EPS,
    compute_aspect_ratio,
    compute_effective_north_deg,
    normalize_angle_deg,
    point_in_polygon,
    polygon_area_and_centroid,
)
from .rooms import project_openings, project_rooms_and_fixtures

# BK-04 [p.003] unequal 81-Padvinyaas quadrant spans (sum = 90.0 * 4 = 360.0 deg)
PADVINYAAS_81_SPANS: Mapping[str, float] = {
    "N": 24.8, "NNE": 22.7, "NE": 23.1, "ENE": 19.4,
    "E": 24.8, "ESE": 22.7, "SE": 23.1, "SSE": 19.4,
    "S": 24.8, "SSW": 22.7, "SW": 23.1, "WSW": 19.4,
    "W": 24.8, "WNW": 22.7, "NW": 23.1, "NNW": 19.4,
}

FIRE_PRAKRITI_ZONES = ("E", "ESE", "SE", "SSE", "S", "SSW")
AIR_PRAKRITI_ZONES = ("SW", "WSW", "W", "WNW", "NW")
WATER_PRAKRITI_ZONES = ("NNW", "N", "NNE", "NE", "ENE")


def _clip_half_plane(
    poly: Sequence[Point2D],
    origin: Point2D,
    normal: Point2D,
) -> list[Point2D]:
    """Clip arbitrary simple polygon against half-plane (P - origin) . normal >= 0."""
    if not poly:
        return []
    ox, oy = origin
    nx, ny = normal
    out: list[Point2D] = []
    n = len(poly)
    for i in range(n):
        curr = poly[i]
        prev = poly[i - 1]
        d_curr = (curr[0] - ox) * nx + (curr[1] - oy) * ny
        d_prev = (prev[0] - ox) * nx + (prev[1] - oy) * ny
        curr_in = d_curr >= -EPS
        prev_in = d_prev >= -EPS
        if curr_in:
            if not prev_in:
                denom = d_prev - d_curr
                if abs(denom) > EPS:
                    t = d_prev / denom
                    out.append((prev[0] + t * (curr[0] - prev[0]), prev[1] + t * (curr[1] - prev[1])))
            out.append(curr)
        elif prev_in:
            denom = d_prev - d_curr
            if abs(denom) > EPS:
                t = d_prev / denom
                out.append((prev[0] + t * (curr[0] - prev[0]), prev[1] + t * (curr[1] - prev[1])))
    return out


def _shoelace_unsigned(pts: Sequence[Point2D]) -> float:
    if len(pts) < 3:
        return 0.0
    total = 0.0
    n = len(pts)
    for i in range(n):
        x1, y1 = pts[i]
        x2, y2 = pts[(i + 1) % n]
        total += x1 * y2 - x2 * y1
    return abs(0.5 * total)


def clip_polygon_to_wedge(
    vertices: Sequence[Sequence[float]],
    centroid: Point2D,
    start_vastu_deg: float,
    span_deg: float,
    effective_north_deg: float,
) -> float:
    """Exact area of polygon clipped to clockwise wedge [start_deg, start_deg + span_deg)."""
    pts: list[Point2D] = [(float(v[0]), float(v[1])) for v in vertices]
    plan_a = math.radians(start_vastu_deg + effective_north_deg)
    plan_b = math.radians(start_vastu_deg + span_deg + effective_north_deg)
    # Inward normals pointing clockwise of ray A and counterclockwise of ray B
    n_start = (math.cos(plan_a), -math.sin(plan_a))
    n_end = (-math.cos(plan_b), math.sin(plan_b))
    clipped = _clip_half_plane(pts, centroid, n_start)
    clipped = _clip_half_plane(clipped, centroid, n_end)
    return _shoelace_unsigned(clipped)


def build_zone_boundaries(
    gridding_method: str,
    north_anchor_mode: str,
) -> list[Tuple[str, float, float, float]]:
    """Return ordered list of (zone_code, start_deg, end_deg, span_deg)."""
    use_unequal = gridding_method == "PADVINYAAS_81_PROJECTED"
    spans = PADVINYAAS_81_SPANS if use_unequal else {z: 22.5 for z in ZONE_16}
    n_span = spans["N"]
    # BOUNDARY_N4_N5 anchors N across 0 deg equally ([-span/2, +span/2));
    # BISECT_N5_SOMA shifts all sectors by -5.625 deg so 0 deg bisects N5 (Soma) for equal grid,
    # or centers N on 0 deg for BK-04 unequal 81-Padvinyaas grid.
    if use_unequal:
        start = -n_span / 2.0 if north_anchor_mode == "BISECT_N5_SOMA" else (-n_span / 2.0 + 5.625)
    else:
        start = -11.25 if north_anchor_mode == "BOUNDARY_N4_N5" else -16.875

    cursor = normalize_angle_deg(start)
    out: list[Tuple[str, float, float, float]] = []
    for zone in ZONE_16:
        sp = spans[zone]
        end = normalize_angle_deg(cursor + sp)
        out.append((zone, cursor, end, sp))
        cursor = end
    return out


def build_pada_boundaries(north_anchor_mode: str) -> list[Tuple[str, float, float, float]]:
    """Return ordered 32 entrance padas starting at N5 (11.25 deg each)."""
    start = 0.0 if north_anchor_mode == "BOUNDARY_N4_N5" else -5.625
    cursor = normalize_angle_deg(start)
    out: list[Tuple[str, float, float, float]] = []
    for pada in PADA_32:
        end = normalize_angle_deg(cursor + 11.25)
        out.append((pada, cursor, end, 11.25))
        cursor = end
    return out


def classify_balance_flags(shares_pct: Mapping[str, float]) -> Tuple[Dict[str, str], float, float]:
    """Compute BK-02 dynamic Lines of Balance (RULE-BK02-0003)."""
    vals = list(shares_pct.values())
    min_line = (6.25 + min(vals)) / 2.0
    max_line = (6.25 + max(vals)) / 2.0
    flags: Dict[str, str] = {}
    for z in ZONE_16:
        v = shares_pct[z]
        if v < min_line - 1e-9:
            flags[z] = "CUT"
        elif v > max_line + 1e-9:
            flags[z] = "EXTENSION"
        else:
            flags[z] = "BALANCED"
    return flags, round(min_line, 4), round(max_line, 4)


def compute_building_prakriti(shares_pct: Mapping[str, float]) -> str:
    """Compute BK-02 Building Prakriti from summed Fire, Air, Water groups (RULE-BK02-0008)."""
    groups = [
        ("FIRE", sum(shares_pct[z] for z in FIRE_PRAKRITI_ZONES)),
        ("AIR", sum(shares_pct[z] for z in AIR_PRAKRITI_ZONES)),
        ("WATER", sum(shares_pct[z] for z in WATER_PRAKRITI_ZONES)),
    ]
    # Deterministic alphabetical tie-break when two sums are equal (OQ-051)
    groups.sort(key=lambda item: (-round(item[1], 8), item[0]))
    return f"{groups[0][0]}_{groups[1][0]}"


def _compute_slices(
    vertices: Sequence[Sequence[float]],
    centroid: Point2D,
    plot_area: float,
    effective_north_deg: float,
    method: str,
    anchor: str,
) -> Tuple[Tuple[ZoneSlice, ...], Dict[str, float], Dict[str, str], float, float]:
    bounds = build_zone_boundaries(method, anchor)
    raw_areas: Dict[str, float] = {}
    for z, st, _en, sp in bounds:
        raw_areas[z] = clip_polygon_to_wedge(vertices, centroid, st, sp, effective_north_deg)
    shares = {z: (raw_areas[z] / plot_area) * 100.0 for z in ZONE_16}
    flags, min_line, max_line = classify_balance_flags(shares)
    slices = tuple(
        ZoneSlice(
            zone_code=z,
            start_deg=round(st, 4),
            end_deg=round(en, 4),
            span_deg=round(sp, 4),
            area=round(raw_areas[z], 6),
            area_share_pct=round(shares[z], 4),
            balance_flag=flags[z],
        )
        for z, st, en, sp in bounds
    )
    return slices, {z: round(shares[z], 4) for z in ZONE_16}, flags, min_line, max_line


def _compute_dual_grid_diff(
    vertices: Sequence[Sequence[float]],
    centroid: Point2D,
    plot_area: float,
    eff_north: float,
    anchor: str,
) -> Dict[str, Any]:
    """Compare equal-angle Shakti Chakra vs 81-Padvinyaas zone area shares."""
    _, sh_eq, fl_eq, _, _ = _compute_slices(
        vertices, centroid, plot_area, eff_north, "SHAKTI_CHAKRA_EQUAL_ANGLE", anchor
    )
    _, sh_81, fl_81, _, _ = _compute_slices(
        vertices, centroid, plot_area, eff_north, "PADVINYAAS_81_PROJECTED", anchor
    )
    return {
        z: {
            "equal_angle_pct": sh_eq[z],
            "padvinyaas_81_pct": sh_81[z],
            "delta_pct": round(sh_81[z] - sh_eq[z], 4),
            "equal_balance": fl_eq[z],
            "padvinyaas_balance": fl_81[z],
        }
        for z in ZONE_16
    }


def build_geometry_result(
    property_input: Mapping[str, Any],
    config: Mapping[str, Any],
) -> GeometryResult:
    """Compute complete pure-Python 2D geometry summary for an input property."""
    vertices = property_input["plot"]["polygon_vertices"]
    plot_area, centroid = polygon_area_and_centroid(vertices)
    centroid_inside = point_in_polygon(centroid, vertices)
    eff_north = compute_effective_north_deg(property_input["orientation"])
    aspect_ratio = compute_aspect_ratio(vertices, eff_north)

    method = str(config["gridding_method"])
    anchor = str(config["north_anchor_mode"])
    primary_method = "SHAKTI_CHAKRA_EQUAL_ANGLE" if method == "COMPARE_BOTH" else method

    slices, shares, flags, min_line, max_line = _compute_slices(
        vertices, centroid, plot_area, eff_north, primary_method, anchor
    )
    compare_diff = (
        _compute_dual_grid_diff(vertices, centroid, plot_area, eff_north, anchor)
        if method == "COMPARE_BOTH"
        else None
    )
    padas = build_pada_boundaries(anchor)
    entrances = project_openings(property_input.get("openings", []), centroid, eff_north, padas)
    zone_bounds = build_zone_boundaries(primary_method, anchor)
    rooms, fixtures = project_rooms_and_fixtures(
        property_input.get("rooms", []), property_input.get("fixtures", []),
        centroid, eff_north, zone_bounds,
    )
    notes = () if centroid_inside else ("CONCAVE_PLOT_CENTROID_OUTSIDE_POLYGON",)

    return GeometryResult(
        centroid_xy=(round(centroid[0], 6), round(centroid[1], 6)),
        centroid_inside_polygon=centroid_inside,
        plot_area=round(plot_area, 6),
        aspect_ratio=round(aspect_ratio, 6),
        true_north_deg=round(eff_north, 4),
        gridding_method=method,
        north_anchor_mode=anchor,
        zone_slices=slices,
        zone_area_shares_pct=shares,
        zone_balance_flags=flags,
        min_balance_line_pct=min_line,
        max_balance_line_pct=max_line,
        building_prakriti=compute_building_prakriti(shares),
        entrance_projections=entrances,
        room_projections=rooms,
        fixture_projections=fixtures,
        devta_45_mappings=map_devtas_to_zones(str(config["tradition_profile"]), flags),
        compare_diff=compare_diff,
        extra_notes=notes,
    )
