"""Pure deterministic Vastu zone heatmap and multi-object auto-placement solver."""

from __future__ import annotations

import copy
from typing import Any, Dict, List, Mapping, Sequence, Tuple

from ..config import resolve_config
from ..engine import run_audit
from ..geometry.marma import compute_marma_metrics
from ..geometry.polygon import compute_effective_north_deg, normalize_angle_deg, polygon_area_and_centroid
from ..geometry.zones import build_pada_boundaries, build_zone_boundaries, clip_polygon_to_wedge
from ..validation import validate_property_input
from .catalog import (
    build_placement_entity,
    get_catalog_item,
    ideal_padas_for_profile,
    resolve_citations,
    resolve_profile_spec,
    serialize_catalog_item,
)
from .catalog_data import CatalogItem
from .geometry_sample import collect_occupied_circles, compute_marma_points, pick_zone_point, sample_perimeter_point


def _build_sampling_ctx(prop: Mapping[str, Any], item: CatalogItem, config: Mapping[str, Any]) -> Dict[str, Any]:
    verts = prop["plot"]["polygon_vertices"]
    plot_area, centroid = polygon_area_and_centroid(verts)
    eff_north = compute_effective_north_deg(prop["orientation"])
    xs = [float(v[0]) for v in verts]
    ys = [float(v[1]) for v in verts]
    diag = max(max(xs) - min(xs), max(ys) - min(ys), 1.0)
    unit = str(prop["plot"].get("unit", "METERS"))
    marma_info = compute_marma_metrics(max(max(xs) - min(xs), 0.5), max(max(ys) - min(ys), 0.5), unit, config)
    fp_rad = max(item.footprint_m[0], item.footprint_m[1]) * 0.35
    return {
        "vertices": verts,
        "plot_area": plot_area,
        "centroid": centroid,
        "eff_north": eff_north,
        "span": diag * 0.55,
        "brahma_radius": diag * 0.11,
        "marma_pts": compute_marma_points(verts),
        "marma_thresh": max(float(marma_info["marma_size_plot_unit"]) * 1.6, diag * 0.04),
        "item_radius": min(fp_rad, diag * 0.06),
        "occupied": collect_occupied_circles(prop),
    }


def _zone_tier_and_score(zone: str, spec: tuple, area_pct: float, marma_clear: bool) -> Tuple[str, float, str]:
    ideal, acceptable, avoid, _rids = spec
    if zone in ideal:
        base, tier, why = 100.0, "IDEAL", f"Ideal zone ({zone}) under active school rules"
    elif zone in acceptable:
        base, tier, why = 65.0, "ACCEPTABLE", f"Acceptable fallback zone ({zone}) under active school rules"
    elif zone in avoid:
        base, tier, why = 10.0, "AVOID", f"Restricted/avoid zone ({zone}) under active school rules"
    else:
        base, tier, why = 40.0, "ACCEPTABLE", f"Neutral zone ({zone}) without direct ban"
    bonus = min(area_pct, 12.0) * 0.8 + (5.0 if marma_clear else -8.0)
    return tier, round(base + bonus, 2), why


def _angle_in_span(deg: float, start_deg: float, span_deg: float) -> bool:
    rel = normalize_angle_deg(deg - start_deg)
    return rel <= span_deg + 1e-6


def _pick_gate_point(zone_row: Tuple[str, float, float, float], ctx: Dict[str, Any], ideal_padas: Tuple[str, ...]) -> Tuple[Tuple[float, float] | None, str]:
    _zone, start_deg, _end_deg, span_deg = zone_row
    padas = build_pada_boundaries(str(ctx["north_anchor_mode"]))
    for pada_code, p_st, _p_en, p_sp in padas:
        p_mid = normalize_angle_deg(p_st + p_sp * 0.5)
        if pada_code in ideal_padas and _angle_in_span(p_mid, start_deg, span_deg):
            hit = sample_perimeter_point(ctx["vertices"], ctx["centroid"], p_mid, float(ctx["eff_north"]))
            if hit is not None:
                return (round(hit[0], 4), round(hit[1], 4)), f" (pada {pada_code})"
    pt, _ok = pick_zone_point((start_deg, span_deg), ctx, is_gate=True)
    return pt, ""


def _resolve_zone_candidate(
    zone_row: Tuple[str, float, float, float],
    ctx: Dict[str, Any],
    is_gate: bool,
) -> Tuple[Tuple[float, float] | None, bool, str]:
    if is_gate:
        pt, note = _pick_gate_point(zone_row, ctx, ctx["ideal_padas"])
        return pt, bool(note), note
    pt, marma_clear = pick_zone_point((zone_row[1], zone_row[3]), ctx, is_gate=False)
    return pt, marma_clear, ""


def _score_one_zone(
    zone_row: Tuple[str, float, float, float],
    spec: tuple,
    ctx: Dict[str, Any],
    is_gate: bool,
) -> Dict[str, Any]:
    zone, start_deg, _end_deg, span_deg = zone_row
    area = clip_polygon_to_wedge(ctx["vertices"], ctx["centroid"], start_deg, span_deg, ctx["eff_north"])
    share_pct = round((area / ctx["plot_area"]) * 100.0, 2)
    pt, marma_clear, pada_note = _resolve_zone_candidate(zone_row, ctx, is_gate)
    tier, score, why = _zone_tier_and_score(zone, spec, share_pct, marma_clear)
    if is_gate and not pada_note and tier == "IDEAL":
        tier, score = "ACCEPTABLE", round(score - 35.0, 2)
    return {
        "zone_16": zone, "tier": tier, "score": score if pt is not None else -1.0,
        "best_xy": list(pt) if pt is not None else None, "available_area_share_pct": share_pct,
        "marma_clear": marma_clear, "brahmasthan_clear": pt is not None,
        "rule_ids": list(spec[3]), "citations": resolve_citations(spec[3]),
        "reason": f"{why}{pada_note}" if pt is not None else f"{why}; no collision-free point available in plot",
    }


