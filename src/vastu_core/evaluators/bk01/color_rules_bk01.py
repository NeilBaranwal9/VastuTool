"""BK-01 color & special-property evaluators (split from room_color_rules.py)."""

from __future__ import annotations

from typing import Any, Dict, Mapping, Tuple

from .helpers import BK01Context, BK01Handler, norm_upper


def _room_colors_upper(rooms: list[Mapping[str, Any]]) -> list[str]:
    return [norm_upper(col) for r in rooms for col in (r.get("wall_colors") or [])]


def _room_color_rule(room_types: Tuple[str, ...], allowed: Tuple[str, ...]) -> BK01Handler:
    allow_set = set(allowed)

    def _fn(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any] | None:
        rooms = c.rooms(*room_types)
        if not rooms:
            return c.advisory(rule, False, "CONDITIONAL", {"room_types": list(room_types), "allowed": list(allowed)}, oq_ids=("OQ-033",))
        cols = _room_colors_upper(rooms)
        if not cols:
            return c.advisory(rule, False, "CONDITIONAL", {"room_ids": [str(r["id"]) for r in rooms], "allowed": list(allowed)}, oq_ids=("OQ-033",))
        ok = all(col in allow_set for col in cols)
        return c.advisory(rule, True, "IDEAL" if ok else "CONDITIONAL", {"colors_found": cols, "allowed": list(allowed)}, oq_ids=("OQ-033",))
    return _fn


def _apt_checks(c: BK01Context) -> Dict[str, bool]:
    return {
        "p1_sw_master": any(c.room_dir8(r) == "SW" for r in c.rooms("MASTER_BEDROOM")),
        "p2_se_nw_kitchen": any(c.room_dir8(r) in ("SE", "NW") for r in c.rooms("KITCHEN")),
        "p3_e_of_ne_entry": any(norm_upper((o.get("attributes") or {}).get("sub_zone")) == "E_OF_NE" for o in c.main_doors()),
        "p4_ne_openings": any((o.get("attributes") or {}).get("openings_n_e_gt_s_w") is True for o in c.all_openings),
    }


def _r0161(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    if norm_upper(c.prop["property"].get("building_type")) not in ("FLAT", "APARTMENT"):
        return c.missing_opt(rule, "property.building_type==APARTMENT")
    checks = _apt_checks(c)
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


def _has_ne_cellar_parking(c: BK01Context) -> bool:
    return any((p.get("attributes") or {}).get("in_cellar_ne") is True for p in c.fixtures("PARKING", "PORTICO"))


def _r0194(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    in_ne = _has_ne_cellar_parking(c)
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


COLOR_SPECIAL_HANDLERS: Dict[str, BK01Handler] = {
    "RULE-BK01-0118": _room_color_rule(("CHILDREN_ROOM", "KIDS_BEDROOM", "STUDY_ROOM"), ("GREEN",)),
    "RULE-BK01-0123": _room_color_rule(("KITCHEN",), ("PINK", "SOFT_PINK", "ORANGE")),
    "RULE-BK01-0126": _room_color_rule(("DINING",), ("PINK", "SOFT_PINK", "ORANGE", "CREAM")),
    "RULE-BK01-0130": _room_color_rule(("LIVING_ROOM",), ("WHITE", "BLUE", "SOFT_BLUE", "GREEN", "SOFT_GREEN")),
    "RULE-BK01-0133": _room_color_rule(("POOJA",), ("WHITE", "BLUE", "SOFT_BLUE")),
    "RULE-BK01-0137": _room_color_rule(("TOILET",), ("WHITE", "CREAM", "OFF_WHITE", "LIGHT")),
    "RULE-BK01-0140": _room_color_rule(("BEDROOM", "MASTER_BEDROOM", "STUDY_ROOM"), ("BLUE", "TRUE_BLUE", "GREEN", "SOFT_GREEN")),
    "RULE-BK01-0161": _r0161,
    "RULE-BK01-0171": _r0171,
    "RULE-BK01-0185": _r0185,
    "RULE-BK01-0194": _r0194,
    "RULE-BK01-0195": _r0195,
    "RULE-BK01-0201": _r0201,
}
