"""All 27 deterministic rule handlers for BK-02 (Modern 16-Zone / 32-Entrance / Astro-Vastu)."""

from __future__ import annotations

from typing import Any, Dict

from ..models import ZONE_16, ZONE_16_TO_ELEMENT
from .context import EvaluationContext, RuleHandler, is_advisory_enabled, make_verdict, room_type_alias
from .tables_bk02 import (
    ASTRO_SIGN_LORDS,
    ASTRO_SIGN_PADAS,
    ASTRO_SIGN_TO_ZONE,
    BK02_TRADITION_SUITS,
    BK02_ZONE_METAL_STRIPS,
    BK02_ZONE_OBJECTS,
    BK02_ZONE_PALETTES,
    COMBUSTION_ORBS,
    DASHA_SYMBOLS,
    HARD_HIT_ANGLES,
    HIT_ACTION_LABELS,
    HOUSE_12_ROOMS,
    PLANET_DIRECTIONS,
    PLANET_OBJECT_FAMILIES,
    POSITIVE_ANGLES,
    VIMSHOTTARI_YEARS,
)
from .tables_bk03 import BK03_CREATES, BK03_PARENT


def _r0001(ctx: EvaluationContext, rule: Dict[str, Any]) -> Dict[str, Any]:
    g = ctx.geometry
    return make_verdict(
        rule, status="FORMULA",
        computed_evidence={"centroid_xy": list(g.centroid_xy), "true_north_deg": g.true_north_deg, "centroid_inside_polygon": g.centroid_inside_polygon},
    )


def _r0002(ctx: EvaluationContext, rule: Dict[str, Any]) -> Dict[str, Any]:
    return make_verdict(rule, status="FORMULA", computed_evidence={"ideal_mean_pct": 6.25, "zone_count": 16, "direction_8_arc_deg": 45.0})


def _r0003(ctx: EvaluationContext, rule: Dict[str, Any]) -> Dict[str, Any]:
    g = ctx.geometry
    cuts = [z for z in ZONE_16 if g.zone_balance_flags[z] == "CUT"]
    exts = [z for z in ZONE_16 if g.zone_balance_flags[z] == "EXTENSION"]
    status = "CONDITIONAL" if (cuts or exts) else "IDEAL"
    return make_verdict(
        rule, status=status,
        computed_evidence={"min_line_pct": g.min_balance_line_pct, "max_line_pct": g.max_balance_line_pct, "cuts": cuts, "extensions": exts},
    )


def _r0004(ctx: EvaluationContext, rule: Dict[str, Any]) -> Dict[str, Any]:
    return make_verdict(rule, status="IDEAL", computed_evidence={"zone_elements": dict(ZONE_16_TO_ELEMENT)})


def _r0005(ctx: EvaluationContext, rule: Dict[str, Any]) -> Dict[str, Any]:
    matches: list[Dict[str, Any]] = []
    mismatches: list[Dict[str, Any]] = []
    for rp in ctx.geometry.room_projections:
        rtype = room_type_alias(rp.room_type)
        allowed = BK02_TRADITION_SUITS.get(rp.primary_zone_16, frozenset())
        rec = {"room_id": rp.room_id, "type": rtype, "zone_16": rp.primary_zone_16}
        if rtype in allowed:
            matches.append(rec)
        else:
            mismatches.append(rec)
    status = "DEFECT" if mismatches else ("IDEAL" if matches else "NOT_APPLICABLE")
    sev = "HIGH" if mismatches else "INFO"
    summary = (
        f"{len(mismatches)} room(s) outside BK-02 TRADITION SUITS; {len(matches)} room(s) aligned."
        if (matches or mismatches)
        else "No rooms supplied for BK-02 placement evaluation."
    )
    return make_verdict(rule, status=status, severity=sev, effect_summary=summary, computed_evidence={"aligned": matches, "misaligned": mismatches})


def _r0006(ctx: EvaluationContext, rule: Dict[str, Any]) -> Dict[str, Any]:
    return make_verdict(
        rule, status="FORMULA",
        computed_evidence={"north_anchor_mode": ctx.geometry.north_anchor_mode, "devta_count": len(ctx.geometry.devta_45_mappings), "pada_count": 32},
    )


def _r0007(ctx: EvaluationContext, rule: Dict[str, Any]) -> Dict[str, Any]:
    if not ctx.config.get("allow_zero_demolition_remedies", True):
        return make_verdict(rule, status="NOT_APPLICABLE", effect_summary="Zero-demolition remedies disabled by engine_config.allow_zero_demolition_remedies.")
    actions = {}
    for z in ZONE_16:
        flag = ctx.geometry.zone_balance_flags[z]
        elem = ZONE_16_TO_ELEMENT[z]
        if flag == "CUT":
            actions[z] = {"action": "STRENGTHEN", "remedy_element": BK03_PARENT[elem]}
        elif flag == "EXTENSION":
            actions[z] = {"action": "CALM", "remedy_element": BK03_CREATES[elem]}
    return make_verdict(rule, status="REMEDY" if actions else "IDEAL", computed_evidence={"zone_actions": actions})


