"""BK-01 domain evaluators: ENTRANCE (27 rules, incl. Mahadwara ADR-005 & ADR-006)."""

from __future__ import annotations

from typing import Any, Dict

from ...geometry.mahadwara import evaluate_mahadwara_division
from .entrance_door_rules import ENTRANCE_DOOR_HANDLERS
from .helpers import BK01Context, BK01Handler, norm_upper
from .tables_bk01 import (
    COMPOUND_GATE_REF, GATE_SUBZONE_IDEAL_BY_FACING,
    MANDALA_AUSPICIOUS_SQUARES, SUBZONE_FAV_MAIN, SUBZONE_FORBIDDEN,
)


def _mahadwara_status(evals: list[Dict[str, Any]]) -> str:
    if any(e["verdict"] == "DEFECT" for e in evals):
        return "DEFECT"
    return "IDEAL" if all(e["exalted"] for e in evals) else "CONDITIONAL"


def _wall_doors(c: BK01Context, side: str) -> list[Dict[str, Any]]:
    return [o for o in c.all_openings if norm_upper(o.get("wall_side")) == side and o.get("wall_division_9") is not None]


def _eval_wall_doors(doors: list[Dict[str, Any]], side: str, config: Dict[str, Any]) -> list[Dict[str, Any]]:
    order = str(config.get("mahadwara_counting_order", "CLOCKWISE_PERIMETER"))
    prec = str(config.get("bk01_ch16_precedence", "CHAPTER_16_CANON"))
    return [
        evaluate_mahadwara_division(
            side, int(d["wall_division_9"]), counting_order=order, ch16_precedence=prec,
            asserted_square=(d.get("attributes") or {}).get("mandala_square"),
        )
        for d in doors
    ]


def _mahadwara_wall_rule(side: str) -> BK01Handler:
    def _fn(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any] | None:
        doors = _wall_doors(c, side)
        if not doors:
            return c.advisory(rule, False, "CONDITIONAL", {"wall_side": side, "doors_found": 0})
        evals = _eval_wall_doors(doors, side, c.config)
        st = _mahadwara_status(evals)
        oqs = [e["internal_conflict"] for e in evals if e["internal_conflict"]]
        sev = "HIGH" if st == "DEFECT" else "INFO"
        return c.advisory(rule, True, st, {"wall_side": side, "divisions": evals}, severity=sev, oq_ids=oqs)
    return _fn


