"""Top-level pure deterministic orchestrator: (PropertyInput, EngineConfig) -> AuditReport."""

from __future__ import annotations

from typing import Any, Dict, List, Mapping, Sequence

from .ayadi import build_ayadi_summary, compute_navapadartha
from .colors import build_room_color_recommendations
from .config import resolve_config
from .evaluators import EvaluationContext, evaluate_all_rules
from .geometry import build_geometry_result, compute_marma_metrics
from .registry import load_registry
from .remedies import build_remedy_plan
from .validation import validate_audit_report, validate_property_input

ENGINE_VERSION = "0.1.0-stage7"

CONFLICT_FLAG_MAP: Mapping[str, str] = {
    "CONFLICT-001": "tradition_profile",
    "CONFLICT-002": "tradition_profile",
    "CONFLICT-003": "tradition_profile",
    "CONFLICT-004": "tradition_profile",
    "CONFLICT-005": "tradition_profile",
    "CONFLICT-006": "allow_zero_demolition_remedies",
    "CONFLICT-007": "tradition_profile",
    "CONFLICT-008": "tradition_profile",
    "CONFLICT-009": "tradition_profile",
    "CONFLICT-010": "zone_model",
    "CONFLICT-011": "color_precedence_mode",
    "CONFLICT-012": "color_precedence_mode",
    "CONFLICT-013": "color_precedence_mode",
    "CONFLICT-014": "gridding_method",
    "CONFLICT-015": "north_anchor_mode",
    "CONFLICT-016": "gridding_method",
    "CONFLICT-017": "tradition_profile",
    "CONFLICT-018": "tradition_profile",
    "CONFLICT-019": "color_precedence_mode",
    "CONFLICT-020": "vkp_aay_formula_mode",
    "CONFLICT-021": "hasta_standard",
    "CONFLICT-022": "tradition_profile",
    "CONFLICT-023": "tradition_profile",
    "CONFLICT-024": "tradition_profile",
    "CONFLICT-025": "tradition_profile",
    "CONFLICT-026": "tradition_profile",
    "CONFLICT-027": "door_ratio_authority",
    "CONFLICT-028": "well_authority",
    "CONFLICT-029": "vkp_bed_proportion_mode",
    "CONFLICT-030": "tradition_profile",
    "CONFLICT-031": "tradition_profile",
}


def _collect_active_conflicts(
    verdicts: Sequence[Mapping[str, Any]],
    config: Mapping[str, Any],
) -> List[Dict[str, Any]]:
    seen = sorted({cid for v in verdicts for cid in v.get("conflicts_with", []) if cid in CONFLICT_FLAG_MAP})
    return [
        {
            "conflict_id": cid,
            "config_flag": CONFLICT_FLAG_MAP[cid],
            "active_value": str(config[CONFLICT_FLAG_MAP[cid]]),
        }
        for cid in seen
    ]


def _weighted_balance(verdicts: Sequence[Mapping[str, Any]], weights: Mapping[str, Any]) -> float:
    pos = sum(float(weights.get(v["severity"], 0)) for v in verdicts if v["status"] in ("IDEAL", "ACCEPTABLE"))
    neg = sum(float(weights.get(v["severity"], 0)) for v in verdicts if v["status"] == "DEFECT")
    return round(pos - neg, 4)


def _compute_summary_metrics(verdicts: Sequence[Mapping[str, Any]], config: Mapping[str, Any]) -> Dict[str, Any]:
    sev_counts = {"CRITICAL": 0, "HIGH": 0, "MEDIUM": 0, "LOW": 0, "INFO": 0}
    for v in verdicts:
        sev_counts[str(v["severity"])] += 1
    merit = sum(1 for v in verdicts if v["status"] in ("IDEAL", "ACCEPTABLE"))
    demerit = sum(1 for v in verdicts if v["status"] == "DEFECT")
    balance = "MERIT_EXCEEDS_DEMERIT" if merit > demerit else ("DEMERIT_EXCEEDS_MERIT" if merit < demerit else "BALANCED_TIE")
    use_weighted = config.get("scoring_mode") == "CONFIGURABLE_WEIGHTED"
    weighted_score = _weighted_balance(verdicts, config["severity_weights"]) if use_weighted else None
    disclaimer = "Engineering heuristic using caller-configured severity weights (ADR-001), not scriptural." if use_weighted else None
    return {"severity_counts": sev_counts, "merit_count": merit, "demerit_count": demerit, "balance_verdict": balance, "weighted_score": weighted_score, "weighted_score_disclaimer": disclaimer}


