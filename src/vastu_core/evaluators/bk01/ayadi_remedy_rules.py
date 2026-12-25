"""BK-01 domain evaluators: PROPORTION_AYADI (28), REMEDY (8) = 36 rules (ADR-002/003)."""

from __future__ import annotations

from typing import Any, Dict

from ...ayadi.units import manasara_sub_angula_ladder, resolve_hasta_spec
from .helpers import BK01Context, BK01Handler, norm_upper
from .remedy_rules import REMEDY_HANDLERS
from .tables_bk01 import PATHWAY_TYPES, SANKHU_SPECS


def _ayadi_field_rule(key: str, status_key: str, *, advisory_oq: tuple[str, ...] = ()) -> BK01Handler:
    def _fn(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any] | None:
        if not c.ayadi:
            return c.missing_opt(rule, "plot.length + plot.width")
        val = c.ayadi.get(key)
        st = str(c.ayadi.get(status_key, "CONDITIONAL"))
        ev = {
            key: val, "status": st, "hasta_standard": c.ayadi["hasta_standard"],
            "hasta_cm": c.ayadi["hasta_cm"], "length_hasta_int": c.ayadi["length_hasta_int"],
            "breadth_hasta_int": c.ayadi["breadth_hasta_int"],
        }
        if key in ("vara", "tithi"):
            ev["c_parameter_used"] = c.ayadi["c_parameter_used"]
            ev["c_value_used"] = c.ayadi["c_value_used"]
            ev["c_citation"] = c.ayadi["c_citation"]
        if advisory_oq:
            if val is None:
                return c.advisory(rule, False, "MISSING_OPTIONAL_INPUT", ev, oq_ids=advisory_oq)
            return c.advisory(rule, True, st, ev, severity=rule["evaluation"]["severity"] if st == "DEFECT" else "INFO", oq_ids=advisory_oq)
        if st == "MISSING_OPTIONAL_INPUT":
            return c.emit(rule, "MISSING_OPTIONAL_INPUT", severity="INFO", evidence=ev)
        return c.emit(rule, st, severity=rule["evaluation"]["severity"] if st == "DEFECT" else "INFO", evidence=ev)
    return _fn


def _r0003(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any] | None:
    hs = resolve_hasta_spec(c.config)
    return c.advisory(rule, True, "FORMULA", {"angula_per_hasta": 24, "hasta_standard": hs["hasta_standard"], "hasta_cm": hs["hasta_cm"]}, oq_ids=("OQ-013",))


