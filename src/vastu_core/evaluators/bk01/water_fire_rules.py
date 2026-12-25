"""BK-01 domain evaluators: WATER_FIRE (14 rules, split from fixture_water_fire.py)."""

from __future__ import annotations

from typing import Any, Dict, Mapping

from .helpers import BK01Context, BK01Handler, norm_upper
from .tables_bk01 import WELL_BRIHAT_RESULTS, WELL_MAYAMATA_RESULTS, WELL_SUBZONE_DEFECT, WELL_SUBZONE_IDEAL


def _attr_values(items: list[Dict[str, Any]], key: str) -> list[Any]:
    return [at[key] for it in items if key in (at := (it.get("attributes") or {}))]


def _attr_upper_values(items: list[Dict[str, Any]], key: str) -> list[str]:
    return [norm_upper(val) for it in items if (val := (it.get("attributes") or {}).get(key))]


def _r0001(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    tl = c.surr.get("trees_and_landscaping") or {}
    ttype = norm_upper(tl.get("tree_type"))
    if not ttype or "tree_covered_with_anthills" not in tl:
        return c.missing_opt(rule, "surroundings.trees_and_landscaping.tree_type")
    hit = ttype in ("PALM", "COCONUT") and tl.get("tree_covered_with_anthills") is True
    return c.emit(rule, "CONDITIONAL" if hit else "NOT_APPLICABLE", severity="INFO", evidence={"water_vein": {"direction": "SOUTH", "distance_cubits": 6, "depth_cubits": 20} if hit else None})


def _r0002(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    tanks = c.fixtures("WATER_TANK", "SUMP")
    if not tanks:
        return c.missing_opt(rule, "fixtures[WATER_TANK/SUMP]")
    at = tanks[0].get("attributes") or {}
    keys = ("east_side_length", "west_side_length", "north_side_length", "south_side_length")
    if not all(k in at for k in keys):
        return c.missing_opt(rule, "water_tank.{east,west,north,south}_side_length")
    ok = min(float(at["east_side_length"]), float(at["west_side_length"])) > max(float(at["north_side_length"]), float(at["south_side_length"]))
    return c.emit(rule, "IDEAL" if ok else "DEFECT", severity="INFO" if ok else "MEDIUM", evidence={k: at[k] for k in keys})


def _r0005(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    wells = c.fixtures("WELL", "BOREWELL", "SUMP")
    if not wells:
        return c.missing_opt(rule, "fixtures[WELL]")
    bad = [str(w["id"]) for w in wells if c.fix_dir8(w) not in ("N", "NE", "E")]
    return c.emit(rule, "DEFECT" if bad else "IDEAL", severity="HIGH" if bad else "INFO", evidence={"wells": [(str(w["id"]), c.fix_dir8(w)) for w in wells]})


def _r0071(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    wells = c.fixtures("WELL", "SUMP")
    if not wells:
        return c.missing_opt(rule, "fixtures[WELL/SUMP]")
    at = wells[0].get("attributes") or {}
    if "water_found_in_n_or_ne" not in at and "is_first_excavation" not in at:
        return c.missing_opt(rule, "well.attributes.water_found_in_n_or_ne")
    rec = "WELL" if at.get("water_found_in_n_or_ne") else "SUMP"
    ok = at.get("is_first_excavation") is True
    return c.emit(rule, "IDEAL" if ok else "CONDITIONAL", severity="INFO", evidence={"recommended_type": rec, "is_first_excavation": ok})


def _r0072(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    wells = c.fixtures("WELL", "SUMP")
    if not wells:
        return c.missing_opt(rule, "fixtures[WELL/SUMP]")
    flags = _attr_values(wells, "intersects_marma_line")
    if not flags:
        return c.missing_opt(rule, "well.attributes.intersects_marma_line")
    bad = any(f is True for f in flags)
    return c.emit(rule, "DEFECT" if bad else "ACCEPTABLE", severity="HIGH" if bad else "INFO", evidence={"intersects_marma_line": flags})


def _r0073(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    subs = _attr_upper_values(c.fixtures("WELL", "SUMP"), "sub_zone")
    if not subs:
        return c.missing_opt(rule, "well.attributes.sub_zone")
    if any(s in WELL_SUBZONE_DEFECT for s in subs):
        return c.emit(rule, "DEFECT", severity="CRITICAL", evidence={"sub_zones": subs})
    ok = all(s in WELL_SUBZONE_IDEAL for s in subs)
    return c.emit(rule, "IDEAL" if ok else "CONDITIONAL", severity="INFO", evidence={"sub_zones": subs})


def _eval_wells(c: BK01Context, wells: list, table: Mapping, alt_table: Mapping, alt_name: str) -> tuple[list, bool, list]:
    evals, any_def, oqs = [], False, []
    for w in wells:
        d = c.fix_dir8(w) or "UNKNOWN"
        st, msg = table.get(d, ("CONDITIONAL", "Direction unspecified"))
        alt_st, alt_msg = alt_table.get(d, ("CONDITIONAL", "Direction unspecified"))
        any_def = any_def or (st == "DEFECT")
        if st != alt_st:
            oqs.append("OQ-025")
        evals.append({"fixture_id": str(w["id"]), "direction_8": d, "status": st, "result": msg, "alternate_authority": alt_name, "alternate_status": alt_st, "alternate_result": alt_msg})
    return evals, any_def, oqs


def _well_authority_rule(authority: str) -> BK01Handler:
    table = WELL_BRIHAT_RESULTS if authority == "BRIHAT_SAMHITA" else WELL_MAYAMATA_RESULTS
    alt_table = WELL_MAYAMATA_RESULTS if authority == "BRIHAT_SAMHITA" else WELL_BRIHAT_RESULTS
    alt_name = "MAYAMATA" if authority == "BRIHAT_SAMHITA" else "BRIHAT_SAMHITA"

    def _fn(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
        active = norm_upper(c.config.get("well_authority", "BRIHAT_SAMHITA"))
        wells = c.fixtures("WELL", "BOREWELL", "SUMP")
        if not wells:
            return c.missing_opt(rule, "fixtures[WELL/SUMP]")
        if active != authority:
            return c.emit(rule, "NOT_APPLICABLE", severity="INFO", evidence={"active_well_authority": active, "rule_authority": authority})
        evals, any_def, oqs = _eval_wells(c, wells, table, alt_table, alt_name)
        return c.emit(rule, "DEFECT" if any_def else "IDEAL", severity="HIGH" if any_def else "INFO", evidence={"well_authority": active, "evaluations": evals}, open_questions=oqs)
    return _fn


def _sump_ratio_matches(at: Mapping[str, Any], pl: Any, pw: Any) -> bool:
    if norm_upper(at.get("shape")) == "SQUARE":
        return True
    if not (pl and pw and at.get("length") and at.get("breadth")):
        return False
    sr = float(at["length"]) / float(at["breadth"])
    return abs(sr - float(pl) / float(pw)) <= 0.05 or abs(sr - float(pw) / float(pl)) <= 0.05


def _r0076(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any] | None:
    sumps = c.fixtures("SUMP")
    at = (sumps[0].get("attributes") or {}) if sumps else {}
    if "shape" not in at and not ("length" in at and "breadth" in at):
        return c.advisory(rule, False, "CONDITIONAL", {"sumps_found": len(sumps)})
    ok = _sump_ratio_matches(at, c.plot.get("length"), c.plot.get("width"))
    return c.advisory(rule, True, "IDEAL" if ok else "CONDITIONAL", dict(at))


def _septic_is_bad(c: BK01Context, tank: Mapping[str, Any]) -> bool:
    at = tank.get("attributes") or {}
    return c.fix_dir8(tank) != "NW" or at.get("touches_compound_wall") is True or at.get("touches_foundation") is True


def _r0142(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    tanks = c.fixtures("SEPTIC_TANK")
    if not tanks:
        return c.missing_opt(rule, "fixtures[SEPTIC_TANK]")
    bad = [str(t["id"]) for t in tanks if _septic_is_bad(c, t)]
    return c.emit(rule, "DEFECT" if bad else "IDEAL", severity="HIGH" if bad else "INFO", evidence={"bad_septic": bad})


def _r0159(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    wells = c.fixtures("WELL", "BOREWELL")
    shared = [w for w in wells if "is_shared_between_plots" in (w.get("attributes") or {})]
    if not shared:
        return c.missing_opt(rule, "well.attributes.is_shared_between_plots")
    at = shared[0]["attributes"]
    if at["is_shared_between_plots"] is False:
        st, sev = "ACCEPTABLE", "INFO"
    elif at.get("in_ne_of_both_plots") is True:
        st, sev = "CONDITIONAL", "INFO"
    else:
        st, sev = "DEFECT", "MEDIUM"
    return c.emit(rule, st, severity=sev, evidence=dict(at))


def _r0198(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    sumps = c.fixtures("SUMP")
    area = c.plot_area_sqft()
    if not sumps or area is None or area > 600.0:
        return c.missing_opt(rule, "small_plot indoor N_OF_NE sump")
    at = sumps[0].get("attributes") or {}
    ok = norm_upper(at.get("sub_zone")) == "N_OF_NE" and at.get("is_inside_building") is True
    return c.emit(rule, "ACCEPTABLE" if ok else "CONDITIONAL", severity="INFO", evidence={"area_sqft": round(area, 2), **at})


WATER_FIRE_HANDLERS: Dict[str, BK01Handler] = {
    "RULE-BK01-0001": _r0001, "RULE-BK01-0002": _r0002, "RULE-BK01-0005": _r0005,
    "RULE-BK01-0071": _r0071, "RULE-BK01-0072": _r0072, "RULE-BK01-0073": _r0073,
    "RULE-BK01-0074": _well_authority_rule("BRIHAT_SAMHITA"),
    "RULE-BK01-0075": _well_authority_rule("MAYAMATA"),
    "RULE-BK01-0076": _r0076, "RULE-BK01-0142": _r0142, "RULE-BK01-0159": _r0159,
    "RULE-BK01-0198": _r0198,
}
