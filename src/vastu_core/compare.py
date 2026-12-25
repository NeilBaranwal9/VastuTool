"""Pure deterministic multi-tradition / multi-preset comparison engine."""

from __future__ import annotations

import copy
from typing import Any, Dict, List, Mapping, Sequence

from .engine import run_audit
from .registry import load_registry


_CROSS_BOOK_PAIR_CHECKS = (
    ("CONFLICT-001", "ROOM_PLACEMENT", "RULE-BK01-0135", "RULE-BK02-0005", "Toilet NW/SE (BK-01) vs SSW/WNW (BK-02)"),
    ("CONFLICT-003", "ROOM_PLACEMENT", "RULE-BK01-0121", "RULE-BK02-0005", "Kitchen SE/NW (BK-01) vs SE/SSE (BK-02)"),
    ("CONFLICT-006", "REMEDY", "RULE-BK01-0006", "RULE-BK02-0007", "Structural/classical (BK-01) vs zero-demolition tape/metal strips (BK-02)"),
    ("CONFLICT-013", "COLOR", "RULE-BK01-0140", "RULE-BK03-0016", "Room-function palette (BK-01) vs element-overrides-room (BK-03)"),
    ("CONFLICT-018", "ROOM_PLACEMENT", "RULE-BK02-0005", "RULE-BK05-0004", "SSE bedroom & NW kitchen (BK-02 vs BK-05)"),
    ("CONFLICT-019", "COLOR", "RULE-BK03-0021", "RULE-BK05-0006", "Universal neutral CREAM (BK-03) vs WHITE/OFF_WHITE (BK-05)"),
    ("CONFLICT-020", "PROPORTION_AYADI", "RULE-BK01-0052", "RULE-BK06-0050", "Linear L/B 6-param Ayadi (BK-01) vs area-based Pind 9-param Navapadartha (BK-06)"),
    ("CONFLICT-021", "PROPORTION_AYADI", "RULE-BK01-0051", "RULE-BK06-0049", "Acharya 45.72 cm / Mayamata 72 cm (BK-01) vs VKP 60.96 cm hasta (BK-06)"),
    ("CONFLICT-023", "ROOM_PLACEMENT", "RULE-BK01-0135", "RULE-BK06-0041", "Toilet NW/SE (BK-01) vs SSW (BK-06)"),
    ("CONFLICT-024", "ROOM_PLACEMENT", "RULE-BK01-0134", "RULE-BK06-0041", "Storeroom NW (BK-01) vs N (BK-06)"),
    ("CONFLICT-025", "MANDALA", "RULE-BK01-0183", "RULE-BK06-0044", "Sarvatobhadra with verandah (BK-01) vs without verandah (BK-06)"),
    ("CONFLICT-026", "ENTRANCE", "RULE-BK03-0014", "RULE-BK06-0033", "Modern 32-pada verdicts (BK-03) vs North Indian classical verdicts (BK-06)"),
    ("CONFLICT-029", "PROPORTION_AYADI", "RULE-BK01-0187", "RULE-BK06-0053", "Cot 3:5 ratio (BK-01) vs 81/90 in bed ratios (BK-06)"),
    ("CONFLICT-031", "PLOT", "RULE-BK05-0004", "RULE-BK06-0020", "Apartment shared wall gap (BK-05) vs Sanghat/shared-wall defect (BK-06)"),
)


_CONFLICT_CONFIG_KEYS = {
    "CONFLICT-006": "allow_zero_demolition_remedies",
    "CONFLICT-013": "color_precedence_mode",
    "CONFLICT-019": "color_precedence_mode",
    "CONFLICT-020": "vkp_aay_formula_mode",
    "CONFLICT-021": "hasta_standard",
    "CONFLICT-029": "vkp_bed_proportion_mode",
}
_ALWAYS_DIFF_CONFLICTS = frozenset({
    "CONFLICT-001", "CONFLICT-018", "CONFLICT-023", "CONFLICT-024",
    "CONFLICT-025", "CONFLICT-026", "CONFLICT-031",
})


