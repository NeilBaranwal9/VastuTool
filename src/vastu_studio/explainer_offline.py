"""Mode 1 pure deterministic explainer rendering strictly from EvidencePacket."""

from __future__ import annotations

import json
from typing import Any, Dict, List, Mapping

from .explainer_verify import verified_report_for_deterministic


def _join_or_none(items: List[str]) -> str:
    return ", ".join(items) if items else "none"


def _format_calc_steps(packet: Mapping[str, Any]) -> List[str]:
    geom = packet["geometry_facts"]
    cfg = packet["active_config"]
    sm = packet["summary_metrics"]
    cx, cy = geom["centroid_xy"]
    steps = [
        f"Centroid ({cx}, {cy}), inside_polygon={geom['centroid_inside_polygon']}, north={geom['true_north_deg']}°.",
        f"Config: preset={cfg.get('preset', '')}, grid={cfg.get('gridding_method', '')}, anchor={cfg.get('north_anchor_mode', '')}.",
        f"Counts: merit={sm.get('merit_count', 0)}, demerit={sm.get('demerit_count', 0)}, verdict={sm.get('balance_verdict', '')}.",
    ]
    if geom["cut_zones"] or geom["extended_zones"]:
        steps.append(f"Zone flags: CUT=[{_join_or_none(geom['cut_zones'])}], EXTENDED=[{_join_or_none(geom['extended_zones'])}].")
    return steps


def _priority_row(item: Mapping[str, Any]) -> Dict[str, str]:
    rems = (item.get("recommendations") or {}).get("remedies") or []
    valid_rem = next((str(r) for r in rems if r and r != "NONE"), "")
    return {
        "rule_id": item["rule_id"],
        "severity": item["severity"],
        "citation": item["citation"],
        "what_happened": item["effect_summary"],
        "why_it_matters": item["book_rationale"] or item["condition_expression"],
        "easiest_fix": valid_rem or item["condition_expression"],
    }


def _color_guidance_rows(packet: Mapping[str, Any]) -> List[Dict[str, Any]]:
    return [
        {
            "room_id": r["room_id"],
            "zone_16": r["zone_16"],
            "element_5": r["element_5"],
            "allowed_colors": list(r.get("allowed_colors") or []),
            "forbidden_colors": list(r.get("forbidden_colors") or []),
            "active_defects": list(r.get("active_defects") or []),
        }
        for r in packet["room_colors"]
    ]


def _base_payload(packet: Mapping[str, Any], headline: str, means: str, why: str, nxt: str) -> Dict[str, Any]:
    allowed = packet["allowed_ids"]
    steps = _format_calc_steps(packet)
    prios = [_priority_row(v) for v in packet["verdicts"][:5]]
    works = [{"rule_id": s["rule_id"], "citation": s["citation"], "summary": s["effect_summary"]} for s in packet["strengths"]]
    return {
        "mode": "offline_grounded",
        "mode_used": "deterministic",
        "focus_type": packet["focus"]["type"],
        "focus_id": packet["focus"]["id"],
        "headline": headline,
        "what_this_means": means,
        "why_it_triggered": why,
        "what_to_do_next": nxt,
        "calculation_steps": steps,
        "how_it_worked": steps,
        "priority_findings": prios,
        "top_priorities": prios,
        "strengths": works,
        "whats_working": works,
        "color_guidance": _color_guidance_rows(packet),
        "conflict_notes": list(packet["active_conflicts"]),
        "active_adrs": list(packet["active_adrs"]),
        "glossary_terms": list(packet["glossary_terms"]),
        "glossary_terms_used": list(packet["glossary_terms"]),
        "cited_rule_ids": list(allowed["rules"]),
        "cited_conflict_ids": list(allowed["conflicts"]),
        "cited_adr_ids": list(allowed["adrs"]),
        "suggested_questions": list(packet["suggested_questions"]),
        "packet_sha256": packet["packet_sha256"],
        "grounding_report": verified_report_for_deterministic(packet),
        "evidence_packet": dict(packet),
    }


def _non_empty_remedies(item: Mapping[str, Any]) -> List[str]:
    return [str(r) for r in ((item.get("recommendations") or {}).get("remedies") or []) if r and r != "NONE"]


def _render_rule(packet: Mapping[str, Any]) -> Dict[str, Any]:
    fid = str(packet["focus"]["id"] or "")
    item = next((v for v in packet["verdicts"] if v["rule_id"] == fid), None)
    if not item:
        return _base_payload(packet, f"{fid}: not present in registry.", "", "", "")
    rems = _non_empty_remedies(item)
    ev_txt = json.dumps(item["computed_evidence"], sort_keys=True)
    headline = f"{fid} ({item['status']} · {item['severity']}): {item['title']}"
    out = _base_payload(packet, headline, item["book_rationale"] or item["effect_summary"], f"condition={item['condition_expression']} | evidence={ev_txt}", rems[0] if rems else item["condition_expression"])
    out.update(citation=item["citation"], verbatim_quote=item["verbatim_quote"], conflicts_with=item["conflicts_with"])
    return out


def _room_allowed_text(rec: Mapping[str, Any]) -> str:
    return _join_or_none(rec.get("allowed_colors") or [])


