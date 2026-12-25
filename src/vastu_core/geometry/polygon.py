"""Exact pure-Python 2D polygon metrics, orientation math, and point-in-polygon checks."""

from __future__ import annotations

import math
from typing import Any, Mapping, Sequence, Tuple

from ..models import Point2D

EPS = 1e-9


def normalize_angle_deg(deg: float) -> float:
    """Normalize an angle in degrees strictly into [0.0, 360.0)."""
    val = deg % 360.0
    if val >= 360.0 - 1e-12 or abs(val) < 1e-12:
        return 0.0
    return val


def _signed_area(pts: Sequence[Point2D]) -> float:
    n = len(pts)
    total = 0.0
    for i in range(n):
        x1, y1 = pts[i]
        x2, y2 = pts[(i + 1) % n]
        total += x1 * y2 - x2 * y1
    return 0.5 * total


def _orient(a: Point2D, b: Point2D, c: Point2D) -> float:
    return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])


def _on_segment(a: Point2D, b: Point2D, p: Point2D) -> bool:
    return (
        min(a[0], b[0]) - EPS <= p[0] <= max(a[0], b[0]) + EPS
        and min(a[1], b[1]) - EPS <= p[1] <= max(a[1], b[1]) + EPS
        and abs(_orient(a, b, p)) <= EPS
    )


def _segments_intersect_proper(a: Point2D, b: Point2D, c: Point2D, d: Point2D) -> bool:
    o1, o2 = _orient(a, b, c), _orient(a, b, d)
    o3, o4 = _orient(c, d, a), _orient(c, d, b)
    if (o1 > EPS and o2 < -EPS or o1 < -EPS and o2 > EPS) and (
        o3 > EPS and o4 < -EPS or o3 < -EPS and o4 > EPS
    ):
        return True
    return False


def _pts_equal(a: Point2D, b: Point2D) -> bool:
    return abs(a[0] - b[0]) <= EPS and abs(a[1] - b[1]) <= EPS


def _assert_non_intersecting(cleaned: Sequence[Point2D]) -> None:
    n = len(cleaned)
    for i in range(n):
        a, b = cleaned[i], cleaned[(i + 1) % n]
        for j in range(i + 2, n):
            if (j + 1) % n == i:
                continue
            if _segments_intersect_proper(a, b, cleaned[j], cleaned[(j + 1) % n]):
                raise ValueError(f"Polygon is self-intersecting between edges {i} and {j}")


def _ensure_simple_polygon(pts: Sequence[Point2D]) -> list[Point2D]:
    cleaned: list[Point2D] = []
    for x, y in pts:
        p = (float(x), float(y))
        if not cleaned or not _pts_equal(p, cleaned[-1]):
            cleaned.append(p)
    if len(cleaned) >= 2 and _pts_equal(cleaned[0], cleaned[-1]):
        cleaned.pop()
    if len(cleaned) < 3:
        raise ValueError("Polygon must have at least 3 distinct vertices")
    _assert_non_intersecting(cleaned)
    return cleaned


def polygon_area_and_centroid(vertices: Sequence[Sequence[float]]) -> Tuple[float, Point2D]:
    """Compute exact unsigned Shoelace area and area centroid (CW or CCW order)."""
    pts = _ensure_simple_polygon([(float(v[0]), float(v[1])) for v in vertices])
    sa = _signed_area(pts)
    if abs(sa) <= EPS:
        raise ValueError("Polygon has zero area (degenerate collinear vertices)")

    cx = 0.0
    cy = 0.0
    n = len(pts)
    for i in range(n):
        x1, y1 = pts[i]
        x2, y2 = pts[(i + 1) % n]
        cross = x1 * y2 - x2 * y1
        cx += (x1 + x2) * cross
        cy += (y1 + y2) * cross
    factor = 1.0 / (6.0 * sa)
    return abs(sa), (cx * factor, cy * factor)


def point_in_polygon(point: Point2D, vertices: Sequence[Sequence[float]]) -> bool:
    """Boundary-inclusive ray-casting point-in-polygon check (handles concave polygons)."""
    pts = [(float(v[0]), float(v[1])) for v in vertices]
    px, py = float(point[0]), float(point[1])
    n = len(pts)
    inside = False
    for i in range(n):
        a = pts[i]
        b = pts[(i + 1) % n]
        if _on_segment(a, b, (px, py)):
            return True
        x1, y1 = a
        x2, y2 = b
        if (y1 > py) != (y2 > py):
            x_int = x1 + (py - y1) * (x2 - x1) / (y2 - y1)
            if px < x_int:
                inside = not inside
    return inside


def compute_effective_north_deg(orientation: Mapping[str, Any]) -> float:
    """Compute effective True North bearing in plan coordinates [0.0, 360.0)."""
    ref = orientation.get("north_reference_type")
    decl = float(orientation.get("magnetic_declination_deg") or 0.0)
    if ref == "MAGNETIC_NORTH":
        base = float(orientation.get("north_angle_deg", orientation["compass_top_edge_deg"]))
        return normalize_angle_deg(base + decl)
    if "north_angle_deg" in orientation and orientation["north_angle_deg"] is not None:
        return normalize_angle_deg(float(orientation["north_angle_deg"]))
    base = float(orientation["compass_top_edge_deg"])
    return normalize_angle_deg(base + decl)


def compute_aspect_ratio(vertices: Sequence[Sequence[float]], effective_north_deg: float) -> float:
    """Compute oriented bounding-box aspect ratio aligned with effective True North."""
    rad = math.radians(effective_north_deg)
    cos_t = math.cos(rad)
    sin_t = math.sin(rad)
    # Rotate clockwise by -effective_north_deg so North aligns with +Y
    xs: list[float] = []
    ys: list[float] = []
    for vx, vy in vertices:
        x, y = float(vx), float(vy)
        rx = x * cos_t - y * sin_t
        ry = x * sin_t + y * cos_t
        xs.append(rx)
        ys.append(ry)
    w = max(xs) - min(xs)
    h = max(ys) - min(ys)
    short_side = min(w, h)
    if short_side <= EPS:
        raise ValueError("Degenerate plot bounding box with zero width or height")
    return max(w, h) / short_side


def azimuth_from_north_deg(centroid: Point2D, point: Point2D, effective_north_deg: float) -> float:
    """Clockwise azimuth in [0.0, 360.0) from effective True North (+Y when north=0)."""
    dx = float(point[0]) - centroid[0]
    dy = float(point[1]) - centroid[1]
    plan_az = math.degrees(math.atan2(dx, dy))
    return normalize_angle_deg(plan_az - effective_north_deg)
