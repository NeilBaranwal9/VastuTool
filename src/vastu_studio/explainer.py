"""Dual-mode grounded Vastu explainer: offline plain-English engine + optional BYOK LLM."""

from __future__ import annotations

import json
import os
import pathlib
import re
from functools import lru_cache
from typing import Any, Dict, List, Mapping, Optional, Sequence

import httpx

from vastu_core.registry import load_registry

REPO_ROOT = pathlib.Path(__file__).resolve().parents[2]
GLOSSARY_PATH = REPO_ROOT / "docs" / "GLOSSARY.md"
_ROW_RE = re.compile(r"^\|\s*`?([^|`]+?)`?\s*\|\s*(.+?)\s*\|\s*(.+?)\s*\|\s*$")
_SEV_RANK = {"CRITICAL": 0, "HIGH": 1, "MEDIUM": 2, "LOW": 3, "INFO": 4}
_RULE_ID_RE = re.compile(r"RULE-BK0[1-6]-\d{4}", re.IGNORECASE)

_PLAIN_FIX: Mapping[str, str] = {
    "COLOR": "Repaint or switch the flagged wall/curtain color to a recommended family in the Colors tab.",
    "ROOM_PLACEMENT": "Review whether this room can be reassigned or balanced using Remedies and multi-tradition Compare.",
    "ENTRANCE": "Verify exact True North degrees and check alternate entrance padas or threshold remedies.",
    "WATER_FIRE": "Check fixture alignment with element zones (or toggle ADR-004 well authority in Settings).",
    "PROPORTION_AYADI": "Adjust building length/width or review Hasta/c-parameter toggles in the Ayadi tab.",
    "FIXTURE": "Shift the movable fixture out of the clashing zone or apply the listed remedy.",
    "PLOT": "Review cuts/extensions on the Zones bar chart and verify polygon vertices.",
    "SLOPE_LEVEL": "Check elevation/drainage notes and floor-level authority settings.",
    "MANDALA": "Keep the central Brahmasthan clear of heavy structural obstructions.",
    "SOIL_SITE": "Review site soil, compaction, and Shailya clearing notes before foundation work.",
    "TREES_SURROUNDINGS": "Verify surrounding tree species, shadow fall (Chaya Vedh), and road obstructions.",
    "ORIENTATION": "Confirm magnetic declination and plot axis alignment against True North.",
    "REMEDY": "Review cited remedial steps and conflict flags before making structural changes.",
}


@lru_cache(maxsize=1)
def load_glossary() -> List[Dict[str, str]]:
    """Parse docs/GLOSSARY.md read-only into structured term definitions."""
    if not GLOSSARY_PATH.is_file():
        return []
    entries: List[Dict[str, str]] = []
    for raw in GLOSSARY_PATH.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line.startswith("|") or line.startswith("| Term") or line.startswith("| ---"):
            continue
        m = _ROW_RE.match(line)
        if not m:
            continue
        term = m.group(1).replace("`", "").strip()
        definition = m.group(2).replace("`", "").strip()
        citation = m.group(3).replace("`", "").strip()
        entries.append({"term": term, "definition": definition, "citation": citation})
    return entries


def _match_glossary(text: str, limit: int = 5) -> List[Dict[str, str]]:
    hay = text.lower()
    hits: List[Dict[str, str]] = []
    for item in load_glossary():
        tok = item["term"].split("/")[0].strip().lower()
        if len(tok) >= 4 and tok in hay:
            hits.append(item)
        if len(hits) >= limit:
            break
    return hits


