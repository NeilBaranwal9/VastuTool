"""Pure-Python multi-resolution space analytics (8/16/32 zones, 5-element, 45-Devta, grids)."""

from __future__ import annotations

from typing import Any, Dict, List, Mapping, Sequence, Tuple

from ..config import resolve_config
from ..evaluators.bk06.tables_bk06 import PADA_32_NORTH_IDEAL
from ..evaluators.tables_bk03 import BK03_PADA_VERDICTS
from ..models import ELEMENT_5, PADA_32, ZONE_16_TO_ELEMENT
from ..registry import load_registry
from .analytics_grids import (
    build_marmsthan,
    build_param_grids,
    build_vpm_anchors,
    compute_center_analysis,
    compute_oriented_box,
)
from .zones import build_geometry_result, build_pada_boundaries, clip_polygon_to_wedge

DIRS_8: Tuple[str, ...] = ("N", "NE", "E", "SE", "S", "SW", "W", "NW")
ELEMENT_IDEAL_PCT: Mapping[str, float] = {"WATER": 25.0, "AIR": 18.75, "FIRE": 18.75, "EARTH": 12.5, "SPACE": 25.0}
_BK03_WALL_RULE: Mapping[str, str] = {"E": "RULE-BK03-0011", "S": "RULE-BK03-0012", "W": "RULE-BK03-0013", "N": "RULE-BK03-0014"}
_BK02_OUTER_ORDER: Tuple[int, ...] = (*range(5, 33), 1, 2, 3, 4)
_BK05_OUTER_ORDER: Tuple[int, ...] = (*range(25, 33), *range(1, 25))


def _flag_against_lines(val: float, low_line: float, high_line: float) -> str:
    if val < low_line - 1e-9:
        return "CUT"
    return "EXTENSION" if val > high_line + 1e-9 else "BALANCED"


def _compute_equal_sectors(
    labels: Tuple[str, ...], start_deg: float, verts: Sequence[Sequence[float]],
    centroid: Tuple[float, float], plot_area: float, eff_north: float,
) -> List[Dict[str, Any]]:
    span = 360.0 / len(labels)
    ideal = 100.0 / len(labels)
    raw = [(lbl, (start_deg + i * span) % 360.0, clip_polygon_to_wedge(verts, centroid, start_deg + i * span, span, eff_north)) for i, lbl in enumerate(labels)]
    shares = [(lbl, st, (area / plot_area) * 100.0, area) for lbl, st, area in raw]
    vals = [s[2] for s in shares]
    low_l, high_l = (ideal + min(vals)) / 2.0, (ideal + max(vals)) / 2.0
    return [
        {
            "code": lbl, "start_deg": round(st, 4), "end_deg": round((st + span) % 360.0, 4), "span_deg": round(span, 4),
            "area": round(area, 6), "area_share_pct": round(pct, 4), "ideal_pct": round(ideal, 4),
            "delta_pct": round(pct - ideal, 4), "balance_flag": _flag_against_lines(pct, low_l, high_l),
        }
        for lbl, st, pct, area in shares
    ]


def _pada_ruling(pada: str, profile: str, rules: Mapping[str, Mapping[str, Any]]) -> Dict[str, str]:
    if profile == "BK-06:Classical_North_VishwakarmaPrakash":
        rid = "RULE-BK06-0033"
        rule = rules[rid]
        st = "IDEAL" if pada in PADA_32_NORTH_IDEAL else "DEFECT"
        msg = "Approved North Indian entrance pada" if st == "IDEAL" else "Inauspicious North Indian entrance pada"
        return {"verdict": st, "effect_summary": msg, "rule_id": rid, "citation": str(rule["citation"]), "verbatim_quote": str(rule["verbatim_quote"])}
    rid = _BK03_WALL_RULE[pada[0]]
    rule = rules[rid]
    st, msg = BK03_PADA_VERDICTS[pada]
    return {"verdict": st, "effect_summary": msg, "rule_id": rid, "citation": str(rule["citation"]), "verbatim_quote": str(rule["verbatim_quote"])}


def _build_padas_32(
    verts: Sequence[Sequence[float]], geom: Any, profile: str, rules: Mapping[str, Mapping[str, Any]],
) -> List[Dict[str, Any]]:
    bounds = build_pada_boundaries(geom.north_anchor_mode)
    raw = [(p, st, en, sp, clip_polygon_to_wedge(verts, geom.centroid_xy, st, sp, geom.true_north_deg)) for p, st, en, sp in bounds]
    vals = [(a / geom.plot_area) * 100.0 for _, _, _, _, a in raw]
    low_l, high_l = (3.125 + min(vals)) / 2.0, (3.125 + max(vals)) / 2.0
    out: List[Dict[str, Any]] = []
    for (p, st, en, sp, area), pct in zip(raw, vals):
        out.append({
            "pada_32": p, "start_deg": round(st, 4), "end_deg": round(en, 4), "span_deg": round(sp, 4),
            "area": round(area, 6), "area_share_pct": round(pct, 4), "ideal_pct": 3.125,
            "delta_pct": round(pct - 3.125, 4), "balance_flag": _flag_against_lines(pct, low_l, high_l),
            **_pada_ruling(p, profile, rules),
        })
    return out