def _geometry_dict(geometry) -> Dict[str, Any]:
    out: Dict[str, Any] = {
        "centroid_xy": list(geometry.centroid_xy),
        "centroid_inside_polygon": geometry.centroid_inside_polygon,
        "plot_area": geometry.plot_area,
        "aspect_ratio": geometry.aspect_ratio,
        "true_north_deg": geometry.true_north_deg,
        "gridding_method": geometry.gridding_method,
        "north_anchor_mode": geometry.north_anchor_mode,
        "zone_area_shares_pct": dict(geometry.zone_area_shares_pct),
        "zone_balance_flags": dict(geometry.zone_balance_flags),
        "min_balance_line_pct": geometry.min_balance_line_pct,
        "max_balance_line_pct": geometry.max_balance_line_pct,
        "building_prakriti": geometry.building_prakriti,
        "entrance_padas": [
            {
                "opening_id": ep.opening_id,
                "is_main_entrance": ep.is_main_entrance,
                "azimuth_deg": ep.azimuth_deg,
                "pada_32": ep.pada_32,
                "straddles_boundary": ep.straddles_boundary,
                "boundary_delta_deg": ep.boundary_delta_deg,
            }
            for ep in geometry.entrance_projections
        ],
        "devta_45_mappings": [dict(d) for d in geometry.devta_45_mappings],
        "room_projections": [
            {
                "room_id": rp.room_id,
                "room_type": rp.room_type,
                "primary_zone_16": rp.primary_zone_16,
                "zone_area_shares_pct": dict(rp.zone_area_shares_pct),
                "from_polygon": rp.from_polygon,
            }
            for rp in geometry.room_projections
        ],
    }
    if geometry.compare_diff is not None:
        out["gridding_comparison"] = dict(geometry.compare_diff)
    if geometry.extra_notes:
        out["notes"] = list(geometry.extra_notes)
    return out


def run_audit(property_input: Dict[str, Any], engine_config: Dict[str, Any] | None = None, *, preset: str | None = None) -> Dict[str, Any]:
    """Run a pure offline deterministic Vastu audit and return a validated AuditReport dict."""
    validate_property_input(property_input)
    config = resolve_config(engine_config, preset_override=preset)
    registry = load_registry()
    geometry = build_geometry_result(property_input, config)
    plot = property_input.get("plot") or {}
    has_dims = plot.get("length") is not None and plot.get("width") is not None
    unit = str(plot.get("unit", "FEET"))
    ctx = EvaluationContext(
        property_input=property_input, config=config, geometry=geometry, registry=registry,
        navapadartha_9=compute_navapadartha(float(plot["length"]), float(plot["width"]), unit, config) if has_dims else None,
        marma_metrics=compute_marma_metrics(float(plot["length"]), float(plot["width"]), unit, config) if has_dims else None,
    )
    verdicts = evaluate_all_rules(ctx)
    ayadi_summary = build_ayadi_summary(property_input, config) if "BK-01:Classical_8Dir_NiranjanBabu" in ctx.active_profiles() else None
    report: Dict[str, Any] = {
        "engine_version": ENGINE_VERSION, "rules_registry_sha256": registry.content_sha256,
        "active_config": config, "geometry_summary": _geometry_dict(geometry),
        "ayadi_summary": ayadi_summary, "rule_verdicts": verdicts,
        "room_color_recommendations": build_room_color_recommendations(property_input, config, geometry),
        "remedy_plan": build_remedy_plan(verdicts, registry.rules_by_id, config),
        "active_conflicts": _collect_active_conflicts(verdicts, config),
        "summary_metrics": _compute_summary_metrics(verdicts, config),
    }
    validate_audit_report(report)
    return report