def _explain_single_rule(report: Mapping[str, Any], rule_id: str) -> Dict[str, Any]:
    reg = load_registry()
    rid = rule_id.upper()
    verdict = next((v for v in report.get("rule_verdicts", []) if v["rule_id"] == rid), None)
    rule = reg.rules_by_id.get(rid)
    if not rule:
        return {"focus_type": "rule", "focus_id": rid, "headline": f"Rule {rid} was not found in the registry.", "mode": "offline_grounded", "glossary_terms_used": []}
    dom = str(rule.get("domain", ""))
    st = verdict["status"] if verdict else "NOT_RUN"
    sev = verdict["severity"] if verdict else rule["evaluation"].get("severity", "INFO")
    ev = verdict["computed_evidence"] if verdict else {}
    recs = (rule.get("recommendations") or {}).get("remedies") or []
    fix = recs[0] if (recs and recs[0] != "NONE") else _PLAIN_FIX.get(dom, "Review the source quote and active tradition settings.")
    rationale = str(rule.get("book_rationale") or rule["evaluation"].get("effect_summary", ""))
    return {
        "focus_type": "rule",
        "focus_id": rid,
        "mode": "offline_grounded",
        "headline": f"{rid} ({st} · {sev}): {rule.get('title', '')}",
        "what_this_means": rationale,
        "why_it_triggered": f"Evaluated under {rule.get('tradition_profile', '')} with evidence: {json.dumps(ev, sort_keys=True)}" if verdict else "This rule is outside the currently active tradition profile.",
        "what_to_do_next": fix,
        "citation": rule["citation"],
        "verbatim_quote": rule["verbatim_quote"],
        "conflicts_with": list(rule.get("conflicts_with", [])),
        "cited_rule_ids": [rid],
        "glossary_terms_used": _match_glossary(f"{rule.get('title', '')} {rationale}"),
    }


def _explain_room(report: Mapping[str, Any], room_id: str) -> Dict[str, Any]:
    rec = next((r for r in report.get("room_color_recommendations", []) if r["room_id"] == room_id), None)
    if not rec:
        return {"focus_type": "room", "focus_id": room_id, "headline": f"Room '{room_id}' was not found in the audit report.", "mode": "offline_grounded", "glossary_terms_used": []}
    defs = rec.get("active_defects") or []
    allow = ", ".join(rec.get("allowed_colors") or []) or "none"
    forbid = ", ".join(rec.get("forbidden_colors") or []) or "none"
    status_line = f"{len(defs)} color clash(es) detected." if defs else "No active color clashes detected."
    return {
        "focus_type": "room",
        "focus_id": room_id,
        "mode": "offline_grounded",
        "headline": f"Room {room_id} in {rec['zone_16']} ({rec['element_5']} element) — {status_line}",
        "what_this_means": f"Under the active color mode, {rec['zone_16']} maps to the {rec['element_5']} element. Allowed families: {allow}. Forbidden families: {forbid}.",
        "why_it_triggered": "; ".join(defs) if defs else "All assigned room colors align with the active zone/element rules.",
        "what_to_do_next": "Click a recommended color chip in the Colors tab to preview a zero-demolition What-If fix before applying it.",
        "cited_rule_ids": [m for d in defs for m in _RULE_ID_RE.findall(d)],
        "glossary_terms_used": _match_glossary(f"{rec['element_5']} {rec['zone_16']} Vastu"),
    }


def _explain_zone(report: Mapping[str, Any], zone_code: str) -> Dict[str, Any]:
    gs = report.get("geometry_summary") or {}
    z = zone_code.upper()
    share = (gs.get("zone_area_shares_pct") or {}).get(z)
    flag = (gs.get("zone_balance_flags") or {}).get(z, "BALANCED")
    if share is None:
        return {"focus_type": "zone", "focus_id": z, "headline": f"Zone '{z}' was not found.", "mode": "offline_grounded", "glossary_terms_used": []}
    meaning = {
        "CUT": f"{z} covers less area ({share:.2f}%) than the dynamic lower balance line, so its qualities are considered under-represented.",
        "EXTENSION": f"{z} covers more area ({share:.2f}%) than the dynamic upper balance line, so its qualities are amplified beyond balance.",
        "BALANCED": f"{z} sits within the healthy area band at {share:.2f}% (equal-angle baseline is 6.25%).",
    }.get(flag, f"{z} area share is {share:.2f}%.")
    return {
        "focus_type": "zone",
        "focus_id": z,
        "mode": "offline_grounded",
        "headline": f"Zone {z}: {share:.2f}% ({flag})",
        "what_this_means": meaning,
        "why_it_triggered": f"Computed using {gs.get('gridding_method', '')} anchored at True North {gs.get('true_north_deg', 0)}°.",
        "what_to_do_next": "Toggle gridding_method to COMPARE_BOTH in Settings to compare equal-angle Shakti Chakra vs 81-Padvinyaas area shares." if flag != "BALANCED" else "No balance correction required for this zone.",
        "cited_rule_ids": ["RULE-BK02-0002", "RULE-BK02-0003"],
        "glossary_terms_used": _match_glossary("Brahmasthana Vastu"),
    }


