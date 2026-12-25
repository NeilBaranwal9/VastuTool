"""All 22 deterministic rule handlers for BK-03 (5-Element Cycle, Colors & 32 Entrances)."""

from __future__ import annotations

from typing import Any, Dict, Tuple

from ..models import ZONE_16, ZONE_16_TO_ELEMENT
from .context import EvaluationContext, RuleHandler, is_advisory_enabled, make_verdict
from .tables_bk03 import (
    BK03_ANTI_PAIRS,
    BK03_COLOR_MATRICES,
    BK03_CREATES,
    BK03_DESTROYS,
    BK03_ELEMENT_PROPS,
    BK03_PADA_VERDICTS,
    BK03_PARENT,
    COLOR_TO_ELEMENT_BK03,
)


def _room_colors_iter(ctx: EvaluationContext):
    room_map = {rp.room_id: rp for rp in ctx.geometry.room_projections}
    for room in sorted(ctx.property_input.get("rooms", []), key=lambda r: str(r["id"])):
        rp = room_map[str(room["id"])]
        zone = rp.primary_zone_16
        elem = ZONE_16_TO_ELEMENT[zone]
        colors: list[str] = list(room.get("wall_colors") or [])
        for slot in ("ceiling_color", "floor_color", "curtain_color"):
            if room.get(slot):
                colors.append(str(room[slot]))
        yield str(room["id"]), str(room["type"]).upper(), zone, elem, colors


def _find_fixture_anti_clashes(ctx: EvaluationContext) -> list[Dict[str, Any]]:
    raw_by_id = {str(f["id"]): f for f in ctx.property_input.get("fixtures", [])}
    clashes: list[Dict[str, Any]] = []
    for fx in ctx.geometry.fixture_projections:
        sec = raw_by_id.get(fx.fixture_id, {}).get("element_5")
        if sec and fx.zone_16 and frozenset({sec, ZONE_16_TO_ELEMENT[fx.zone_16]}) in BK03_ANTI_PAIRS:
            clashes.append({"fixture_id": fx.fixture_id, "zone_16": fx.zone_16, "zone_element": ZONE_16_TO_ELEMENT[fx.zone_16], "secondary_element": sec})
    return clashes


def _r0001(ctx: EvaluationContext, rule: Dict[str, Any]) -> Dict[str, Any]:
    clashes = [
        {"room_id": rid, "zone_16": zone, "zone_element": elem, "color": col, "color_element": COLOR_TO_ELEMENT_BK03[col]}
        for rid, _rt, zone, elem, colors in _room_colors_iter(ctx)
        for col in colors
        if col in COLOR_TO_ELEMENT_BK03 and frozenset({COLOR_TO_ELEMENT_BK03[col], elem}) in BK03_ANTI_PAIRS
    ] + _find_fixture_anti_clashes(ctx)
    return make_verdict(
        rule, status="DEFECT" if clashes else "IDEAL", severity="HIGH" if clashes else "INFO",
        effect_summary=f"Detected {len(clashes)} anti-color / anti-element clash(es)." if clashes else "No anti-color or anti-element clashes detected.",
        computed_evidence={"clashes": clashes},
    )


def _elem_spec_handler(element_key: str) -> RuleHandler:
    def _handler(ctx: EvaluationContext, rule: Dict[str, Any]) -> Dict[str, Any] | None:
        if not is_advisory_enabled(ctx):
            return None
        spec = BK03_ELEMENT_PROPS[element_key]
        return make_verdict(rule, status="IDEAL", evaluation_mode="ADVISORY_NEEDS_QUANTIFICATION", open_questions=("OQ-052",), computed_evidence={"element": element_key, "spec": dict(spec)})
    return _handler


def _r0005(ctx: EvaluationContext, rule: Dict[str, Any]) -> Dict[str, Any] | None:
    if not is_advisory_enabled(ctx):
        return None
    return make_verdict(
        rule, status="IDEAL", evaluation_mode="ADVISORY_NEEDS_QUANTIFICATION", open_questions=("OQ-052",),
        computed_evidence={"SPACE": dict(BK03_ELEMENT_PROPS["SPACE"]), "AIR": dict(BK03_ELEMENT_PROPS["AIR"])},
    )


def _r0006(ctx: EvaluationContext, rule: Dict[str, Any]) -> Dict[str, Any]:
    return make_verdict(rule, status="FORMULA", computed_evidence={"creates": dict(BK03_CREATES), "parent": dict(BK03_PARENT)})


