"""Evaluation context and verdict factory backed strictly by rules_registry.json."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Callable, Dict, Iterable, Mapping

from ..models import GeometryResult
from ..registry import RuleRegistry


@dataclass(frozen=True)
class EvaluationContext:
    property_input: Mapping[str, Any]
    config: Mapping[str, Any]
    geometry: GeometryResult
    registry: RuleRegistry
    navapadartha_9: Mapping[str, Any] | None = None
    marma_metrics: Mapping[str, Any] | None = None

    def active_profiles(self) -> set[str]:
        prof = str(self.config["tradition_profile"])
        if prof == "MULTI_PROFILE_COMPARE":
            return {
                "BK-01:Classical_8Dir_NiranjanBabu",
                "BK-02:Modern_16Zone_32Entrance",
                "BK-03:Modern_16Zone_ElementalColor",
                "BK-04:Geometric_Gridding_Methodology",
                "BK-05:Modern_Apartment_AppliedVastu",
                "BK-06:Classical_North_VishwakarmaPrakash",
            }
        # Shared modern geometry rules (BK-04) execute when comparing or when active;
        # primary profile always executes its own rules.
        active = {prof}
        if self.config["gridding_method"] in ("PADVINYAAS_81_PROJECTED", "COMPARE_BOTH"):
            active.add("BK-04:Geometric_Gridding_Methodology")
        if prof == "BK-02:Modern_16Zone_32Entrance":
            # BK-03 supplies the missing 32-pada verdicts & 5-element cycle (OQ-055, OQ-056)
            active.add("BK-03:Modern_16Zone_ElementalColor")
        if self.property_input["property"]["building_type"] in ("FLAT", "APARTMENT"):
            active.add("BK-05:Modern_Apartment_AppliedVastu")
        return active


RuleHandler = Callable[[EvaluationContext, Dict[str, Any]], Dict[str, Any] | None]


def make_verdict(
    rule: Mapping[str, Any],
    *,
    status: str,
    severity: str | None = None,
    effect_summary: str | None = None,
    computed_evidence: Mapping[str, Any] | None = None,
    evaluation_mode: str | None = None,
    open_questions: Iterable[str] = (),
    extra_conflicts: Iterable[str] = (),
) -> Dict[str, Any]:
    """Build a schema-compliant AuditReport rule_verdict stamped from rules_registry.json."""
    default_mode = str(rule["execution_tier"])
    mode = evaluation_mode or default_mode
    conflicts = sorted(set(rule.get("conflicts_with", [])) | set(extra_conflicts))
    verdict: Dict[str, Any] = {
        "rule_id": str(rule["rule_id"]),
        "tradition_profile": str(rule["tradition_profile"]),
        "status": status,
        "severity": str(severity or rule["evaluation"].get("severity", "INFO")),
        "evaluation_mode": mode,
        "computed_evidence": dict(computed_evidence or {}),
        "effect_summary": str(effect_summary or rule["evaluation"].get("effect_summary", "")),
        "citation": str(rule["citation"]),
        "verbatim_quote": str(rule["verbatim_quote"]),
        "conflicts_with": conflicts,
    }
    oq_list = sorted(set(open_questions))
    if oq_list:
        verdict["open_questions"] = oq_list
    return verdict


def is_advisory_enabled(ctx: EvaluationContext) -> bool:
    return bool(ctx.config.get("include_advisory_rules", True))


def room_type_alias(raw_type: str) -> str:
    t = raw_type.upper().strip()
    aliases = {
        "WC": "TOILET",
        "WASHROOM": "TOILET",
        "BATHROOM": "BATH",
        "PUJA": "POOJA",
        "PRAYER": "POOJA",
        "POOJA_ROOM": "POOJA",
        "KIDS_BEDROOM": "KIDS_BEDROOM",
        "CHILDREN_ROOM": "KIDS_BEDROOM",
        "LIVING": "LIVING_ROOM",
        "DRAWING_ROOM": "LIVING_ROOM",
        "HALL": "LIVING_ROOM",
        "MASTER_BED": "MASTER_BEDROOM",
        "STUDY": "STUDY_ROOM",
        "DINING_ROOM": "DINING",
        "LOUNGE": "LIVING_ROOM",
    }
    return aliases.get(t, t)