def _explain_ayadi(report: Mapping[str, Any]) -> Dict[str, Any]:
    ay = report.get("ayadi_summary")
    if not ay:
        return {
            "focus_type": "ayadi",
            "focus_id": "summary",
            "mode": "offline_grounded",
            "headline": "Ayadi calculations are not active in the current preset.",
            "what_this_means": "Ayadi Shadvarga uses classical building dimensions (in Hasta) to compute six auspicious proportion remainders.",
            "why_it_triggered": "Switch preset to CLASSICAL_NIRANJAN_BABU or open the Ayadi tab directly to run them.",
            "what_to_do_next": "Open the Ayadi tab and sync dimensions from your active floor plan.",
            "cited_rule_ids": ["RULE-BK01-0052", "RULE-BK01-0056"],
            "glossary_terms_used": _match_glossary("Ayadi Shadvarga Hasta Aya Vyaya Yoni"),
        }
    return {
        "focus_type": "ayadi",
        "focus_id": "summary",
        "mode": "offline_grounded",
        "headline": f"Ayadi ({ay['hasta_standard']}): Aya={ay['aya']}, Vyaya={ay['vyaya']}, Yoni={ay['yoni']} ({ay.get('yoni_name', '')})",
        "what_this_means": f"Using {ay['length_hasta']} × {ay['breadth_hasta']} hasta, Aya vs Vyaya is {ay.get('aya_vs_vyaya_status')}. Core four check: {'PASS' if ay.get('core_pass') else 'FAIL'}.",
        "why_it_triggered": f"Vara ({ay.get('vara')}) and Tithi ({ay.get('tithi')}) used parameter c={ay.get('ayadi_c_parameter')} {ay.get('c_citation', '[BK-01 | p.051]')}.",
        "what_to_do_next": "Compare ACHARYA_18IN (45.72 cm) vs MAYAMATA_72CM (72 cm) in the Ayadi tab to inspect the 1.57× unit sensitivity (ADR-002).",
        "cited_rule_ids": ["RULE-BK01-0051", "RULE-BK01-0052", "RULE-BK01-0054", "RULE-BK01-0056", "RULE-BK01-0059", "RULE-BK01-0060"],
        "glossary_terms_used": _match_glossary("Ayadi Shadvarga Aya Vyaya Yoni Vara Tithi Hasta"),
    }


def _build_overview_explanation(audit_report: Mapping[str, Any]) -> Dict[str, Any]:
    """Build the plain-English overview summary for an AuditReport."""
    reg = load_registry()
    verdicts = audit_report.get("rule_verdicts") or []
    cfg = audit_report.get("active_config") or {}
    gs = audit_report.get("geometry_summary") or {}
    sm = audit_report.get("summary_metrics") or {}
    sc = sm.get("severity_counts") or {}
    defects = sorted(
        [v for v in verdicts if v["status"] == "DEFECT"],
        key=lambda v: (_SEV_RANK.get(v["severity"], 9), v["rule_id"]),
    )
    ideals = [v for v in verdicts if v["status"] == "IDEAL"]
    hi_crit = int(sc.get("CRITICAL", 0)) + int(sc.get("HIGH", 0))
    zd_count = sum(1 for r in (audit_report.get("remedy_plan") or []) if r.get("remedy_type") == "ZERO_DEMOLITION")
    headline = (
        f"{len(defects)} defect(s) found ({hi_crit} critical/high) across {len(verdicts)} evaluated rules — "
        f"{zd_count} zero-demolition fix option(s) available."
        if defects
        else f"Zero defects found across {len(verdicts)} evaluated rules — {len(ideals)} ideal alignments confirmed."
    )
    top_priorities = [
        {
            "rule_id": v["rule_id"],
            "severity": v["severity"],
            "citation": v["citation"],
            "what_happened": v["effect_summary"],
            "why_it_matters": f"Flagged under {v['tradition_profile']} ({v['evaluation_mode']}).",
            "easiest_fix": _PLAIN_FIX.get(reg.rules_by_id.get(v["rule_id"], {}).get("domain", ""), "Open Remedies tab for prioritized options."),
        }
        for v in defects[:5]
    ]
    whats_working = [
        {"rule_id": v["rule_id"], "citation": v["citation"], "summary": v["effect_summary"]}
        for v in ideals[:3]
    ]
    terms_src = " ".join([*(p["what_happened"] for p in top_priorities), "Brahmasthana Shakti Vastu Ayadi Mahadwara"])
    return {
        "focus_type": "overview",
        "mode": "offline_grounded",
        "headline": headline,
        "how_it_worked": [
            f"Found plot centroid at ({gs.get('centroid_xy', [0, 0])[0]}, {gs.get('centroid_xy', [0, 0])[1]}) with True North set to {gs.get('true_north_deg', 0)}°.",
            f"Ran {len(verdicts)} cited rules under preset {cfg.get('preset', '')} ({cfg.get('gridding_method', '')}).",
            f"Compared {sm.get('merit_count', 0)} positive alignments against {sm.get('demerit_count', 0)} defects ({sm.get('balance_verdict', '')}).",
        ],
        "top_priorities": top_priorities,
        "whats_working": whats_working,
        "cited_rule_ids": [v["rule_id"] for v in defects[:5]],
        "glossary_terms_used": _match_glossary(terms_src, limit=5),
    }


