"""BK-01 domain evaluators: PROPORTION_AYADI (28), REMEDY (8) = 36 rules (ADR-002/003)."""

from __future__ import annotations

from typing import Any, Dict

from ...ayadi.units import manasara_sub_angula_ladder, resolve_hasta_spec
from .helpers import BK01Context, BK01Handler, norm_set, norm_upper
from .tables_bk01 import AGNI_APPEASEMENT_ITEMS, GRAFTING_SCHEDULE, PATHWAY_TYPES, SANKHU_SPECS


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


def _r0081(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    sb, l_v, w_v = c.plot.get("setbacks") or {}, c.plot.get("length"), c.plot.get("width")
    if not (l_v and w_v and "setback_length_axis" in sb and "setback_breadth_axis" in sb):
        return c.missing_opt(rule, "plot.setbacks.setback_{length,breadth}_axis")
    ok = float(sb["setback_length_axis"]) >= float(l_v) / 9.0 and float(sb["setback_breadth_axis"]) >= float(w_v) / 9.0
    return c.emit(rule, "IDEAL" if ok else "DEFECT", severity="INFO" if ok else "HIGH", evidence={"req_l": round(float(l_v) / 9.0, 3), "req_b": round(float(w_v) / 9.0, 3)})


def _r0101(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    md = c.main_doors()
    if not md or not md[0].get("height") or not md[0].get("width"):
        return c.missing_opt(rule, "main_door.height/width")
    ratio = float(md[0]["height"]) / float(md[0]["width"])
    auth = norm_upper(c.config.get("door_ratio_authority", "RATIO_2_TO_1"))
    ok = (ratio >= 2.0) if auth == "RATIO_2_TO_1" else (abs(ratio - 3.0) <= 0.05)
    return c.emit(rule, "IDEAL" if ok else "DEFECT", severity="INFO" if ok else "MEDIUM", evidence={"height_to_width": round(ratio, 3), "door_ratio_authority": auth})


def _r0154(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    wins = c.windows()
    if not wins:
        return c.missing_opt(rule, "openings[kind=WINDOW]")
    cnt = len(wins)
    an_ae = sum(float(w.get("width", 0)) * float(w.get("height", 0)) for w in wins if norm_upper(w.get("wall_side")) in ("N", "E"))
    as_aw = sum(float(w.get("width", 0)) * float(w.get("height", 0)) for w in wins if norm_upper(w.get("wall_side")) in ("S", "W"))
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


def _r0182(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    pa = c.surr.get("pathway_attributes") or {}
    lrs = c.rooms("LIVING_ROOM")
    if not pa or not lrs:
        return c.missing_opt(rule, "surroundings.pathway_attributes + living_room.dimensions")
    hb = (lrs[0].get("dimensions") or {}).get("breadth")
    pb = pa.get("breadth")
    if hb is None or pb is None:
        return c.missing_opt(rule, "pathway.breadth / hall.breadth")
    ok = norm_upper(pa.get("type")) in PATHWAY_TYPES and abs(float(pb) - float(hb) / 3.0) <= 0.05 * (float(hb) / 3.0)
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


def _r0006(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any] | None:
    hits = [str(r["item_name"]) for r in c.applied_remedies if any(k in norm_upper(r["item_name"]) for k in ("PYRAMID", "MIRROR", "YANTRA"))]
    return c.advisory(rule, bool(hits), "CONDITIONAL", {"optional_non_integral_aids": hits})


def _r0021(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    elev = norm_upper((c.plot.get("level_profile") or {}).get("elevated_side"))
    purch = (c.plot.get("site_flags") or {}).get("already_purchased")
    if not elev:
        return c.missing_opt(rule, "plot.level_profile.elevated_side")
    hit = elev in ("N", "E", "NE") and purch is True
    return c.emit(rule, "REMEDY" if hit else "NOT_APPLICABLE", severity="MEDIUM" if hit else "INFO", evidence={"elevated_side": elev, "already_purchased": purch})


def _r0041(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any] | None:
    roads, sf = c.plot.get("roads") or {}, c.plot.get("site_flags") or {}
    hit = roads.get("is_corner_plot") is True and norm_upper(roads.get("corner_direction")) in ("SE", "NW", "SW") and sf.get("already_occupied") is True
    return c.advisory(rule, bool(roads.get("is_corner_plot")), "REMEDY" if hit else "NOT_APPLICABLE", {"corner_direction": roads.get("corner_direction"), "occupied": sf.get("already_occupied")})


def _r0048(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    sf = c.plot.get("site_flags") or {}
    if "plot_deity_offerings_completed" not in sf:
        return c.missing_opt(rule, "plot.site_flags.plot_deity_offerings_completed")
    ok = sf["plot_deity_offerings_completed"] is True
    return c.emit(rule, "ACCEPTABLE" if ok else "DEFECT", severity="INFO" if ok else "LOW", evidence={"plot_deity_offerings_completed": ok})


def _r0141(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    items = [norm_upper((r.get("attributes") or {}).get("se_corner_appeasement_item")) for r in c.all_rooms if (r.get("attributes") or {}).get("se_corner_appeasement_item")]
    if not items:
        return c.missing_opt(rule, "rooms[].attributes.se_corner_appeasement_item")
    ok = all(i in AGNI_APPEASEMENT_ITEMS for i in items)
    return c.emit(rule, "IDEAL" if ok else "CONDITIONAL", severity="INFO", evidence={"items": items})


def _sw_balcony_mitigated(bals: list[Dict[str, Any]], c: BK01Context) -> bool:
    sw_items = [b for b in bals if c.fix_dir8(b) == "SW"]
    return all((b.get("attributes") or {}).get("sw_has_grills_and_curtains") is True for b in sw_items)


def _r0156(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    bals = c.fixtures("BALCONY")
    if not bals:
        return c.missing_opt(rule, "fixtures[BALCONY]")
    zones = {z for b in bals if (z := c.fix_dir8(b))}
    if zones.issubset({"N", "E"}):
        return c.emit(rule, "IDEAL", severity="INFO", evidence={"zones": sorted(zones)})
    if "SW" in zones:
        mit = _sw_balcony_mitigated(bals, c)
        return c.emit(rule, "CONDITIONAL" if mit else "DEFECT", severity="INFO" if mit else "HIGH", evidence={"zones": sorted(zones), "sw_mitigated": mit})
    return c.emit(rule, "DEFECT", severity="MEDIUM", evidence={"zones": sorted(zones)})


def _r0165(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    tl = c.surr.get("trees_and_landscaping") or {}
    st_key, sea = norm_upper(tl.get("plant_branch_stage")), norm_upper(tl.get("grafting_season"))
    if not st_key or not sea:
        return c.missing_opt(rule, "trees_and_landscaping.plant_branch_stage/grafting_season")
    ok = GRAFTING_SCHEDULE.get(st_key) == sea
    return c.emit(rule, "IDEAL" if ok else "CONDITIONAL", severity="INFO", evidence={"stage": st_key, "season": sea})


def _r0166(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    tl = c.surr.get("trees_and_landscaping") or {}
    if "tree_causes_vedha_to_main_door" not in tl and "trees_in_ne_count" not in tl:
        return c.missing_opt(rule, "trees_and_landscaping.tree_causes_vedha_to_main_door")
    need = tl.get("tree_causes_vedha_to_main_door") is True or int(tl.get("trees_in_ne_count", 0)) in (1, 2)
    return c.emit(rule, "REMEDY" if need else "NOT_APPLICABLE", severity="MEDIUM" if need else "INFO", evidence=dict(tl))


AYADI_REMEDY_HANDLERS: Dict[str, BK01Handler] = {
    "RULE-BK01-0003": _r0003, "RULE-BK01-0006": _r0006, "RULE-BK01-0016": _r0016,
    "RULE-BK01-0021": _r0021, "RULE-BK01-0041": _r0041, "RULE-BK01-0044": _r0044,
    "RULE-BK01-0048": _r0048, "RULE-BK01-0049": _r0049, "RULE-BK01-0050": _r0050,
    "RULE-BK01-0051": _r0051,
    "RULE-BK01-0052": _ayadi_field_rule("aya", "aya_status"),
    "RULE-BK01-0053": _ayadi_field_rule("vyaya", "vyaya_status"),
    "RULE-BK01-0054": _ayadi_field_rule("aya_vs_vyaya_status", "aya_vs_vyaya_status"),
    "RULE-BK01-0055": _ayadi_field_rule("rksa", "rksa_status", advisory_oq=("OQ-018",)),
    "RULE-BK01-0056": _ayadi_field_rule("yoni", "yoni_status"),
    "RULE-BK01-0057": _r0057,
    "RULE-BK01-0059": _ayadi_field_rule("vara", "vara_status", advisory_oq=("OQ-021",)),
    "RULE-BK01-0060": _ayadi_field_rule("tithi", "tithi_status", advisory_oq=("OQ-022",)),
    "RULE-BK01-0061": _r0061, "RULE-BK01-0062": _r0062, "RULE-BK01-0063": _r0063,
    "RULE-BK01-0081": _r0081, "RULE-BK01-0101": _r0101, "RULE-BK01-0141": _r0141,
    "RULE-BK01-0154": _r0154, "RULE-BK01-0156": _r0156, "RULE-BK01-0158": _r0158,
    "RULE-BK01-0160": _r0160, "RULE-BK01-0165": _r0165, "RULE-BK01-0166": _r0166,
    "RULE-BK01-0167": _r0167, "RULE-BK01-0168": _r0168, "RULE-BK01-0169": _r0169,
    "RULE-BK01-0181": _r0181, "RULE-BK01-0182": _r0182, "RULE-BK01-0187": _r0187,
}