def _r0008(ctx: EvaluationContext, rule: Dict[str, Any]) -> Dict[str, Any]:
    return make_verdict(rule, status="FORMULA", computed_evidence={"building_prakriti": ctx.geometry.building_prakriti})


def _r0009(ctx: EvaluationContext, rule: Dict[str, Any]) -> Dict[str, Any]:
    outer = [d["name"] for d in ctx.geometry.devta_45_mappings if d["ring"] == "Outer"]
    return make_verdict(rule, status="IDEAL", computed_evidence={"outer_devta_count": len(outer), "scheme": outer[0] if outer else ""})


def _r0010(ctx: EvaluationContext, rule: Dict[str, Any]) -> Dict[str, Any]:
    flagged = [d["name"] for d in ctx.geometry.devta_45_mappings if d["needs_care"]]
    status = "REMEDY" if (flagged and ctx.config.get("allow_zero_demolition_remedies", True)) else ("CONDITIONAL" if flagged else "IDEAL")
    return make_verdict(rule, status=status, computed_evidence={"devtas_needing_care": flagged, "count": len(flagged)})


def _r0011(ctx: EvaluationContext, rule: Dict[str, Any]) -> Dict[str, Any] | None:
    if not is_advisory_enabled(ctx):
        return None
    zones = ("N", "NNE", "NE", "ENE", "ESE", "SE", "SSE", "S")
    data = {z: {"palette": BK02_ZONE_PALETTES[z], "metal": BK02_ZONE_METAL_STRIPS[z], "objects": list(BK02_ZONE_OBJECTS.get(z, ()))} for z in zones}
    return make_verdict(rule, status="REMEDY", evaluation_mode="ADVISORY_NEEDS_QUANTIFICATION", open_questions=("OQ-050", "OQ-052"), computed_evidence={"zones": data})


def _r0012(ctx: EvaluationContext, rule: Dict[str, Any]) -> Dict[str, Any] | None:
    if not is_advisory_enabled(ctx):
        return None
    zones = ("SSW", "SW", "WSW", "WNW", "NW", "NNW")
    ssw_flag = ctx.geometry.zone_balance_flags.get("SSW", "BALANCED")
    data = {z: {"palette": BK02_ZONE_PALETTES[z], "metal": BK02_ZONE_METAL_STRIPS[z], "objects": list(BK02_ZONE_OBJECTS.get(z, ()))} for z in zones}
    return make_verdict(rule, status="REMEDY", evaluation_mode="ADVISORY_NEEDS_QUANTIFICATION", open_questions=("OQ-050", "OQ-052"), computed_evidence={"zones": data, "ssw_balance": ssw_flag, "ssw_tape_width_in": 3.0})


def _astro_chart(ctx: EvaluationContext) -> Dict[str, Any]:
    return dict((ctx.property_input.get("occupants") or {}).get("astro_chart") or {})


def _r0013(ctx: EvaluationContext, rule: Dict[str, Any]) -> Dict[str, Any]:
    sign = _astro_chart(ctx).get("sign")
    ev = {"sign": sign, "mapped_zone": ASTRO_SIGN_TO_ZONE.get(str(sign).upper())} if sign else {"sign_to_zone_count": len(ASTRO_SIGN_TO_ZONE)}
    return make_verdict(rule, status="IDEAL" if sign else "MISSING_OPTIONAL_INPUT", computed_evidence=ev)


def _classify_aspect(angle: float) -> str:
    if any(abs(angle - t) <= 5.0 for t in POSITIVE_ANGLES):
        return "POSITIVE_FLOW"
    return "HARD_HIT" if any(abs(angle - t) <= 5.0 for t in HARD_HIT_ANGLES) else "NONE"


def _r0014(ctx: EvaluationContext, rule: Dict[str, Any]) -> Dict[str, Any]:
    astro = _astro_chart(ctx)
    planet, angle = str(astro.get("caster_planet") or "").upper(), astro.get("aspect_angle_deg")
    if not planet or angle is None:
        return make_verdict(rule, status="MISSING_OPTIONAL_INPUT", computed_evidence={"positive": list(POSITIVE_ANGLES), "hard_hit": list(HARD_HIT_ANGLES), "orb_deg": 5.0})
    if planet in ("RAHU", "KETU"):
        return make_verdict(rule, status="CONDITIONAL", computed_evidence={"caster_planet": planet, "result": "NO_CAST"})
    ang = float(angle)
    return make_verdict(rule, status="FORMULA", computed_evidence={"angle_deg": ang, "result": _classify_aspect(ang)})


