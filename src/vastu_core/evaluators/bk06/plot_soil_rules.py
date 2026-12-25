"""BK-06 PLOT (11), SOIL_SITE (7), and SLOPE_LEVEL (2) rule evaluators (20 rules)."""

from __future__ import annotations

from typing import Any, Dict

from ..context import EvaluationContext, RuleHandler, is_advisory_enabled, make_verdict
from .tables_bk06 import (
    AUSPICIOUS_PLOT_SHAPES,
    BAD_LANDFORMS,
    BAD_SITE_SYMPTOMS,
    BRAHM_VEDH_KEYS,
    DAND_SAFE_BUFFERS,
    FLOWER_BY_VARNA,
    INAUSPICIOUS_PLOT_SHAPES,
    LAMP_WICK_BY_VARNA,
    SLOPE_DEFECT_DIRS,
    SLOPE_IDEAL_DIRS,
    SOIL_BY_VARNA,
    VEDH_16_FLAWS,
)


def _advisory_or_user(ctx: EvaluationContext, rule: Dict[str, Any], has_input: bool, **kw: Any) -> Dict[str, Any] | None:
    if not has_input:
        if not is_advisory_enabled(ctx):
            return None
        return make_verdict(rule, status="CONDITIONAL", evaluation_mode="ADVISORY_NEEDS_QUANTIFICATION", open_questions=("OQ-074",), **kw)
    return make_verdict(rule, evaluation_mode="USER_ASSERTED_QUALITATIVE", **kw)


def _upper_flag_hits(mapping: Dict[str, Any], allowed: set[str] | frozenset[str]) -> set[str]:
    return {k.upper() for k, v in mapping.items() if v is True and k.upper() in allowed}


def _r0001(ctx: EvaluationContext, rule: Dict[str, Any]) -> Dict[str, Any] | None:
    flags = ctx.property_input["plot"].get("site_flags") or {}
    raw_syms = {str(x).upper() for x in (flags.get("dosha_symptoms") or [])}
    hits = sorted((raw_syms & BAD_SITE_SYMPTOMS) | _upper_flag_hits(flags, BAD_SITE_SYMPTOMS))
    if not hits and "dosha_symptoms" not in flags:
        return _advisory_or_user(ctx, rule, False, computed_evidence={"symptoms_found": []})
    st = "DEFECT" if hits else "ACCEPTABLE"
    return _advisory_or_user(ctx, rule, True, status=st, severity="HIGH" if hits else "INFO", computed_evidence={"symptoms_found": hits})


def _soil_triple(soil: Dict[str, Any]) -> tuple[str, str, str]:
    return tuple(str(soil.get(k) or "").upper() for k in ("color", "smell", "taste"))  # type: ignore[return-value]


def _soil_matches_varna(varna: str, triple: tuple[str, str, str]) -> bool:
    return varna in SOIL_BY_VARNA and any(triple) and triple == SOIL_BY_VARNA[varna]


def _r0002(ctx: EvaluationContext, rule: Dict[str, Any]) -> Dict[str, Any]:
    soil = ctx.property_input["plot"].get("soil_attributes") or {}
    varna = _household_varna(ctx)
    triple = _soil_triple(soil)
    if triple[0] == "WHITE":
        return make_verdict(rule, status="IDEAL", computed_evidence={"color": triple[0], "universal_white": True})
    if varna in SOIL_BY_VARNA and any(triple):
        matched = _soil_matches_varna(varna, triple)
        return make_verdict(rule, status="IDEAL" if matched else "CONDITIONAL", computed_evidence={"varna": varna, "matched": matched})
    return make_verdict(rule, status="MISSING_OPTIONAL_INPUT", computed_evidence={"varna": varna or None})


def _r0003(ctx: EvaluationContext, rule: Dict[str, Any]) -> Dict[str, Any]:
    shape = str(ctx.property_input["plot"].get("shape") or "").upper()
    st = "IDEAL" if shape in AUSPICIOUS_PLOT_SHAPES else "CONDITIONAL"
    return make_verdict(rule, status=st, computed_evidence={"plot_shape": shape, "auspicious": shape in AUSPICIOUS_PLOT_SHAPES})


def _opening_has_bad_shape(op: Dict[str, Any]) -> bool:
    return str((op.get("attributes") or {}).get("shape") or "").upper() in INAUSPICIOUS_PLOT_SHAPES