def explain_audit_offline(
    audit_report: Mapping[str, Any],
    focus_type: Optional[str] = None,
    focus_id: Optional[str] = None,
) -> Dict[str, Any]:
    """Deterministically translate an AuditReport (or focused item) into plain English."""
    if focus_type == "rule" and focus_id:
        return _explain_single_rule(audit_report, focus_id)
    if focus_type == "room" and focus_id:
        return _explain_room(audit_report, focus_id)
    if focus_type == "zone" and focus_id:
        return _explain_zone(audit_report, focus_id)
    if focus_type == "ayadi":
        return _explain_ayadi(audit_report)
    return _build_overview_explanation(audit_report)


def _offline_qa(question: str, report: Mapping[str, Any]) -> Dict[str, Any]:
    q = question.lower().strip()
    explicit_ids = [m.upper() for m in _RULE_ID_RE.findall(q)]
    if explicit_ids:
        ex = _explain_single_rule(report, explicit_ids[0])
        return {"mode": "offline_grounded", "answer": f"{ex['headline']}\n\n{ex['what_this_means']}\nNext step: {ex['what_to_do_next']}", "cited_rule_ids": ex["cited_rule_ids"]}

    if any(k in q for k in ("color", "colour", "paint", "wall")):
        recs = report.get("room_color_recommendations") or []
        flagged = [r for r in recs if r.get("active_defects")]
        if flagged:
            lines = [f"- {r['room_id']} ({r['zone_16']}/{r['element_5']}): {'; '.join(r['active_defects'])}. Try: {', '.join(r['allowed_colors'][:4])}." for r in flagged[:5]]
            cids = sorted({m for r in flagged for d in r["active_defects"] for m in _RULE_ID_RE.findall(d)}) or ["RULE-BK03-0016"]
            return {"mode": "offline_grounded", "answer": "Flagged room colors:\n" + "\n".join(lines), "cited_rule_ids": cids}
        return {"mode": "offline_grounded", "answer": "No room colors currently clash under your active color_precedence_mode. Click any swatch in the Colors tab to preview What-If changes.", "cited_rule_ids": ["RULE-BK03-0021"]}

    if any(k in q for k in ("entrance", "door", "pada", "mahadwara")):
        eps = (report.get("geometry_summary") or {}).get("entrance_padas") or []
        main = next((e for e in eps if e.get("is_main_entrance")), eps[0] if eps else None)
        if main:
            return {"mode": "offline_grounded", "answer": f"Main opening '{main['opening_id']}' sits at {main['azimuth_deg']}° in pada {main['pada_32']} (boundary straddle: {main['straddles_boundary']}). Toggle north_anchor_mode or mahadwara_counting_order in Settings to compare school rulings.", "cited_rule_ids": ["RULE-BK02-0006", "RULE-BK03-0010"]}

    if any(k in q for k in ("ayadi", "hasta", "yoni", "vara", "tithi")):
        ay = _explain_ayadi(report)
        return {"mode": "offline_grounded", "answer": f"{ay['headline']}\n{ay['what_this_means']}\n{ay['why_it_triggered']}", "cited_rule_ids": ay["cited_rule_ids"]}

    if any(k in q for k in ("remedy", "remedies", "fix first", "first", "biggest", "summary", "summarize", "issue")):
        ov = explain_audit_offline(report)
        lines = [f"- [{p['severity']}] {p['rule_id']} ({p['citation']}): {p['what_happened']} -> {p['easiest_fix']}" for p in ov["top_priorities"]]
        body = f"{ov['headline']}\n" + ("\n".join(lines) if lines else "Everything evaluated looks balanced.")
        return {"mode": "offline_grounded", "answer": body, "cited_rule_ids": ov["cited_rule_ids"]}

    if any(k in q for k in ("bar", "zone", "cut", "extension")):
        flags = (report.get("geometry_summary") or {}).get("zone_balance_flags") or {}
        cuts = [z for z, f in flags.items() if f == "CUT"]
        exts = [z for z, f in flags.items() if f == "EXTENSION"]
        return {"mode": "offline_grounded", "answer": f"CUT zones (< dynamic lower line): {', '.join(cuts) or 'none'}. EXTENDED zones (> upper line): {', '.join(exts) or 'none'}. Open the Zones tab for exact percentages vs 6.25%.", "cited_rule_ids": ["RULE-BK02-0002", "RULE-BK02-0003"]}

    ov = explain_audit_offline(report)
    return {"mode": "offline_grounded", "answer": f"{ov['headline']}\n\nAsk about: biggest issues, room colors, entrance pada, zone bar chart, remedies, Ayadi, or a specific RULE-BKXX-XXXX ID.", "cited_rule_ids": ov["cited_rule_ids"]}


