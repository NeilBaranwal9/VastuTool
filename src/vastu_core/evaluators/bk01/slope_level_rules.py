"""BK-01 domain evaluators: SLOPE_LEVEL (9 rules, split from plot_rules.py)."""

from __future__ import annotations

from typing import Any, Dict

from .helpers import BK01Context, BK01Handler, norm_upper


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


def _floor_level_status(auth: str, unif: Any, swr: Any) -> str:
    if auth in ("UNIFORM_CLASSICAL", "CLASSICAL_BK01"):
        return "IDEAL" if (unif is True and swr is not True) else "DEFECT"
    return "ACCEPTABLE" if swr is True else "CONDITIONAL"


def _r0147(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    lp = c.plot.get("level_profile") or {}
    if "floor_level_uniform" not in lp and "sw_rooms_raised" not in lp:
        return c.missing_opt(rule, "plot.level_profile.sw_rooms_raised")
    auth = norm_upper(c.config.get("floor_level_authority", "UNIFORM_CLASSICAL"))
    unif, swr = lp.get("floor_level_uniform"), lp.get("sw_rooms_raised")
    st = _floor_level_status(auth, unif, swr)
    return c.emit(rule, st, severity="MEDIUM" if st == "DEFECT" else "INFO", evidence={"floor_level_authority": auth, "floor_level_uniform": unif, "sw_rooms_raised": swr})


def _r0173(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    lp = c.plot.get("level_profile") or {}
    if "compound_floor_above_road_feet" not in lp or "plinth_above_compound_feet" not in lp:
        return c.missing_opt(rule, "plot.level_profile.compound_floor_above_road_feet")
    cf, pl = float(lp["compound_floor_above_road_feet"]), float(lp["plinth_above_compound_feet"])
    ok = cf >= 2.0 and pl >= 2.0
    return c.emit(rule, "IDEAL" if ok else "DEFECT", severity="INFO" if ok else "HIGH", evidence={"compound_floor_above_road_feet": cf, "plinth_above_compound_feet": pl})


SLOPE_LEVEL_HANDLERS: Dict[str, BK01Handler] = {
    "RULE-BK01-0017": _r0017,
    "RULE-BK01-0018": _r0018,
    "RULE-BK01-0023": _r0023,
    "RULE-BK01-0029": _r0029,
    "RULE-BK01-0030": _r0030,
    "RULE-BK01-0093": _r0093,
    "RULE-BK01-0112": _r0112,
    "RULE-BK01-0147": _r0147,
    "RULE-BK01-0173": _r0173,
}
