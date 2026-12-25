"""BK-01 domain evaluators: FIXTURE (23), WATER_FIRE (14) = 37 rules (incl. ADR-004)."""

from __future__ import annotations

from typing import Any, Dict, Mapping, Tuple

from .helpers import BK01Context, BK01Handler, check_sub_attrs, norm_set, norm_upper
from .water_fire_rules import WATER_FIRE_HANDLERS


def _room_attrs_status(bad_l: list[str], defect_on_fail: bool, rule: Dict[str, Any]) -> tuple[str, str]:
    if not bad_l:
        return "IDEAL", "INFO"
    return ("DEFECT", rule["evaluation"]["severity"]) if defect_on_fail else ("CONDITIONAL", "INFO")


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
        st, sev = _room_attrs_status(bad_l, defect_on_fail, rule)
        return c.emit(rule, st, severity=sev, evidence={"passed": ok_l, "failed": bad_l})
    return _fn


def _bed_is_master(fix: Mapping[str, Any]) -> bool:
    return (fix.get("attributes") or {}).get("room_type") in ("MASTER_BEDROOM", None)


def _bed_ideal(at: Mapping[str, Any], head: str) -> bool:
    return norm_upper(at.get("zone_in_room")) == "SW" and at.get("touches_wall") is False and head == "S"


