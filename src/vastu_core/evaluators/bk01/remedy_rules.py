"""BK-01 domain evaluators: REMEDY (8 rules, split from ayadi_remedy_rules.py)."""

from __future__ import annotations

from typing import Any, Dict

from .helpers import BK01Context, BK01Handler, norm_upper
from .tables_bk01 import AGNI_APPEASEMENT_ITEMS, GRAFTING_SCHEDULE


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


REMEDY_HANDLERS: Dict[str, BK01Handler] = {
    "RULE-BK01-0006": _r0006,
    "RULE-BK01-0021": _r0021,
    "RULE-BK01-0041": _r0041,
    "RULE-BK01-0048": _r0048,
    "RULE-BK01-0141": _r0141,
    "RULE-BK01-0156": _r0156,
    "RULE-BK01-0165": _r0165,
    "RULE-BK01-0166": _r0166,
}
