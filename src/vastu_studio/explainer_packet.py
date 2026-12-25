"""Deterministic EvidencePacket builder (single source of truth for Modes 1 & 2)."""

from __future__ import annotations

import hashlib
import json
import re
from dataclasses import dataclass
from typing import Any, Dict, List, Mapping, Optional, Set, Tuple

from .explainer_sources import load_adrs, load_conflicts, load_glossary, load_rules_map

RULE_ID_RE = re.compile(r"\bRULE-BK0[1-6]-\d{4}\b", re.IGNORECASE)
CONFLICT_ID_RE = re.compile(r"\bCONFLICT-\d{3}\b", re.IGNORECASE)
ADR_ID_RE = re.compile(r"\bADR-\d{3}\b", re.IGNORECASE)
_SEV_RANK = {"CRITICAL": 0, "HIGH": 1, "MEDIUM": 2, "LOW": 3, "INFO": 4}
_STATUS_RANK = {"DEFECT": 0, "REMEDY": 1, "CONDITIONAL": 2, "IDEAL": 3, "ACCEPTABLE": 4, "FORMULA": 5, "NOT_APPLICABLE": 6}
_CONFIG_KEYS = (
    "preset", "tradition_profile", "gridding_method", "north_anchor_mode",
    "hasta_standard", "color_precedence_mode", "well_authority", "remedy_mode", "scoring_mode",
)


@dataclass(frozen=True)
class FocusSpec:
    focus_type: str = "overall"
    focus_id: Optional[str] = None


