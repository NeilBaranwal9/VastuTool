"""Pure deterministic multi-tradition / multi-preset comparison engine."""

from __future__ import annotations

import copy
from typing import Any, Dict, List, Mapping, Sequence

from .engine import run_audit
from .registry import load_registry


def _detect_semantic_conflicts(
    reports: Mapping[str, Dict[str, Any]],
    presets: Sequence[str],
) -> List[Dict[str, Any]]:
    """Surface cross-tradition disagreements keyed to CONFLICT-001..019."""
    diffs: List[Dict[str, Any]] = []
    verdicts_by_p = {
        p: {v["rule_id"]: v for v in reports[p]["rule_verdicts"]}
        for p in presets
    }
    all_rids = sorted({rid for vmap in verdicts_by_p.values() for rid in vmap})
    registry = load_registry()
    for rid in all_rids:
        statuses = {p: verdicts_by_p[p][rid]["status"] for p in presets if rid in verdicts_by_p[p]}
        if len(set(statuses.values())) > 1:
            rule = registry.get(rid)
            diffs.append({
                "kind": "RULE_VERDICT_DIVERGENCE",
                "rule_id": rid,
                "domain": rule["domain"],
                "statuses_by_preset": statuses,
                "conflicts_with": list(rule.get("conflicts_with", [])),
                "citation": rule["citation"],
            })

    # Explicit cross-book room placement & policy comparisons (CONFLICT-001/003/006/013/018/019)
    pair_checks = [
        ("CONFLICT-001", "ROOM_PLACEMENT", "RULE-BK01-0135", "RULE-BK02-0005", "Toilet NW/SE (BK-01) vs SSW/WNW (BK-02)"),
        ("CONFLICT-003", "ROOM_PLACEMENT", "RULE-BK01-0121", "RULE-BK02-0005", "Kitchen SE/NW (BK-01) vs SE/SSE (BK-02)"),
        ("CONFLICT-006", "REMEDY", "RULE-BK01-0006", "RULE-BK02-0007", "Structural/classical (BK-01) vs zero-demolition tape/metal strips (BK-02)"),
        ("CONFLICT-013", "COLOR", "RULE-BK01-0140", "RULE-BK03-0016", "Room-function palette (BK-01) vs element-overrides-room (BK-03)"),
        ("CONFLICT-018", "ROOM_PLACEMENT", "RULE-BK02-0005", "RULE-BK05-0004", "SSE bedroom & NW kitchen (BK-02 vs BK-05)"),
        ("CONFLICT-019", "COLOR", "RULE-BK03-0021", "RULE-BK05-0006", "Universal neutral CREAM (BK-03) vs WHITE/OFF_WHITE (BK-05)"),
    ]
    for cid, dom, r_a, r_b, desc in pair_checks:
        st_a = {p: verdicts_by_p[p][r_a]["status"] for p in presets if r_a in verdicts_by_p[p]}
        st_b = {p: verdicts_by_p[p][r_b]["status"] for p in presets if r_b in verdicts_by_p[p]}
        if not (st_a and st_b):
            continue
        vals = set(st_a.values()) | set(st_b.values())
        cfg_diff = False
        if cid == "CONFLICT-006":
            cfg_diff = len({reports[p]["active_config"]["allow_zero_demolition_remedies"] for p in presets}) > 1
        elif cid in ("CONFLICT-013", "CONFLICT-019"):
            cfg_diff = len({reports[p]["active_config"]["color_precedence_mode"] for p in presets}) > 1
        elif cid == "CONFLICT-001":
            cfg_diff = True  # BK-01 NW/SE vs BK-02 SSW/WNW toilet placement matrix
        elif cid == "CONFLICT-018":
            cfg_diff = True  # BK-02 vs BK-05 opposite SSE bedroom & NW kitchen rulings
        if len(vals) > 1 or cfg_diff:
            diffs.append({
                "kind": "CROSS_BOOK_CONFLICT",
                "conflict_id": cid,
                "domain": dom,
                "description": desc,
                "rule_pair": [r_a, r_b],
                "statuses_a": st_a,
                "statuses_b": st_b,
            })
    return diffs