def _r0004(ctx: EvaluationContext, rule: Dict[str, Any]) -> Dict[str, Any]:
    shape = str(ctx.property_input["plot"].get("shape") or "").upper()
    bad_openings = [str(op["id"]) for op in ctx.property_input.get("openings", []) if _opening_has_bad_shape(op)]
    bad = shape in INAUSPICIOUS_PLOT_SHAPES or bool(bad_openings)
    return make_verdict(rule, status="DEFECT" if bad else "ACCEPTABLE", severity="HIGH" if bad else "INFO", computed_evidence={"plot_shape": shape, "bad_shape_openings": bad_openings})


def _r0005(ctx: EvaluationContext, rule: Dict[str, Any]) -> Dict[str, Any] | None:
    surr = ctx.property_input.get("surroundings") or {}
    lm = {str(x).upper() for x in (surr.get("adjacent_landmarks") or [])}
    terr = str(surr.get("terrain_type") or "").upper()
    hits = sorted((lm & BAD_LANDFORMS) | ({terr} & BAD_LANDFORMS))
    if not surr:
        return _advisory_or_user(ctx, rule, False, computed_evidence={"landform_hits": []})
    return _advisory_or_user(ctx, rule, True, status="DEFECT" if hits else "ACCEPTABLE", severity="HIGH" if hits else "INFO", computed_evidence={"landform_hits": hits})


def _r0006(ctx: EvaluationContext, rule: Dict[str, Any]) -> Dict[str, Any]:
    tort = bool((ctx.property_input["plot"].get("site_flags") or {}).get("center_raised_tortoise", False))
    return make_verdict(rule, status="DEFECT" if tort else "ACCEPTABLE", severity="HIGH" if tort else "INFO", computed_evidence={"center_raised_tortoise": tort})


def _r0007(ctx: EvaluationContext, rule: Dict[str, Any]) -> Dict[str, Any]:
    refill = str((ctx.property_input["plot"].get("soil_attributes") or {}).get("pit_refill_status") or "").upper()
    if not refill:
        return make_verdict(rule, status="MISSING_OPTIONAL_INPUT", computed_evidence={"pit_refill_status": None})
    st = "IDEAL" if refill == "OVERFLOWS" else ("ACCEPTABLE" if refill == "JUST_FILLS" else "DEFECT")
    return make_verdict(rule, status=st, computed_evidence={"pit_refill_status": refill})


def _r0008(ctx: EvaluationContext, rule: Dict[str, Any]) -> Dict[str, Any]:
    dec = (ctx.property_input["plot"].get("soil_attributes") or {}).get("water_level_decreased_after_100_steps")
    if dec is None:
        return make_verdict(rule, status="MISSING_OPTIONAL_INPUT", computed_evidence={"water_level_decreased_after_100_steps": None})
    return make_verdict(rule, status="DEFECT" if bool(dec) else "IDEAL", computed_evidence={"water_level_decreased_after_100_steps": bool(dec)})


def _household_varna(ctx: EvaluationContext) -> str:
    return str(((ctx.property_input.get("occupants") or {}).get("household_flags") or {}).get("varna") or "").upper()


def _r0009(ctx: EvaluationContext, rule: Dict[str, Any]) -> Dict[str, Any]:
    wick = str((ctx.property_input["plot"].get("soil_attributes") or {}).get("brightest_wick") or "").upper()
    varna = _household_varna(ctx)
    if not wick or varna not in LAMP_WICK_BY_VARNA:
        return make_verdict(rule, status="MISSING_OPTIONAL_INPUT", computed_evidence={"brightest_wick": wick or None, "varna": varna or None})
    ok = wick == LAMP_WICK_BY_VARNA[varna]
    return make_verdict(rule, status="IDEAL" if ok else "CONDITIONAL", computed_evidence={"brightest_wick": wick, "expected": LAMP_WICK_BY_VARNA[varna]})


def _r0010(ctx: EvaluationContext, rule: Dict[str, Any]) -> Dict[str, Any]:
    nights = (ctx.property_input["plot"].get("soil_attributes") or {}).get("germination_nights")
    if nights is None:
        return make_verdict(rule, status="MISSING_OPTIONAL_INPUT", computed_evidence={"germination_nights": None})
    n = float(nights)
    st = "IDEAL" if n <= 3 else ("ACCEPTABLE" if n <= 5 else "DEFECT")
    return make_verdict(rule, status=st, computed_evidence={"germination_nights": n})


def _r0011(ctx: EvaluationContext, rule: Dict[str, Any]) -> Dict[str, Any] | None:
    flower = str((ctx.property_input["plot"].get("soil_attributes") or {}).get("longest_fresh_flower") or "").upper()
    varna = _household_varna(ctx)
    if not flower or varna not in FLOWER_BY_VARNA:
        return _advisory_or_user(ctx, rule, False, computed_evidence={"longest_fresh_flower": flower or None})
    ok = flower in FLOWER_BY_VARNA[varna][0]
    return _advisory_or_user(ctx, rule, True, status="IDEAL" if ok else "CONDITIONAL", computed_evidence={"longest_fresh_flower": flower, "expected": FLOWER_BY_VARNA[varna]})