def _resolve_llm_config(llm_config: Optional[Mapping[str, Any]]) -> Optional[Dict[str, str]]:
    cfg = llm_config or {}
    base_url = str(cfg.get("base_url") or os.getenv("VASTU_AI_BASE_URL") or "").strip().rstrip("/")
    api_key = str(cfg.get("api_key") or os.getenv("VASTU_AI_API_KEY") or "").strip()
    model = str(cfg.get("model") or os.getenv("VASTU_AI_MODEL") or "llama3.2").strip()
    if not base_url:
        return None
    return {"base_url": base_url, "api_key": api_key, "model": model}


def answer_question(
    question: str,
    audit_report: Mapping[str, Any],
    llm_config: Optional[Mapping[str, Any]] = None,
) -> Dict[str, Any]:
    """Answer strictly grounded in AuditReport (offline default, opt-in BYOK LLM)."""
    resolved = _resolve_llm_config(llm_config)
    if not resolved:
        return _offline_qa(question, audit_report)

    compact_ctx = {
        "active_config": audit_report.get("active_config"),
        "summary_metrics": audit_report.get("summary_metrics"),
        "defects": [v for v in (audit_report.get("rule_verdicts") or []) if v["status"] == "DEFECT"][:15],
        "colors": audit_report.get("room_color_recommendations"),
        "remedies": (audit_report.get("remedy_plan") or [])[:10],
        "ayadi": audit_report.get("ayadi_summary"),
    }
    sys_prompt = (
        "You are VastuTool's strictly grounded explainer. Explain ONLY facts present in the supplied "
        "AuditReport JSON. Never invent Vastu rules, remedies, or scores not in the JSON. Always cite "
        "exact RULE-BKXX-XXXX identifiers when mentioning a finding. Answer clearly in plain English."
    )
    headers = {"Content-Type": "application/json"}
    if resolved["api_key"]:
        headers["Authorization"] = f"Bearer {resolved['api_key']}"
    payload = {
        "model": resolved["model"],
        "temperature": 0.1,
        "messages": [
            {"role": "system", "content": sys_prompt},
            {"role": "user", "content": f"AuditReport:\n{json.dumps(compact_ctx, sort_keys=True)}\n\nQuestion: {question}"},
        ],
    }
    try:
        with httpx.Client(timeout=20.0) as client:
            resp = client.post(f"{resolved['base_url']}/chat/completions", headers=headers, json=payload)
            resp.raise_for_status()
            data = resp.json()
            text = str(data["choices"][0]["message"]["content"]).strip()
            cited = sorted(set(m.upper() for m in _RULE_ID_RE.findall(text)))
            return {"mode": "byok_llm", "model": resolved["model"], "answer": text, "cited_rule_ids": cited}
    except Exception as exc:
        fb = _offline_qa(question, audit_report)
        fb["notice"] = f"LLM endpoint unavailable ({type(exc).__name__}); answered via offline grounded engine."
        return fb
