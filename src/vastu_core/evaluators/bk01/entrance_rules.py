"""BK-01 domain evaluators: ENTRANCE (27 rules, incl. Mahadwara ADR-005 & ADR-006)."""

from __future__ import annotations

from typing import Any, Dict

from ...geometry.mahadwara import evaluate_mahadwara_division
from .helpers import BK01Context, BK01Handler, norm_upper
from .tables_bk01 import (
    COMPOUND_GATE_REF, DECORATION_MOTIFS, GATE_SUBZONE_IDEAL_BY_FACING,
    MANDALA_AUSPICIOUS_SQUARES, SUBZONE_FAV_MAIN, SUBZONE_FORBIDDEN,
)


def _mahadwara_wall_rule(side: str) -> BK01Handler:
    def _fn(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any] | None:
        doors = [o for o in c.all_openings if norm_upper(o.get("wall_side")) == side and o.get("wall_division_9") is not None]
        if not doors:
            return c.advisory(rule, False, "CONDITIONAL", {"wall_side": side, "doors_found": 0})
        order = str(c.config.get("mahadwara_counting_order", "CLOCKWISE_PERIMETER"))
        prec = str(c.config.get("bk01_ch16_precedence", "CHAPTER_16_CANON"))
        evals = [
            evaluate_mahadwara_division(
                side, int(d["wall_division_9"]), counting_order=order, ch16_precedence=prec,
                asserted_square=(d.get("attributes") or {}).get("mandala_square"),
            )
            for d in doors
        ]
        st = "DEFECT" if any(e["verdict"] == "DEFECT" for e in evals) else ("IDEAL" if all(e["exalted"] for e in evals) else "CONDITIONAL")
        oqs = [e["internal_conflict"] for e in evals if e["internal_conflict"]]
        return c.advisory(rule, True, st, {"wall_side": side, "divisions": evals}, severity="HIGH" if st == "DEFECT" else "INFO", oq_ids=oqs)
    return _fn


