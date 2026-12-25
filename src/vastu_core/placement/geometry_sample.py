"""Deterministic polygon-wedge clipping and collision-free candidate point sampling."""

from __future__ import annotations

import math
from typing import Any, List, Mapping, Sequence, Tuple

from ..geometry.polygon import point_in_polygon
from ..geometry.zones import _clip_half_plane
from ..models import Point2D

OccupiedItem = Tuple[float, float, float]  # (x, y, clearance_radius)


def clip_wedge_polygon(
    vertices: Sequence[Sequence[float]],
    centroid: Point2D,
    angle_span: Tuple[float, float],
    eff_north_deg: float,
) -> List[Point2D]:
    """Return polygon vertices clipped to clockwise wedge [start_deg, start_deg + span_deg)."""
    pts: List[Point2D] = [(float(v[0]), float(v[1])) for v in vertices]
    start_deg, span_deg = angle_span
    plan_a = math.radians(start_deg + eff_north_deg)
    plan_b = math.radians(start_deg + span_deg + eff_north_deg)
    clipped = _clip_half_plane(pts, centroid, (math.cos(plan_a), -math.sin(plan_a)))
    return _clip_half_plane(clipped, centroid, (-math.cos(plan_b), math.sin(plan_b)))


def _item_radius(entry: Mapping[str, Any]) -> float:
    fp = (entry.get("attributes") or {}).get("footprint_m")
    if isinstance(fp, list) and len(fp) == 2:
        return max(0.35, min(max(float(fp[0]), float(fp[1])) * 0.45, 1.4))
    return 0.45


def _append_occupied(out: List[OccupiedItem], items: Any, key: str, default_rad: float | None) -> None:
    for entry in items or ():
        pos = entry.get(key)
        if pos and len(pos) == 2:
            rad = _item_radius(entry) if default_rad is None else default_rad
            out.append((float(pos[0]), float(pos[1]), rad))


def collect_occupied_circles(property_input: Mapping[str, Any]) -> List[OccupiedItem]:
    """Collect (x, y, radius) for existing fixtures and openings to prevent overlaps."""
    out: List[OccupiedItem] = []
    _append_occupied(out, property_input.get("fixtures"), "position_xy", None)
    _append_occupied(out, property_input.get("openings"), "midpoint_xy", 0.4)
    return out


def compute_marma_points(vertices: Sequence[Sequence[float]]) -> List[Point2D]:
    """Return the 9x9 grid diagonal intersection (Marma) center and inner diagonal nodes."""
    xs = [float(v[0]) for v in vertices]
    ys = [float(v[1]) for v in vertices]
    min_x, max_x, min_y, max_y = min(xs), max(xs), min(ys), max(ys)
    sx, sy = (max_x - min_x) / 9.0, (max_y - min_y) / 9.0
    return [
        (min_x + 4.5 * sx, min_y + 4.5 * sy),
        (min_x + 3.0 * sx, min_y + 3.0 * sy),
        (min_x + 6.0 * sx, min_y + 3.0 * sy),
        (min_x + 3.0 * sx, min_y + 6.0 * sy),
        (min_x + 6.0 * sx, min_y + 6.0 * sy),
    ]


def _dist(a: Point2D, b: Point2D) -> float:
    return math.hypot(a[0] - b[0], a[1] - b[1])


def is_point_clear(pt: Point2D, ctx: Mapping[str, Any]) -> bool:
    """Return True if candidate lies strictly inside plot, off Brahmasthan/Marma, and clear of objects."""
    if not point_in_polygon(pt, ctx["vertices"]):
        return False
    if _dist(pt, ctx["centroid"]) < float(ctx["brahma_radius"]):
        return False
    for ox, oy, rad in ctx["occupied"]:
        if _dist(pt, (ox, oy)) < rad + float(ctx["item_radius"]):
            return False
    return True


def _marma_ok(pt: Point2D, marma_pts: Sequence[Point2D], thresh: float) -> bool:
    return all(_dist(pt, mp) >= thresh for mp in marma_pts)


def _edge_hit_t(origin: Point2D, dir_xy: Point2D, p1: Point2D, p2: Point2D) -> float | None:
    ex, ey = p2[0] - p1[0], p2[1] - p1[1]
    denom = dir_xy[0] * ey - dir_xy[1] * ex
    if abs(denom) < 1e-9:
        return None
    rx, ry = p1[0] - origin[0], p1[1] - origin[1]
    t = (rx * ey - ry * ex) / denom
    u = (rx * dir_xy[1] - ry * dir_xy[0]) / denom
    return t if (t > 1e-6 and -1e-6 <= u <= 1.0 + 1e-6) else None


def _ray_edge_hit(origin: Point2D, dir_xy: Point2D, vertices: Sequence[Sequence[float]]) -> Point2D | None:
    best_t: float | None = None
    n = len(vertices)
    for i in range(n):
        p1 = (float(vertices[i][0]), float(vertices[i][1]))
        p2 = (float(vertices[(i + 1) % n][0]), float(vertices[(i + 1) % n][1]))
        t = _edge_hit_t(origin, dir_xy, p1, p2)
        if t is not None and (best_t is None or t < best_t):
            best_t = t
    return None if best_t is None else (origin[0] + best_t * dir_xy[0], origin[1] + best_t * dir_xy[1])


def sample_perimeter_point(
    vertices: Sequence[Sequence[float]],
    centroid: Point2D,
    vastu_deg: float,
    eff_north_deg: float,
) -> Point2D | None:
    """Intersect ray from centroid at vastu_deg with outer plot perimeter for gate placement."""
    rad = math.radians(vastu_deg + eff_north_deg)
    return _ray_edge_hit(centroid, (math.sin(rad), math.cos(rad)), vertices)


def _radial_candidates(centroid: Point2D, span: float, angle_span: Tuple[float, float], eff_north: float) -> List[Point2D]:
    start_deg, sp_deg = angle_span
    pts: List[Point2D] = []
    for r_frac in (0.68, 0.56, 0.80, 0.45, 0.88):
        for a_frac in (0.5, 0.3, 0.7, 0.18, 0.82):
            ang = math.radians(start_deg + sp_deg * a_frac + eff_north)
            pts.append((centroid[0] + span * r_frac * math.sin(ang), centroid[1] + span * r_frac * math.cos(ang)))
    return pts


def pick_zone_point(
    angle_span: Tuple[float, float],
    ctx: Mapping[str, Any],
    is_gate: bool = False,
) -> Tuple[Point2D | None, bool]:
    """Select deterministic best collision-free point inside a zone wedge."""
    centroid = ctx["centroid"]
    eff_north = float(ctx["eff_north"])
    if is_gate:
        mid_deg = angle_span[0] + angle_span[1] * 0.5
        hit = sample_perimeter_point(ctx["vertices"], centroid, mid_deg, eff_north)
        if hit is not None:
            return (round(hit[0], 4), round(hit[1], 4)), True
        return None, False

    candidates = _radial_candidates(centroid, float(ctx["span"]), angle_span, eff_north)
    marma_pts = ctx["marma_pts"]
    m_thr = float(ctx["marma_thresh"])
    first_clear: Point2D | None = None
    for pt in candidates:
        if not is_point_clear(pt, ctx):
            continue
        if first_clear is None:
            first_clear = (round(pt[0], 4), round(pt[1], 4))
        if _marma_ok(pt, marma_pts, m_thr):
            return (round(pt[0], 4), round(pt[1], 4)), True
    return first_clear, False
