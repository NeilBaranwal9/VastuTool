"""Oriented parametric grids (3x3, 64, 81), dual-center, Marmsthan, and VPM anchors."""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Any, Dict, List, Mapping, Sequence, Tuple

from ..models import Point2D
from .marma import compute_marma_metrics
from .polygon import point_in_polygon

_MARMA_ROOM_TYPES = frozenset({"TOILET", "SEPTIC_TANK", "STAIRCASE", "COLUMN", "PILLAR"})
_MARMA_FIXTURE_TYPES = frozenset({"TOILET", "SEPTIC_TANK", "STAIRCASE", "PILLAR", "COLUMN", "WELL", "SUMP"})


@dataclass(frozen=True)
class OrientedBox:
    origin_xy: Point2D
    cos_a: float
    sin_a: float
    min_u: float
    max_u: float
    min_v: float
    max_v: float

    @property
    def span_u(self) -> float:
        return self.max_u - self.min_u

    @property
    def span_v(self) -> float:
        return self.max_v - self.min_v

    def to_world(self, u: float, v: float) -> List[float]:
        ox, oy = self.origin_xy
        return [round(ox + u * self.cos_a + v * self.sin_a, 5), round(oy - u * self.sin_a + v * self.cos_a, 5)]

    def at_frac(self, fu: float, fv: float) -> List[float]:
        return self.to_world(self.min_u + fu * self.span_u, self.min_v + fv * self.span_v)


def compute_oriented_box(vertices: Sequence[Sequence[float]], centroid: Point2D, eff_north: float) -> OrientedBox:
    """Compute True-North-aligned bounding box around plot centroid."""
    rad = math.radians(eff_north)
    cos_a, sin_a = math.cos(rad), math.sin(rad)
    ox, oy = centroid
    us = [(float(vx) - ox) * cos_a - (float(vy) - oy) * sin_a for vx, vy in vertices]
    vs = [(float(vx) - ox) * sin_a + (float(vy) - oy) * cos_a for vx, vy in vertices]
    return OrientedBox(centroid, cos_a, sin_a, min(us), max(us), min(vs), max(vs))


def compute_center_analysis(centroid: Point2D, box: OrientedBox, inside: bool) -> Dict[str, Any]:
    """Compare Shoelace mass centroid against oriented bounding-box geometric center."""
    geo_xy = box.at_frac(0.5, 0.5)
    dx, dy = centroid[0] - geo_xy[0], centroid[1] - geo_xy[1]
    offset = math.hypot(dx, dy)
    diag = max(math.hypot(box.span_u, box.span_v), 1e-9)
    return {
        "mass_centroid_xy": [round(centroid[0], 5), round(centroid[1], 5)],
        "geometric_center_xy": geo_xy,
        "center_offset_units": round(offset, 5),
        "offset_pct_of_diagonal": round((offset / diag) * 100.0, 3),
        "centroid_inside_polygon": bool(inside),
    }


def _grid_cell_ring(row: int, col: int, n: int) -> str:
    if n == 9 and 3 <= row <= 5 and 3 <= col <= 5:
        return "Brahma"
    if row in (0, n - 1) or col in (0, n - 1):
        return "Outer"
    return "Inner"


def _build_grid_cell(box: OrientedBox, n: int, row: int, col: int) -> Dict[str, Any]:
    u0, u1 = col / n, (col + 1) / n
    v0, v1 = 1.0 - (row + 1) / n, 1.0 - row / n
    pts = [box.at_frac(u0, v0), box.at_frac(u1, v0), box.at_frac(u1, v1), box.at_frac(u0, v1)]
    return {"index": row * n + col + 1, "row": row, "col": col, "ring": _grid_cell_ring(row, col, n), "polygon": pts, "center_xy": box.at_frac((u0 + u1) / 2, (v0 + v1) / 2)}


def build_param_grids(box: OrientedBox) -> Dict[str, Any]:
    """Generate world-space 3x3, 64-pada Manduka, and 81-pada Paramasayika grid cells."""
    return {
        "grid_3x3": [_build_grid_cell(box, 3, r, c) for r in range(3) for c in range(3)],
        "grid_64": [_build_grid_cell(box, 8, r, c) for r in range(8) for c in range(8)],
        "grid_81": [_build_grid_cell(box, 9, r, c) for r in range(9) for c in range(9)],
    }


def build_vpm_anchors(box: OrientedBox) -> Dict[str, List[float]]:
    """Compute True-North-aligned Vastu Purusha Mandala orientation anchors."""
    return {
        "head_ne": box.at_frac(0.86, 0.86),
        "feet_sw": box.at_frac(0.14, 0.14),
        "left_hand_nw": box.at_frac(0.16, 0.84),
        "right_hand_se": box.at_frac(0.84, 0.16),
        "navel_center": box.at_frac(0.5, 0.5),
    }