def _r0015(ctx: EvaluationContext, rule: Dict[str, Any]) -> Dict[str, Any]:
    hs = _astro_chart(ctx).get("house_system", "PLACIDUS_SIDEREAL_LAHIRI")
    return make_verdict(rule, status="FORMULA", computed_evidence={"house_system": hs})


def _r0016(ctx: EvaluationContext, rule: Dict[str, Any]) -> Dict[str, Any]:
    astro = _astro_chart(ctx)
    c_lon, t_lon = astro.get("caster_longitude_deg"), astro.get("target_longitude_deg")
    planet = str(astro.get("caster_planet") or "").upper()
    if c_lon is None or t_lon is None:
        return make_verdict(rule, status="MISSING_OPTIONAL_INPUT", computed_evidence={"orb_deg": 5.0})
    delta = (float(t_lon) - float(c_lon)) % 360.0
    matched = [t for t in POSITIVE_ANGLES + HARD_HIT_ANGLES if abs(delta - t) <= 5.0]
    if planet in ("RAHU", "KETU"):
        matched = []
    return make_verdict(rule, status="FORMULA", computed_evidence={"delta_deg": round(delta, 4), "matched_hits": matched})


def _r0017(ctx: EvaluationContext, rule: Dict[str, Any]) -> Dict[str, Any]:
    sign = _astro_chart(ctx).get("sign")
    lord = ASTRO_SIGN_LORDS.get(str(sign).upper()) if sign else None
    return make_verdict(rule, status="IDEAL" if lord else "MISSING_OPTIONAL_INPUT", computed_evidence={"sign": sign, "lord": lord})


def _r0018(ctx: EvaluationContext, rule: Dict[str, Any]) -> Dict[str, Any]:
    planet = str(_astro_chart(ctx).get("caster_planet") or "").upper()
    sources = ["PLANETS_ASPECTING_NODE", "PLANETS_AHEAD_IN_SAME_SIGN", "STAR_LORD", "SIGN_LORD"]
    return make_verdict(rule, status="FORMULA" if planet in ("RAHU", "KETU") else "NOT_APPLICABLE", computed_evidence={"result_sources": sources})


def _r0019(ctx: EvaluationContext, rule: Dict[str, Any]) -> Dict[str, Any]:
    astro = _astro_chart(ctx)
    planet = str(astro.get("caster_planet") or "").upper()
    dist = astro.get("angular_distance_from_sun_deg")
    if planet not in COMBUSTION_ORBS or dist is None:
        return make_verdict(rule, status="MISSING_OPTIONAL_INPUT", computed_evidence={"orbs_deg": dict(COMBUSTION_ORBS)})
    combust = float(dist) <= COMBUSTION_ORBS[planet]
    return make_verdict(rule, status="FORMULA", computed_evidence={"planet": planet, "distance_deg": float(dist), "combust": combust})


def _r0020(ctx: EvaluationContext, rule: Dict[str, Any]) -> Dict[str, Any]:
    return make_verdict(rule, status="FORMULA", computed_evidence={"durations_years": dict(VIMSHOTTARI_YEARS), "year_days": 365.25, "total_cycle_years": 120})


def _r0021(ctx: EvaluationContext, rule: Dict[str, Any]) -> Dict[str, Any]:
    return make_verdict(rule, status="IDEAL", computed_evidence={"planet_object_families": dict(PLANET_OBJECT_FAMILIES)})


def _r0022(ctx: EvaluationContext, rule: Dict[str, Any]) -> Dict[str, Any]:
    astro = _astro_chart(ctx)
    dist = astro.get("distance_to_sign_boundary_deg")
    sign = str(astro.get("sign") or "").upper()
    dual = bool(float(dist) <= 4.0) if dist is not None else None
    return make_verdict(rule, status="FORMULA" if dual is not None else "MISSING_OPTIONAL_INPUT", computed_evidence={"dual_sign": dual, "sign_padas": list(ASTRO_SIGN_PADAS.get(sign, ()))})


def _r0023(ctx: EvaluationContext, rule: Dict[str, Any]) -> Dict[str, Any]:
    angle = _astro_chart(ctx).get("aspect_angle_deg")
    if angle is None:
        return make_verdict(rule, status="MISSING_OPTIONAL_INPUT", computed_evidence={"action_labels": {str(int(k)): v for k, v in HIT_ACTION_LABELS.items()}})
    ang = float(angle)
    action = next((v for k, v in HIT_ACTION_LABELS.items() if abs(ang - k) <= 5.0), "NONE")
    return make_verdict(rule, status="FORMULA", computed_evidence={"angle_deg": ang, "action": action})