def evaluate_object_zones(
    property_input: Mapping[str, Any],
    item_code: str,
    engine_config: Mapping[str, Any] | None = None,
) -> Dict[str, Any]:
    """Return deterministic 16-zone heatmap tiers, citations, and best (x, y) for one catalog object."""
    validate_property_input(property_input)
    cfg = resolve_config(dict(engine_config) if engine_config else None)
    item = get_catalog_item(item_code)
    profile = str(cfg["tradition_profile"])
    spec = resolve_profile_spec(item.code, profile)
    ctx = _build_sampling_ctx(property_input, item, cfg)
    ctx["north_anchor_mode"] = str(cfg["north_anchor_mode"])
    ctx["ideal_padas"] = ideal_padas_for_profile(profile)
    method = "SHAKTI_CHAKRA_EQUAL_ANGLE" if cfg["gridding_method"] == "COMPARE_BOTH" else str(cfg["gridding_method"])
    bounds = build_zone_boundaries(method, str(cfg["north_anchor_mode"]))
    rankings = [_score_one_zone(row, spec, ctx, item.code == "GAT") for row in bounds]
    rankings.sort(key=lambda r: (-float(r["score"]), str(r["zone_16"])))
    best = next((r for r in rankings if r["best_xy"] is not None), rankings[0])
    return {
        "item": serialize_catalog_item(item),
        "active_preset": str(cfg["preset"]),
        "tradition_profile": profile,
        "zone_rankings": rankings,
        "recommended_placement": {
            "zone_16": best["zone_16"],
            "tier": best["tier"],
            "best_xy": best["best_xy"],
            "marma_clear": best["marma_clear"],
            "rule_ids": best["rule_ids"],
            "citations": best["citations"],
            "reason": best["reason"],
        },
    }


def _defect_ids(report: Mapping[str, Any]) -> set[str]:
    return {str(v["rule_id"]) for v in report.get("rule_verdicts", []) if v.get("status") == "DEFECT"}


def _next_entity_id(prop: Mapping[str, Any], code: str, entity_kind: str) -> str:
    key = "openings" if entity_kind == "opening" else "fixtures"
    prefix = f"cad_{code.lower()}_"
    existing = {str(x.get("id", "")) for x in prop.get(key, []) or []}
    idx = 1
    while f"{prefix}{idx}" in existing:
        idx += 1
    return f"{prefix}{idx}"


def _place_single_item(working: Dict[str, Any], code: str, cfg: Mapping[str, Any]) -> Dict[str, Any]:
    item = get_catalog_item(code)
    rec = evaluate_object_zones(working, item.code, cfg)["recommended_placement"]
    if rec["best_xy"] is None:
        raise ValueError(f"No valid collision-free point inside plot for {item.code}")
    eid = _next_entity_id(working, item.code, item.canonical_entity)
    _, centroid = polygon_area_and_centroid(working["plot"]["polygon_vertices"])
    entity = build_placement_entity(item, tuple(rec["best_xy"]), {"zone_16": rec["zone_16"], "entity_id": eid, "centroid_xy": centroid})
    target_key = "openings" if item.canonical_entity == "opening" else "fixtures"
    working.setdefault(target_key, []).append(entity)
    return {
        "entity_id": eid,
        "code": item.code,
        "name": item.name,
        "category": item.category,
        "canonical_entity": item.canonical_entity,
        "grounding_tier": item.grounding_tier,
        "zone_16": rec["zone_16"],
        "tier": rec["tier"],
        "position_xy": rec["best_xy"],
        "rule_ids": rec["rule_ids"],
        "citations": rec["citations"],
        "reason": rec["reason"],
    }


def auto_place_objects(
    property_input: Mapping[str, Any],
    item_codes: Sequence[str],
    engine_config: Mapping[str, Any] | None = None,
) -> Dict[str, Any]:
    """Deterministically auto-place 1 or more catalog objects without mutating input."""
    if not item_codes:
        raise ValueError("item_codes must contain at least one catalog code")
    validate_property_input(property_input)
    cfg = resolve_config(dict(engine_config) if engine_config else None)
    ordered = sorted((get_catalog_item(c) for c in item_codes), key=lambda it: (it.priority, it.code))
    working: Dict[str, Any] = copy.deepcopy(dict(property_input))
    baseline = run_audit(working, dict(cfg))
    placements = [_place_single_item(working, it.code, cfg) for it in ordered]
    projected = run_audit(working, dict(cfg))
    introduced = sorted(_defect_ids(projected) - _defect_ids(baseline))
    return {
        "active_preset": str(cfg["preset"]),
        "tradition_profile": str(cfg["tradition_profile"]),
        "placements": placements,
        "updated_property_input": working,
        "baseline_summary": baseline["summary_metrics"],
        "projected_summary": projected["summary_metrics"],
        "defects_introduced": introduced,
    }
