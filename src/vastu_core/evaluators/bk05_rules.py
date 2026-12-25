"""All 7 deterministic rule handlers for BK-05 (AppliedVastu Flats & Apartments)."""

from __future__ import annotations

from typing import Any, Dict

from ..models import ZONE_16
from .context import EvaluationContext, RuleHandler, is_advisory_enabled, make_verdict, room_type_alias

BK05_BALCONY_IDEAL = frozenset({"E", "N", "NNE"})
BK05_BALCONY_DEFECT = frozenset({"ESE", "SE", "S"})

BK05_ROOM_VERDICTS: Dict[str, Dict[str, str]] = {
    "SW": {"MASTER_BEDROOM": "IDEAL", "BEDROOM": "IDEAL", "TOILET": "DEFECT"},
    "S": {"BEDROOM": "IDEAL", "MASTER_BEDROOM": "IDEAL"},
    "SSW": {"TOILET": "IDEAL", "BEDROOM": "DEFECT", "MASTER_BEDROOM": "DEFECT"},
    "SSE": {"TOILET": "DEFECT", "BEDROOM": "DEFECT", "MASTER_BEDROOM": "DEFECT"},
    "SE": {"TOILET": "DEFECT"},
    "NE": {"POOJA": "IDEAL", "BEDROOM": "DEFECT", "MASTER_BEDROOM": "DEFECT"},
    "ENE": {"POOJA": "ACCEPTABLE", "TOILET": "DEFECT"},
    "WSW": {"STUDY_ROOM": "IDEAL", "TOILET": "DEFECT"},
    "NW": {"KITCHEN": "IDEAL", "TOILET": "DEFECT"},
    "NNW": {"KITCHEN": "DEFECT", "LIVING_ROOM": "IDEAL"},
    "N": {"DINING": "ACCEPTABLE"},
    "NNE": {"DINING": "ACCEPTABLE"},
    "E": {"BATH": "ACCEPTABLE"},
    "WNW": {"LIVING_ROOM": "DEFECT"},
}

BK05_AUSPICIOUS_PLANTS = frozenset({"PEACE_LILY", "MONEY_PLANT", "LUCKY_BAMBOO", "JASMINE", "NEEM"})


def _is_apartment(ctx: EvaluationContext) -> bool:
    return str(ctx.property_input["property"]["building_type"]) in ("FLAT", "APARTMENT")


def _r0001(ctx: EvaluationContext, rule: Dict[str, Any]) -> Dict[str, Any]:
    if not _is_apartment(ctx):
        return make_verdict(rule, status="NOT_APPLICABLE", severity="INFO")
    hits = [
        {"opening_id": ep.opening_id, "pada_32": ep.pada_32}
        for ep in ctx.geometry.entrance_projections
        if ep.is_main_entrance and ep.pada_32 in ("W6", "W7")
    ]
    return make_verdict(rule, status="DEFECT" if hits else "IDEAL", severity="HIGH" if hits else "INFO", computed_evidence={"inauspicious_entrances": hits})


def _r0002(ctx: EvaluationContext, rule: Dict[str, Any]) -> Dict[str, Any] | None:
    if not is_advisory_enabled(ctx):
        return None
    sample = ctx.geometry.devta_45_mappings[:3]
    return make_verdict(
        rule, status="CONDITIONAL", evaluation_mode="ADVISORY_NEEDS_QUANTIFICATION", open_questions=("OQ-065",),
        computed_evidence={"devta_count": len(ctx.geometry.devta_45_mappings), "first_three": [d["name"] for d in sample], "scheme": sample[0]["numbering_scheme"] if sample else ""},
    )


def _balcony_hits(ctx: EvaluationContext, zone_set: frozenset[str]) -> list[Dict[str, str]]:
    return [
        {"fixture_id": b.fixture_id, "zone_16": b.zone_16}
        for b in ctx.geometry.fixture_projections
        if b.fixture_type == "BALCONY" and b.zone_16 in zone_set
    ]