def _r0078(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    cw = c.plot.get("compound_wall") or {}
    rs, ref, idx = norm_upper(cw.get("road_side")), norm_upper(cw.get("gate_reference_corner")), cw.get("gate_division_9")
    if not (rs and ref and idx is not None):
        return c.missing_opt(rule, "plot.compound_wall.road_side/gate_reference_corner/gate_division_9")
    ok = COMPOUND_GATE_REF.get(rs) == ref and int(idx) == 4
    return c.emit(rule, "IDEAL" if ok else "DEFECT", severity="INFO" if ok else "HIGH", evidence={"road_side": rs, "ref": ref, "division_9": idx})


def _door_centered_rule(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any] | None:
    flags = [(d.get("attributes") or {}).get("is_centered_on_wall") for d in c.main_doors()]
    has = any(f is not None for f in flags)
    bad = any(f is True for f in flags)
    sev = rule["evaluation"]["severity"] if bad else "INFO"
    return c.advisory(rule, has, "DEFECT" if bad else "ACCEPTABLE", {"is_centered_on_wall": flags}, severity=sev)


def _r0099(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any] | None:
    has = any("doors_all_four_sides_in_4th_zone" in (o.get("attributes") or {}) for o in c.all_openings)
    ok = any((o.get("attributes") or {}).get("doors_all_four_sides_in_4th_zone") is True for o in c.all_openings)
    return c.advisory(rule, has, "IDEAL" if ok else "CONDITIONAL", {"doors_all_four_sides_in_4th_zone": ok})


def _door_area(op: Dict[str, Any]) -> float | None:
    w, h = op.get("width"), op.get("height")
    return float(w) * float(h) if (w and h) else None


def _is_other_door(op: Dict[str, Any]) -> bool:
    return norm_upper(op.get("kind")) in ("DOOR", "EXIT_DOOR") and not op.get("is_main_entrance")


def _missing_door_key(c: BK01Context, m_area: float | None) -> str:
    if m_area is None or not any(_is_other_door(o) for o in c.all_openings):
        return "openings[main_door + other doors].width/height"
    return "other_doors.width/height"


def _r0100(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    md = c.main_doors()
    m_area = _door_area(md[0]) if md else None
    o_areas = [a for o in c.all_openings if _is_other_door(o) and (a := _door_area(o)) is not None]
    if m_area is None or not o_areas:
        return c.missing_opt(rule, _missing_door_key(c, m_area))
    max_other = max(o_areas)
    return c.emit(rule, "IDEAL" if m_area >= max_other else "CONDITIONAL", severity="INFO", evidence={"main_area": round(m_area, 3), "max_other_area": round(max_other, 3)})


def _r0150(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    gs = norm_upper((c.plot.get("compound_wall") or {}).get("gate_sub_zone"))
    fd = norm_upper(c.prop["property"].get("facing_direction"))
    if not gs:
        return c.missing_opt(rule, "plot.compound_wall.gate_sub_zone")
    if gs in SUBZONE_FORBIDDEN:
        return c.emit(rule, "DEFECT", severity="CRITICAL", evidence={"gate_sub_zone": gs, "facing_direction": fd})
    return c.emit(rule, "IDEAL" if GATE_SUBZONE_IDEAL_BY_FACING.get(fd) == gs else "CONDITIONAL", severity="INFO", evidence={"gate_sub_zone": gs, "facing_direction": fd})


def _classify_door_subzones(subs: list[str]) -> str:
    if any(s in SUBZONE_FORBIDDEN for s in subs):
        return "DEFECT"
    if all(s in ("E_OF_NE", "N_OF_NE") for s in subs):
        return "IDEAL"
    return "ACCEPTABLE" if all(s in SUBZONE_FAV_MAIN for s in subs) else "CONDITIONAL"


def _r0153(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    subs = [
        norm_upper(sz) for r in c.all_rooms
        if (sz := (r.get("attributes") or {}).get("door_sub_zone"))
    ]
    if not subs:
        return c.missing_opt(rule, "rooms[].attributes.door_sub_zone")
    st = _classify_door_subzones(subs)
    return c.emit(rule, st, severity="HIGH" if st == "DEFECT" else "INFO", evidence={"door_sub_zones": subs})


def _r0174(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    auth = norm_upper(c.config.get("main_door_authority", "CH16_SINGLE_DOOR"))
    md = c.main_doors()
    sub = norm_upper((md[0].get("attributes") or {}).get("sub_zone")) if md else ""
    if not sub:
        return c.missing_opt(rule, "main_door.attributes.sub_zone")
    st = "DEFECT" if sub in SUBZONE_FORBIDDEN else ("IDEAL" if sub in SUBZONE_FAV_MAIN else "CONDITIONAL")
    return c.emit(rule, st, severity="HIGH" if st == "DEFECT" else "INFO", evidence={"main_door_authority": auth, "sub_zone": sub})


_VERANDAH_CHECKS = {
    "SARVATOBHADRA": lambda s: s == {"N", "E", "S", "W"},
    "NANDYAVARTA": lambda s: s == {"N", "E", "S"},
    "VARDHAMANA": lambda s: "S" not in s,
    "SWASTIKA": lambda s: s == {"E"},
    "RUCHAKA": lambda s: "N" not in s,
}


def _eval_verandah(c: BK01Context, rule: Dict[str, Any], allowed: tuple[str, ...]) -> Dict[str, Any]:
    vt = norm_upper((c.plot.get("building_envelope") or {}).get("verandah_typology"))
    if vt not in allowed:
        return c.missing_opt(rule, "plot.building_envelope.verandah_typology")
    sides = {
        norm_upper(o.get("wall_side"))
        for o in c.all_openings
        if norm_upper(o.get("kind")) in ("DOOR", "MAIN_DOOR", "EXIT_DOOR") and o.get("wall_side")
    }
    ok = _VERANDAH_CHECKS[vt](sides)
    return c.emit(rule, "IDEAL" if ok else "DEFECT", severity="INFO" if ok else "MEDIUM", evidence={"typology": vt, "door_sides": sorted(sides)})


def _r0183(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    return _eval_verandah(c, rule, ("SARVATOBHADRA", "NANDYAVARTA", "VARDHAMANA"))


def _r0184(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    return _eval_verandah(c, rule, ("SWASTIKA", "RUCHAKA"))


def _r0186(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any] | None:
    md = c.main_doors()
    sq = norm_upper((md[0].get("attributes") or {}).get("mandala_square")) if md else ""
    return c.advisory(rule, bool(sq), "IDEAL" if sq in MANDALA_AUSPICIOUS_SQUARES else "CONDITIONAL", {"mandala_square": sq})


def _east_north_exit_ok(m: Dict[str, Any], e: Dict[str, Any]) -> bool:
    return norm_upper(m.get("wall_side")) == "E" and int(m["wall_division_9"]) in (3, 4) and norm_upper(e.get("wall_side")) == "N" and int(e["wall_division_9"]) == 4


def _r0190(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    md, ex = c.main_doors(), c.exit_doors()
    if not md or not ex or md[0].get("wall_division_9") is None or ex[0].get("wall_division_9") is None:
        return c.missing_opt(rule, "main_door + exit_door wall_division_9")
    ok = _east_north_exit_ok(md[0], ex[0])
    return c.emit(rule, "IDEAL" if ok else "CONDITIONAL", severity="INFO", evidence={"main": (md[0].get("wall_side"), md[0].get("wall_division_9")), "exit": (ex[0].get("wall_side"), ex[0].get("wall_division_9"))})


def _r0192(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    md, ex = c.main_doors(), c.exit_doors()
    if not md or not ex:
        return c.missing_opt(rule, "main_door + exit_door")
    ok = norm_upper(md[0].get("wall_side")) == "E" and md[0].get("wall_division_9") == 4 and norm_upper(ex[0].get("wall_side")) == "W" and ex[0].get("aligned_with_opposite_opening") is True
    return c.emit(rule, "IDEAL" if ok else "CONDITIONAL", severity="INFO", evidence={"main_side": md[0].get("wall_side"), "exit_side": ex[0].get("wall_side"), "aligned": ex[0].get("aligned_with_opposite_opening")})


def _main_door_meta(c: BK01Context) -> tuple[str, str]:
    md = c.main_doors()
    if not md:
        return "", ""
    return norm_upper(md[0].get("wall_side")), norm_upper((md[0].get("attributes") or {}).get("mandala_square"))


def _r0199(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any] | None:
    side, sq = _main_door_meta(c)
    prec = norm_upper(c.config.get("bk01_ch16_precedence", "CHAPTER_16_CANON"))
    if not (side == "N" and sq == "KUSUMADANTA"):
        return c.advisory(rule, bool(sq and side), "ACCEPTABLE", {"wall_side": side, "mandala_square": sq, "precedence": prec}, oq_ids=("OQ-047",))
    st = "CONDITIONAL" if prec == "SEC_V_SAMPLE_PLANS" else "DEFECT"
    ev = {"wall_side": side, "mandala_square": sq, "precedence": prec, "internal_conflict": "OQ-047"}
    return c.advisory(rule, True, st, ev, severity="MEDIUM" if st == "DEFECT" else "INFO", oq_ids=("OQ-047",))


ENTRANCE_HANDLERS: Dict[str, BK01Handler] = {
    **ENTRANCE_DOOR_HANDLERS,
    "RULE-BK01-0078": _r0078,
    "RULE-BK01-0094": _mahadwara_wall_rule("E"), "RULE-BK01-0095": _door_centered_rule,
    "RULE-BK01-0096": _mahadwara_wall_rule("S"), "RULE-BK01-0097": _mahadwara_wall_rule("W"),
    "RULE-BK01-0098": _mahadwara_wall_rule("N"), "RULE-BK01-0099": _r0099,
    "RULE-BK01-0100": _r0100, "RULE-BK01-0105": _door_centered_rule,
    "RULE-BK01-0150": _r0150, "RULE-BK01-0153": _r0153, "RULE-BK01-0174": _r0174,
    "RULE-BK01-0183": _r0183, "RULE-BK01-0184": _r0184, "RULE-BK01-0186": _r0186,
    "RULE-BK01-0190": _r0190, "RULE-BK01-0192": _r0192, "RULE-BK01-0199": _r0199,
}
