"""BK-01 domain evaluators: FIXTURE (23), WATER_FIRE (14) = 37 rules (incl. ADR-004)."""

from __future__ import annotations

from typing import Any, Dict, Mapping, Tuple

from .helpers import BK01Context, BK01Handler, check_sub_attrs, norm_set, norm_upper
from .tables_bk01 import WELL_BRIHAT_RESULTS, WELL_MAYAMATA_RESULTS, WELL_SUBZONE_DEFECT, WELL_SUBZONE_IDEAL


def _room_attrs_rule(
    room_types: Tuple[str, ...],
    eq: Mapping[str, Any] | None = None,
    in_map: Mapping[str, frozenset[str]] | None = None,
    forb: Mapping[str, Any] | None = None,
    defect_on_fail: bool = False,
) -> BK01Handler:
    def _fn(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
        rooms = c.rooms(*room_types) if room_types else list(c.all_rooms)
        if not rooms:
            return c.missing_opt(rule, f"rooms[{room_types}]")
        matched, ok_l, bad_l = check_sub_attrs(rooms, eq or {}, in_map, forb)
        if not matched:
            return c.missing_opt(rule, f"rooms[{room_types}].attributes")
        st = ("DEFECT" if defect_on_fail else "CONDITIONAL") if bad_l else "IDEAL"
        sev = rule["evaluation"]["severity"] if (bad_l and defect_on_fail) else "INFO"
        return c.emit(rule, st, severity=sev, evidence={"passed": ok_l, "failed": bad_l})
    return _fn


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
    flags = [(w.get("attributes") or {}).get("intersects_marma_line") for w in wells if "intersects_marma_line" in (w.get("attributes") or {})]
    if not flags:
        return c.missing_opt(rule, "well.attributes.intersects_marma_line")
    bad = any(f is True for f in flags)
    return c.emit(rule, "DEFECT" if bad else "ACCEPTABLE", severity="HIGH" if bad else "INFO", evidence={"intersects_marma_line": flags})


def _r0073(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    wells = c.fixtures("WELL", "SUMP")
    subs = [norm_upper((w.get("attributes") or {}).get("sub_zone")) for w in wells if (w.get("attributes") or {}).get("sub_zone")]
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


def _r0108(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    beds = [f for f in c.fixtures("BED", "COT") if (f.get("attributes") or {}).get("room_type") in ("MASTER_BEDROOM", None)]
    if not beds:
        return c.missing_opt(rule, "fixtures[BED/COT]")
    b, at = beds[0], (beds[0].get("attributes") or {})
    head = norm_upper(b.get("facing_direction") or at.get("head_direction"))
    ok = norm_upper(at.get("zone_in_room")) == "SW" and at.get("touches_wall") is False and head == "S"
    return c.emit(rule, "IDEAL" if ok else "CONDITIONAL", severity="INFO", evidence={"fixture_id": str(b["id"]), "zone_in_room": at.get("zone_in_room"), "head": head})


def _safe_ok(s: Mapping[str, Any]) -> bool:
    at = s.get("attributes") or {}
    return norm_upper(at.get("zone_in_room")) == "SW" and norm_upper(s.get("facing_direction") or at.get("facing_open_direction")) == "N"


def _r0109(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    safes, wards = c.fixtures("SAFE", "CASH_SAFE"), c.fixtures("WARDROBE", "CUPBOARD")
    if not safes and not wards:
        return c.missing_opt(rule, "fixtures[SAFE/WARDROBE]")
    s_ok, w_ok = all(_safe_ok(s) for s in safes), all(norm_upper((w.get("attributes") or {}).get("zone_in_room")) == "NW" for w in wards)
    return c.emit(rule, "IDEAL" if (s_ok and w_ok) else "DEFECT", severity="INFO" if (s_ok and w_ok) else "MEDIUM", evidence={"safe_ok": s_ok, "wardrobe_ok": w_ok})


def _zones_in(items: list[Mapping[str, Any]], allowed: tuple[str, ...]) -> bool:
    return all(norm_upper((it.get("attributes") or {}).get("zone_in_room")) in allowed for it in items)


def _r0111(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    dress = c.fixtures("DRESSING_TABLE")
    baths = [r for r in c.rooms("TOILET") if any(k in (r.get("attributes") or {}) for k in ("attached_to_master", "zone_in_room"))]
    if not dress and not baths:
        return c.missing_opt(rule, "DRESSING_TABLE / attached_toilet")
    d_ok, t_ok = _zones_in(dress, ("E", "N")), _zones_in(baths, ("NW", "SE"))
    return c.emit(rule, "IDEAL" if (d_ok and t_ok) else "CONDITIONAL", severity="INFO", evidence={"dressing_ok": d_ok, "attached_toilet_ok": t_ok})


def _r0125(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    dins = c.rooms("DINING")
    if not dins:
        return c.missing_opt(rule, "rooms[DINING]")
    at = dins[0].get("attributes") or {}
    if not at:
        return c.missing_opt(rule, "rooms[DINING].attributes")
    if norm_upper(at.get("table_shape")) in ("OVAL", "EGG", "IRREGULAR"):
        return c.emit(rule, "DEFECT", severity="MEDIUM", evidence=dict(at))
    ok = norm_upper(at.get("table_shape")) == "RECTANGLE" and at.get("table_touches_wall") is False and norm_upper(at.get("fridge_zone")) == "SE" and norm_upper(at.get("mirror_wall")) in ("E", "N")
    return c.emit(rule, "IDEAL" if ok else "CONDITIONAL", severity="INFO", evidence=dict(at))


def _r0132(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    poojas = c.rooms("POOJA")
    if not poojas or not (poojas[0].get("attributes") or {}):
        return c.missing_opt(rule, "rooms[POOJA].attributes")
    at = poojas[0]["attributes"]
    if at.get("has_deceased_photos") is True or at.get("is_clean") is False:
        return c.emit(rule, "DEFECT", severity="HIGH", evidence=dict(at))
    ok = norm_upper(at.get("deity_wall")) == "E" and norm_upper(at.get("worshipper_facing")) == "E" and norm_upper(at.get("roof_shape")) == "PYRAMID" and norm_set(at.get("cupboard_walls")).issubset({"S", "W"})
    return c.emit(rule, "IDEAL" if ok else "CONDITIONAL", severity="INFO", evidence=dict(at))


def _r0142(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    tanks = c.fixtures("SEPTIC_TANK")
    if not tanks:
        return c.missing_opt(rule, "fixtures[SEPTIC_TANK]")
    bad = []
    for t in tanks:
        at = t.get("attributes") or {}
        if c.fix_dir8(t) != "NW" or at.get("touches_compound_wall") is True or at.get("touches_foundation") is True:
            bad.append(str(t["id"]))
    return c.emit(rule, "DEFECT" if bad else "IDEAL", severity="HIGH" if bad else "INFO", evidence={"bad_septic": bad})


def _r0145(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    stairs = c.fixtures("STAIRCASE")
    if not stairs:
        return c.missing_opt(rule, "fixtures[STAIRCASE]")
    at = stairs[0].get("attributes") or {}
    if not at:
        return c.missing_opt(rule, "staircase.attributes")
    checks = (
        norm_upper(at.get("rotation_direction")) == "CLOCKWISE",
        norm_upper(at.get("start_direction")) in ("N", "E"),
        norm_upper(at.get("end_direction")) in ("S", "W"),
        at.get("internal_opposite_entrance") is False,
        at.get("external_crosses_main_door") is False,
        at.get("under_space_occupied") is False,
    )
    ok = all(checks)
    return c.emit(rule, "IDEAL" if ok else "DEFECT", severity="INFO" if ok else "HIGH", evidence=dict(at))


def _r0146(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    stairs = c.fixtures("STAIRCASE")
    if not stairs:
        return c.missing_opt(rule, "fixtures[STAIRCASE]")
    s = stairs[0]
    d, at = c.fix_dir8(s), (s.get("attributes") or {})
    if d in ("NE", "CENTER"):
        return c.emit(rule, "DEFECT", severity="CRITICAL", evidence={"zone": d})
    if d in ("S", "W", "SW"):
        return c.emit(rule, "IDEAL", severity="INFO", evidence={"zone": d})
    if d in ("NW", "SE") and at.get("is_lightweight") is True:
        return c.emit(rule, "ACCEPTABLE", severity="INFO", evidence={"zone": d, "is_lightweight": True})
    return c.emit(rule, "CONDITIONAL", severity="INFO", evidence={"zone": d})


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


def _r0170(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any] | None:
    mirrors = c.fixtures("MIRROR")
    if not mirrors:
        return c.advisory(rule, False, "CONDITIONAL", {"mirrors_found": 0}, oq_ids=("OQ-043",))
    ok = all(norm_upper((m.get("attributes") or {}).get("shape")) in ("SQUARE", "RECTANGLE") and norm_upper((m.get("attributes") or {}).get("wall_side")) in ("E", "N") for m in mirrors)
    return c.advisory(rule, True, "IDEAL" if ok else "CONDITIONAL", {"mirror_count": len(mirrors)}, oq_ids=("OQ-043",))


def _r0196(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    checked = [r for r in c.rooms("BATH", "TOILET") if any(k in (r.get("attributes") or {}) for k in ("has_window", "has_ventilator"))]
    if not checked:
        return c.missing_opt(rule, "rooms[BATH/TOILET].attributes.has_window/has_ventilator")
    ok = all((r["attributes"].get("has_window") is False and r["attributes"].get("has_ventilator") is True) for r in checked)
    return c.emit(rule, "IDEAL" if ok else "DEFECT", severity="INFO" if ok else "LOW", evidence={"checked": len(checked), "ok": ok})


def _r0197(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    ext = [s for s in c.fixtures("STAIRCASE") if (s.get("attributes") or {}).get("is_external") is True]
    if not ext:
        return c.missing_opt(rule, "staircase[is_external=true]")
    at = ext[0]["attributes"]
    ok = at.get("touches_main_building") is False and norm_upper(at.get("start_direction")) == "N" and norm_upper(at.get("end_direction")) == "S" and float(at.get("width_feet", 0)) >= 2.5
    return c.emit(rule, "ACCEPTABLE" if ok else "CONDITIONAL", severity="INFO", evidence=dict(at))


def _r0198(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    sumps = c.fixtures("SUMP")
    area = c.plot_area_sqft()
    if not sumps or area is None or area > 600.0:
        return c.missing_opt(rule, "small_plot indoor N_OF_NE sump")
    at = sumps[0].get("attributes") or {}
    ok = norm_upper(at.get("sub_zone")) == "N_OF_NE" and at.get("is_inside_building") is True
    return c.emit(rule, "ACCEPTABLE" if ok else "CONDITIONAL", severity="INFO", evidence={"area_sqft": round(area, 2), **at})


FIXTURE_WATER_FIRE_HANDLERS: Dict[str, BK01Handler] = {
    "RULE-BK01-0001": _r0001, "RULE-BK01-0002": _r0002, "RULE-BK01-0005": _r0005,
    "RULE-BK01-0071": _r0071, "RULE-BK01-0072": _r0072, "RULE-BK01-0073": _r0073,
    "RULE-BK01-0074": _well_authority_rule("BRIHAT_SAMHITA"),
    "RULE-BK01-0075": _well_authority_rule("MAYAMATA"),
    "RULE-BK01-0076": _r0076, "RULE-BK01-0108": _r0108, "RULE-BK01-0109": _r0109,
    "RULE-BK01-0111": _r0111,
    "RULE-BK01-0113": _room_attrs_rule(("BATH",), eq={"geyser_zone": "SE"}),
    "RULE-BK01-0114": _room_attrs_rule(("BATH",), eq={"tap_shower_zone": "N", "drain_direction": "NE", "bathtub_side": "W", "bathtub_head_direction": "S", "washing_stone_zone": "NW", "floor_material": "STONE"}, in_map={"mirror_wall": frozenset({"E", "N"})}),
    "RULE-BK01-0117": _room_attrs_rule(("CHILDREN_ROOM", "STUDY_ROOM"), eq={"bed_zone": "SW", "bed_touches_wall": False, "bed_head_direction": "W", "study_facing_direction": "E"}, in_map={"desk_zone": frozenset({"E", "N"}), "door_wall": frozenset({"E", "N"})}),
    "RULE-BK01-0120": _room_attrs_rule(("GUEST_ROOM",), eq={"bed_zone": "SW", "bed_touches_wall": False, "bed_head_direction": "S", "table_wall": "E"}),
    "RULE-BK01-0122": _room_attrs_rule(("KITCHEN",), eq={"platform_wall": "E", "platform_touches_e_or_s_wall": False, "stove_zone": "SE", "cook_facing_direction": "E", "sink_zone": "NE", "drinking_water_zone": "NE", "exhaust_fan_wall": "E", "mirror_wall": "E", "cleaning_materials_zone": "NW", "heavy_grain_stock_zone": "SW"}, in_map={"door_sub_zone": frozenset({"N_OF_NE", "W_OF_NW"}), "loft_walls": frozenset({"S", "W"})}),
    "RULE-BK01-0125": _r0125,
    "RULE-BK01-0127": _room_attrs_rule(("DINING",), in_map={"wall_painting_subjects": frozenset({"RISING_SUN", "NATURE_CALM"})}, forb={"wall_painting_subjects": "WILD_ANIMALS"}),
    "RULE-BK01-0129": _room_attrs_rule(("LIVING_ROOM",), eq={"door_sub_zone": "E_OF_NE", "spacious_on_right_at_entry": True, "master_seat_zone": "SW", "deity_photo_zone": "NE", "center_has_heavy_loads": False}, in_map={"heavy_furniture_zones": frozenset({"S", "W"}), "light_furniture_zones": frozenset({"E", "N"}), "master_seat_facing": frozenset({"E", "N"})}, forb={"center_has_heavy_loads": True}, defect_on_fail=True),
    "RULE-BK01-0132": _r0132,
    "RULE-BK01-0134": _room_attrs_rule(("GRANARY", "STORE_ASSETS"), eq={"oils_dairy_zone": "SE", "heavy_provisions_zone": "SW", "daily_grains_zone": "NW"}, in_map={"loft_walls": frozenset({"S", "W"})}),
    "RULE-BK01-0136": _room_attrs_rule(("TOILET",), eq={"seat_axis": "N_S"}, in_map={"mirror_walls": frozenset({"N", "E"})}),
    "RULE-BK01-0139": _room_attrs_rule((), forb={"bed_in_center": True, "door_zone": "SW", "sleep_head_direction": "N", "bed_under_beam": True}, in_map={"storage_walls": frozenset({"S", "W"})}, defect_on_fail=True),
    "RULE-BK01-0142": _r0142, "RULE-BK01-0145": _r0145, "RULE-BK01-0146": _r0146,
    "RULE-BK01-0149": _room_attrs_rule(("VERANDAH",), eq={"expanse_right_gt_left_at_entry": True, "shoe_rack_zone": "NW"}, in_map={"mirror_walls": frozenset({"E", "N"}), "furniture_zones": frozenset({"S", "W"}), "large_window_walls": frozenset({"N", "E"})}),
    "RULE-BK01-0155": _room_attrs_rule((), eq={"guest_seating_zone": "NW", "adult_sleep_head": "S", "child_sleep_head": "W"}, forb={"ne_corner_has_loads": True}, defect_on_fail=True),
    "RULE-BK01-0159": _r0159,
    "RULE-BK01-0162": _room_attrs_rule((), eq={"furniture_clears_n_e_and_brahmasthana": True, "has_negative_wall_art": False}, forb={"has_negative_wall_art": True}, defect_on_fail=True),
    "RULE-BK01-0170": _r0170,
    "RULE-BK01-0178": _room_attrs_rule((), in_map={"master_seating_sub_zone": frozenset({"S_OF_SW", "W_OF_SW"}), "family_seating_facing": frozenset({"E", "N"})}),
    "RULE-BK01-0179": _room_attrs_rule(("LIVING_ROOM",), forb={"has_prohibited_art": True}, in_map={"deceased_photos_wall": frozenset({"S", "NONE"})}, defect_on_fail=True),
    "RULE-BK01-0196": _r0196, "RULE-BK01-0197": _r0197, "RULE-BK01-0198": _r0198,
}