def _r0078(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    cw = c.plot.get("compound_wall") or {}
    rs, ref, idx = norm_upper(cw.get("road_side")), norm_upper(cw.get("gate_reference_corner")), cw.get("gate_division_9")
    if not (rs and ref and idx is not None):
        return c.missing_opt(rule, "plot.compound_wall.road_side/gate_reference_corner/gate_division_9")
    ok = COMPOUND_GATE_REF.get(rs) == ref and int(idx) == 4
    return c.emit(rule, "IDEAL" if ok else "DEFECT", severity="INFO" if ok else "HIGH", evidence={"road_side": rs, "ref": ref, "division_9": idx})


def _door_centered_rule(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any] | None:
    attrs = [(d.get("attributes") or {}) for d in c.main_doors()]
    has = any("is_centered_on_wall" in a for a in attrs)
    bad = any(a.get("is_centered_on_wall") is True for a in attrs)
    sev = rule["evaluation"]["severity"] if (has and bad) else "INFO"
    return c.advisory(rule, has, "DEFECT" if bad else "ACCEPTABLE", {"is_centered_on_wall": [a.get("is_centered_on_wall") for a in attrs]}, severity=sev)


def _r0099(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any] | None:
    has = any("doors_all_four_sides_in_4th_zone" in (o.get("attributes") or {}) for o in c.all_openings)
    ok = any((o.get("attributes") or {}).get("doors_all_four_sides_in_4th_zone") is True for o in c.all_openings)
    return c.advisory(rule, has, "IDEAL" if ok else "CONDITIONAL", {"doors_all_four_sides_in_4th_zone": ok})


def _r0100(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    md = c.main_doors()
    others = [o for o in c.all_openings if norm_upper(o.get("kind")) in ("DOOR", "EXIT_DOOR") and not o.get("is_main_entrance")]
    if not md or not others or not (md[0].get("width") and md[0].get("height")):
        return c.missing_opt(rule, "openings[main_door + other doors].width/height")
    m_area = float(md[0]["width"]) * float(md[0]["height"])
    o_areas = [float(o["width"]) * float(o["height"]) for o in others if o.get("width") and o.get("height")]
    if not o_areas:
        return c.missing_opt(rule, "other_doors.width/height")
    ok = m_area >= max(o_areas)
    return c.emit(rule, "IDEAL" if ok else "CONDITIONAL", severity="INFO", evidence={"main_area": round(m_area, 3), "max_other_area": round(max(o_areas), 3)})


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


def _r0107(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    md = c.main_doors()
    at = (md[0].get("attributes") or {}) if md else {}
    if "leaf_count" not in at:
        return c.missing_opt(rule, "main_door.attributes.leaf_count")
    lc = int(at["leaf_count"])
    if lc == 2 and "right_leaf_width_angula" in at and "left_leaf_width_angula" in at:
        st = "IDEAL" if (float(at["right_leaf_width_angula"]) - float(at["left_leaf_width_angula"])) in (1, 2, 3) else "CONDITIONAL"
    else:
        st = "ACCEPTABLE" if lc == 1 else "CONDITIONAL"
    return c.emit(rule, st, severity="INFO", evidence=dict(at))


def _r0110(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    mdoors = [o for o in c.all_openings if norm_upper((o.get("attributes") or {}).get("room_type")) == "MASTER_BEDROOM"]
    if not mdoors:
        return c.missing_opt(rule, "openings[room_type=MASTER_BEDROOM].wall_side")
    ok = all(norm_upper(d.get("wall_side")) in ("N", "E") for d in mdoors)
    return c.emit(rule, "IDEAL" if ok else "CONDITIONAL", severity="INFO" if ok else "MEDIUM", evidence={"sides": [d.get("wall_side") for d in mdoors]})


def _r0115(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    dz = [norm_upper((b.get("attributes") or {}).get("door_zone")) for b in c.rooms("BATH") if (b.get("attributes") or {}).get("door_zone")]
    if not dz:
        return c.missing_opt(rule, "rooms[BATH].attributes.door_zone")
    bad = "SW" in dz
    return c.emit(rule, "DEFECT" if bad else "ACCEPTABLE", severity="MEDIUM" if bad else "INFO", evidence={"door_zones": dz})


def _r0150(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    gs = norm_upper((c.plot.get("compound_wall") or {}).get("gate_sub_zone"))
    fd = norm_upper(c.prop["property"].get("facing_direction"))
    if not gs:
        return c.missing_opt(rule, "plot.compound_wall.gate_sub_zone")
    if gs in SUBZONE_FORBIDDEN:
        return c.emit(rule, "DEFECT", severity="CRITICAL", evidence={"gate_sub_zone": gs, "facing_direction": fd})
    return c.emit(rule, "IDEAL" if GATE_SUBZONE_IDEAL_BY_FACING.get(fd) == gs else "CONDITIONAL", severity="INFO", evidence={"gate_sub_zone": gs, "facing_direction": fd})


def _r0153(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    subs = [norm_upper((r.get("attributes") or {}).get("door_sub_zone")) for r in c.all_rooms if (r.get("attributes") or {}).get("door_sub_zone")]
    if not subs:
        return c.missing_opt(rule, "rooms[].attributes.door_sub_zone")
    if any(s in SUBZONE_FORBIDDEN for s in subs):
        return c.emit(rule, "DEFECT", severity="HIGH", evidence={"door_sub_zones": subs})
    st = "IDEAL" if all(s in ("E_OF_NE", "N_OF_NE") for s in subs) else ("ACCEPTABLE" if all(s in SUBZONE_FAV_MAIN for s in subs) else "CONDITIONAL")
    return c.emit(rule, st, severity="INFO", evidence={"door_sub_zones": subs})


def _r0174(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    auth = norm_upper(c.config.get("main_door_authority", "CH16_SINGLE_DOOR"))
    md = c.main_doors()
    sub = norm_upper((md[0].get("attributes") or {}).get("sub_zone")) if md else ""
    if not sub:
        return c.missing_opt(rule, "main_door.attributes.sub_zone")
    st = "DEFECT" if sub in SUBZONE_FORBIDDEN else ("IDEAL" if sub in SUBZONE_FAV_MAIN else "CONDITIONAL")
    return c.emit(rule, st, severity="HIGH" if st == "DEFECT" else "INFO", evidence={"main_door_authority": auth, "sub_zone": sub})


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


def _r0183(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    vt = norm_upper((c.plot.get("building_envelope") or {}).get("verandah_typology"))
    if vt not in ("SARVATOBHADRA", "NANDYAVARTA", "VARDHAMANA"):
        return c.missing_opt(rule, "plot.building_envelope.verandah_typology")
    sides = {norm_upper(o.get("wall_side")) for o in c.all_openings if norm_upper(o.get("kind")) in ("DOOR", "MAIN_DOOR", "EXIT_DOOR") and o.get("wall_side")}
    ok = (vt == "SARVATOBHADRA" and sides == {"N", "E", "S", "W"}) or (vt == "NANDYAVARTA" and sides == {"N", "E", "S"}) or (vt == "VARDHAMANA" and "S" not in sides)
    return c.emit(rule, "IDEAL" if ok else "DEFECT", severity="INFO" if ok else "MEDIUM", evidence={"typology": vt, "door_sides": sorted(sides)})


def _r0184(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    vt = norm_upper((c.plot.get("building_envelope") or {}).get("verandah_typology"))
    if vt not in ("SWASTIKA", "RUCHAKA"):
        return c.missing_opt(rule, "plot.building_envelope.verandah_typology")
    sides = {norm_upper(o.get("wall_side")) for o in c.all_openings if norm_upper(o.get("kind")) in ("DOOR", "MAIN_DOOR", "EXIT_DOOR") and o.get("wall_side")}
    ok = (vt == "SWASTIKA" and sides == {"E"}) or (vt == "RUCHAKA" and "N" not in sides)
    return c.emit(rule, "IDEAL" if ok else "DEFECT", severity="INFO" if ok else "MEDIUM", evidence={"typology": vt, "door_sides": sorted(sides)})


def _r0186(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any] | None:
    md = c.main_doors()
    sq = norm_upper((md[0].get("attributes") or {}).get("mandala_square")) if md else ""
    return c.advisory(rule, bool(sq), "IDEAL" if sq in MANDALA_AUSPICIOUS_SQUARES else "CONDITIONAL", {"mandala_square": sq})


def _r0190(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    md, ex = c.main_doors(), c.exit_doors()
    if not md or not ex or md[0].get("wall_division_9") is None or ex[0].get("wall_division_9") is None:
        return c.missing_opt(rule, "main_door + exit_door wall_division_9")
    ok = norm_upper(md[0].get("wall_side")) == "E" and int(md[0]["wall_division_9"]) in (3, 4) and norm_upper(ex[0].get("wall_side")) == "N" and int(ex[0]["wall_division_9"]) == 4
    return c.emit(rule, "IDEAL" if ok else "CONDITIONAL", severity="INFO", evidence={"main": (md[0].get("wall_side"), md[0].get("wall_division_9")), "exit": (ex[0].get("wall_side"), ex[0].get("wall_division_9"))})


def _r0192(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any]:
    md, ex = c.main_doors(), c.exit_doors()
    if not md or not ex:
        return c.missing_opt(rule, "main_door + exit_door")
    ok = norm_upper(md[0].get("wall_side")) == "E" and md[0].get("wall_division_9") == 4 and norm_upper(ex[0].get("wall_side")) == "W" and ex[0].get("aligned_with_opposite_opening") is True
    return c.emit(rule, "IDEAL" if ok else "CONDITIONAL", severity="INFO", evidence={"main_side": md[0].get("wall_side"), "exit_side": ex[0].get("wall_side"), "aligned": ex[0].get("aligned_with_opposite_opening")})


def _r0199(c: BK01Context, rule: Dict[str, Any]) -> Dict[str, Any] | None:
    md = c.main_doors()
    side = norm_upper(md[0].get("wall_side")) if md else ""
    sq = norm_upper((md[0].get("attributes") or {}).get("mandala_square")) if md else ""
    prec = norm_upper(c.config.get("bk01_ch16_precedence", "CHAPTER_16_CANON"))
    if not (side == "N" and sq == "KUSUMADANTA"):
        return c.advisory(rule, bool(sq and side), "ACCEPTABLE", {"wall_side": side, "mandala_square": sq, "precedence": prec}, oq_ids=("OQ-047",))
    st = "CONDITIONAL" if prec == "SEC_V_SAMPLE_PLANS" else "DEFECT"
    return c.advisory(rule, True, st, {"wall_side": side, "mandala_square": sq, "precedence": prec, "internal_conflict": "OQ-047"}, severity="MEDIUM" if st == "DEFECT" else "INFO", oq_ids=("OQ-047",))


ENTRANCE_HANDLERS: Dict[str, BK01Handler] = {
    "RULE-BK01-0078": _r0078,
    "RULE-BK01-0094": _mahadwara_wall_rule("E"), "RULE-BK01-0095": _door_centered_rule,
    "RULE-BK01-0096": _mahadwara_wall_rule("S"), "RULE-BK01-0097": _mahadwara_wall_rule("W"),
    "RULE-BK01-0098": _mahadwara_wall_rule("N"), "RULE-BK01-0099": _r0099,
    "RULE-BK01-0100": _r0100, "RULE-BK01-0102": _r0102, "RULE-BK01-0103": _r0103,
    "RULE-BK01-0104": _r0104, "RULE-BK01-0105": _door_centered_rule, "RULE-BK01-0106": _r0106,
    "RULE-BK01-0107": _r0107, "RULE-BK01-0110": _r0110, "RULE-BK01-0115": _r0115,
    "RULE-BK01-0150": _r0150, "RULE-BK01-0153": _r0153, "RULE-BK01-0174": _r0174,
    "RULE-BK01-0175": _r0175, "RULE-BK01-0177": _r0177, "RULE-BK01-0183": _r0183,
    "RULE-BK01-0184": _r0184, "RULE-BK01-0186": _r0186, "RULE-BK01-0190": _r0190,
    "RULE-BK01-0192": _r0192, "RULE-BK01-0199": _r0199,
}
