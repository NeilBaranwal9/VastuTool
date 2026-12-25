"""All 7 deterministic rule handlers for BK-04 (Gridding Geometry & Calculation Modes)."""

from __future__ import annotations

from typing import Any, Dict

from ..geometry.zones import PADVINYAAS_81_SPANS
from ..models import CORNER_ZONES_16, NON_CORNER_ZONES_16
from .context import EvaluationContext, RuleHandler, is_advisory_enabled, make_verdict


def _is_square(ctx: EvaluationContext) -> bool:
    return abs(ctx.geometry.aspect_ratio - 1.0) <= 0.01


def _r0001(ctx: EvaluationContext, rule: Dict[str, Any]) -> Dict[str, Any]:
    gm = str(ctx.config["gridding_method"])
    is_equal = gm == "SHAKTI_CHAKRA_EQUAL_ANGLE"
    return make_verdict(
        rule,
        status="DEFECT" if is_equal else "IDEAL",
        severity="HIGH" if is_equal else "INFO",
        computed_evidence={"gridding_method": gm, "equal_zone_deg": 22.5, "equal_pada_deg": 11.25},
    )


def _r0002(ctx: EvaluationContext, rule: Dict[str, Any]) -> Dict[str, Any]:
    gm = str(ctx.config["gridding_method"])
    north0 = abs(ctx.geometry.true_north_deg) <= 0.01 or abs(ctx.geometry.true_north_deg - 360.0) <= 0.01
    warn = _is_square(ctx) and north0 and gm == "SHAKTI_CHAKRA_EQUAL_ANGLE"
    return make_verdict(
        rule,
        status="DEFECT" if warn else "IDEAL",
        severity="HIGH" if warn else "INFO",
        effect_summary="BAR_CHART_DISTORTION_WARNING: equal-angle slicing on a 0 deg North square produces non-uniform zone areas." if warn else "No equal-angle square-plot distortion triggered.",
        computed_evidence={"warning": warn, "aspect_ratio": ctx.geometry.aspect_ratio, "true_north_deg": ctx.geometry.true_north_deg},
    )


def _r0003(ctx: EvaluationContext, rule: Dict[str, Any]) -> Dict[str, Any]:
    anchor = str(ctx.config["north_anchor_mode"])
    bisects = anchor == "BISECT_N5_SOMA"
    return make_verdict(
        rule,
        status="IDEAL" if bisects else "CONDITIONAL",
        severity="INFO" if bisects else "HIGH",
        computed_evidence={"north_anchor_mode": anchor, "n5_bisected_at_0": bisects},
    )


def _r0004(ctx: EvaluationContext, rule: Dict[str, Any]) -> Dict[str, Any] | None:
    if not is_advisory_enabled(ctx):
        return None
    plot = ctx.property_input["plot"]
    length = float(plot.get("length") or 0.0)
    width = float(plot.get("width") or 0.0)
    inner_side = min(length, width) if (length > 0 and width > 0) else None
    is_rect = not _is_square(ctx)
    return make_verdict(
        rule, status="FORMULA" if is_rect else "NOT_APPLICABLE",
        evaluation_mode="ADVISORY_NEEDS_QUANTIFICATION", open_questions=("OQ-061",),
        computed_evidence={"aspect_ratio": ctx.geometry.aspect_ratio, "inner_square_side": inner_side, "is_rectangular": is_rect},
    )


def _r0005(ctx: EvaluationContext, rule: Dict[str, Any]) -> Dict[str, Any] | None:
    if not is_advisory_enabled(ctx):
        return None
    return make_verdict(
        rule, status="FORMULA", evaluation_mode="ADVISORY_NEEDS_QUANTIFICATION", open_questions=("OQ-062",),
        computed_evidence={"sector_spans_deg": dict(PADVINYAAS_81_SPANS), "sum_deg": round(sum(PADVINYAAS_81_SPANS.values()), 4)},
    )


def _r0006(ctx: EvaluationContext, rule: Dict[str, Any]) -> Dict[str, Any] | None:
    if not is_advisory_enabled(ctx):
        return None
    return make_verdict(
        rule, status="CONDITIONAL" if _is_square(ctx) else "NOT_APPLICABLE",
        evaluation_mode="ADVISORY_NEEDS_QUANTIFICATION", open_questions=("OQ-063",),
        computed_evidence={"zone_shares_pct": dict(ctx.geometry.zone_area_shares_pct)},
    )


def _r0007(ctx: EvaluationContext, rule: Dict[str, Any]) -> Dict[str, Any] | None:
    if not is_advisory_enabled(ctx):
        return None
    shares = ctx.geometry.zone_area_shares_pct
    corners = {z: shares[z] for z in CORNER_ZONES_16}
    non_corners = {z: shares[z] for z in NON_CORNER_ZONES_16}
    return make_verdict(
        rule, status="CONDITIONAL" if _is_square(ctx) else "NOT_APPLICABLE",
        evaluation_mode="ADVISORY_NEEDS_QUANTIFICATION", open_questions=("OQ-064",),
        computed_evidence={"corner_zones_pct": corners, "non_corner_zones_pct": non_corners, "corner_count": 4, "non_corner_count": 12},
    )


BK04_HANDLERS: Dict[str, RuleHandler] = {
    "RULE-BK04-0001": _r0001,
    "RULE-BK04-0002": _r0002,
    "RULE-BK04-0003": _r0003,
    "RULE-BK04-0004": _r0004,
    "RULE-BK04-0005": _r0005,
    "RULE-BK04-0006": _r0006,
    "RULE-BK04-0007": _r0007,
}
