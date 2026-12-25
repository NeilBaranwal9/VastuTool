"""BK-01 door attribute evaluators (split from entrance_rules.py)."""

from __future__ import annotations

from typing import Any, Dict

from .helpers import BK01Context, BK01Handler, norm_upper
from .tables_bk01 import DECORATION_MOTIFS


def _r0102(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    md = c.main_doors()
    at = (md[0].get("attributes") or {}) if md else {}
    if "decoration_motif" not in at or "decoration_height_inches" not in at:
        return c.missing_opt(rule, "main_door.attributes.decoration_motif/height_inches")
    ok = norm_upper(at["decoration_motif"]) in DECORATION_MOTIFS and float(at["decoration_height_inches"]) < 18.0
    return c.emit(rule, "IDEAL" if ok else "DEFECT", severity="INFO", evidence=dict(at))


def _r0103(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    doors = [o for o in c.all_openings if norm_upper(o.get("kind")) in ("DOOR", "MAIN_DOOR", "EXIT_DOOR") and "has_threshold" in (o.get("attributes") or {})]
    if not doors:
        return c.missing_opt(rule, "openings.attributes.has_threshold")
    ok = all(d["attributes"]["has_threshold"] is True for d in doors)
    return c.emit(rule, "IDEAL" if ok else "CONDITIONAL", severity="INFO", evidence={"doors_checked": len(doors), "all_have_threshold": ok})


def _r0104(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    md = c.main_doors()
    at = (md[0].get("attributes") or {}) if md else {}
    if "shaka_frame_count" not in at:
        return c.missing_opt(rule, "main_door.attributes.shaka_frame_count")
    cnt = int(at["shaka_frame_count"])
    return c.emit(rule, "IDEAL" if cnt <= 5 else "DEFECT", severity="INFO" if cnt <= 5 else "LOW", evidence={"shaka_frame_count": cnt})


def _r0106(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    md = c.main_doors()
    at = (md[0].get("attributes") or {}) if md else {}
    if "has_steps" not in at:
        return c.missing_opt(rule, "main_door.attributes.has_steps")
    ok = at["has_steps"] is True
    return c.emit(rule, "IDEAL" if ok else "CONDITIONAL", severity="INFO", evidence={"has_steps": ok})


def _leaf_status(at: Dict[str, Any]) -> str:
    lc = int(at["leaf_count"])
    if lc == 2 and "right_leaf_width_angula" in at and "left_leaf_width_angula" in at:
        diff = float(at["right_leaf_width_angula"]) - float(at["left_leaf_width_angula"])
        return "IDEAL" if diff in (1, 2, 3) else "CONDITIONAL"
    return "ACCEPTABLE" if lc == 1 else "CONDITIONAL"


def _r0107(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    md = c.main_doors()
    at = (md[0].get("attributes") or {}) if md else {}
    if "leaf_count" not in at:
        return c.missing_opt(rule, "main_door.attributes.leaf_count")
    return c.emit(rule, _leaf_status(at), severity="INFO", evidence=dict(at))


def _master_doors(c: BK01Context) -> list[Dict[str, Any]]:
    return [o for o in c.all_openings if norm_upper((o.get("attributes") or {}).get("room_type")) == "MASTER_BEDROOM"]


def _r0110(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    mdoors = _master_doors(c)
    if not mdoors:
        return c.missing_opt(rule, "openings[room_type=MASTER_BEDROOM].wall_side")
    sides = [d.get("wall_side") for d in mdoors]
    ok = all(norm_upper(s) in ("N", "E") for s in sides)
    return c.emit(rule, "IDEAL" if ok else "CONDITIONAL", severity="INFO" if ok else "MEDIUM", evidence={"sides": sides})


def _r0115(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    dz = [norm_upper((b.get("attributes") or {}).get("door_zone")) for b in c.rooms("BATH") if (b.get("attributes") or {}).get("door_zone")]
    if not dz:
        return c.missing_opt(rule, "rooms[BATH].attributes.door_zone")
    bad = "SW" in dz
    return c.emit(rule, "DEFECT" if bad else "ACCEPTABLE", severity="MEDIUM" if bad else "INFO", evidence={"door_zones": dz})


def _r0175(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    md = c.main_doors()
    at = (md[0].get("attributes") or {}) if md else {}
    if "has_side_viewing_window" not in at:
        return c.missing_opt(rule, "main_door.attributes.has_side_viewing_window")
    ok = at["has_side_viewing_window"] is True
    return c.emit(rule, "IDEAL" if ok else "CONDITIONAL", severity="INFO", evidence={"has_side_viewing_window": ok})


def _r0177(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    md = c.main_doors()
    sw = norm_upper(md[0].get("swing_direction")) if md else ""
    if not sw:
        return c.missing_opt(rule, "main_door.swing_direction")
    ok = sw in ("CLOCKWISE", "LEFT_CLOCKWISE")
    return c.emit(rule, "IDEAL" if ok else "DEFECT", severity="INFO" if ok else "LOW", evidence={"swing_direction": sw})


ENTRANCE_DOOR_HANDLERS: Dict[str, BK01Handler] = {
    "RULE-BK01-0102": _r0102,
    "RULE-BK01-0103": _r0103,
    "RULE-BK01-0104": _r0104,
    "RULE-BK01-0106": _r0106,
    "RULE-BK01-0107": _r0107,
    "RULE-BK01-0110": _r0110,
    "RULE-BK01-0115": _r0115,
    "RULE-BK01-0175": _r0175,
    "RULE-BK01-0177": _r0177,
}
