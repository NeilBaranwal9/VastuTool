"""BK-01 domain evaluators: SURROUNDINGS (15 rules)."""

from __future__ import annotations

from typing import Any, Dict

from .helpers import BK01Context, BK01Handler, norm_set, norm_upper
from .tables_bk01 import PLANTING_NAKSHATRAS, VEEDHI_SHOOLA_FAV, VEEDHI_SHOOLA_UNFAV


def _veedhi_dirs(c: BK01Context) -> set[str]:
    dirs = norm_set(c.surr.get("veedhi_shoola_directions"))
    subs = norm_set((c.surr.get("pathway_attributes") or {}).get("veedhi_shoola_sub_zones"))
    return dirs | subs


def _veedhi_rule(direction: str, favourable: bool) -> BK01Handler:
    def _fn(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
        dirs = _veedhi_dirs(c)
        if not dirs:
            return c.missing_opt(rule, "surroundings.veedhi_shoola_directions")
        hit = direction in dirs
        status = ("IDEAL" if favourable else "DEFECT") if hit else "NOT_APPLICABLE"
        sev = ("INFO" if favourable else "HIGH") if hit else "INFO"
        return c.emit(rule, status, severity=sev, evidence={"direction": direction, "hit": hit, "all": sorted(dirs)})
    return _fn


def _r0019(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any] | None:
    lm = norm_set(c.surr.get("adjacent_landmarks"))
    bad = sorted(lm & {"TEMPLE", "BURIAL_GROUND", "FACTORY"})
    return c.advisory(rule, bool(lm), "DEFECT" if bad else "ACCEPTABLE", {"adjacent_landmarks": sorted(lm), "flagged": bad}, severity="HIGH" if bad else "INFO")


def _r0025(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    sf = c.plot.get("site_flags") or {}
    if "smaller_between_bigger_plots" not in sf:
        return c.missing_opt(rule, "plot.site_flags.smaller_between_bigger_plots")
    bad = sf["smaller_between_bigger_plots"] is True
    return c.emit(rule, "DEFECT" if bad else "ACCEPTABLE", severity="MEDIUM" if bad else "INFO", evidence={"smaller_between_bigger_plots": bad})


def _r0039(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    dirs = _veedhi_dirs(c)
    if not dirs:
        return c.missing_opt(rule, "surroundings.veedhi_shoola_directions")
    tiers = {d: ("BEST" if d in ("N_OF_NE", "E_OF_NE") else ("MODERATE" if d in ("S_OF_SE", "W_OF_NW") else "UNFAVOURABLE")) for d in sorted(dirs)}
    st = "IDEAL" if (dirs & VEEDHI_SHOOLA_FAV) else ("DEFECT" if (dirs & VEEDHI_SHOOLA_UNFAV) else "NOT_APPLICABLE")
    return c.emit(rule, st, severity="INFO", evidence={"tiers": tiers})


def _r0151(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    tl = c.surr.get("trees_and_landscaping") or {}
    if not tl:
        return c.missing_opt(rule, "surroundings.trees_and_landscaping")
    if tl.get("has_thorny_plants_indoors") or tl.get("tree_in_front_of_main_door") or tl.get("tree_roots_reach_foundation"):
        return c.emit(rule, "DEFECT", severity="MEDIUM", evidence=dict(tl))
    ok = norm_set(tl.get("heavy_trees_zones")).issubset({"S", "W"}) and norm_upper(tl.get("herbal_plants_zone")) == "NE"
    return c.emit(rule, "IDEAL" if ok else "CONDITIONAL", severity="INFO", evidence=dict(tl))


def _garden_ideal(tl: Dict[str, Any], sp: float | None, nak: str) -> bool:
    spacing_ok = sp is not None and abs(sp - 6.0) <= 0.5
    nak_ok = not nak or nak in PLANTING_NAKSHATRAS
    return norm_upper(tl.get("garden_zone")) == "NW" and spacing_ok and nak_ok


def _r0163(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    tl = c.surr.get("trees_and_landscaping") or {}
    if "garden_zone" not in tl and "sapling_spacing_feet" not in tl:
        return c.missing_opt(rule, "surroundings.trees_and_landscaping.garden_zone")
    nak = norm_upper((c.occ.get("calendar_context") or {}).get("nakshatra"))
    sp = float(tl["sapling_spacing_feet"]) if "sapling_spacing_feet" in tl else None
    ok = _garden_ideal(tl, sp, nak)
    return c.emit(rule, "IDEAL" if ok else "CONDITIONAL", severity="INFO", evidence={"garden_zone": tl.get("garden_zone"), "sapling_spacing_feet": sp, "nakshatra": nak})


def _r0164(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    tl = c.surr.get("trees_and_landscaping") or {}
    if "rock_garden_zone" not in tl:
        return c.missing_opt(rule, "surroundings.trees_and_landscaping.rock_garden_zone")
    ok = (
        norm_upper(tl.get("rock_garden_zone")) == "SW"
        and norm_set(tl.get("heavy_trees_zones")).issubset({"SW", "S", "W"})
        and norm_upper(tl.get("herbal_plants_zone")) == "NE"
        and tl.get("trees_protected_with_walls") is True
    )
    return c.emit(rule, "IDEAL" if ok else "CONDITIONAL", severity="INFO", evidence=dict(tl))


def _r0172(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    if norm_upper(c.surr.get("terrain_type")) != "HILL_STATION":
        return c.missing_opt(rule, "surroundings.terrain_type==HILL_STATION")
    hs = norm_set(c.surr.get("heavy_side"))
    sd = norm_upper(c.plot.get("slope_direction"))
    wb = norm_upper(c.surr.get("water_body_side", "NONE"))
    ok = hs.issubset({"S", "W", "SW"}) and sd in ("N", "E", "NE") and wb in ("N", "E", "NE", "NONE", "")
    return c.emit(rule, "IDEAL" if ok else "DEFECT", severity="INFO" if ok else "HIGH", evidence={"heavy_side": sorted(hs), "slope": sd, "water_body_side": wb})


SURROUNDINGS_HANDLERS: Dict[str, BK01Handler] = {
    "RULE-BK01-0019": _r0019, "RULE-BK01-0025": _r0025,
    "RULE-BK01-0031": _veedhi_rule("N_OF_NE", True), "RULE-BK01-0032": _veedhi_rule("E_OF_NE", True),
    "RULE-BK01-0033": _veedhi_rule("S_OF_SE", True), "RULE-BK01-0034": _veedhi_rule("E_OF_SE", False),
    "RULE-BK01-0035": _veedhi_rule("N_OF_NW", False), "RULE-BK01-0036": _veedhi_rule("W_OF_NW", True),
    "RULE-BK01-0037": _veedhi_rule("W_OF_SW", False), "RULE-BK01-0038": _veedhi_rule("S_OF_SW", False),
    "RULE-BK01-0039": _r0039, "RULE-BK01-0151": _r0151, "RULE-BK01-0163": _r0163,
    "RULE-BK01-0164": _r0164, "RULE-BK01-0172": _r0172,
}