def _r0012(ctx: EvaluationContext, rule: Dict[str, Any]) -> Dict[str, Any] | None:
    sand = str((ctx.property_input["plot"].get("soil_attributes") or {}).get("blown_sand_behavior") or "").upper()
    if not sand:
        return _advisory_or_user(ctx, rule, False, computed_evidence={"blown_sand_behavior": None})
    st = "IDEAL" if sand == "RISES_UP" else ("ACCEPTABLE" if sand == "FALLS_DISTANCE" else "DEFECT")
    return _advisory_or_user(ctx, rule, True, status=st, computed_evidence={"blown_sand_behavior": sand})


def _r0013(ctx: EvaluationContext, rule: Dict[str, Any]) -> Dict[str, Any]:
    slope = str(ctx.property_input["plot"].get("slope_direction") or "").upper()
    if not slope:
        return make_verdict(rule, status="MISSING_OPTIONAL_INPUT", computed_evidence={"slope_direction": None})
    if slope in SLOPE_IDEAL_DIRS:
        return make_verdict(rule, status="IDEAL", severity="INFO", computed_evidence={"slope_direction": slope})
    if slope in SLOPE_DEFECT_DIRS:
        return make_verdict(rule, status="DEFECT", severity="HIGH", computed_evidence={"slope_direction": slope, "conflict": "CONFLICT-022"})
    return make_verdict(rule, status="CONDITIONAL", computed_evidence={"slope_direction": slope})


def _r0014(ctx: EvaluationContext, rule: Dict[str, Any]) -> Dict[str, Any]:
    pw = (ctx.property_input.get("surroundings") or {}).get("pathway_attributes") or {}
    alley_w = pw.get("alleyway_width")
    room_w = pw.get("room_width")
    if alley_w is None or not room_w:
        return make_verdict(rule, status="MISSING_OPTIONAL_INPUT", computed_evidence={"alleyway_width": alley_w, "pathway_type": pw.get("type")})
    expected = float(room_w) / 3.0
    ok = abs(float(alley_w) - expected) <= 0.15 * expected
    return make_verdict(rule, status="IDEAL" if ok else "CONDITIONAL", computed_evidence={"alleyway_width": alley_w, "expected_one_third": round(expected, 4), "pathway_type": pw.get("type")})


def _r0017(ctx: EvaluationContext, rule: Dict[str, Any]) -> Dict[str, Any]:
    sb = ctx.property_input["plot"].get("setbacks") or {}
    vac = sb.get("town_vacant_area")
    built = sb.get("town_constructed_area")
    if vac is None or not built:
        return make_verdict(rule, status="MISSING_OPTIONAL_INPUT", computed_evidence={"town_vacant_area": vac})
    ok = float(vac) >= 2.0 * float(built)
    return make_verdict(rule, status="IDEAL" if ok else "CONDITIONAL", computed_evidence={"vacant_area": vac, "constructed_area": built, "ratio": round(float(vac) / float(built), 4)})


def _collect_vedh_flaws(ctx: EvaluationContext, vp: Dict[str, Any]) -> list[str]:
    flaws = {str(x).upper() for x in (vp.get("flaws_16") or [])} & VEDH_16_FLAWS
    if not ctx.property_input.get("openings"):
        flaws.add("ANDHAK")
    return sorted(flaws)


def _r0018(ctx: EvaluationContext, rule: Dict[str, Any]) -> Dict[str, Any] | None:
    vp = ctx.property_input["plot"].get("vedh_profile") or {}
    flaws = _collect_vedh_flaws(ctx, vp)
    if not vp and ctx.property_input.get("openings"):
        return _advisory_or_user(ctx, rule, False, computed_evidence={"flaws_found": []})
    return _advisory_or_user(ctx, rule, True, status="DEFECT" if flaws else "ACCEPTABLE", severity="HIGH" if flaws else "INFO", computed_evidence={"flaws_found": flaws})


def _brahm_vedh_hits(vp: Dict[str, Any]) -> list[str]:
    raw = {str(x).upper() for x in (vp.get("brahm_vedh_flags") or [])}
    return sorted((raw & BRAHM_VEDH_KEYS) | _upper_flag_hits(vp, BRAHM_VEDH_KEYS))