def _render_room(packet: Mapping[str, Any]) -> Dict[str, Any]:
    fid = str(packet["focus"]["id"] or "")
    rec = next((r for r in packet["room_colors"] if r["room_id"] == fid), None)
    if not rec:
        return _base_payload(packet, f"Room '{fid}' not found in report.", "", "", "")
    defs = rec.get("active_defects") or []
    allowed_txt = _room_allowed_text(rec)
    forb_txt = _join_or_none(rec.get("forbidden_colors") or [])
    why = "; ".join(defs) if defs else "No active defects recorded."
    return _base_payload(packet, f"{fid} — {rec['zone_16']} ({rec['element_5']}), {len(defs)} defect(s)", f"allowed=[{allowed_txt}] | forbidden=[{forb_txt}]", why, f"Allowed families: {allowed_txt}")


def _render_zone(packet: Mapping[str, Any]) -> Dict[str, Any]:
    z = str(packet["focus"]["id"] or "").upper()
    geom = packet["geometry_facts"]
    share = geom["zone_area_shares_pct"].get(z)
    if share is None:
        return _base_payload(packet, f"Zone '{z}' not found in geometry_summary.", "", "", "")
    flag = geom["zone_balance_flags"].get(z, "BALANCED")
    why = f"gridding_method={geom['gridding_method']}, north_anchor_mode={geom['north_anchor_mode']}, true_north_deg={geom['true_north_deg']}"
    nxt = f"cut_zones=[{_join_or_none(geom['cut_zones'])}], extended_zones=[{_join_or_none(geom['extended_zones'])}]"
    return _base_payload(packet, f"Zone {z}: {share:.2f}% ({flag})", f"area_share_pct={share:.2f}, balance_flag={flag}", why, nxt)


def _render_ayadi(packet: Mapping[str, Any]) -> Dict[str, Any]:
    ay = packet.get("ayadi_summary")
    if not ay:
        return _base_payload(packet, "ayadi_summary is absent in this AuditReport.", "Not computed for active preset.", "", "Select a preset computing Ayadi or use /api/ayadi.")
    headline = f"Ayadi ({ay.get('hasta_standard')}): Aya={ay.get('aya')}, Vyaya={ay.get('vyaya')}, Yoni={ay.get('yoni')}"
    means = json.dumps({k: ay[k] for k in sorted(ay) if k in ("length_hasta", "breadth_hasta", "aya_vs_vyaya_status", "core_pass", "vara", "tithi", "yoni_name")}, sort_keys=True)
    why = f"c_parameter={ay.get('ayadi_c_parameter') or ay.get('c_parameter_used')}, citation={ay.get('c_citation', '')}"
    return _base_payload(packet, headline, means, why, f"active_adrs={_join_or_none(packet['allowed_ids']['adrs'])}")


def _render_overall(packet: Mapping[str, Any]) -> Dict[str, Any]:
    sm = packet["summary_metrics"]
    defects = sum(1 for v in packet["verdicts"] if v["status"] == "DEFECT")
    sc = sm.get("severity_counts") or {}
    hi_crit = int(sc.get("CRITICAL", 0)) + int(sc.get("HIGH", 0))
    headline = f"{defects} priority defect(s) ({hi_crit} critical/high) | balance={sm.get('balance_verdict', '')}"
    means = f"merit={sm.get('merit_count', 0)}, demerit={sm.get('demerit_count', 0)}, remedies={len(packet['remedies'])}, conflicts={len(packet['active_conflicts'])}"
    why = f"preset={packet['active_config'].get('preset', '')}, gridding={packet['geometry_facts']['gridding_method']}"
    nxt = packet["suggested_questions"][0] if packet["suggested_questions"] else "Inspect verdicts[] inside evidence_packet."
    return _base_payload(packet, headline, means, why, nxt)


_RENDERERS = {"rule": _render_rule, "room": _render_room, "zone": _render_zone, "ayadi": _render_ayadi}


def render_offline_explanation(packet: Mapping[str, Any]) -> Dict[str, Any]:
    """Render deterministic structured explanation strictly from EvidencePacket."""
    fn = _RENDERERS.get(str(packet["focus"]["type"]), _render_overall)
    return fn(packet)


def render_offline_answer(question: str, packet: Mapping[str, Any]) -> Dict[str, Any]:
    """Render deterministic grounded chat answer strictly from EvidencePacket."""
    exp = render_offline_explanation(packet)
    lines = [exp["headline"]]
    for item in packet["verdicts"][:5]:
        lines.append(f"- [{item['severity']}] {item['rule_id']} ({item['citation']}): {item['effect_summary']}")
    if not packet["verdicts"] and packet["room_colors"]:
        for rc in packet["room_colors"][:4]:
            lines.append(f"- {rc['room_id']} ({rc['zone_16']}/{rc['element_5']}): allowed={_join_or_none(rc.get('allowed_colors') or [])}")
    return {
        "mode": "offline_grounded",
        "mode_used": "deterministic",
        "question": question,
        "answer": "\n".join(lines),
        "cited_rule_ids": exp["cited_rule_ids"],
        "cited_conflict_ids": exp["cited_conflict_ids"],
        "cited_adr_ids": exp["cited_adr_ids"],
        "suggested_questions": exp["suggested_questions"],
        "packet_sha256": packet["packet_sha256"],
        "grounding_report": exp["grounding_report"],
        "evidence_packet": dict(packet),
    }