def _build_zones_16(geom: Any) -> List[Dict[str, Any]]:
    return [
        {
            "code": sl.zone_code, "start_deg": sl.start_deg, "end_deg": sl.end_deg, "span_deg": sl.span_deg,
            "area": sl.area, "area_share_pct": sl.area_share_pct, "ideal_pct": 6.25,
            "delta_pct": round(sl.area_share_pct - 6.25, 4), "balance_flag": sl.balance_flag,
        }
        for sl in geom.zone_slices
    ]


def _element_status(pct: float, ideal: float) -> str:
    band = ideal * 0.10
    if pct < ideal - band:
        return "DEFICIENT"
    return "EXCESS" if pct > ideal + band else "BALANCED"


def _build_elements_5(shares_16: Mapping[str, float]) -> List[Dict[str, Any]]:
    sums = {el: 0.0 for el in ELEMENT_5}
    for z, pct in shares_16.items():
        sums[ZONE_16_TO_ELEMENT[z]] += float(pct)
    return [
        {
            "element": el, "area_share_pct": round(sums[el], 4), "ideal_pct": ELEMENT_IDEAL_PCT[el],
            "delta_pct": round(sums[el] - ELEMENT_IDEAL_PCT[el], 4),
            "status": _element_status(sums[el], ELEMENT_IDEAL_PCT[el]),
            "zones": [z for z, ze in ZONE_16_TO_ELEMENT.items() if ze == el],
        }
        for el in ELEMENT_5
    ]


def _build_devtas_45(geom: Any, padas_32: List[Dict[str, Any]], profile: str) -> List[Dict[str, Any]]:
    order = _BK05_OUTER_ORDER if profile == "BK-05:Modern_Apartment_AppliedVastu" else _BK02_OUTER_ORDER
    pada_by_idx = {dev_idx: padas_32[i] for i, dev_idx in enumerate(order)}
    rows: List[Dict[str, Any]] = []
    for d in geom.devta_45_mappings:
        idx = int(d["index"])
        ring = str(d["ring"])
        if ring == "Outer" and idx in pada_by_idx:
            p = pada_by_idx[idx]
            share, basis, pada_lbl = float(p["area_share_pct"]), "OUTER_32_PADA_EXACT", str(p["pada_32"])
        elif ring == "Centre":
            share, basis, pada_lbl = round(100.0 * (9.0 / 81.0), 4), "MANDALA_9_OF_81", "CENTER"
        else:
            share, basis, pada_lbl = round(100.0 * (2.0 / 81.0), 4), "MANDALA_INNER_PROPORTIONAL", ""
        rows.append({**dict(d), "pada_32": pada_lbl, "area_share_pct": share, "share_basis": basis})
    return rows


def compute_space_analytics(property_input: Mapping[str, Any], engine_config: Mapping[str, Any] | None = None) -> Dict[str, Any]:
    """Compute complete multi-resolution space analytics without modifying run_audit()."""
    cfg = resolve_config(dict(engine_config or {}))
    geom = build_geometry_result(property_input, cfg)
    verts = property_input["plot"]["polygon_vertices"]
    profile = str(cfg["tradition_profile"])
    box = compute_oriented_box(verts, geom.centroid_xy, geom.true_north_deg)
    rules = load_registry().rules_by_id
    padas_32 = _build_padas_32(verts, geom, profile, rules)
    return {
        "tradition_profile": profile,
        "gridding_method": geom.gridding_method,
        "north_anchor_mode": geom.north_anchor_mode,
        "effective_north_deg": geom.true_north_deg,
        "center_analysis": compute_center_analysis(geom.centroid_xy, box, geom.centroid_inside_polygon),
        "zones_8": _compute_equal_sectors(DIRS_8, -22.5, verts, geom.centroid_xy, geom.plot_area, geom.true_north_deg),
        "zones_16": _build_zones_16(geom),
        "padas_32": padas_32,
        "elements_5": _build_elements_5(geom.zone_area_shares_pct),
        "devtas_45": _build_devtas_45(geom, padas_32, profile),
        "grids": build_param_grids(box),
        "marmsthan": build_marmsthan(box, property_input, cfg),
        "vpm_anchors": build_vpm_anchors(box),
        "placed_entrances": [{"opening_id": e.opening_id, "pada_32": e.pada_32, "azimuth_deg": e.azimuth_deg, "is_main_entrance": e.is_main_entrance} for e in geom.entrance_projections],
    }
