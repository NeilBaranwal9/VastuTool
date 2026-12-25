"""BK-01 domain evaluators: ROOM_PLACEMENT (29), COLOR (7) = 36 rules."""

from __future__ import annotations

from typing import Any, Dict, Mapping, Tuple

from .helpers import BK01Context, BK01Handler, norm_upper


def _classify_zone_rooms(c: BK01Context, rooms: list[Mapping[str, Any]], tset: set[str], fbset: set[str], frset: set[str]) -> tuple[list, list, list, list]:
    hits, fbs, bads, other = [], [], [], []
    for r in rooms:
        d = c.room_dir8(r)
        rec = {"room_id": str(r["id"]), "type": r["type"], "direction_8": d}
        bucket = bads if d in frset else (hits if d in tset else (fbs if d in fbset else other))
        bucket.append(rec)
    return hits, fbs, bads, other


def _zone_room_rule(
    target_zones: Tuple[str, ...], room_types: Tuple[str, ...], *,
    fallback_zones: Tuple[str, ...] = (), forbid_zones: Tuple[str, ...] = (), defect_severity: str = "HIGH",
) -> BK01Handler:
    tset, fbset, frset = set(target_zones), set(fallback_zones), set(forbid_zones)

    def _fn(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
        rooms = c.rooms(*room_types)
        if not rooms:
            return c.missing_opt(rule, f"rooms[type in {room_types}]")
        hits, fbs, bads, other = _classify_zone_rooms(c, rooms, tset, fbset, frset)
        if bads:
            st, sev = "DEFECT", defect_severity
        elif not other and hits:
            st, sev = "IDEAL", "INFO"
        else:
            st, sev = ("ACCEPTABLE" if (not other and fbs) else "CONDITIONAL"), "INFO"
        return c.emit(rule, st, severity=sev, evidence={"ideal": hits, "acceptable": fbs, "defects": bads, "other": other})
    return _fn


def _room_color_rule(room_types: Tuple[str, ...], allowed: Tuple[str, ...]) -> BK01Handler:
    allow_set = set(allowed)

    def _fn(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any] | None:
        rooms = c.rooms(*room_types)
        if not rooms:
            return c.advisory(rule, False, "CONDITIONAL", {"room_types": list(room_types), "allowed": list(allowed)}, oq_ids=("OQ-033",))
        cols = [norm_upper(col) for r in rooms for col in (r.get("wall_colors") or [])]
        if not cols:
            return c.advisory(rule, False, "CONDITIONAL", {"room_ids": [str(r["id"]) for r in rooms], "allowed": list(allowed)}, oq_ids=("OQ-033",))
        ok = all(col in allow_set for col in cols)
        return c.advisory(rule, True, "IDEAL" if ok else "CONDITIONAL", {"colors_found": cols, "allowed": list(allowed)}, oq_ids=("OQ-033",))
    return _fn


def _r0082(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    garages = c.rooms("GARAGE")
    if not garages:
        return c.missing_opt(rule, "rooms[type=GARAGE]")
    ok_l, bad_l = [], []
    for g in garages:
        d, at = c.room_dir8(g), (g.get("attributes") or {})
        ok = d in ("NW", "SE") and at.get("touches_compound_wall", True) is True and at.get("touches_main_building", False) is False
        (ok_l if ok else bad_l).append({"room_id": str(g["id"]), "direction_8": d, "touches_main": at.get("touches_main_building")})
    return c.emit(rule, "IDEAL" if not bad_l else "DEFECT", severity="INFO" if not bad_l else "MEDIUM", evidence={"ideal": ok_l, "defects": bad_l})


def _ne_room_partition(items: list[Mapping[str, Any]], c: BK01Context) -> tuple[list[str], list[str]]:
    ne_items = [r for r in items if c.room_dir8(r) == "NE"]
    bad = [str(r["id"]) for r in ne_items if norm_upper(r["type"]) == "HEAVY_STORAGE"]
    good = [str(r["id"]) for r in ne_items if norm_upper(r["type"]) != "HEAVY_STORAGE"]
    return good, bad


def _r0084(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    items = c.rooms("POOJA", "VERANDAH", "PORTICO", "HEAVY_STORAGE")
    if not items:
        return c.missing_opt(rule, "rooms[POOJA/VERANDAH/PORTICO/HEAVY_STORAGE]")
    good, bad = _ne_room_partition(items, c)
    st = "DEFECT" if bad else ("IDEAL" if good else "CONDITIONAL")
    return c.emit(rule, st, severity="HIGH" if bad else "INFO", evidence={"ne_ideal": good, "ne_heavy_defects": bad})


def _is_nw_or_guest(c: BK01Context, room: Mapping[str, Any], nw_types: Tuple[str, ...]) -> bool:
    return c.room_dir8(room) == "NW" or norm_upper(room["type"]) in nw_types


def _nw_room_partition(c: BK01Context, rooms: list[Mapping[str, Any]], nw_types: Tuple[str, ...]) -> tuple[list[str], list[str]]:
    nw_rooms = [r for r in rooms if c.room_dir8(r) == "NW"]
    bad = [str(r["id"]) for r in nw_rooms if (r.get("attributes") or {}).get("primary_occupant_is_child") is True]
    good = [str(r["id"]) for r in nw_rooms if norm_upper(r["type"]) in nw_types]
    return good, bad


def _r0119(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    nw_types = ("GUEST_ROOM", "NEWLYWEDS_ROOM")
    rooms = [r for r in c.all_rooms if _is_nw_or_guest(c, r, nw_types)]
    if not rooms:
        return c.missing_opt(rule, "rooms[GUEST_ROOM/NEWLYWEDS_ROOM or NW]")
    good, bad = _nw_room_partition(c, rooms, nw_types)
    st = "DEFECT" if bad else ("IDEAL" if good else "CONDITIONAL")
    return c.emit(rule, st, severity="MEDIUM" if bad else "INFO", evidence={"ideal": good, "child_in_nw_defects": bad})


def _r0124(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    dinings = c.rooms("DINING")
    if not dinings:
        return c.missing_opt(rule, "rooms[type=DINING]")
    kits = c.rooms("KITCHEN")
    kdir = c.room_dir8(kits[0]) if kits else None
    d = c.room_dir8(dinings[0])
    if (kdir == "SE" and d == "E") or (kdir == "NW" and d == "W"):
        st = "IDEAL"
    elif d in ("E", "W"):
        st = "ACCEPTABLE"
    else:
        st = "CONDITIONAL"
    return c.emit(rule, st, severity="INFO", evidence={"dining_dir": d, "kitchen_dir": kdir})


def _r0128(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    lrs = c.rooms("LIVING_ROOM")
    if not lrs:
        return c.missing_opt(rule, "rooms[type=LIVING_ROOM]")
    kona = any((r.get("attributes") or {}).get("inner_wall_on_konasutra") is True for r in lrs)
    if kona:
        return c.emit(rule, "DEFECT", severity="HIGH", evidence={"inner_wall_on_konasutra": True})
    ok = all(c.room_dir8(r) in ("N", "E", "NE") for r in lrs)
    return c.emit(rule, "IDEAL" if ok else "CONDITIONAL", severity="INFO", evidence={"dirs": [c.room_dir8(r) for r in lrs]})


def _eval_pooja_state(d: str, at: Dict[str, Any], vbig: bool) -> tuple[str, str]:
    if at.get("inside_bedroom") is True:
        return "DEFECT", "CRITICAL"
    if at.get("inside_kitchen") is True:
        ok_k = norm_upper(at.get("sub_zone_in_kitchen")) == "NE" and norm_upper(at.get("deity_facing_direction")) == "W"
        return ("ACCEPTABLE", "INFO") if ok_k else ("DEFECT", "HIGH")
    if (vbig and d == "CENTER") or d in ("NE", "E", "N"):
        return "IDEAL", "INFO"
    return "CONDITIONAL", "INFO"


def _r0131(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any] | None:
    poojas = c.rooms("POOJA")
    if not poojas:
        return c.advisory(rule, False, "CONDITIONAL", {"rooms_found": 0})
    at, d = (poojas[0].get("attributes") or {}), c.room_dir8(poojas[0])
    vbig = bool((c.plot.get("site_flags") or {}).get("is_very_big_plot"))
    st, sev = _eval_pooja_state(d, at, vbig)
    return c.advisory(rule, True, st, {"direction_8": d, "inside_bedroom": at.get("inside_bedroom"), "very_big_plot": vbig}, severity=sev)


def _r0138(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    beds = c.rooms("BEDROOM", "MASTER_BEDROOM")
    if not beds:
        return c.missing_opt(rule, "rooms[BEDROOM/MASTER_BEDROOM]")
    se_beds = [str(r["id"]) for r in beds if c.room_dir8(r) == "SE"]
    return c.emit(rule, "DEFECT" if se_beds else "ACCEPTABLE", severity="HIGH" if se_beds else "INFO", evidence={"se_bedrooms": se_beds})


def _r0143(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    ports = c.fixtures("PORTICO", "PARKING", "CAR_PARKING")
    if not ports:
        return c.missing_opt(rule, "fixtures[PORTICO/PARKING]")
    p = ports[0]
    d, at = c.fix_dir8(p), (p.get("attributes") or {})
    if d in ("NE", "SW"):
        return c.emit(rule, "DEFECT", severity="HIGH", evidence={"portico_zone": d})
    drop = float(at.get("portico_roof_drop_feet", -1.0))
    ok = d in ("N", "E") and norm_upper(p.get("facing_direction")) in ("N", "E") and 1.0 <= drop <= 2.0 and at.get("portico_touches_main_building") is False
    return c.emit(rule, "IDEAL" if ok else "CONDITIONAL", severity="INFO", evidence={"portico_zone": d, "drop_ft": drop})


def _basement_heights_match(gf_h: Any, bh: Any) -> bool:
    return gf_h is not None and bh is not None and float(bh) == float(gf_h)


def _basement_spec(env: Mapping[str, Any]) -> tuple[str, bool, Any]:
    b = env.get("basement") or env
    return norm_upper(b.get("zone") or env.get("basement_zone")), b.get("is_residential_use") is True, b.get("height")


def _r0144(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    env = c.plot.get("building_envelope") or {}
    if "basement_zone" not in env and "basement" not in env:
        return c.missing_opt(rule, "plot.building_envelope.basement")
    z, res, bh = _basement_spec(env)
    if z == "SW" or res:
        return c.emit(rule, "DEFECT", severity="CRITICAL", evidence={"zone": z, "is_residential_use": res})
    gf_h = (c.plot.get("level_profile") or {}).get("ground_floor_height")
    st = "IDEAL" if (z in ("N", "E", "NE") and _basement_heights_match(gf_h, bh)) else "CONDITIONAL"
    return c.emit(rule, st, severity="INFO", evidence={"zone": z, "height": bh, "ground_floor_height": gf_h})


def _r0161(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    if norm_upper(c.prop["property"].get("building_type")) not in ("FLAT", "APARTMENT"):
        return c.missing_opt(rule, "property.building_type==APARTMENT")
    checks = {
        "p1_sw_master": any(c.room_dir8(r) == "SW" for r in c.rooms("MASTER_BEDROOM")),
        "p2_se_nw_kitchen": any(c.room_dir8(r) in ("SE", "NW") for r in c.rooms("KITCHEN")),
        "p3_e_of_ne_entry": any(norm_upper((o.get("attributes") or {}).get("sub_zone")) == "E_OF_NE" for o in c.main_doors()),
        "p4_ne_openings": any((o.get("attributes") or {}).get("openings_n_e_gt_s_w") is True for o in c.all_openings),
    }
    score = sum(checks.values())
    return c.emit(rule, "IDEAL" if score == 4 else "CONDITIONAL", severity="INFO" if score >= 2 else "CRITICAL", evidence=checks)


def _r0171(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    pr = c.prop["property"]
    if not pr.get("is_partially_rented"):
        return c.missing_opt(rule, "property.is_partially_rented")
    oz = norm_upper(pr.get("owner_retained_zone"))
    st = "IDEAL" if oz == "SW" else ("DEFECT" if oz == "NW" else "CONDITIONAL")
    return c.emit(rule, st, severity="HIGH" if st == "DEFECT" else "INFO", evidence={"owner_retained_zone": oz})


def _r0185(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    expected = {"DINING": "S", "TREASURY": "N", "KITCHEN": "SE", "GRANARY": "NW", "POOJA": "NE", "BATH": "E", "MASTER_BEDROOM": "SW", "CHILDREN_ROOM": "W", "LIVING_ROOM": "CENTER"}
    matched, other = [], []
    for r in c.all_rooms:
        t = norm_upper(r["type"])
        if t in expected:
            d = c.room_dir8(r)
            (matched if d == expected[t] else other).append({"room_id": str(r["id"]), "type": t, "dir": d, "expected": expected[t]})
    if not matched and not other:
        return c.missing_opt(rule, "rooms[]")
    return c.emit(rule, "IDEAL" if (matched and not other) else "CONDITIONAL", severity="INFO", evidence={"matched": matched, "other": other})


def _is_nw_circular_stair(c: BK01Context, stair: Mapping[str, Any]) -> bool:
    return c.fix_dir8(stair) == "NW" and norm_upper((stair.get("attributes") or {}).get("shape")) == "CIRCULAR"


def _r0194(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    in_ne = any((p.get("attributes") or {}).get("in_cellar_ne") is True for p in c.fixtures("PARKING", "PORTICO"))
    nw_circ = any(_is_nw_circular_stair(c, s) for s in c.fixtures("STAIRCASE"))
    if not (in_ne or nw_circ):
        return c.missing_opt(rule, "NE cellar parking / NW circular stair")
    oqs = ("OQ-046",) if in_ne else ()
    return c.emit(rule, "CONDITIONAL" if in_ne else "ACCEPTABLE", severity="MEDIUM" if in_ne else "INFO", evidence={"in_cellar_ne": in_ne, "nw_circular_stair": nw_circ}, open_questions=oqs)


def _r0195(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    flags = {
        "se_parking": any(c.fix_dir8(p) == "SE" for p in c.fixtures("PARKING", "PORTICO")),
        "se_stair": any(c.fix_dir8(s) == "SE" for s in c.fixtures("STAIRCASE")),
        "n_of_ne_sump": any(norm_upper((w.get("attributes") or {}).get("sub_zone")) == "N_OF_NE" for w in c.fixtures("SUMP", "WELL")),
    }
    if not any(flags.values()):
        return c.missing_opt(rule, "SE parking / SE stair / N_OF_NE sump")
    return c.emit(rule, "ACCEPTABLE" if all(flags.values()) else "CONDITIONAL", severity="INFO", evidence=flags)


def _r0201(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    area = c.plot_area_sqft()
    if area is None or area < 10000.0:
        return c.missing_opt(rule, "plot >= 10000 sq.ft")
    req = (("POOJA", "CENTER"), ("MASTER_BEDROOM", "SW"), ("STUDY_ROOM", "NE"), ("GARAGE", "NW"))
    ok = all(any(c.room_dir8(r) == z for r in c.rooms(rt)) for rt, z in req)
    return c.emit(rule, "IDEAL" if ok else "CONDITIONAL", severity="INFO", evidence={"area_sqft": round(area, 2), "matched_all": ok})


ROOM_COLOR_HANDLERS: Dict[str, BK01Handler] = {
    "RULE-BK01-0065": _zone_room_rule(("CENTER",), ("FAMILY_DEITY_TEMPLE",)),
    "RULE-BK01-0082": _r0082,
    "RULE-BK01-0083": _zone_room_rule(("N",), ("TREASURY",)),
    "RULE-BK01-0084": _r0084,
    "RULE-BK01-0085": _zone_room_rule(("E",), ("BATH", "DINING")),
    "RULE-BK01-0086": _zone_room_rule(("SE",), ("KITCHEN", "GARAGE")),
    "RULE-BK01-0087": _zone_room_rule(("S",), ("BEDROOM", "DINING")),
    "RULE-BK01-0088": _zone_room_rule(("SW",), ("MASTER_BEDROOM", "DRESSING_ROOM", "STORE_ASSETS")),
    "RULE-BK01-0089": _zone_room_rule(("W",), ("CHILDREN_ROOM", "STUDY_ROOM")),
    "RULE-BK01-0090": _zone_room_rule(("NW",), ("GRANARY", "TOILET", "ANIMAL_SHED", "GARAGE", "GUEST_ROOM")),
    "RULE-BK01-0116": _zone_room_rule(("W", "N"), ("CHILDREN_ROOM", "STUDY_ROOM")),
    "RULE-BK01-0118": _room_color_rule(("CHILDREN_ROOM", "KIDS_BEDROOM", "STUDY_ROOM"), ("GREEN",)),
    "RULE-BK01-0119": _r0119,
    "RULE-BK01-0121": _zone_room_rule(("SE",), ("KITCHEN",), fallback_zones=("NW",), forbid_zones=("NE", "SW", "N", "E", "S", "W", "CENTER"), defect_severity="CRITICAL"),
    "RULE-BK01-0123": _room_color_rule(("KITCHEN",), ("PINK", "SOFT_PINK", "ORANGE")),
    "RULE-BK01-0124": _r0124,
    "RULE-BK01-0126": _room_color_rule(("DINING",), ("PINK", "SOFT_PINK", "ORANGE", "CREAM")),
    "RULE-BK01-0128": _r0128,
    "RULE-BK01-0130": _room_color_rule(("LIVING_ROOM",), ("WHITE", "BLUE", "SOFT_BLUE", "GREEN", "SOFT_GREEN")),
    "RULE-BK01-0131": _r0131,
    "RULE-BK01-0133": _room_color_rule(("POOJA",), ("WHITE", "BLUE", "SOFT_BLUE")),
    "RULE-BK01-0135": _zone_room_rule(("NW",), ("TOILET",), fallback_zones=("SE",), forbid_zones=("NE", "SW", "CENTER"), defect_severity="CRITICAL"),
    "RULE-BK01-0137": _room_color_rule(("TOILET",), ("WHITE", "CREAM", "OFF_WHITE", "LIGHT")),
    "RULE-BK01-0138": _r0138,
    "RULE-BK01-0140": _room_color_rule(("BEDROOM", "MASTER_BEDROOM", "STUDY_ROOM"), ("BLUE", "TRUE_BLUE", "GREEN", "SOFT_GREEN")),
    "RULE-BK01-0143": _r0143, "RULE-BK01-0144": _r0144,
    "RULE-BK01-0148": _zone_room_rule(("E", "N"), ("VERANDAH",)),
    "RULE-BK01-0152": _zone_room_rule(("S", "W"), ("MEZZANINE",), forbid_zones=("N", "E", "NE", "SE", "SW", "NW", "CENTER"), defect_severity="MEDIUM"),
    "RULE-BK01-0161": _r0161, "RULE-BK01-0171": _r0171, "RULE-BK01-0185": _r0185,
    "RULE-BK01-0194": _r0194, "RULE-BK01-0195": _r0195,
    "RULE-BK01-0200": _zone_room_rule(("N", "S"), ("TREASURY", "STUDY_ROOM", "MUSIC_ROOM", "DINING")),
    "RULE-BK01-0201": _r0201,
}