def _canonical_sha256(payload: Mapping[str, Any]) -> str:
    encoded = json.dumps(payload, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")
    return hashlib.sha256(encoded).hexdigest()


def _verdict_conflicts(verdict: Mapping[str, Any], rule: Mapping[str, Any]) -> List[str]:
    return sorted(set(verdict.get("conflicts_with") or rule.get("conflicts_with") or []))


def _enrich_verdict(verdict: Mapping[str, Any], rules: Mapping[str, Dict[str, Any]]) -> Dict[str, Any]:
    rid = str(verdict["rule_id"])
    rule = rules.get(rid, {})
    ev = rule.get("evaluation") or {}
    return {
        "rule_id": rid, "title": str(rule.get("title", "")), "domain": str(rule.get("domain", "")),
        "status": str(verdict.get("status", "NOT_RUN")), "severity": str(verdict.get("severity", ev.get("severity", "INFO"))),
        "evaluation_mode": str(verdict.get("evaluation_mode", "")),
        "effect_summary": str(verdict.get("effect_summary", ev.get("effect_summary", ""))),
        "condition_expression": str(rule.get("condition_expression", "")), "formula_expression": str(rule.get("formula_expression", "NONE")),
        "book_rationale": str(rule.get("book_rationale", "")),
        "citation": str(verdict.get("citation") or rule.get("citation", "")),
        "verbatim_quote": str(verdict.get("verbatim_quote") or rule.get("verbatim_quote", "")),
        "recommendations": dict(rule.get("recommendations") or {}), "exceptions": list(rule.get("exceptions") or []),
        "conflicts_with": _verdict_conflicts(verdict, rule),
        "open_questions": sorted(set(verdict.get("open_questions") or [])),
        "computed_evidence": dict(verdict.get("computed_evidence") or {}),
    }


def _enrich_rule_only(rid: str, rules: Mapping[str, Dict[str, Any]]) -> Optional[Dict[str, Any]]:
    rule = rules.get(rid)
    if not rule:
        return None
    stub = {"rule_id": rid, "status": "NOT_RUN", "severity": rule.get("evaluation", {}).get("severity", "INFO")}
    return _enrich_verdict(stub, rules)


def _verdict_sort_key(item: Mapping[str, Any]) -> Tuple[int, int, str, str]:
    return (_STATUS_RANK.get(item["status"], 9), _SEV_RANK.get(item["severity"], 9), item["domain"], item["rule_id"])


def _extract_tokens(question: str) -> Dict[str, List[str]]:
    return {"rules": sorted({m.upper() for m in RULE_ID_RE.findall(question)}), "conflicts": sorted({m.upper() for m in CONFLICT_ID_RE.findall(question)}), "adrs": sorted({m.upper() for m in ADR_ID_RE.findall(question)})}


def _matched_room_ids(report: Mapping[str, Any], q_low: str) -> List[str]:
    hits: List[str] = []
    for rec in report.get("room_color_recommendations") or []:
        rid = str(rec.get("room_id", ""))
        tokens = {rid.lower(), rid.lower().removeprefix("r_").replace("_", " ")}
        if any(len(t) >= 3 and t in q_low for t in tokens):
            hits.append(rid)
    return sorted(set(hits))


def _matched_zone_codes(report: Mapping[str, Any], q_low: str) -> List[str]:
    shares = (report.get("geometry_summary") or {}).get("zone_area_shares_pct") or {}
    words = set(re.findall(r"[a-z]+", q_low))
    return sorted(z for z in shares if z.lower() in words)


def _apply_focus_override(scope: Dict[str, Any], focus: FocusSpec) -> None:
    if not (fid := focus.focus_id):
        return
    mapping = {"room": ("rooms", fid), "zone": ("zones", fid.upper()), "rule": ("rules", fid.upper()), "conflict": ("conflicts", fid.upper()), "adr": ("adrs", fid.upper())}
    if focus.focus_type in mapping:
        key, val = mapping[focus.focus_type]
        scope[key] = [val]


def _match_focus_and_query(report: Mapping[str, Any], focus: FocusSpec, question: Optional[str]) -> Dict[str, Any]:
    q_low = (question or "").lower()
    scope: Dict[str, Any] = {
        "q_low": q_low,
        "rooms": _matched_room_ids(report, q_low),
        "zones": _matched_zone_codes(report, q_low),
        **_extract_tokens(question or ""),
    }
    _apply_focus_override(scope, focus)
    return scope


def _has_any_kw(q_low: str, kws: Tuple[str, ...]) -> bool:
    return any(k in q_low for k in kws)


def _matches_evidence_tokens(item: Mapping[str, Any], tokens: List[str]) -> bool:
    if not tokens:
        return False
    blob = json.dumps(item["computed_evidence"])
    return any(tok in blob for tok in tokens)


def _room_or_zone_hit(item: Mapping[str, Any], scope: Mapping[str, Any]) -> Optional[bool]:
    q = scope["q_low"]
    if scope["rooms"] or _has_any_kw(q, ("color", "colour", "paint")):
        return item["domain"] == "COLOR" or _matches_evidence_tokens(item, scope["rooms"])
    if scope["zones"] or _has_any_kw(q, ("zone", "cut", "exten")):
        return item["domain"] in ("PLOT", "MANDALA") or _matches_evidence_tokens(item, scope["zones"])
    return None


def _match_topic_domain(item: Mapping[str, Any], scope: Mapping[str, Any], focus_type: str) -> Optional[bool]:
    if focus_type == "ayadi" or _has_any_kw(scope["q_low"], ("ayadi", "hasta")):
        return item["domain"] == "PROPORTION_AYADI"
    if (rz := _room_or_zone_hit(item, scope)) is not None:
        return rz
    return (item["domain"] == "ENTRANCE") if _has_any_kw(scope["q_low"], ("entrance", "door", "pada", "mahadwara")) else None


def _verdict_matches_scope(item: Mapping[str, Any], scope: Mapping[str, Any], focus_type: str) -> bool:
    if scope["rules"]:
        return item["rule_id"] in scope["rules"]
    if scope["conflicts"]:
        return bool(set(item["conflicts_with"]) & set(scope["conflicts"]))
    topic_hit = _match_topic_domain(item, scope, focus_type)
    return item["status"] in ("DEFECT", "REMEDY") if topic_hit is None else topic_hit


def _resolve_explicit_rules(rule_ids: List[str], by_id: Mapping[str, Dict[str, Any]], rules: Mapping[str, Dict[str, Any]]) -> List[Dict[str, Any]]:
    return [item for r in rule_ids if (item := by_id.get(r) or _enrich_rule_only(r, rules)) is not None]


def _pick_top_verdicts(enriched: List[Dict[str, Any]], focus_type: str, scope: Mapping[str, Any]) -> Tuple[List[Dict[str, Any]], List[Dict[str, Any]]]:
    matched = [e for e in enriched if _verdict_matches_scope(e, scope, focus_type)]
    strengths = [e for e in enriched if e["status"] == "IDEAL"][:3]
    cap = 12 if focus_type == "overall" else 20
    return matched[:cap], strengths


def _select_verdicts(report: Mapping[str, Any], focus: FocusSpec, scope: Mapping[str, Any]) -> Tuple[List[Dict[str, Any]], List[Dict[str, Any]]]:
    rules = load_rules_map()
    enriched = sorted((_enrich_verdict(v, rules) for v in (report.get("rule_verdicts") or [])), key=_verdict_sort_key)
    if scope["rules"]:
        return _resolve_explicit_rules(scope["rules"], {e["rule_id"]: e for e in enriched}, rules), []
    return _pick_top_verdicts(enriched, focus.focus_type, scope)


def _zones_with_flag(flags: Mapping[str, Any], target: str) -> List[str]:
    return sorted(z for z, f in flags.items() if f == target)


def _build_geometry_facts(report: Mapping[str, Any]) -> Dict[str, Any]:
    gs = report.get("geometry_summary") or {}
    flags = gs.get("zone_balance_flags") or {}
    return {
        "centroid_xy": list(gs.get("centroid_xy") or [0, 0]), "centroid_inside_polygon": bool(gs.get("centroid_inside_polygon", True)),
        "plot_area": gs.get("plot_area"), "aspect_ratio": gs.get("aspect_ratio"), "true_north_deg": gs.get("true_north_deg", 0),
        "gridding_method": gs.get("gridding_method", ""), "north_anchor_mode": gs.get("north_anchor_mode", ""),
        "building_prakriti": gs.get("building_prakriti", ""),
        "cut_zones": _zones_with_flag(flags, "CUT"), "extended_zones": _zones_with_flag(flags, "EXTENSION"),
        "zone_area_shares_pct": dict(gs.get("zone_area_shares_pct") or {}), "zone_balance_flags": dict(flags),
        "entrance_padas": list(gs.get("entrance_padas") or []),
    }


def _collect_conflicts(verdicts: List[Dict[str, Any]], scope: Mapping[str, Any]) -> List[Dict[str, str]]:
    all_conflicts = load_conflicts()
    ids: Set[str] = set(scope["conflicts"])
    for item in verdicts:
        ids.update(item.get("conflicts_with") or [])
    return [all_conflicts[cid].to_dict() for cid in sorted(ids) if cid in all_conflicts]


def _collect_adrs(active_cfg: Mapping[str, Any], scope: Mapping[str, Any]) -> List[Dict[str, Any]]:
    all_adrs = load_adrs()
    cfg_keys = set(active_cfg.keys())
    selected: Set[str] = set(scope["adrs"])
    for aid, entry in all_adrs.items():
        if set(entry.config_flags) & cfg_keys:
            selected.add(aid)
    return [all_adrs[aid].to_dict() for aid in sorted(selected) if aid in all_adrs]


def _match_glossary_entries(haystack: str, limit: int = 8) -> List[Dict[str, str]]:
    hay, hits = haystack.lower(), []
    for entry in load_glossary().values():
        tok = entry.term.split("/")[0].strip().lower()
        if len(tok) >= 4 and re.search(rf"\b{re.escape(tok)}\b", hay):
            hits.append(entry.to_dict())
        if len(hits) >= limit:
            break
    return hits


def _opt_prompt(items: Any, pred: Any, fmt: Any) -> Optional[str]:
    hit = next((x for x in (items or []) if pred(x)), None)
    return fmt(hit) if hit is not None else None


def _context_prompt(report: Mapping[str, Any], conflicts: List[Dict[str, str]]) -> Optional[str]:
    if conflicts:
        return f"Explain {conflicts[0]['conflict_id']}"
    return "Explain Ayadi summary" if report.get("ayadi_summary") else ("List top remedies" if report.get("remedy_plan") else None)


def _dynamic_suggested_questions(report: Mapping[str, Any], conflicts: List[Dict[str, str]]) -> List[str]:
    flags = ((report.get("geometry_summary") or {}).get("zone_balance_flags") or {}).items()
    cands = (
        _opt_prompt(report.get("room_color_recommendations"), lambda r: r.get("active_defects"), lambda r: f"Why is {r['room_id']} color flagged?"),
        _opt_prompt(report.get("rule_verdicts"), lambda v: v.get("status") == "DEFECT", lambda v: f"Explain {v['rule_id']}"),
        _opt_prompt(flags, lambda kv: kv[1] != "BALANCED", lambda kv: f"Explain zone {kv[0]}"),
        _context_prompt(report, conflicts),
    )
    return [q for q in cands if q][:4]


def _allowed_ids_map(verdicts: list, strengths: list, conflicts: list, adrs: list) -> Dict[str, List[str]]:
    return {"rules": sorted({v["rule_id"] for v in (*verdicts, *strengths)}), "conflicts": sorted({c["conflict_id"] for c in conflicts}), "adrs": sorted({a["adr_id"] for a in adrs})}


def _filter_room_colors(report: Mapping[str, Any], scope: Mapping[str, Any]) -> List[Dict[str, Any]]:
    recs = list(report.get("room_color_recommendations") or [])
    return [r for r in recs if r.get("room_id") in scope["rooms"]] if scope["rooms"] else recs


def _assemble_packet_body(fspec: FocusSpec, question: Optional[str], raw_cfg: Mapping[str, Any], report: Mapping[str, Any], scope: Mapping[str, Any]) -> Dict[str, Any]:
    verdicts, strengths = _select_verdicts(report, fspec, scope)
    room_colors, conflicts, adrs = _filter_room_colors(report, scope), _collect_conflicts(verdicts, scope), _collect_adrs(raw_cfg, scope)
    hay = " ".join([question or "", json.dumps(verdicts), json.dumps(room_colors), json.dumps(conflicts)])
    return {
        "focus": {"type": fspec.focus_type, "id": fspec.focus_id}, "question": (question or "").strip() or None,
        "active_config": {k: raw_cfg[k] for k in _CONFIG_KEYS if k in raw_cfg},
        "summary_metrics": dict(report.get("summary_metrics") or {}), "geometry_facts": _build_geometry_facts(report),
        "verdicts": verdicts, "strengths": strengths, "room_colors": room_colors,
        "remedies": list((report.get("remedy_plan") or [])[:12]), "active_conflicts": conflicts, "active_adrs": adrs,
        "ayadi_summary": report.get("ayadi_summary"), "glossary_terms": _match_glossary_entries(hay),
        "allowed_ids": _allowed_ids_map(verdicts, strengths, conflicts, adrs),
        "suggested_questions": _dynamic_suggested_questions(report, conflicts),
    }


def build_evidence_packet(
    audit_report: Mapping[str, Any],
    focus: Optional[FocusSpec] = None,
    question: Optional[str] = None,
) -> Dict[str, Any]:
    """Build canonical, deterministic EvidencePacket strictly from AuditReport + docs + registry."""
    fspec = focus or FocusSpec()
    scope = _match_focus_and_query(audit_report, fspec, question)
    body = _assemble_packet_body(fspec, question, audit_report.get("active_config") or {}, audit_report, scope)
    body["packet_sha256"] = _canonical_sha256(body)
    return body