def _pair_has_config_diff(cid: str, reports: Mapping[str, Dict[str, Any]], presets: Sequence[str]) -> bool:
    key = _CONFLICT_CONFIG_KEYS.get(cid)
    if key:
        return len({reports[p]["active_config"][key] for p in presets}) > 1
    return cid in _ALWAYS_DIFF_CONFLICTS


def _collect_verdict_divergences(verdicts_by_p: Mapping[str, Dict[str, Any]], presets: Sequence[str]) -> List[Dict[str, Any]]:
    registry = load_registry()
    all_rids = sorted({rid for vmap in verdicts_by_p.values() for rid in vmap})
    diffs: List[Dict[str, Any]] = []
    for rid in all_rids:
        statuses = {p: verdicts_by_p[p][rid]["status"] for p in presets if rid in verdicts_by_p[p]}
        if len(set(statuses.values())) > 1:
            rule = registry.get(rid)
            diffs.append({
                "kind": "RULE_VERDICT_DIVERGENCE", "rule_id": rid, "domain": rule["domain"],
                "statuses_by_preset": statuses, "conflicts_with": list(rule.get("conflicts_with", [])),
                "citation": rule["citation"],
            })
    return diffs


def _pair_statuses(verdicts_by_p: Mapping[str, Dict[str, Any]], presets: Sequence[str], rid: str) -> Dict[str, str]:
    return {p: verdicts_by_p[p][rid]["status"] for p in presets if rid in verdicts_by_p[p]}


def _detect_semantic_conflicts(reports: Mapping[str, Dict[str, Any]], presets: Sequence[str]) -> List[Dict[str, Any]]:
    """Surface cross-tradition disagreements keyed to CONFLICT-001..031."""
    verdicts_by_p = {p: {v["rule_id"]: v for v in reports[p]["rule_verdicts"]} for p in presets}
    diffs = _collect_verdict_divergences(verdicts_by_p, presets)
    for cid, dom, r_a, r_b, desc in _CROSS_BOOK_PAIR_CHECKS:
        st_a, st_b = _pair_statuses(verdicts_by_p, presets, r_a), _pair_statuses(verdicts_by_p, presets, r_b)
        has_diff = len(set(st_a.values()) | set(st_b.values())) > 1 or _pair_has_config_diff(cid, reports, presets)
        if st_a and st_b and has_diff:
            diffs.append({
                "kind": "CROSS_BOOK_CONFLICT", "conflict_id": cid, "domain": dom,
                "description": desc, "rule_pair": [r_a, r_b], "statuses_a": st_a, "statuses_b": st_b,
            })
    return diffs


def _color_entry(rec: Mapping[str, Any]) -> Dict[str, Any]:
    return {
        "zone_16": rec["zone_16"], "allowed_colors": rec["allowed_colors"],
        "forbidden_colors": rec["forbidden_colors"], "active_defects": rec["active_defects"],
    }


def _entries_differ(entries: Mapping[str, Dict[str, Any]]) -> bool:
    allow_sets = {tuple(e["allowed_colors"]) for e in entries.values()}
    forbid_sets = {tuple(e["forbidden_colors"]) for e in entries.values()}
    return len(allow_sets) > 1 or len(forbid_sets) > 1


def _compare_colors(reports: Mapping[str, Dict[str, Any]], presets: Sequence[str]) -> List[Dict[str, Any]]:
    by_preset = {p: {r["room_id"]: r for r in reports[p]["room_color_recommendations"]} for p in presets}
    out: List[Dict[str, Any]] = []
    for rid in sorted({rid for m in by_preset.values() for rid in m}):
        entries = {p: _color_entry(by_preset[p][rid]) for p in presets if rid in by_preset[p]}
        out.append({"room_id": rid, "differs_across_presets": _entries_differ(entries), "by_preset": entries})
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
