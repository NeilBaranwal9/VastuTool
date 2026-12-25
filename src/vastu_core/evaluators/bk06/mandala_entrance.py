"""BK-06 ORIENTATION (2), MANDALA (6), and ENTRANCE (9) rule evaluators (17 rules)."""

from __future__ import annotations

import math
from typing import Any, Dict, List

from ..context import EvaluationContext, RuleHandler, make_verdict
from .tables_bk06 import (
    BAD_DOOR_SHAPES,
    DIR_CLOCKWISE,
    FRONT_VEDH_OBSTRUCTIONS,
    PADA_32_NORTH_IDEAL,
)


def _main_door(ctx: EvaluationContext) -> Dict[str, Any] | None:
    ops = ctx.property_input.get("openings", [])
    return next((o for o in ops if o.get("is_main_entrance") or o.get("kind") == "MAIN_DOOR"), ops[0] if ops else None)


def _r0025(ctx: EvaluationContext, rule: Dict[str, Any]) -> Dict[str, Any]:
    sk = (ctx.property_input.get("orientation") or {}).get("sankhu_attributes") or {}
    h = sk.get("sankhu_height_inches") or sk.get("sankhu_height")
    p1 = sk.get("forenoon_shadow_point")
    p2 = sk.get("day2_morning_shadow_point")
    drift = round((float(p2[0]) - float(p1[0])) / 3.0, 4) if (p1 and p2) else None
    valid_h = h is not None and float(h) in (9.0, 12.0, 14.0, 24.0)
    return make_verdict(rule, status="FORMULA", severity="INFO", computed_evidence={"gnomon_height_in": h, "standard_height_ok": valid_h, "ew_day2_correction": drift})


def _r0026(ctx: EvaluationContext, rule: Dict[str, Any]) -> Dict[str, Any]:
    btype = str(ctx.property_input["property"]["building_type"]).upper()
    ma = (ctx.property_input.get("brahmasthana") or {}).get("mandala_attributes") or {}
    expected = 64 if btype == "TEMPLE" else (81 if btype in ("HOUSE", "FLAT", "APARTMENT") else 81)
    chosen = ma.get("grid_size", expected)
    ok = int(chosen) == expected
    return make_verdict(rule, status="IDEAL" if ok else "CONDITIONAL", computed_evidence={"building_type": btype, "grid_size": chosen, "expected_grid": expected})


def _r0027(ctx: EvaluationContext, rule: Dict[str, Any]) -> Dict[str, Any]:
    verts = ctx.property_input["plot"]["polygon_vertices"]
    if len(verts) != 4:
        return make_verdict(rule, status="CONDITIONAL", computed_evidence={"vertex_count": len(verts), "square_ok": False})
    d_ac = math.hypot(verts[2][0] - verts[0][0], verts[2][1] - verts[0][1])
    d_bd = math.hypot(verts[3][0] - verts[1][0], verts[3][1] - verts[1][1])
    ok = abs(d_ac - d_bd) <= 0.05
    return make_verdict(rule, status="IDEAL" if ok else "DEFECT", severity="INFO" if ok else "MEDIUM", computed_evidence={"diag_ac": round(d_ac, 4), "diag_bd": round(d_bd, 4), "equal": ok})


def _r0028(ctx: EvaluationContext, rule: Dict[str, Any]) -> Dict[str, Any]:
    obs = {str(x).upper() for x in ((ctx.property_input.get("brahmasthana") or {}).get("obstructions") or [])}
    marma_hits = sorted(obs & {"COLUMN_ON_MARMA", "WALL_ON_MARMA", "BEAM_ON_MARMA", "SHOES_ON_MARMA", "USED_UTENSILS_ON_MARMA", "PILLAR", "COLUMN"})
    mm = dict(ctx.marma_metrics or {})
    st = "DEFECT" if marma_hits else "FORMULA"
    sev = "CRITICAL" if marma_hits else "INFO"
    return make_verdict(rule, status=st, severity=sev, computed_evidence={"marma_metrics": mm, "obstruction_hits": marma_hits})


_BRAHMA_FORBIDDEN = frozenset({
    "PILLAR", "COLUMN", "WALL", "METALLIC_SCREWS_NAILS", "SCREWS", "NAILS", "DIRT", "ASH", "WATER_BODY",
})


def _has_uncleared_shailya(plot: Dict[str, Any]) -> bool:
    shailya = plot.get("shailya_profile") or {}
    return bool(shailya.get("detected_items") and not shailya.get("cleared"))


