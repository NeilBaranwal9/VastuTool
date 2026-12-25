"""BK-01 domain evaluators: ORIENTATION (11), MANDALA (8) = 19 rules."""

from __future__ import annotations

from typing import Any, Dict

from ...geometry.mahadwara import brahmasthana_ratio
from .helpers import BK01Context, BK01Handler, norm_set, norm_upper
from .tables_bk01 import (
    CHARA_VASTU_GAZE, MUHURTHA_MONTHS, MUHURTHA_NAKSHATRAS, MUHURTHA_TITHIS, MUHURTHA_WEEKDAYS,
)


def _r0007(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    month = norm_upper((c.occ.get("calendar_context") or {}).get("lunar_month"))
    if not month:
        return c.missing_opt(rule, "occupants.calendar_context.lunar_month")
    gaze = CHARA_VASTU_GAZE.get(month)
    return c.emit(rule, "FORMULA" if gaze else "CONDITIONAL", severity="INFO", evidence={"lunar_month": month, "gaze_direction": gaze})


def _r0015(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any] | None:
    sf = c.plot.get("site_flags") or {}
    has = "oriented_to_cardinal_directions" in sf
    ok = sf.get("oriented_to_cardinal_directions") is True
    return c.advisory(rule, has, "ACCEPTABLE" if ok else "DEFECT", {"oriented_to_cardinal_directions": sf.get("oriented_to_cardinal_directions")}, severity="HIGH" if (has and not ok) else "INFO")


def _r0020(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    fd = norm_upper(c.prop["property"].get("facing_direction"))
    if not fd:
        return c.missing_opt(rule, "property.facing_direction")
    st = "IDEAL" if fd in ("E", "N") else ("CONDITIONAL" if fd in ("S", "W") else "NOT_APPLICABLE")
    return c.emit(rule, st, severity="INFO" if st == "IDEAL" else "LOW", evidence={"facing_direction": fd})


def _r0043(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any] | None:
    be, cw = c.plot.get("building_envelope") or {}, c.plot.get("compound_wall") or {}
    has = "cardinal_alignment_deg" in be or "cardinal_alignment_deg" in cw
    b_deg = float(be.get("cardinal_alignment_deg", 0.0))
    c_deg = float(cw.get("cardinal_alignment_deg", 0.0))
    ok = abs(b_deg) == 0.0 and abs(c_deg) == 0.0
    return c.advisory(rule, has, "IDEAL" if ok else "DEFECT", {"building_deg": b_deg, "compound_deg": c_deg}, severity="CRITICAL" if (has and not ok) else "INFO")


def _r0045(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    sk = c.prop.get("orientation", {}).get("sankhu_attributes") or {}
    if not sk:
        return c.missing_opt(rule, "orientation.sankhu_attributes")
    h = float(sk.get("sankhu_height", 0.0))
    return c.emit(rule, "FORMULA", severity="INFO", evidence={"sankhu_height": h, "circle_radius_R": 2.0 * h})


def _r0046(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    sign = norm_upper(c.prop.get("orientation", {}).get("measurement_solar_sign"))
    if not sign:
        return c.missing_opt(rule, "orientation.measurement_solar_sign")
    ok = sign in ("KANYA", "VRISHABHA")
    return c.emit(rule, "ACCEPTABLE" if ok else "CONDITIONAL", severity="INFO", evidence={"measurement_solar_sign": sign})


def _r0047(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    fd = norm_upper(c.prop["property"].get("facing_direction"))
    if not fd:
        return c.missing_opt(rule, "property.facing_direction")
    return c.emit(rule, "IDEAL" if fd == "E" else "CONDITIONAL", severity="INFO", evidence={"facing_direction": fd})


def _r0058(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    fd = norm_upper(c.prop["property"].get("facing_direction"))
    if not c.ayadi or not fd:
        return c.missing_opt(rule, "plot.length/width + property.facing_direction")
    ydir, yval = str(c.ayadi["yoni_direction"]), int(c.ayadi["yoni"])
    st = "IDEAL" if (yval == 1 and fd == "E") else ("DEFECT" if ydir != fd else "ACCEPTABLE")
    return c.emit(rule, st, severity="HIGH" if st == "DEFECT" else "INFO", evidence={"yoni": yval, "yoni_direction": ydir, "facing_direction": fd})


def _r0067(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    sf = c.plot.get("site_flags") or {}
    if "pooja_corner" not in sf and "priest_facing_direction" not in sf:
        return c.missing_opt(rule, "plot.site_flags.pooja_corner")
    ok = norm_upper(sf.get("pooja_corner")) == "NE" and norm_upper(sf.get("priest_facing_direction")) == "E"
    return c.emit(rule, "IDEAL" if ok else "DEFECT", severity="INFO" if ok else "MEDIUM", evidence={"pooja_corner": sf.get("pooja_corner"), "priest_facing": sf.get("priest_facing_direction")})


def _muhurtha_calendar_ok(cal: Dict[str, Any]) -> bool:
    checks = (
        norm_upper(cal.get("lunar_month")) in MUHURTHA_MONTHS,
        cal.get("is_adhika_masa") is False,
        norm_upper(cal.get("nakshatra")) in MUHURTHA_NAKSHATRAS,
        cal.get("tithi_number") in MUHURTHA_TITHIS,
        norm_upper(cal.get("weekday")) in MUHURTHA_WEEKDAYS,
    )
    return all(checks)


def _muhurtha_chart_ok(muh: Dict[str, Any], hh: Dict[str, Any]) -> bool:
    checks = (
        norm_upper(muh.get("lagna_modality")) == "FIXED",
        norm_upper(muh.get("sun_sign_modality")) == "FIXED",
        muh.get("malefics_in_3_6_11") is True,
        muh.get("benefics_in_kendra_trikona") is True,
        muh.get("eighth_house_vacant_unafflicted") is True,
        hh.get("female_in_6th_pregnancy_month") is False,
        hh.get("member_seriously_ill") is False,
    )
    return all(checks)


def _muhurtha_present(cal: Dict[str, Any], muh: Dict[str, Any], hh: Dict[str, Any]) -> bool:
    return bool(cal or muh or hh)


def _r0068(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    cal, muh, hh = c.occ.get("calendar_context") or {}, c.occ.get("muhurtha_context") or {}, c.occ.get("household_flags") or {}
    if not _muhurtha_present(cal, muh, hh):
        return c.missing_opt(rule, "occupants.calendar_context/muhurtha_context")
    ok = _muhurtha_calendar_ok(cal) and _muhurtha_chart_ok(muh, hh)
    return c.emit(rule, "IDEAL" if ok else "DEFECT", severity="INFO" if ok else "MEDIUM", evidence={"calendar": dict(cal), "household": dict(hh)})


def _r0180(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    be = c.plot.get("building_envelope") or {}
    tilt = float(be.get("cardinal_alignment_deg", c.base.geometry.true_north_deg))
    return c.emit(rule, "FORMULA", severity="INFO", evidence={"tilt_deg": tilt, "method": "Project true N-S 9-grid parts 2..4 onto tilted East wall"})


def _r0004(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any] | None:
    return c.advisory(rule, False, "CONDITIONAL", {"scoring_mode": c.config.get("scoring_mode"), "note": "Merit vs demerit computed via ADR-001"}, oq_ids=("OQ-003",))


def _r0008(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    ma = c.brahma.get("mandala_attributes") or {}
    return c.emit(rule, "FORMULA", severity="INFO", evidence={"vastu_mode": norm_upper(ma.get("vastu_mode", "STHIRA")), "head": "NE", "right_arm": "SE", "left_arm": "NW", "feet": "SW"})


def _r0014(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    g = c.base.geometry
    return c.emit(rule, "FORMULA", severity="INFO", evidence={"centroid_xy": list(g.centroid_xy), "plot_area": g.plot_area, "inside_polygon": g.centroid_inside_polygon})


def _r0064(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    ma = c.brahma.get("mandala_attributes") or {}
    gsize = int(ma.get("grid_size", 9))
    obs = norm_set(c.brahma.get("obstructions"))
    dirty = bool(ma.get("has_dirty_items_or_leftovers")) or bool(obs & {"DIRTY_ITEMS", "LEFTOVERS", "TOILET"})
    return c.emit(rule, "DEFECT" if dirty else "IDEAL", severity="CRITICAL" if dirty else "INFO", evidence={"grid_size": gsize, "brahmasthana_ratio": round(brahmasthana_ratio(gsize), 4), "dirty_or_obstructed": dirty})


def _is_marma_fixture(fix: Dict[str, Any]) -> bool:
    at = fix.get("attributes") or {}
    return at.get("intersects_marma_line") is True or at.get("on_marma_point") is True


_MARMA_OBS = frozenset({"NAIL", "PILLAR", "PEG", "HEAVY_OBJECT"})


def _marma_obstructions(c: BK01Context) -> list[str]:
    return [str(x) for x in (c.brahma.get("obstructions") or []) if norm_upper(x) in _MARMA_OBS]


def _r0066(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    bad = [str(f["id"]) for f in c.all_fixtures if _is_marma_fixture(f)]
    obs = _marma_obstructions(c)
    hit = bool(bad or obs)
    return c.emit(rule, "DEFECT" if hit else "ACCEPTABLE", severity="CRITICAL" if hit else "INFO", evidence={"marma_fixtures": bad, "brahmasthana_marma_obs": obs})


def _r0092(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any] | None:
    ma = c.brahma.get("mandala_attributes") or {}
    has = "paisacha_zone_clear" in ma
    ok = ma.get("paisacha_zone_clear") is True
    return c.advisory(rule, has, "IDEAL" if ok else "DEFECT", {"paisacha_zone_clear": ma.get("paisacha_zone_clear")}, severity="MEDIUM" if (has and not ok) else "INFO")


def _r0176(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    ports = c.fixtures("PORTICO", "PARKING", "CAR_PARKING")
    if not ports:
        return c.missing_opt(rule, "fixtures[type=PORTICO/PARKING]")
    at = ports[0].get("attributes") or {}
    if at.get("portico_has_ne_pillar") is True:
        return c.emit(rule, "DEFECT", severity="HIGH", evidence=dict(at))
    ok = at.get("portico_is_cantilever") is True and at.get("portico_touches_compound_wall") is False
    return c.emit(rule, "IDEAL" if ok else "CONDITIONAL", severity="INFO", evidence=dict(at))


def _r0189(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    ma = c.brahma.get("mandala_attributes") or {}
    obs = norm_set(c.brahma.get("obstructions"))
    usage = norm_upper(c.brahma.get("usage", "OPEN"))
    beams = bool(ma.get("has_beams_or_pillars")) or bool(obs & {"BEAM", "PILLAR", "BEAMS", "PILLARS", "STAIRCASE"})
    ok = not beams and usage in ("OPEN", "OPEN_AREA", "COURTYARD", "LOUNGE", "POOJA")
    return c.emit(rule, "IDEAL" if ok else "DEFECT", severity="INFO" if ok else "CRITICAL", evidence={"usage": usage, "has_beams_or_pillars": beams, "obstructions": sorted(obs)})


MANDALA_HANDLERS: Dict[str, BK01Handler] = {
    "RULE-BK01-0004": _r0004, "RULE-BK01-0007": _r0007, "RULE-BK01-0008": _r0008,
    "RULE-BK01-0014": _r0014, "RULE-BK01-0015": _r0015, "RULE-BK01-0020": _r0020,
    "RULE-BK01-0043": _r0043, "RULE-BK01-0045": _r0045, "RULE-BK01-0046": _r0046,
    "RULE-BK01-0047": _r0047, "RULE-BK01-0058": _r0058, "RULE-BK01-0064": _r0064,
    "RULE-BK01-0066": _r0066, "RULE-BK01-0067": _r0067, "RULE-BK01-0068": _r0068,
    "RULE-BK01-0092": _r0092, "RULE-BK01-0176": _r0176, "RULE-BK01-0180": _r0180,
    "RULE-BK01-0189": _r0189,
}