def _r0024(ctx: EvaluationContext, rule: Dict[str, Any]) -> Dict[str, Any]:
    astro = _astro_chart(ctx)
    planet = str(astro.get("caster_planet") or "").upper()
    ang = astro.get("aspect_angle_deg")
    shift = ang is not None and (abs(float(ang) - 90.0) <= 5.0 or abs(float(ang) - 180.0) <= 5.0)
    return make_verdict(rule, status="REMEDY" if shift else "IDEAL", computed_evidence={"planet_direction": PLANET_DIRECTIONS.get(planet), "shift_objects": shift})


def _r0025(ctx: EvaluationContext, rule: Dict[str, Any]) -> Dict[str, Any]:
    hnum = _astro_chart(ctx).get("house_number")
    if hnum is None:
        return make_verdict(rule, status="MISSING_OPTIONAL_INPUT", computed_evidence={"house_count": len(HOUSE_12_ROOMS)})
    return make_verdict(rule, status="IDEAL", computed_evidence={"house_number": int(hnum), "room_mapping": HOUSE_12_ROOMS.get(int(hnum))})


def _r0026(ctx: EvaluationContext, rule: Dict[str, Any]) -> Dict[str, Any] | None:
    if not is_advisory_enabled(ctx):
        return None
    planet = str(_astro_chart(ctx).get("caster_planet") or "").upper()
    if planet in DASHA_SYMBOLS:
        z, syms = DASHA_SYMBOLS[planet]
        return make_verdict(rule, status="REMEDY", evaluation_mode="ADVISORY_NEEDS_QUANTIFICATION", open_questions=("OQ-053",), computed_evidence={"planet": planet, "zone": z, "symbols": list(syms)})
    return make_verdict(rule, status="REMEDY", evaluation_mode="ADVISORY_NEEDS_QUANTIFICATION", open_questions=("OQ-053",), computed_evidence={"listed_planets": sorted(DASHA_SYMBOLS.keys())})


def _check_remedy_markers(remedies: list[Dict[str, Any]]) -> tuple[list[Dict[str, Any]], list[Dict[str, Any]]]:
    valid, invalid = [], []
    for rem in remedies:
        mh, mm = rem.get("mount_height_m"), rem.get("mounting_method")
        if mh is None and mm is None:
            continue
        ok = (mh is not None and 1.4 <= float(mh) <= 1.6) and mm in ("REMOVABLE_STRIP", "MUSEUM_PUTTY", "SHELF")
        (valid if ok else invalid).append({"item_name": rem["item_name"], "mount_height_m": mh, "mounting_method": mm})
    return valid, invalid


def _r0027(ctx: EvaluationContext, rule: Dict[str, Any]) -> Dict[str, Any]:
    if not ctx.config.get("allow_zero_demolition_remedies", True):
        return make_verdict(rule, status="NOT_APPLICABLE", effect_summary="Zero-demolition remedies disabled.")
    good, bad = _check_remedy_markers(ctx.property_input.get("applied_remedies", []))
    if not good and not bad:
        return make_verdict(rule, status="MISSING_OPTIONAL_INPUT", computed_evidence={"height_range_m": [1.4, 1.6]})
    return make_verdict(rule, status="DEFECT" if bad else "IDEAL", severity="LOW", computed_evidence={"valid_markers": good, "invalid_markers": bad})


BK02_HANDLERS: Dict[str, RuleHandler] = {
    "RULE-BK02-0001": _r0001, "RULE-BK02-0002": _r0002, "RULE-BK02-0003": _r0003,
    "RULE-BK02-0004": _r0004, "RULE-BK02-0005": _r0005, "RULE-BK02-0006": _r0006,
    "RULE-BK02-0007": _r0007, "RULE-BK02-0008": _r0008, "RULE-BK02-0009": _r0009,
    "RULE-BK02-0010": _r0010, "RULE-BK02-0011": _r0011, "RULE-BK02-0012": _r0012,
    "RULE-BK02-0013": _r0013, "RULE-BK02-0014": _r0014, "RULE-BK02-0015": _r0015,
    "RULE-BK02-0016": _r0016, "RULE-BK02-0017": _r0017, "RULE-BK02-0018": _r0018,
    "RULE-BK02-0019": _r0019, "RULE-BK02-0020": _r0020, "RULE-BK02-0021": _r0021,
    "RULE-BK02-0022": _r0022, "RULE-BK02-0023": _r0023, "RULE-BK02-0024": _r0024,
    "RULE-BK02-0025": _r0025, "RULE-BK02-0026": _r0026, "RULE-BK02-0027": _r0027,
}