def _r0029(ctx: EvaluationContext, rule: Dict[str, Any]) -> Dict[str, Any]:
    obs = {str(x).upper() for x in ((ctx.property_input.get("brahmasthana") or {}).get("obstructions") or [])}
    bad = sorted(obs & _BRAHMA_FORBIDDEN)
    if _has_uncleared_shailya(ctx.property_input["plot"]):
        bad.append("SUBTERRANEAN_SHAILYA")
    return make_verdict(rule, status="DEFECT" if bad else "IDEAL", severity="CRITICAL" if bad else "INFO", computed_evidence={"brahmasthana_violations": bad})


def _r0030(ctx: EvaluationContext, rule: Dict[str, Any]) -> Dict[str, Any]:
    h = ctx.property_input["plot"].get("height")
    nabhi_h = round(float(h) * 2.0 / 5.0, 4) if h else None
    return make_verdict(rule, status="FORMULA", severity="INFO", computed_evidence={"house_height": h, "nabhi_from_bottom": nabhi_h, "ratio": "3_top:2_bottom"})


def _bed_head_status(hdir: str, traveling: bool) -> str:
    if hdir in ("E", "S"):
        return "IDEAL"
    if hdir == "W" and traveling:
        return "ACCEPTABLE"
    return "DEFECT" if hdir in ("N", "W") else "CONDITIONAL"


def _bed_finding(bed: Dict[str, Any], traveling: bool) -> Dict[str, Any]:
    hdir = str(bed.get("facing_direction") or (bed.get("attributes") or {}).get("head_direction") or "").upper()
    return {"fixture_id": bed["id"], "head_direction": hdir, "status": _bed_head_status(hdir, traveling)}


def _worst_bed_status(statuses: set[str]) -> str:
    if "DEFECT" in statuses:
        return "DEFECT"
    return "CONDITIONAL" if "CONDITIONAL" in statuses else "IDEAL"


def _is_bed_fixture(fx: Dict[str, Any]) -> bool:
    return "BED" in str(fx.get("type", "")).upper()


def _is_traveling(ctx: EvaluationContext) -> bool:
    return bool(((ctx.property_input.get("occupants") or {}).get("household_flags") or {}).get("traveling", False))


def _r0031(ctx: EvaluationContext, rule: Dict[str, Any]) -> Dict[str, Any]:
    beds = [fx for fx in ctx.property_input.get("fixtures", []) if _is_bed_fixture(fx)]
    if not beds:
        return make_verdict(rule, status="MISSING_OPTIONAL_INPUT", computed_evidence={"beds": []})
    traveling = _is_traveling(ctx)
    findings = [_bed_finding(b, traveling) for b in beds]
    worst = _worst_bed_status({f["status"] for f in findings})
    return make_verdict(rule, status=worst, severity="HIGH" if worst == "DEFECT" else "INFO", computed_evidence={"bed_orientations": findings, "traveling": traveling})


def _entry_side(ctx: EvaluationContext) -> tuple[str, str]:
    md = _main_door(ctx)
    roads = ctx.property_input["plot"].get("roads") or {}
    plot_entry = str(roads.get("plot_entry_side") or ctx.property_input["property"].get("facing_direction") or "").upper()
    return plot_entry, str((md or {}).get("wall_side") or "").upper()


def _r0032(ctx: EvaluationContext, rule: Dict[str, Any]) -> Dict[str, Any]:
    plot_entry, house_entry = _entry_side(ctx)
    if plot_entry not in DIR_CLOCKWISE or house_entry not in DIR_CLOCKWISE:
        return make_verdict(rule, status="MISSING_OPTIONAL_INPUT", computed_evidence={"plot_entry": plot_entry, "house_entry": house_entry})
    delta = (DIR_CLOCKWISE.index(house_entry) - DIR_CLOCKWISE.index(plot_entry)) % 4
    labels = {0: ("UTSANG", "IDEAL"), 1: ("PURNABAAHU", "IDEAL"), 2: ("PRATYAKSHAAY", "DEFECT"), 3: ("HEENBAAHU", "DEFECT")}
    name, st = labels[delta]
    return make_verdict(rule, status=st, severity="HIGH" if st == "DEFECT" else "INFO", computed_evidence={"alignment": name, "plot_entry": plot_entry, "house_entry": house_entry})