def _r0108(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    beds = [f for f in c.fixtures("BED", "COT") if _bed_is_master(f)]
    if not beds:
        return c.missing_opt(rule, "fixtures[BED/COT]")
    b, at = beds[0], (beds[0].get("attributes") or {})
    head = norm_upper(b.get("facing_direction") or at.get("head_direction"))
    ok = _bed_ideal(at, head)
    return c.emit(rule, "IDEAL" if ok else "CONDITIONAL", severity="INFO", evidence={"fixture_id": str(b["id"]), "zone_in_room": at.get("zone_in_room"), "head": head})


def _safe_ok(s: Mapping[str, Any]) -> bool:
    at = s.get("attributes") or {}
    return norm_upper(at.get("zone_in_room")) == "SW" and norm_upper(s.get("facing_direction") or at.get("facing_open_direction")) == "N"


def _wardrobe_ok(w: Mapping[str, Any]) -> bool:
    return norm_upper((w.get("attributes") or {}).get("zone_in_room")) == "NW"


def _r0109(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    safes, wards = c.fixtures("SAFE", "CASH_SAFE"), c.fixtures("WARDROBE", "CUPBOARD")
    if not safes and not wards:
        return c.missing_opt(rule, "fixtures[SAFE/WARDROBE]")
    s_ok, w_ok = all(_safe_ok(s) for s in safes), all(_wardrobe_ok(w) for w in wards)
    ok = s_ok and w_ok
    return c.emit(rule, "IDEAL" if ok else "DEFECT", severity="INFO" if ok else "MEDIUM", evidence={"safe_ok": s_ok, "wardrobe_ok": w_ok})


def _zones_in(items: list[Mapping[str, Any]], allowed: tuple[str, ...]) -> bool:
    return all(norm_upper((it.get("attributes") or {}).get("zone_in_room")) in allowed for it in items)


def _attached_toilets(c: BK01Context) -> list[Mapping[str, Any]]:
    return [r for r in c.rooms("TOILET") if any(k in (r.get("attributes") or {}) for k in ("attached_to_master", "zone_in_room"))]


def _r0111(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    dress, baths = c.fixtures("DRESSING_TABLE"), _attached_toilets(c)
    if not dress and not baths:
        return c.missing_opt(rule, "DRESSING_TABLE / attached_toilet")
    d_ok, t_ok = _zones_in(dress, ("E", "N")), _zones_in(baths, ("NW", "SE"))
    return c.emit(rule, "IDEAL" if (d_ok and t_ok) else "CONDITIONAL", severity="INFO", evidence={"dressing_ok": d_ok, "attached_toilet_ok": t_ok})


def _dining_ideal(at: Mapping[str, Any]) -> bool:
    return (
        norm_upper(at.get("table_shape")) == "RECTANGLE"
        and at.get("table_touches_wall") is False
        and norm_upper(at.get("fridge_zone")) == "SE"
        and norm_upper(at.get("mirror_wall")) in ("E", "N")
    )


def _r0125(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    dins = c.rooms("DINING")
    if not dins:
        return c.missing_opt(rule, "rooms[DINING]")
    at = dins[0].get("attributes") or {}
    if not at:
        return c.missing_opt(rule, "rooms[DINING].attributes")
    if norm_upper(at.get("table_shape")) in ("OVAL", "EGG", "IRREGULAR"):
        return c.emit(rule, "DEFECT", severity="MEDIUM", evidence=dict(at))
    return c.emit(rule, "IDEAL" if _dining_ideal(at) else "CONDITIONAL", severity="INFO", evidence=dict(at))


def _pooja_attrs_ideal(at: Mapping[str, Any]) -> bool:
    return (
        norm_upper(at.get("deity_wall")) == "E"
        and norm_upper(at.get("worshipper_facing")) == "E"
        and norm_upper(at.get("roof_shape")) == "PYRAMID"
        and norm_set(at.get("cupboard_walls")).issubset({"S", "W"})
    )


def _r0132(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    poojas = c.rooms("POOJA")
    if not poojas or not (poojas[0].get("attributes") or {}):
        return c.missing_opt(rule, "rooms[POOJA].attributes")
    at = poojas[0]["attributes"]
    if at.get("has_deceased_photos") is True or at.get("is_clean") is False:
        return c.emit(rule, "DEFECT", severity="HIGH", evidence=dict(at))
    return c.emit(rule, "IDEAL" if _pooja_attrs_ideal(at) else "CONDITIONAL", severity="INFO", evidence=dict(at))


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


def _r0170(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any] | None:
    mirrors = c.fixtures("MIRROR")
    if not mirrors:
        return c.advisory(rule, False, "CONDITIONAL", {"mirrors_found": 0}, oq_ids=("OQ-043",))
    ok = all(norm_upper((m.get("attributes") or {}).get("shape")) in ("SQUARE", "RECTANGLE") and norm_upper((m.get("attributes") or {}).get("wall_side")) in ("E", "N") for m in mirrors)
    return c.advisory(rule, True, "IDEAL" if ok else "CONDITIONAL", {"mirror_count": len(mirrors)}, oq_ids=("OQ-043",))


def _bath_vent_checked(c: BK01Context) -> list[Mapping[str, Any]]:
    return [r for r in c.rooms("BATH", "TOILET") if any(k in (r.get("attributes") or {}) for k in ("has_window", "has_ventilator"))]


def _bath_vent_ok(room: Mapping[str, Any]) -> bool:
    at = room["attributes"]
    return at.get("has_window") is False and at.get("has_ventilator") is True


def _r0196(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    checked = _bath_vent_checked(c)
    if not checked:
        return c.missing_opt(rule, "rooms[BATH/TOILET].attributes.has_window/has_ventilator")
    ok = all(_bath_vent_ok(r) for r in checked)
    return c.emit(rule, "IDEAL" if ok else "DEFECT", severity="INFO" if ok else "LOW", evidence={"checked": len(checked), "ok": ok})


def _ext_stair_ok(at: Mapping[str, Any]) -> bool:
    return (
        at.get("touches_main_building") is False
        and norm_upper(at.get("start_direction")) == "N"
        and norm_upper(at.get("end_direction")) == "S"
        and float(at.get("width_feet", 0)) >= 2.5
    )


def _r0197(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    ext = [s for s in c.fixtures("STAIRCASE") if (s.get("attributes") or {}).get("is_external") is True]
    if not ext:
        return c.missing_opt(rule, "staircase[is_external=true]")
    at = ext[0]["attributes"]
    return c.emit(rule, "ACCEPTABLE" if _ext_stair_ok(at) else "CONDITIONAL", severity="INFO", evidence=dict(at))


FIXTURE_WATER_FIRE_HANDLERS: Dict[str, BK01Handler] = {
    **WATER_FIRE_HANDLERS,
    "RULE-BK01-0108": _r0108, "RULE-BK01-0109": _r0109, "RULE-BK01-0111": _r0111,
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
    "RULE-BK01-0145": _r0145, "RULE-BK01-0146": _r0146,
    "RULE-BK01-0149": _room_attrs_rule(("VERANDAH",), eq={"expanse_right_gt_left_at_entry": True, "shoe_rack_zone": "NW"}, in_map={"mirror_walls": frozenset({"E", "N"}), "furniture_zones": frozenset({"S", "W"}), "large_window_walls": frozenset({"N", "E"})}),
    "RULE-BK01-0155": _room_attrs_rule((), eq={"guest_seating_zone": "NW", "adult_sleep_head": "S", "child_sleep_head": "W"}, forb={"ne_corner_has_loads": True}, defect_on_fail=True),
    "RULE-BK01-0162": _room_attrs_rule((), eq={"furniture_clears_n_e_and_brahmasthana": True, "has_negative_wall_art": False}, forb={"has_negative_wall_art": True}, defect_on_fail=True),
    "RULE-BK01-0170": _r0170,
    "RULE-BK01-0178": _room_attrs_rule((), in_map={"master_seating_sub_zone": frozenset({"S_OF_SW", "W_OF_SW"}), "family_seating_facing": frozenset({"E", "N"})}),
    "RULE-BK01-0179": _room_attrs_rule(("LIVING_ROOM",), forb={"has_prohibited_art": True}, in_map={"deceased_photos_wall": frozenset({"S", "NONE"})}, defect_on_fail=True),
    "RULE-BK01-0196": _r0196, "RULE-BK01-0197": _r0197,
}