def _r0007(ctx: EvaluationContext, rule: Dict[str, Any]) -> Dict[str, Any]:
    return make_verdict(
        rule, status="DEFECT", severity="INFO", open_questions=("OQ-057",),
        computed_evidence={"destroys": {k: list(v) for k, v in BK03_DESTROYS.items()}, "anti_pairs": [sorted(p) for p in sorted(BK03_ANTI_PAIRS, key=sorted)]},
    )


def _r0008(ctx: EvaluationContext, rule: Dict[str, Any]) -> Dict[str, Any]:
    found = [
        {"fixture_id": fx.fixture_id, "type": fx.fixture_type, "zone_16": fx.zone_16}
        for fx in ctx.geometry.fixture_projections
        if fx.zone_16 == "ESE" and fx.fixture_type in ("WASHING_MACHINE", "DISHWASHER", "GRINDER")
    ]
    return make_verdict(rule, status="IDEAL", severity="INFO" if not found else "MEDIUM", computed_evidence={"ese_churning_appliances": found})


def _r0009(ctx: EvaluationContext, rule: Dict[str, Any]) -> Dict[str, Any]:
    sw_disposal = [
        {"fixture_id": fx.fixture_id, "type": fx.fixture_type, "zone_16": fx.zone_16}
        for fx in ctx.geometry.fixture_projections
        if fx.zone_16 == "SW" and fx.fixture_type in ("TOILET", "WC", "DUSTBIN")
    ]
    return make_verdict(
        rule, status="DEFECT" if sw_disposal else "IDEAL", severity="HIGH" if sw_disposal else "INFO",
        open_questions=("OQ-058",), computed_evidence={"sw_disposal_defects": sw_disposal},
    )


def _r0010(ctx: EvaluationContext, rule: Dict[str, Any]) -> Dict[str, Any]:
    mains = [ep for ep in ctx.geometry.entrance_projections if ep.is_main_entrance]
    return make_verdict(
        rule, status="FORMULA",
        computed_evidence={"pada_width_deg": 11.25, "padas_per_side": 8, "main_entrances": [{"id": m.opening_id, "pada": m.pada_32, "azimuth": m.azimuth_deg} for m in mains]},
    )


_VERDICT_PRIORITY = {"IDEAL": 0, "ACCEPTABLE": 1, "CONDITIONAL": 2, "DEFECT": 3}


def _pada_group_handler(allowed_padas: Tuple[str, ...]) -> RuleHandler:
    allowed_set = set(allowed_padas)

    def _handler(ctx: EvaluationContext, rule: Dict[str, Any]) -> Dict[str, Any]:
        hits = []
        for ep in ctx.geometry.entrance_projections:
            if ep.pada_32 in allowed_set:
                verdict, desc = BK03_PADA_VERDICTS[ep.pada_32]
                hits.append({"opening_id": ep.opening_id, "pada_32": ep.pada_32, "verdict": verdict, "effect": desc, "straddles_boundary": ep.straddles_boundary})
        if not hits:
            return make_verdict(rule, status="NOT_APPLICABLE", severity="INFO", computed_evidence={"evaluated_padas": list(allowed_padas), "matches": []})
        worst = max((h["verdict"] for h in hits), key=lambda v: _VERDICT_PRIORITY.get(v, 0))
        return make_verdict(rule, status=worst, severity="HIGH" if worst == "DEFECT" else "INFO", computed_evidence={"matches": hits})

    return _handler


def _matrix_violations(ctx: EvaluationContext) -> list[Dict[str, Any]]:
    return [
        {"room_id": rid, "room_type": rtype, "zone_16": zone, "element": elem, "color": col}
        for rid, rtype, zone, elem, colors in _room_colors_iter(ctx)
        for col in colors
        if (mat := BK03_COLOR_MATRICES.get(col)) and zone in mat["forbid"]
    ]


def _r0015(ctx: EvaluationContext, rule: Dict[str, Any]) -> Dict[str, Any]:
    violations = _matrix_violations(ctx)
    mode = str(ctx.config.get("color_precedence_mode", "ELEMENT_OVERRIDES_ROOM"))
    status = "DEFECT" if (violations and mode == "ELEMENT_OVERRIDES_ROOM") else ("CONDITIONAL" if violations else "IDEAL")
    return make_verdict(rule, status=status, severity="HIGH" if status == "DEFECT" else "INFO", computed_evidence={"color_precedence_mode": mode, "violations": violations})