def _r0033(ctx: EvaluationContext, rule: Dict[str, Any]) -> Dict[str, Any]:
    eps = [ep for ep in ctx.geometry.entrance_projections if ep.is_main_entrance] or list(ctx.geometry.entrance_projections[:1])
    if not eps:
        return make_verdict(rule, status="MISSING_OPTIONAL_INPUT", computed_evidence={"entrance_padas": []})
    ep = eps[0]
    ok = ep.pada_32 in PADA_32_NORTH_IDEAL
    return make_verdict(rule, status="IDEAL" if ok else "DEFECT", severity="INFO" if ok else "HIGH", computed_evidence={"opening_id": ep.opening_id, "pada_32": ep.pada_32, "ideal_north_padas": sorted(PADA_32_NORTH_IDEAL)})


def _r0034(ctx: EvaluationContext, rule: Dict[str, Any]) -> Dict[str, Any]:
    btype = str(ctx.property_input["property"]["building_type"]).upper()
    md = _main_door(ctx)
    if not md:
        return make_verdict(rule, status="MISSING_OPTIONAL_INPUT", computed_evidence={})
    attrs = md.get("attributes") or {}
    centered = bool(attrs.get("is_centered_on_wall", md.get("wall_division_9") == 5))
    if btype == "TEMPLE":
        return make_verdict(rule, status="IDEAL" if centered else "CONDITIONAL", computed_evidence={"building_type": btype, "centered": centered})
    return make_verdict(rule, status="DEFECT" if centered else "IDEAL", severity="HIGH" if centered else "INFO", computed_evidence={"building_type": btype, "centered": centered})


def _front_obs_cleared(ctx: EvaluationContext, height: float) -> tuple[bool, Any]:
    dist = (ctx.property_input["plot"].get("vedh_profile") or {}).get("front_obstruction_distance")
    return (dist is not None and float(dist) > 2.0 * height), dist


def _r0035(ctx: EvaluationContext, rule: Dict[str, Any]) -> Dict[str, Any]:
    md = _main_door(ctx)
    if not md:
        return make_verdict(rule, status="MISSING_OPTIONAL_INPUT", computed_evidence={})
    hits = sorted({str(x).upper() for x in (md.get("obstructions") or [])} & FRONT_VEDH_OBSTRUCTIONS)
    h = float(ctx.property_input["plot"].get("height") or 10.0)
    cleared, dist = _front_obs_cleared(ctx, h)
    bad = bool(hits) and not cleared
    return make_verdict(rule, status="DEFECT" if bad else "ACCEPTABLE", severity="HIGH" if bad else "INFO", computed_evidence={"front_obstructions": hits, "distance": dist, "safe_threshold": 2.0 * h})


def _is_defective_door(op: Dict[str, Any]) -> bool:
    if op.get("kind") not in ("DOOR", "MAIN_DOOR", "EXIT_DOOR"):
        return False
    attrs = op.get("attributes") or {}
    return bool(attrs.get("opens_partially") or attrs.get("self_opening") or str(attrs.get("shape") or "").upper() in BAD_DOOR_SHAPES)


def _r0036(ctx: EvaluationContext, rule: Dict[str, Any]) -> Dict[str, Any]:
    bad_ids = [str(op["id"]) for op in ctx.property_input.get("openings", []) if _is_defective_door(op)]
    return make_verdict(rule, status="DEFECT" if bad_ids else "ACCEPTABLE", severity="HIGH" if bad_ids else "INFO", computed_evidence={"defective_doors": bad_ids})


def _r0037(ctx: EvaluationContext, rule: Dict[str, Any]) -> Dict[str, Any]:
    md = _main_door(ctx)
    if not md or not md.get("width") or not md.get("height"):
        return make_verdict(rule, status="MISSING_OPTIONAL_INPUT", computed_evidence={"door_ratio_authority": ctx.config["door_ratio_authority"]})
    ratio = float(md["height"]) / float(md["width"])
    target = 3.0 if ctx.config["door_ratio_authority"] == "RATIO_3_TO_1" else 2.0
    ok = abs(ratio - target) <= 0.1
    return make_verdict(rule, status="IDEAL" if ok else "DEFECT", severity="INFO" if ok else "MEDIUM", computed_evidence={"actual_ratio": round(ratio, 4), "target_ratio": target, "door_ratio_authority": ctx.config["door_ratio_authority"]})


