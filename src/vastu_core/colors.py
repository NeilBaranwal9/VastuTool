"""Dedicated deterministic room color recommendation engine (CONFLICT-011/012/013/019)."""

from __future__ import annotations

from typing import Any, Dict, List, Mapping, Tuple

from .evaluators.tables_bk02 import BK02_ZONE_PALETTES
from .evaluators.tables_bk03 import BK03_COLOR_MATRICES
from .models import GeometryResult, ZONE_16_TO_ELEMENT

# Room-function-first palettes from BK-01/BK-02 (used when color_precedence_mode == ROOM_FUNCTION_FIRST)
ROOM_FUNCTION_PALETTES: Mapping[str, Tuple[str, ...]] = {
    "KITCHEN": ("PINK", "ORANGE"),
    "DINING": ("PINK", "ORANGE", "CREAM"),
    "LIVING_ROOM": ("WHITE", "BLUE", "GREEN"),
    "POOJA": ("WHITE", "BLUE"),
    "MASTER_BEDROOM": ("BLUE",),
    "BEDROOM": ("BLUE",),
    "KIDS_BEDROOM": ("GREEN",),
    "STUDY_ROOM": ("GREEN",),
    "TOILET": ("WHITE", "CREAM", "OFF_WHITE"),
}


def _bk03_sets(zone_16: str, element_5: str) -> Tuple[list[str], list[str], list[str]]:
    allowed: list[str] = ["CREAM"]
    forbidden: list[str] = []
    citations = ["[BK-03 | p.007]", "[BK-03 | p.008]"]
    for col in ("BLUE", "GREEN", "RED", "YELLOW", "WHITE"):
        mat = BK03_COLOR_MATRICES[col]
        if zone_16 in mat["allow"]:
            allowed.append(col)
        elif zone_16 in mat["forbid"]:
            forbidden.append(col)
    if element_5 == "FIRE":
        forbidden.append("BLACK")
        citations.append("[BK-03 | p.009]")
    return sorted(set(allowed)), sorted(set(forbidden)), citations


def _recommend_for_zone(
    room_type: str,
    zone_16: str,
    element_5: str,
    mode: str,
) -> Tuple[list[str], list[str], list[str]]:
    b3_allow, b3_forbid, b3_cit = _bk03_sets(zone_16, element_5)
    b2_pal = BK02_ZONE_PALETTES.get(zone_16, {"use": (), "avoid": ()})
    if mode == "ELEMENT_OVERRIDES_ROOM":
        return b3_allow, b3_forbid, b3_cit
    if mode == "NEUTRAL_FALLBACK_CREAM":
        allow = sorted(set(b3_allow) | {"CREAM"})
        return allow, b3_forbid, b3_cit
    if mode == "NEUTRAL_FALLBACK_WHITE":
        allow = sorted(set(b3_allow) | {"WHITE", "OFF_WHITE"})
        forbid = [c for c in b3_forbid if c not in ("WHITE", "OFF_WHITE")]
        return allow, forbid, sorted(set(b3_cit + ["[BK-05 | p.013]"]))
    # ROOM_FUNCTION_FIRST (BK-01 room palette precedence, CONFLICT-013)
    func_allow = list(ROOM_FUNCTION_PALETTES.get(room_type, ()))
    use_list = sorted(set(func_allow) | set(b2_pal["use"]) | {"CREAM"})
    avoid_list = sorted(set(b2_pal["avoid"]) - set(func_allow))
    cits = ["[BK-01 | p.088]", "[BK-01 | p.093]", "[BK-01 | p.100]", "[BK-02 | p.009]", "[BK-02 | p.010]"]
    return use_list, avoid_list, cits


def _surface_color_slots(room: Mapping[str, Any]) -> list[Tuple[str, str]]:
    slots = [("wall_colors", str(c)) for c in (room.get("wall_colors") or [])]
    extra = [(s, str(room[s])) for s in ("ceiling_color", "floor_color", "curtain_color") if room.get(s)]
    return sorted(slots + extra)


def _color_defect_text(slot: str, col: str, zone_16: str, element_5: str, mode: str) -> str:
    if col == "BLACK" and element_5 == "FIRE":
        return f"{slot}={col} forbidden in {zone_16} ({element_5}) [RULE-BK03-0022]"
    tag = "RULE-BK03-0015" if mode != "ROOM_FUNCTION_FIRST" else "RULE-BK02-0011"
    return f"{slot}={col} clashes with {zone_16} ({element_5}) [{tag}]"


def _audit_surface_colors(
    room: Mapping[str, Any],
    zone_16: str,
    element_5: str,
    forbidden: list[str],
    mode: str,
) -> list[str]:
    forbid_set = set(forbidden)
    return [
        _color_defect_text(slot, col, zone_16, element_5, mode)
        for slot, col in _surface_color_slots(room)
        if col in forbid_set
    ]


def build_room_color_recommendations(
    property_input: Mapping[str, Any],
    config: Mapping[str, Any],
    geometry: GeometryResult,
) -> List[Dict[str, Any]]:
    """Build deterministic color recommendations and surface audits for every room."""
    mode = str(config.get("color_precedence_mode", "ELEMENT_OVERRIDES_ROOM"))
    proj_map = {rp.room_id: rp for rp in geometry.room_projections}
    results: List[Dict[str, Any]] = []
    for room in sorted(property_input.get("rooms", []), key=lambda r: str(r["id"])):
        rid = str(room["id"])
        rp = proj_map[rid]
        z16 = rp.primary_zone_16
        elem = ZONE_16_TO_ELEMENT[z16]
        allow, forbid, citations = _recommend_for_zone(rp.room_type, z16, elem, mode)
        defects = _audit_surface_colors(room, z16, elem, forbid, mode)
        results.append(
            {
                "room_id": rid,
                "zone_16": z16,
                "element_5": elem,
                "allowed_colors": allow,
                "forbidden_colors": forbid,
                "active_defects": defects,
                "rule_citations": citations,
            }
        )
    return results