def _fixture_marma_hits(fixtures: Sequence[Mapping[str, Any]], pts: List[Dict[str, Any]], radius: float) -> List[Dict[str, Any]]:
    hits: List[Dict[str, Any]] = []
    for fx in fixtures:
        ftype = str(fx.get("type", "")).upper()
        pos = fx.get("position_xy")
        if ftype not in _MARMA_FIXTURE_TYPES or not pos:
            continue
        for mp in pts:
            dist = math.hypot(float(pos[0]) - mp["xy"][0], float(pos[1]) - mp["xy"][1])
            if dist <= radius:
                hits.append({"entity_kind": "fixture", "entity_id": str(fx["id"]), "entity_type": ftype, "marma_id": mp["id"], "distance": round(dist, 4)})
    return hits


def _room_marma_hits(rooms: Sequence[Mapping[str, Any]], pts: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    hits: List[Dict[str, Any]] = []
    for rm in rooms:
        rtype = str(rm.get("type", "")).upper()
        poly = rm.get("polygon_vertices")
        if rtype not in _MARMA_ROOM_TYPES or not poly or len(poly) < 3:
            continue
        for mp in pts:
            if point_in_polygon((mp["xy"][0], mp["xy"][1]), poly):
                hits.append({"entity_kind": "room", "entity_id": str(rm["id"]), "entity_type": rtype, "marma_id": mp["id"], "distance": 0.0})
    return hits


def _marma_points(box: OrientedBox) -> List[Dict[str, Any]]:
    specs = (
        ("M-NE", "Konasutra", 6 / 9, 6 / 9), ("M-NW", "Konasutra", 3 / 9, 6 / 9),
        ("M-SW", "Konasutra", 3 / 9, 3 / 9), ("M-SE", "Konasutra", 6 / 9, 3 / 9),
        ("M-N", "Vansh", 4.5 / 9, 6 / 9), ("M-S", "Vansh", 4.5 / 9, 3 / 9),
        ("M-E", "Shira", 6 / 9, 4.5 / 9), ("M-W", "Shira", 3 / 9, 4.5 / 9),
        ("M-C", "Brahma", 4.5 / 9, 4.5 / 9),
    )
    return [{"id": mid, "line": line, "xy": box.at_frac(u, v)} for mid, line, u, v in specs]


def _marma_lines(box: OrientedBox) -> Tuple[List[Dict[str, Any]], List[Dict[str, Any]]]:
    vansh = [
        {"id": "V-DIAG-1", "a": box.at_frac(0.0, 0.0), "b": box.at_frac(1.0, 1.0)},
        {"id": "V-DIAG-2", "a": box.at_frac(0.0, 1.0), "b": box.at_frac(1.0, 0.0)},
        {"id": "V-NS", "a": box.at_frac(0.5, 0.0), "b": box.at_frac(0.5, 1.0)},
        {"id": "V-EW", "a": box.at_frac(0.0, 0.5), "b": box.at_frac(1.0, 0.5)},
    ]
    shira = [
        {"id": "S-U3", "a": box.at_frac(3 / 9, 0.0), "b": box.at_frac(3 / 9, 1.0)},
        {"id": "S-U6", "a": box.at_frac(6 / 9, 0.0), "b": box.at_frac(6 / 9, 1.0)},
        {"id": "S-V3", "a": box.at_frac(0.0, 3 / 9), "b": box.at_frac(1.0, 3 / 9)},
        {"id": "S-V6", "a": box.at_frac(0.0, 6 / 9), "b": box.at_frac(1.0, 6 / 9)},
    ]
    return vansh, shira


def _mark_marma_impacts(pts: List[Dict[str, Any]], impacts: List[Dict[str, Any]]) -> None:
    impact_ids = {h["marma_id"] for h in impacts}
    for mp in pts:
        mp["impacted"] = mp["id"] in impact_ids


def build_marmsthan(box: OrientedBox, prop: Mapping[str, Any], cfg: Mapping[str, Any]) -> Dict[str, Any]:
    """Compute Marmsthan metrics, Vansh/Shira lines, intersection points, and impacts."""
    plot = prop["plot"]
    length, width = float(plot.get("length") or box.span_v or 1.0), float(plot.get("width") or box.span_u or 1.0)
    metrics = compute_marma_metrics(length, width, str(plot.get("unit", "FEET")), cfg)
    pts = _marma_points(box)
    vansh, shira = _marma_lines(box)
    impacts = [*_fixture_marma_hits(prop.get("fixtures") or [], pts, float(metrics["marma_size_plot_unit"])), *_room_marma_hits(prop.get("rooms") or [], pts)]
    _mark_marma_impacts(pts, impacts)
    return {**metrics, "vansh_lines": vansh, "shira_lines": shira, "marma_points": pts, "marma_impacts": impacts}