def _r0003(ctx: EvaluationContext, rule: Dict[str, Any]) -> Dict[str, Any]:
    if not _is_apartment(ctx):
        return make_verdict(rule, status="NOT_APPLICABLE", severity="INFO")
    bad = _balcony_hits(ctx, BK05_BALCONY_DEFECT)
    good = _balcony_hits(ctx, BK05_BALCONY_IDEAL)
    if not good and not bad:
        return make_verdict(rule, status="NOT_APPLICABLE", severity="INFO", computed_evidence={"balconies_evaluated": []})
    return make_verdict(rule, status="DEFECT" if bad else "IDEAL", severity="HIGH" if bad else "INFO", computed_evidence={"ideal": good, "defects": bad})


def _evaluated_bk05_rooms(ctx: EvaluationContext) -> list[Dict[str, Any]]:
    evaluated = [
        {"room_id": rp.room_id, "type": room_type_alias(rp.room_type), "zone_16": rp.primary_zone_16, "verdict": v}
        for rp in ctx.geometry.room_projections
        if (v := BK05_ROOM_VERDICTS.get(rp.primary_zone_16, {}).get(room_type_alias(rp.room_type)))
    ]
    if str((ctx.property_input.get("brahmasthana") or {}).get("usage") or "").upper() == "OPEN_AREA":
        evaluated.append({"zone_16": "CENTER", "type": "OPEN_AREA", "verdict": "IDEAL"})
    return evaluated


def _r0004(ctx: EvaluationContext, rule: Dict[str, Any]) -> Dict[str, Any]:
    if not _is_apartment(ctx):
        return make_verdict(rule, status="NOT_APPLICABLE", severity="INFO")
    evaluated = _evaluated_bk05_rooms(ctx)
    defects = [rec for rec in evaluated if rec["verdict"] == "DEFECT"]
    status = "DEFECT" if defects else ("IDEAL" if evaluated else "NOT_APPLICABLE")
    return make_verdict(rule, status=status, severity="HIGH" if defects else "INFO", computed_evidence={"evaluated": evaluated, "defects": defects})


def _r0005(ctx: EvaluationContext, rule: Dict[str, Any]) -> Dict[str, Any] | None:
    if not is_advisory_enabled(ctx):
        return None
    normalized = {z: round(ctx.geometry.zone_area_shares_pct[z] / 6.25, 4) for z in ZONE_16}
    return make_verdict(
        rule, status="FORMULA", evaluation_mode="ADVISORY_NEEDS_QUANTIFICATION", open_questions=("OQ-066",),
        computed_evidence={"balance_unit": 1.0, "normalized_zones": normalized},
    )


def _r0006(ctx: EvaluationContext, rule: Dict[str, Any]) -> Dict[str, Any] | None:
    if not is_advisory_enabled(ctx):
        return None
    mode = str(ctx.config.get("color_precedence_mode", ""))
    return make_verdict(
        rule, status="IDEAL", evaluation_mode="ADVISORY_NEEDS_QUANTIFICATION", open_questions=("OQ-052",),
        computed_evidence={"neutral_fallback": ["WHITE", "OFF_WHITE"], "color_precedence_mode": mode},
    )


def _r0007(ctx: EvaluationContext, rule: Dict[str, Any]) -> Dict[str, Any] | None:
    if not is_advisory_enabled(ctx):
        return None
    matched = []
    for rem in ctx.property_input.get("applied_remedies", []):
        name = str(rem.get("item_name", "")).upper().replace(" ", "_")
        if name in BK05_AUSPICIOUS_PLANTS:
            matched.append(name)
    for fx in ctx.geometry.fixture_projections:
        if fx.fixture_type in BK05_AUSPICIOUS_PLANTS:
            matched.append(fx.fixture_type)
    mode = "USER_ASSERTED_QUALITATIVE" if matched else "ADVISORY_NEEDS_QUANTIFICATION"
    return make_verdict(rule, status="REMEDY", evaluation_mode=mode, open_questions=("OQ-067",), computed_evidence={"matched_plants": sorted(set(matched)), "whitelist": sorted(BK05_AUSPICIOUS_PLANTS)})


BK05_HANDLERS: Dict[str, RuleHandler] = {
    "RULE-BK05-0001": _r0001,
    "RULE-BK05-0002": _r0002,
    "RULE-BK05-0003": _r0003,
    "RULE-BK05-0004": _r0004,
    "RULE-BK05-0005": _r0005,
    "RULE-BK05-0006": _r0006,
    "RULE-BK05-0007": _r0007,
}