def _r0019(ctx: EvaluationContext, rule: Dict[str, Any]) -> Dict[str, Any] | None:
    vp = ctx.property_input["plot"].get("vedh_profile") or {}
    if not vp:
        return _advisory_or_user(ctx, rule, False, computed_evidence={"brahm_vedh_hits": []})
    hits = _brahm_vedh_hits(vp)
    return _advisory_or_user(ctx, rule, True, status="DEFECT" if hits else "ACCEPTABLE", severity="HIGH" if hits else "INFO", computed_evidence={"brahm_vedh_hits": hits})


def _is_sanghat_vedh(shared: bool, adj_ratio: Any) -> bool:
    return shared and adj_ratio is not None and abs(float(adj_ratio) - 0.5) <= 0.1


def _r0020(ctx: EvaluationContext, rule: Dict[str, Any]) -> Dict[str, Any]:
    vp = ctx.property_input["plot"].get("vedh_profile") or {}
    lp = ctx.property_input["plot"].get("level_profile") or {}
    ne_high = bool(vp.get("uchavedh") or lp.get("elevated_side") == "NE")
    shared = bool(vp.get("common_wall_shared", False))
    sanghat = _is_sanghat_vedh(shared, vp.get("adjacent_height_ratio"))
    dant = bool(vp.get("dant_vedh", False))
    bad = any((ne_high, sanghat, shared, dant))
    ev = {"uchavedh": ne_high, "sanghat_vedh": sanghat, "common_wall_shared": shared, "dant_vedh": dant}
    return make_verdict(rule, status="DEFECT" if bad else "ACCEPTABLE", severity="CRITICAL" if bad else "INFO", computed_evidence=ev)


def _extract_dand_map(vp: Dict[str, Any]) -> Dict[str, Any] | None:
    dmap = vp.get("defect_distances_dand")
    if isinstance(dmap, dict) and dmap:
        return dmap
    d, side = vp.get("dist_dand"), str(vp.get("defect_direction") or "").upper()
    return {side: d} if (d is not None and side in DAND_SAFE_BUFFERS) else None


def _r0021(ctx: EvaluationContext, rule: Dict[str, Any]) -> Dict[str, Any]:
    dmap = _extract_dand_map(ctx.property_input["plot"].get("vedh_profile") or {})
    if dmap is None:
        return make_verdict(rule, status="MISSING_OPTIONAL_INPUT", computed_evidence={"defect_distances_dand": None})
    violations = {
        k: v for k, v in dmap.items()
        if str(k).upper() in DAND_SAFE_BUFFERS and float(v) <= DAND_SAFE_BUFFERS[str(k).upper()]
    }
    return make_verdict(rule, status="DEFECT" if violations else "ACCEPTABLE", severity="HIGH" if violations else "INFO", computed_evidence={"distances_dand": dmap, "violations": violations})


def _is_sw_elevated(ctx: EvaluationContext, lp: Dict[str, Any]) -> bool:
    slope = str(ctx.property_input["plot"].get("slope_direction") or "").upper()
    return bool(lp.get("sw_rooms_raised") or lp.get("elevated_side") == "SW" or slope == "NE")


def _r0024(ctx: EvaluationContext, rule: Dict[str, Any]) -> Dict[str, Any]:
    lp = ctx.property_input["plot"].get("level_profile") or {}
    reused = bool((ctx.property_input["plot"].get("timber_profile") or {}).get("reused_old_house_wood", False))
    sw_high = _is_sw_elevated(ctx, lp)
    if reused:
        return make_verdict(rule, status="DEFECT", severity="HIGH", computed_evidence={"reused_old_house_wood": True, "sw_elevated": sw_high})
    return make_verdict(rule, status="IDEAL" if sw_high else "CONDITIONAL", severity="INFO" if sw_high else "LOW", computed_evidence={"reused_old_house_wood": False, "sw_elevated": sw_high})


PLOT_SOIL_HANDLERS: Dict[str, RuleHandler] = {
    "RULE-BK06-0001": _r0001, "RULE-BK06-0002": _r0002, "RULE-BK06-0003": _r0003,
    "RULE-BK06-0004": _r0004, "RULE-BK06-0005": _r0005, "RULE-BK06-0006": _r0006,
    "RULE-BK06-0007": _r0007, "RULE-BK06-0008": _r0008, "RULE-BK06-0009": _r0009,
    "RULE-BK06-0010": _r0010, "RULE-BK06-0011": _r0011, "RULE-BK06-0012": _r0012,
    "RULE-BK06-0013": _r0013, "RULE-BK06-0014": _r0014, "RULE-BK06-0017": _r0017,
    "RULE-BK06-0018": _r0018, "RULE-BK06-0019": _r0019, "RULE-BK06-0020": _r0020,
    "RULE-BK06-0021": _r0021, "RULE-BK06-0024": _r0024,
}