def _compare_colors(reports: Mapping[str, Dict[str, Any]], presets: Sequence[str]) -> List[Dict[str, Any]]:
    by_preset = {
        p: {r["room_id"]: r for r in reports[p]["room_color_recommendations"]}
        for p in presets
    }
    room_ids = sorted({rid for m in by_preset.values() for rid in m})
    out: List[Dict[str, Any]] = []
    for rid in room_ids:
        entries = {
            p: {
                "zone_16": by_preset[p][rid]["zone_16"],
                "allowed_colors": by_preset[p][rid]["allowed_colors"],
                "forbidden_colors": by_preset[p][rid]["forbidden_colors"],
                "active_defects": by_preset[p][rid]["active_defects"],
            }
            for p in presets
            if rid in by_preset[p]
        }
        allow_sigs = {tuple(e["allowed_colors"]) for e in entries.values()}
        forbid_sigs = {tuple(e["forbidden_colors"]) for e in entries.values()}
        out.append({
            "room_id": rid,
            "differs_across_presets": len(allow_sigs) > 1 or len(forbid_sigs) > 1,
            "by_preset": entries,
        })
    return out


def _compare_remedies(reports: Mapping[str, Dict[str, Any]], presets: Sequence[str]) -> Dict[str, Any]:
    per_preset: Dict[str, Any] = {}
    for p in presets:
        plan = reports[p]["remedy_plan"]
        zd = [r["description"] for r in plan if r["remedy_type"] == "ZERO_DEMOLITION"]
        st = [r["description"] for r in plan if r["remedy_type"] == "STRUCTURAL"]
        per_preset[p] = {
            "total": len(plan),
            "zero_demolition_count": len(zd),
            "structural_count": len(st),
            "remedy_mode": reports[p]["active_config"]["remedy_mode"],
            "allow_zero_demolition_remedies": reports[p]["active_config"]["allow_zero_demolition_remedies"],
        }
    return {"by_preset": per_preset}


def compare_profiles(
    property_input: Dict[str, Any],
    presets: Sequence[str],
    overrides: Dict[str, Any] | None = None,
) -> Dict[str, Any]:
    """Run deterministic audits across 2+ presets and return a structured diff."""
    preset_list = list(presets)
    if len(preset_list) < 2:
        raise ValueError("compare_profiles requires at least 2 presets")
    reports: Dict[str, Dict[str, Any]] = {}
    per_preset_summary: Dict[str, Any] = {}
    for preset in preset_list:
        cfg_override = copy.deepcopy(overrides) if overrides else None
        rep = run_audit(property_input, cfg_override, preset=preset)
        reports[preset] = rep
        per_preset_summary[preset] = {
            "tradition_profile": rep["active_config"]["tradition_profile"],
            "verdict_count": len(rep["rule_verdicts"]),
            "summary_metrics": rep["summary_metrics"],
            "active_conflict_ids": [c["conflict_id"] for c in rep["active_conflicts"]],
            "ayadi_summary": rep["ayadi_summary"],
        }

    divergent = _detect_semantic_conflicts(reports, preset_list)
    div_domains = {d["domain"] for d in divergent}
    registry = load_registry()
    all_domains = sorted(registry.rules_by_domain.keys())
    agreed_domains = [d for d in all_domains if d not in div_domains]

    return {
        "presets_compared": preset_list,
        "rules_registry_sha256": registry.content_sha256,
        "per_preset_summary": per_preset_summary,
        "agreed_domains": agreed_domains,
        "divergent_verdicts": divergent,
        "room_color_comparison": _compare_colors(reports, preset_list),
        "remedy_comparison": _compare_remedies(reports, preset_list),
    }