def _r0016(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    l_v, w_v = c.plot.get("length"), c.plot.get("width")
    if not l_v or not w_v:
        return c.missing_opt(rule, "plot.length/width")
    ratio = max(float(l_v), float(w_v)) / min(float(l_v), float(w_v))
    st = "IDEAL" if ratio <= 1.25 else ("ACCEPTABLE" if ratio <= 2.0 else "DEFECT")
    return c.emit(rule, st, severity="MEDIUM" if st == "DEFECT" else "INFO", evidence={"aspect_ratio": round(ratio, 4)})


def _r0044(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    sk = c.prop.get("orientation", {}).get("sankhu_attributes") or {}
    stype = norm_upper(sk.get("sankhu_type"))
    if stype not in SANKHU_SPECS:
        return c.missing_opt(rule, "orientation.sankhu_attributes.sankhu_type")
    h, b, top = SANKHU_SPECS[stype]
    return c.emit(rule, "FORMULA", severity="INFO", evidence={"sankhu_type": stype, "height_angula": h, "base_angula": b, "top_angula": top, "base_square_inches": 36.0})


def _r0049(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    hs = resolve_hasta_spec(c.config)
    return c.emit(rule, "FORMULA", severity="INFO", evidence={"building_unit": "HASTA", "idol_unit": "ANGULA", "hasta_cm": hs["hasta_cm"]})


def _r0050(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    return c.emit(rule, "FORMULA", severity="INFO", evidence=manasara_sub_angula_ladder())


def _r0051(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any] | None:
    hs = resolve_hasta_spec(c.config)
    return c.advisory(rule, True, "CONDITIONAL", hs, oq_ids=("OQ-013",))


def _r0057(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    if not c.ayadi:
        return c.missing_opt(rule, "plot.length + plot.width")
    return c.emit(rule, "FORMULA", severity="INFO", evidence={"ayadi_variant": c.ayadi["ayadi_variant"], "yoni_brihat_samhita": c.ayadi["yoni_brihat_samhita"], "yoni_manasara": c.ayadi["yoni_manasara"]})


def _r0061(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    target = norm_upper(c.config.get("ayadi_target_entity", "BUILDING"))
    unit = norm_upper(c.plot.get("unit", "FEET"))
    ok = target == "BUILDING"
    return c.emit(rule, "FORMULA" if ok else "CONDITIONAL", severity="INFO" if ok else "HIGH", evidence={"ayadi_target_entity": target, "input_unit": unit, "length_hasta": c.ayadi["length_hasta"] if c.ayadi else None})


def _r0062(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    if not c.ayadi:
        return c.missing_opt(rule, "plot.length + plot.width")
    return c.emit(rule, "FORMULA", severity="INFO", evidence={"vayas_years": c.ayadi["vayas"], "hasta_standard": c.ayadi["hasta_standard"]})


def _r0063(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    if not c.ayadi:
        return c.missing_opt(rule, "plot.length + plot.width")
    ok = bool(c.ayadi["core_pass"])
    return c.emit(rule, "ACCEPTABLE" if ok else "DEFECT", severity="INFO" if ok else "HIGH", evidence={"core_pass": ok, "aya_status": c.ayadi["aya_status"], "vyaya_status": c.ayadi["vyaya_status"], "aya_vs_vyaya": c.ayadi["aya_vs_vyaya_status"], "yoni_status": c.ayadi["yoni_status"], "rksa_status": c.ayadi["rksa_status"]})


def _has_setback_dims(sb: Dict[str, Any], l_v: Any, w_v: Any) -> bool:
    return bool(l_v and w_v and "setback_length_axis" in sb and "setback_breadth_axis" in sb)


def _r0081(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    sb, l_v, w_v = c.plot.get("setbacks") or {}, c.plot.get("length"), c.plot.get("width")
    if not _has_setback_dims(sb, l_v, w_v):
        return c.missing_opt(rule, "plot.setbacks.setback_{length,breadth}_axis")
    req_l, req_b = float(l_v) / 9.0, float(w_v) / 9.0
    ok = float(sb["setback_length_axis"]) >= req_l and float(sb["setback_breadth_axis"]) >= req_b
    return c.emit(rule, "IDEAL" if ok else "DEFECT", severity="INFO" if ok else "HIGH", evidence={"req_l": round(req_l, 3), "req_b": round(req_b, 3)})


def _r0101(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    md = c.main_doors()
    if not md or not md[0].get("height") or not md[0].get("width"):
        return c.missing_opt(rule, "main_door.height/width")
    ratio = float(md[0]["height"]) / float(md[0]["width"])
    auth = norm_upper(c.config.get("door_ratio_authority", "RATIO_2_TO_1"))
    ok = (ratio >= 2.0) if auth == "RATIO_2_TO_1" else (abs(ratio - 3.0) <= 0.05)
    return c.emit(rule, "IDEAL" if ok else "DEFECT", severity="INFO" if ok else "MEDIUM", evidence={"height_to_width": round(ratio, 3), "door_ratio_authority": auth})


def _window_area_by_sides(wins: list[Dict[str, Any]], sides: tuple[str, ...]) -> float:
    return sum(
        float(w.get("width", 0)) * float(w.get("height", 0))
        for w in wins if norm_upper(w.get("wall_side")) in sides
    )


def _r0154(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    wins = c.windows()
    if not wins:
        return c.missing_opt(rule, "openings[kind=WINDOW]")
    cnt = len(wins)
    an_ae = _window_area_by_sides(wins, ("N", "E"))
    as_aw = _window_area_by_sides(wins, ("S", "W"))
    ok = (cnt % 2 == 0 and cnt % 10 != 0) and (an_ae > as_aw)
    return c.emit(rule, "IDEAL" if ok else "DEFECT", severity="INFO" if ok else "HIGH", evidence={"window_count": cnt, "area_n_e": round(an_ae, 3), "area_s_w": round(as_aw, 3)})


def _r0158(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    hs = (c.plot.get("level_profile") or {}).get("floor_heights_bottom_to_top")
    if not isinstance(hs, list) or len(hs) < 2:
        return c.missing_opt(rule, "plot.level_profile.floor_heights_bottom_to_top")
    ok = all(float(hs[i + 1]) < float(hs[i]) for i in range(len(hs) - 1))
    return c.emit(rule, "IDEAL" if ok else "CONDITIONAL", severity="INFO", evidence={"floor_heights": hs})


def _r0160(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    hs = (c.plot.get("level_profile") or {}).get("floor_heights_bottom_to_top")
    if not isinstance(hs, list) or len(hs) < 1:
        return c.missing_opt(rule, "plot.level_profile.floor_heights_bottom_to_top")
    h0 = float(hs[0])
    mode = norm_upper(c.config.get("storey_height_formula", "VEENA_SERIES"))
    exp = [h0]
    for k in range(1, max(3, len(hs))):
        factor = ((4.0 + k) / (5.0 + k)) if mode == "VEENA_SERIES" else (11.0 / 12.0)
        exp.append(round(exp[-1] * factor, 4))
    return c.emit(rule, "FORMULA", severity="INFO", evidence={"storey_height_formula": mode, "recommended_heights": exp})


def _r0167(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    l_v, w_v = c.plot.get("length"), c.plot.get("width")
    if not l_v or not w_v:
        return c.missing_opt(rule, "plot.length/width")
    ratio = max(float(l_v), float(w_v)) / min(float(l_v), float(w_v))
    st = "IDEAL" if (abs(ratio - 1.0) <= 0.01 or abs(ratio - 1.25) <= 0.01) else ("ACCEPTABLE" if ratio <= 2.0 else "DEFECT")
    return c.emit(rule, st, severity="MEDIUM" if st == "DEFECT" else "INFO", evidence={"ratio": round(ratio, 4)})


def _r0168(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    h, w = c.plot.get("height"), c.plot.get("width")
    if not h or not w:
        return c.missing_opt(rule, "plot.height/width")
    ok = abs(float(h) - float(w)) <= 0.01 * float(w)
    return c.emit(rule, "IDEAL" if ok else "CONDITIONAL", severity="INFO", evidence={"height": h, "width": w})


def _r0169(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    sc = norm_upper(c.prop["property"].get("scale_class"))
    cs = norm_upper(c.prop["property"].get("construction_status"))
    if not sc and not cs:
        return c.missing_opt(rule, "property.scale_class/construction_status")
    req = sc in ("LARGE", "VERY_BIG", "MANSION", "LARGE_BUNGALOW", "PUBLIC_BUILDING")
    return c.emit(rule, "CONDITIONAL", severity="INFO", evidence={"ayadi_required": req, "scale_class": sc, "construction_status": cs})


def _r0181(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    env, w = c.plot.get("building_envelope") or {}, c.plot.get("width")
    mat = norm_upper(env.get("wall_material"))
    if not mat or not w:
        return c.missing_opt(rule, "plot.building_envelope.wall_material + plot.width")
    if mat == "WOOD":
        return c.emit(rule, "ACCEPTABLE", severity="INFO", evidence={"wall_material": "WOOD"})
    wt = env.get("wall_thickness", c.plot.get("thickness"))
    if wt is None:
        return c.missing_opt(rule, "wall_thickness")
    target = float(w) / 16.0
    ok = abs(float(wt) - target) <= 0.05 * target
    return c.emit(rule, "IDEAL" if ok else "CONDITIONAL", severity="INFO", evidence={"wall_thickness": wt, "expected_1_16": round(target, 4)})


def _pathway_ok(pa: Dict[str, Any], pb: Any, hb: Any) -> bool:
    third = float(hb) / 3.0
    return norm_upper(pa.get("type")) in PATHWAY_TYPES and abs(float(pb) - third) <= 0.05 * third


def _r0182(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    pa, lrs = c.surr.get("pathway_attributes") or {}, c.rooms("LIVING_ROOM")
    if not pa or not lrs:
        return c.missing_opt(rule, "surroundings.pathway_attributes + living_room.dimensions")
    hb, pb = (lrs[0].get("dimensions") or {}).get("breadth"), pa.get("breadth")
    if hb is None or pb is None:
        return c.missing_opt(rule, "pathway.breadth / hall.breadth")
    ok = _pathway_ok(pa, pb, hb)
    return c.emit(rule, "IDEAL" if ok else "CONDITIONAL", severity="INFO", evidence={"type": pa.get("type"), "breadth": pb, "hall_breadth": hb})


def _r0187(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    cots = c.fixtures("COT", "BED")
    if not cots:
        return c.missing_opt(rule, "fixtures[COT/BED]")
    at = cots[0].get("attributes") or {}
    if "width" not in at or "length" not in at:
        return c.missing_opt(rule, "cot.attributes.{width,length}")
    ratio = float(at["width"]) / float(at["length"])
    leg = float(at.get("leg_height_inches", 0))
    ok = abs(ratio - 0.6) <= 0.02 and 18.0 < leg < 27.0 and at.get("legs_straight", True) is True
    return c.emit(rule, "IDEAL" if ok else "CONDITIONAL", severity="INFO", evidence={"ratio": round(ratio, 3), "leg_height_inches": leg})


AYADI_REMEDY_HANDLERS: Dict[str, BK01Handler] = {
    **REMEDY_HANDLERS,
    "RULE-BK01-0003": _r0003, "RULE-BK01-0016": _r0016, "RULE-BK01-0044": _r0044,
    "RULE-BK01-0049": _r0049, "RULE-BK01-0050": _r0050, "RULE-BK01-0051": _r0051,
    "RULE-BK01-0052": _ayadi_field_rule("aya", "aya_status"),
    "RULE-BK01-0053": _ayadi_field_rule("vyaya", "vyaya_status"),
    "RULE-BK01-0054": _ayadi_field_rule("aya_vs_vyaya_status", "aya_vs_vyaya_status"),
    "RULE-BK01-0055": _ayadi_field_rule("rksa", "rksa_status", advisory_oq=("OQ-018",)),
    "RULE-BK01-0056": _ayadi_field_rule("yoni", "yoni_status"),
    "RULE-BK01-0057": _r0057,
    "RULE-BK01-0059": _ayadi_field_rule("vara", "vara_status", advisory_oq=("OQ-021",)),
    "RULE-BK01-0060": _ayadi_field_rule("tithi", "tithi_status", advisory_oq=("OQ-022",)),
    "RULE-BK01-0061": _r0061, "RULE-BK01-0062": _r0062, "RULE-BK01-0063": _r0063,
    "RULE-BK01-0081": _r0081, "RULE-BK01-0101": _r0101, "RULE-BK01-0154": _r0154,
    "RULE-BK01-0158": _r0158, "RULE-BK01-0160": _r0160, "RULE-BK01-0167": _r0167,
    "RULE-BK01-0168": _r0168, "RULE-BK01-0169": _r0169, "RULE-BK01-0181": _r0181,
    "RULE-BK01-0182": _r0182, "RULE-BK01-0187": _r0187,
}
