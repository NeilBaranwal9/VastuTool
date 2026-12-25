"""BK-01 domain evaluators: PLOT (22), SLOPE_LEVEL (9), SURROUNDINGS (15) = 46 rules."""

from __future__ import annotations

from typing import Any, Dict

from .helpers import BK01Context, BK01Handler, norm_set, norm_upper


def _corner_cut_rule(corner: str) -> BK01Handler:
    def _fn(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
        cuts = norm_set(c.plot.get("cuts"))
        hit = corner in cuts
        return c.emit(
            rule,
            "DEFECT" if hit else "ACCEPTABLE",
            severity=rule["evaluation"]["severity"] if hit else "INFO",
            evidence={"corner": corner, "present_cuts": sorted(cuts), "cut_detected": hit},
        )
    return _fn


def _r0009(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    shape = norm_upper(c.plot.get("shape"))
    if not shape:
        return c.missing_opt(rule, "plot.shape")
    ok = shape in ("SQUARE", "RECTANGLE")
    return c.emit(rule, "IDEAL" if ok else "DEFECT", severity="INFO" if ok else "HIGH", evidence={"shape": shape})


def _r0022(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    shape = norm_upper(c.plot.get("shape"))
    if not shape:
        return c.missing_opt(rule, "plot.shape")
    bad = shape in ("TRIANGLE", "CIRCLE", "OVAL", "IRREGULAR")
    return c.emit(rule, "DEFECT" if bad else "ACCEPTABLE", severity="HIGH" if bad else "INFO", evidence={"shape": shape})


def _r0024(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any] | None:
    exts = norm_set(c.plot.get("extensions"))
    if not exts:
        return c.advisory(rule, False, "CONDITIONAL", {"extensions": []})
    st = "IDEAL" if exts == {"NE"} else ("CONDITIONAL" if (exts & {"SE", "SW", "NW"}) else "ACCEPTABLE")
    return c.advisory(rule, True, st, {"extensions": sorted(exts)})


def _r0026(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    exp = norm_upper((c.plot.get("roads") or {}).get("expansion_direction"))
    if not exp:
        return c.missing_opt(rule, "plot.roads.expansion_direction")
    st = "IDEAL" if exp in ("N", "E", "NE") else ("DEFECT" if exp in ("S", "W", "SW", "SE", "NW") else "CONDITIONAL")
    return c.emit(rule, st, severity="HIGH" if st == "DEFECT" else "INFO", evidence={"expansion_direction": exp})


def _r0027(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any] | None:
    soil = c.plot.get("soil_attributes") or {}
    has = any(k in soil for k in ("soil_texture", "soil_smell_and_taste", "soil_hollow_underneath"))
    ok = (
        norm_upper(soil.get("soil_texture")) == "SOFT"
        and norm_upper(soil.get("soil_smell_and_taste")) == "SWEET"
        and soil.get("soil_hollow_underneath") is False
    )
    return c.advisory(rule, has, "IDEAL" if ok else "DEFECT", dict(soil))


def _r0028(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    refill = norm_upper((c.plot.get("soil_attributes") or {}).get("soil_pit_refill_status"))
    if not refill:
        return c.missing_opt(rule, "plot.soil_attributes.soil_pit_refill_status")
    st = {"OVERFLOWS": "IDEAL", "JUST_FILLS": "ACCEPTABLE", "INSUFFICIENT": "DEFECT"}.get(refill, "CONDITIONAL")
    return c.emit(rule, st, severity="HIGH" if st == "DEFECT" else "INFO", evidence={"soil_pit_refill_status": refill})


def _r0040(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    roads = c.plot.get("roads") or {}
    if not roads.get("is_corner_plot"):
        return c.missing_opt(rule, "plot.roads.is_corner_plot")
    cd = norm_upper(roads.get("corner_direction"))
    st = "IDEAL" if cd == "NE" else ("DEFECT" if cd in ("SE", "NW", "SW") else "CONDITIONAL")
    return c.emit(rule, st, severity="HIGH" if st == "DEFECT" else "INFO", evidence={"corner_direction": cd})


def _r0042(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    soil = c.plot.get("soil_attributes") or {}
    if "site_ploughed_and_levelled" not in soil and "debris_cleared" not in soil:
        return c.missing_opt(rule, "plot.soil_attributes.site_ploughed_and_levelled")
    ok = soil.get("site_ploughed_and_levelled") is True and soil.get("debris_cleared") is True
    return c.emit(rule, "ACCEPTABLE" if ok else "DEFECT", severity="INFO" if ok else "MEDIUM", evidence=dict(soil))


def _r0069(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    seq = [norm_upper(x) for x in ((c.plot.get("site_flags") or {}).get("digging_sequence") or [])]
    if not seq:
        return c.missing_opt(rule, "plot.site_flags.digging_sequence")
    ok = seq == ["NE", "NW", "SE", "SW"]
    return c.emit(rule, "IDEAL" if ok else "DEFECT", severity="INFO" if ok else "HIGH", evidence={"digging_sequence": seq})


def _r0070(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    seq = [norm_upper(x) for x in ((c.plot.get("site_flags") or {}).get("foundation_laying_sequence") or [])]
    if not seq:
        return c.missing_opt(rule, "plot.site_flags.foundation_laying_sequence")
    ok = seq == ["SW", "SE", "NW", "NE"]
    return c.emit(rule, "IDEAL" if ok else "DEFECT", severity="INFO" if ok else "HIGH", evidence={"foundation_laying_sequence": seq})


def _r0077(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    cw = c.plot.get("compound_wall") or {}
    if "sides_enclosed_count" not in cw and "peg_sequence" not in cw:
        return c.missing_opt(rule, "plot.compound_wall.peg_sequence")
    seq = [norm_upper(x) for x in (cw.get("peg_sequence") or [])]
    ok = cw.get("sides_enclosed_count") == 4 and seq == ["NE", "NW", "SE", "SW"]
    return c.emit(rule, "IDEAL" if ok else "DEFECT", severity="INFO" if ok else "MEDIUM", evidence={"sides": cw.get("sides_enclosed_count"), "peg_sequence": seq})


def _r0079(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    cw = c.plot.get("compound_wall") or {}
    keys = ("height_n", "height_e", "height_s", "height_w", "thickness_n", "thickness_e", "thickness_s", "thickness_w")
    if not all(k in cw for k in keys):
        return c.missing_opt(rule, "plot.compound_wall.height_*/thickness_*")
    ok = (
        min(float(cw["height_s"]), float(cw["height_w"])) > max(float(cw["height_n"]), float(cw["height_e"]))
        and min(float(cw["thickness_s"]), float(cw["thickness_w"])) > max(float(cw["thickness_n"]), float(cw["thickness_e"]))
    )
    return c.emit(rule, "IDEAL" if ok else "DEFECT", severity="INFO" if ok else "HIGH", evidence={k: cw[k] for k in keys})


def _r0080(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    sb = c.plot.get("setbacks") or {}
    if "touches_compound_wall" not in sb:
        return c.missing_opt(rule, "plot.setbacks.touches_compound_wall")
    ok = sb["touches_compound_wall"] is False
    return c.emit(rule, "IDEAL" if ok else "CONDITIONAL", severity="INFO" if ok else "MEDIUM", evidence={"touches_compound_wall": sb["touches_compound_wall"]})


def _r0091(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    sb = c.plot.get("setbacks") or {}
    keys = ("setback_north", "setback_south", "setback_east", "setback_west")
    if not all(k in sb for k in keys):
        return c.missing_opt(rule, "plot.setbacks.setback_{n,s,e,w}")
    ok = float(sb["setback_north"]) > float(sb["setback_south"]) and float(sb["setback_east"]) > float(sb["setback_west"])
    return c.emit(rule, "IDEAL" if ok else "DEFECT", severity="INFO" if ok else "HIGH", evidence={k: sb[k] for k in keys})


def _r0157(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    env = c.plot.get("building_envelope") or {}
    if "terrace_zones" not in env and "partial_upper_floor_zone" not in env:
        return c.missing_opt(rule, "plot.building_envelope")
    terr = norm_set(env.get("terrace_zones"))
    puf = norm_upper(env.get("partial_upper_floor_zone", "NONE"))
    if puf in ("NE", "SE"):
        return c.emit(rule, "DEFECT", severity="CRITICAL", evidence={"terrace_zones": sorted(terr), "partial_upper_floor_zone": puf})
    ok = terr.issubset({"N", "E"}) and puf in ("SW", "NONE", "")
    return c.emit(rule, "IDEAL" if ok else "CONDITIONAL", severity="INFO" if ok else "MEDIUM", evidence={"terrace_zones": sorted(terr), "partial_upper_floor_zone": puf})


def _small_setbacks_ok(e: float, n: float, w: float, s: float) -> bool:
    has_margin = e >= 3 and n >= 3 and w >= 2 and s >= 2
    zero_all = (e, n, w, s) == (0, 0, 0, 0)
    return has_margin or zero_all


def _r0188(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    sb = c.plot.get("setbacks") or {}
    area_sqft = c.plot_area_sqft()
    keys = ("setback_east", "setback_north", "setback_west", "setback_south")
    if area_sqft is None or area_sqft > 600.0 or not all(k in sb for k in keys):
        return c.missing_opt(rule, "small_plot_setbacks (<=600 sq.ft)")
    ok = _small_setbacks_ok(*(float(sb[k]) for k in keys))
    ev = {"area_sqft": round(area_sqft, 2), "setbacks": {k: sb[k] for k in keys}}
    return c.emit(rule, "ACCEPTABLE" if ok else "CONDITIONAL", severity="INFO" if ok else "MEDIUM", evidence=ev)


def _paisacha_40x60_ok(sb: Dict[str, Any], pf: bool) -> bool:
    ew_min = 5 + 5 / 12
    ns_ok = float(sb["setback_north"]) >= 6.5 and float(sb["setback_south"]) >= 6.5
    ew_ok = float(sb["setback_east"]) >= ew_min and float(sb["setback_west"]) >= ew_min
    return pf and ns_ok and ew_ok


def _r0191(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    sb = c.plot.get("setbacks") or {}
    l_v, w_v = c.plot.get("length"), c.plot.get("width")
    keys = ("setback_north", "setback_south", "setback_east", "setback_west")
    if l_v is None or w_v is None or not all(k in sb for k in keys):
        return c.missing_opt(rule, "plot.setbacks (40x60 paisacha)")
    if (float(l_v), float(w_v)) != (60.0, 40.0):
        return c.emit(rule, "NOT_APPLICABLE", severity="INFO", evidence={"length": l_v, "width": w_v, "note": "40x60 ft reference check"})
    pf = bool((c.brahma.get("mandala_attributes") or {}).get("paisacha_free_all_round", False))
    ok = _paisacha_40x60_ok(sb, pf)
    return c.emit(rule, "IDEAL" if ok else "CONDITIONAL", severity="INFO" if ok else "MEDIUM", evidence={"paisacha_free_all_round": pf})


def _r0193(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    sb = c.plot.get("setbacks") or {}
    l_v, w_v = c.plot.get("length"), c.plot.get("width")
    keys = ("setback_north", "setback_south", "setback_east", "setback_west")
    if l_v is None or w_v is None or not all(k in sb for k in keys):
        return c.missing_opt(rule, "plot.setbacks (1/9 per side)")
    ok = min(float(sb["setback_east"]), float(sb["setback_west"])) >= float(w_v) / 9.0 and min(float(sb["setback_north"]), float(sb["setback_south"])) >= float(l_v) / 9.0
    return c.emit(rule, "IDEAL" if ok else "CONDITIONAL", severity="INFO" if ok else "HIGH", evidence={"req_ew": round(float(w_v) / 9.0, 3), "req_ns": round(float(l_v) / 9.0, 3)})


def _r0017(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    sd = norm_upper(c.plot.get("slope_direction"))
    if not sd:
        return c.missing_opt(rule, "plot.slope_direction")
    return c.emit(rule, "IDEAL" if sd in ("N", "E", "NE") else "CONDITIONAL", severity="INFO" if sd in ("N", "E", "NE") else "HIGH", evidence={"slope_direction": sd})


def _r0018(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    elev = norm_upper((c.plot.get("level_profile") or {}).get("elevated_side"))
    if not elev:
        return c.missing_opt(rule, "plot.level_profile.elevated_side")
    btype = norm_upper(c.prop["property"].get("building_type"))
    ok = (btype == "TEMPLE" and elev == "S") or (btype in ("HOUSE", "FLAT", "APARTMENT", "RESIDENTIAL") and elev == "W")
    return c.emit(rule, "IDEAL" if ok else "CONDITIONAL", severity="INFO", evidence={"building_type": btype, "elevated_side": elev})


def _r0023(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    sf = c.plot.get("site_flags") or {}
    if "center_raised_tortoise" not in sf:
        return c.missing_opt(rule, "plot.site_flags.center_raised_tortoise")
    bad = sf["center_raised_tortoise"] is True
    return c.emit(rule, "DEFECT" if bad else "ACCEPTABLE", severity="HIGH" if bad else "INFO", evidence={"center_raised_tortoise": bad})


def _r0029(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    lp = c.plot.get("level_profile") or {}
    elev, dep = norm_upper(lp.get("elevated_side")), norm_upper(lp.get("depressed_side"))
    if not elev and not dep:
        return c.missing_opt(rule, "plot.level_profile.elevated_side/depressed_side")
    if elev in ("N", "E") or dep in ("S", "W"):
        return c.emit(rule, "DEFECT", severity="HIGH", evidence={"elevated_side": elev, "depressed_side": dep})
    ok = elev in ("S", "W") or dep in ("N", "E")
    return c.emit(rule, "IDEAL" if ok else "CONDITIONAL", severity="INFO", evidence={"elevated_side": elev, "depressed_side": dep})


def _corner_elev_status(ne: float, nw: float, se: float, sw: float) -> str:
    if sw >= se >= nw >= ne:
        return "IDEAL"
    top, low = max(ne, nw, se, sw), min(ne, nw, se, sw)
    is_bad = ne == top or se == low or nw < ne or sw == low
    return "DEFECT" if is_bad else "CONDITIONAL"


def _r0030(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any] | None:
    lp = c.plot.get("level_profile") or {}
    keys = ("ne_elev", "nw_elev", "se_elev", "sw_elev")
    if not all(k in lp for k in keys):
        return c.advisory(rule, False, "CONDITIONAL", {"present_keys": sorted(lp.keys())})
    st = _corner_elev_status(*(float(lp[k]) for k in keys))
    return c.advisory(rule, True, st, {k: lp[k] for k in keys}, severity="HIGH" if st == "DEFECT" else "INFO")


def _r0093(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    lp = c.plot.get("level_profile") or {}
    if "has_split_levels" not in lp and "floor_level_uniform" not in lp:
        return c.missing_opt(rule, "plot.level_profile.has_split_levels")
    bad = lp.get("has_split_levels") is True or lp.get("floor_level_uniform") is False
    return c.emit(rule, "DEFECT" if bad else "IDEAL", severity="HIGH" if bad else "INFO", evidence={"has_split_levels": lp.get("has_split_levels"), "floor_level_uniform": lp.get("floor_level_uniform")})


def _bath_slope_ok(at: Dict[str, Any]) -> bool:
    return norm_upper(at.get("window_wall")) == "E" and norm_upper(at.get("floor_slope_direction")) in ("N", "E", "NE")


def _bath_has_slope_attrs(room: Dict[str, Any]) -> bool:
    at = room.get("attributes") or {}
    return "window_wall" in at or "floor_slope_direction" in at


def _partition_baths(baths: list[Dict[str, Any]]) -> tuple[list[str], list[str]]:
    ok_l = [str(b["id"]) for b in baths if _bath_slope_ok(b.get("attributes") or {})]
    bad_l = [str(b["id"]) for b in baths if not _bath_slope_ok(b.get("attributes") or {})]
    return ok_l, bad_l


def _r0112(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    all_baths = c.rooms("BATH")
    if not all_baths:
        return c.missing_opt(rule, "rooms[type=BATH].attributes")
    baths = [b for b in all_baths if _bath_has_slope_attrs(b)]
    if not baths:
        return c.missing_opt(rule, "rooms[type=BATH].attributes.window_wall")
    ok_l, bad_l = _partition_baths(baths)
    return c.emit(rule, "IDEAL" if not bad_l else "CONDITIONAL", severity="INFO" if not bad_l else "MEDIUM", evidence={"ok": ok_l, "non_ideal": bad_l})


def _r0147(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    lp = c.plot.get("level_profile") or {}
    if "floor_level_uniform" not in lp and "sw_rooms_raised" not in lp:
        return c.missing_opt(rule, "plot.level_profile.sw_rooms_raised")
    auth = norm_upper(c.config.get("floor_level_authority", "UNIFORM_CLASSICAL"))
    unif, swr = lp.get("floor_level_uniform"), lp.get("sw_rooms_raised")
    if auth in ("UNIFORM_CLASSICAL", "CLASSICAL_BK01"):
        st = "IDEAL" if (unif is True and swr is not True) else "DEFECT"
    else:
        st = "ACCEPTABLE" if swr is True else "CONDITIONAL"
    return c.emit(rule, st, severity="MEDIUM" if st == "DEFECT" else "INFO", evidence={"floor_level_authority": auth, "floor_level_uniform": unif, "sw_rooms_raised": swr})


def _r0173(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    lp = c.plot.get("level_profile") or {}
    if "compound_floor_above_road_feet" not in lp or "plinth_above_compound_feet" not in lp:
        return c.missing_opt(rule, "plot.level_profile.compound_floor_above_road_feet")
    cf, pl = float(lp["compound_floor_above_road_feet"]), float(lp["plinth_above_compound_feet"])
    ok = cf >= 2.0 and pl >= 2.0
    return c.emit(rule, "IDEAL" if ok else "DEFECT", severity="INFO" if ok else "HIGH", evidence={"compound_floor_above_road_feet": cf, "plinth_above_compound_feet": pl})


PLOT_HANDLERS: Dict[str, BK01Handler] = {
    "RULE-BK01-0009": _r0009, "RULE-BK01-0010": _corner_cut_rule("SE"),
    "RULE-BK01-0011": _corner_cut_rule("NW"), "RULE-BK01-0012": _corner_cut_rule("NE"),
    "RULE-BK01-0013": _corner_cut_rule("SW"), "RULE-BK01-0017": _r0017,
    "RULE-BK01-0018": _r0018, "RULE-BK01-0022": _r0022,
    "RULE-BK01-0023": _r0023, "RULE-BK01-0024": _r0024,
    "RULE-BK01-0026": _r0026, "RULE-BK01-0027": _r0027, "RULE-BK01-0028": _r0028,
    "RULE-BK01-0029": _r0029, "RULE-BK01-0030": _r0030,
    "RULE-BK01-0040": _r0040, "RULE-BK01-0042": _r0042,
    "RULE-BK01-0069": _r0069, "RULE-BK01-0070": _r0070, "RULE-BK01-0077": _r0077,
    "RULE-BK01-0079": _r0079, "RULE-BK01-0080": _r0080, "RULE-BK01-0091": _r0091,
    "RULE-BK01-0093": _r0093, "RULE-BK01-0112": _r0112, "RULE-BK01-0147": _r0147,
    "RULE-BK01-0157": _r0157, "RULE-BK01-0173": _r0173,
    "RULE-BK01-0188": _r0188, "RULE-BK01-0191": _r0191, "RULE-BK01-0193": _r0193,
}