def _r0038(ctx: EvaluationContext, rule: Dict[str, Any]) -> Dict[str, Any]:
    md = _main_door(ctx)
    hh = ctx.property_input["plot"].get("height")
    if not md or not md.get("height") or not hh:
        return make_verdict(rule, status="MISSING_OPTIONAL_INPUT", computed_evidence={})
    expected = (2.0 / 3.0) * float(hh)
    ok = abs(float(md["height"]) - expected) <= 0.5
    return make_verdict(rule, status="IDEAL" if ok else "DEFECT", severity="INFO" if ok else "MEDIUM", computed_evidence={"door_height": md["height"], "expected_two_thirds": round(expected, 4)})


def _op_area(op: Dict[str, Any]) -> float:
    return float(op.get("width") or 0) * float(op.get("height") or 0)


def _other_door_areas(openings: List[Dict[str, Any]], main_id: Any) -> List[float]:
    return [
        _op_area(o) for o in openings
        if o["id"] != main_id and o.get("kind") in ("DOOR", "EXIT_DOOR")
    ]


def _door_dominance_ok(m_area: float, others: List[float]) -> bool:
    return not m_area or not others or m_area > max(others)


def _r0039(ctx: EvaluationContext, rule: Dict[str, Any]) -> Dict[str, Any]:
    md = _main_door(ctx)
    if not md:
        return make_verdict(rule, status="MISSING_OPTIONAL_INPUT", computed_evidence={})
    shakha = (md.get("attributes") or {}).get("shaka_frame_count")
    m_area = _op_area(md)
    others = _other_door_areas(ctx.property_input.get("openings", []), md["id"])
    ok = (shakha is None or int(shakha) in (3, 5, 7, 9)) and _door_dominance_ok(m_area, others)
    ev = {"shaka_frame_count": shakha, "main_area": round(m_area, 3), "largest_other": round(max(others, default=0.0), 3)}
    return make_verdict(rule, status="IDEAL" if ok else "DEFECT", severity="INFO" if ok else "LOW", computed_evidence=ev)


def _r0040(ctx: EvaluationContext, rule: Dict[str, Any]) -> Dict[str, Any]:
    bad = [str(o["id"]) for o in ctx.property_input.get("openings", []) if (o.get("attributes") or {}).get("unreinforced_wall_cut") or (o.get("attributes") or {}).get("stacked_over_door")]
    return make_verdict(rule, status="DEFECT" if bad else "ACCEPTABLE", severity="MEDIUM" if bad else "INFO", computed_evidence={"flagged_openings": bad})


def _three_side_typology(sides: set[str]) -> str | None:
    if len(sides) < 3:
        return None
    return "NANDYAVRAT" if "W" not in sides else ("VARDHMAN" if "S" not in sides else None)


def _resolve_verandah_typology(has_v: bool, sides: set[str], fallback: Any) -> str:
    if not has_v and {"N", "E", "S", "W"} <= sides:
        return "SARVATOBHADRA"
    three = _three_side_typology(sides)
    if three:
        return three
    return "SWASTIK" if ("E" in sides and fallback == "SWASTIK") else str(fallback or "STANDARD")


def _r0044(ctx: EvaluationContext, rule: Dict[str, Any]) -> Dict[str, Any]:
    env = ctx.property_input["plot"].get("building_envelope") or {}
    has_v = bool(env.get("has_verandah", True))
    sides = {
        str(o.get("wall_side") or "").upper()
        for o in ctx.property_input.get("openings", [])
        if o.get("kind") in ("DOOR", "MAIN_DOOR", "EXIT_DOOR")
    }
    typ = _resolve_verandah_typology(has_v, sides, env.get("verandah_typology"))
    return make_verdict(rule, status="IDEAL", severity="INFO", computed_evidence={"typology": typ, "has_verandah": has_v, "door_sides": sorted(sides)})


MANDALA_ENTRANCE_HANDLERS: Dict[str, RuleHandler] = {
    "RULE-BK06-0025": _r0025, "RULE-BK06-0026": _r0026, "RULE-BK06-0027": _r0027,
    "RULE-BK06-0028": _r0028, "RULE-BK06-0029": _r0029, "RULE-BK06-0030": _r0030,
    "RULE-BK06-0031": _r0031, "RULE-BK06-0032": _r0032, "RULE-BK06-0033": _r0033,
    "RULE-BK06-0034": _r0034, "RULE-BK06-0035": _r0035, "RULE-BK06-0036": _r0036,
    "RULE-BK06-0037": _r0037, "RULE-BK06-0038": _r0038, "RULE-BK06-0039": _r0039,
    "RULE-BK06-0040": _r0040, "RULE-BK06-0044": _r0044,
}