def _classify_color_match(zone: str, mat: Dict[str, Any]) -> str:
    if zone in mat["forbid"]:
        return "DEFECT"
    return "IDEAL" if zone in mat["allow"] else "CONDITIONAL"


def _color_mode(advisory: bool, has_matches: bool) -> str:
    if not advisory:
        return "STRICT_DETERMINISTIC"
    return "USER_ASSERTED_QUALITATIVE" if has_matches else "ADVISORY_NEEDS_QUANTIFICATION"


def _color_matches(ctx: EvaluationContext, color_name: str, mat: Dict[str, Any]) -> list[Dict[str, str]]:
    return [
        {"room_id": rid, "zone_16": zone, "result": _classify_color_match(zone, mat)}
        for rid, _rt, zone, _e, colors in _room_colors_iter(ctx)
        if color_name in colors
    ]


def _color_matrix_handler(color_name: str, advisory: bool = False, oqs: Tuple[str, ...] = ()) -> RuleHandler:
    def _handler(ctx: EvaluationContext, rule: Dict[str, Any]) -> Dict[str, Any] | None:
        if advisory and not is_advisory_enabled(ctx):
            return None
        matches = _color_matches(ctx, color_name, BK03_COLOR_MATRICES[color_name])
        status = max((m["result"] for m in matches), key=lambda v: _VERDICT_PRIORITY.get(v, 0)) if matches else "NOT_APPLICABLE"
        sev = "HIGH" if status == "DEFECT" else "INFO"
        return make_verdict(rule, status=status, severity=sev, evaluation_mode=_color_mode(advisory, bool(matches)), open_questions=oqs, computed_evidence={"color": color_name, "matches": matches})

    return _handler


def _r0021(ctx: EvaluationContext, rule: Dict[str, Any]) -> Dict[str, Any]:
    cream_rooms = [rid for rid, _rt, _z, _e, colors in _room_colors_iter(ctx) if "CREAM" in colors]
    return make_verdict(rule, status="IDEAL", severity="INFO", computed_evidence={"universal_zone_count": len(ZONE_16), "cream_rooms": cream_rooms})


def _r0022(ctx: EvaluationContext, rule: Dict[str, Any]) -> Dict[str, Any]:
    hits = [
        {"room_id": rid, "zone_16": zone, "element": elem}
        for rid, _rt, zone, elem, colors in _room_colors_iter(ctx)
        if "BLACK" in colors and elem == "FIRE"
    ]
    return make_verdict(rule, status="DEFECT" if hits else "IDEAL", severity="HIGH" if hits else "INFO", computed_evidence={"black_in_fire_zones": hits})


BK03_HANDLERS: Dict[str, RuleHandler] = {
    "RULE-BK03-0001": _r0001,
    "RULE-BK03-0002": _elem_spec_handler("FIRE"),
    "RULE-BK03-0003": _elem_spec_handler("EARTH"),
    "RULE-BK03-0004": _elem_spec_handler("WATER"),
    "RULE-BK03-0005": _r0005,
    "RULE-BK03-0006": _r0006,
    "RULE-BK03-0007": _r0007,
    "RULE-BK03-0008": _r0008,
    "RULE-BK03-0009": _r0009,
    "RULE-BK03-0010": _r0010,
    "RULE-BK03-0011": _pada_group_handler(("E1", "E2", "E3", "E4", "E5", "E6", "E7", "E8")),
    "RULE-BK03-0012": _pada_group_handler(("S1", "S2", "S3", "S4", "S5", "S6", "S7", "S8", "W1", "W2", "W3", "W4", "W5", "W6", "W7", "W8")),
    "RULE-BK03-0013": _pada_group_handler(("N1", "N2", "N3", "N4", "N5", "N6")),
    "RULE-BK03-0014": _pada_group_handler(("N7", "N8")),
    "RULE-BK03-0015": _r0015,
    "RULE-BK03-0016": _color_matrix_handler("BLUE"),
    "RULE-BK03-0017": _color_matrix_handler("GREEN"),
    "RULE-BK03-0018": _color_matrix_handler("RED"),
    "RULE-BK03-0019": _color_matrix_handler("YELLOW", advisory=True, oqs=("OQ-060",)),
    "RULE-BK03-0020": _color_matrix_handler("WHITE", advisory=True, oqs=("OQ-052",)),
    "RULE-BK03-0021": _r0021,
    "RULE-BK03-0022": _r0022,
}
