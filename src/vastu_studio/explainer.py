"""Dual-mode grounded Vastu explainer: offline plain-English engine + optional BYOK LLM."""

from __future__ import annotations

import json
import os
import pathlib
import re
from functools import lru_cache
from typing import Any, Dict, List, Mapping, Optional

import httpx

from vastu_core.registry import load_registry

REPO_ROOT = pathlib.Path(__file__).resolve().parents[2]
GLOSSARY_PATH = REPO_ROOT / "docs" / "GLOSSARY.md"
_ROW_RE = re.compile(r"^\|\s*`?([^|`]+?)`?\s*\|\s*(.+?)\s*\|\s*(.+?)\s*\|\s*$")
_SEV_RANK = {"CRITICAL": 0, "HIGH": 1, "MEDIUM": 2, "LOW": 3, "INFO": 4}
_RULE_ID_RE = re.compile(r"RULE-BK0[1-6]-\d{4}", re.IGNORECASE)

_PLAIN_FIX: Mapping[str, str] = {
    "COLOR": "Repaint or switch the flagged wall/curtain color to a recommended family in the Colors tab.", "ROOM_PLACEMENT": "Review whether this room can be reassigned or balanced using Remedies and multi-tradition Compare.",
    "ENTRANCE": "Verify exact True North degrees and check alternate entrance padas or threshold remedies.", "WATER_FIRE": "Check fixture alignment with element zones (or toggle ADR-004 well authority in Settings).",
    "PROPORTION_AYADI": "Adjust building length/width or review Hasta/c-parameter toggles in the Ayadi tab.", "FIXTURE": "Shift the movable fixture out of the clashing zone or apply the listed remedy.",
    "PLOT": "Review cuts/extensions on the Zones bar chart and verify polygon vertices.", "SLOPE_LEVEL": "Check elevation/drainage notes and floor-level authority settings.",
    "MANDALA": "Keep the central Brahmasthan clear of heavy structural obstructions.", "SOIL_SITE": "Review site soil, compaction, and Shailya clearing notes before foundation work.",
    "TREES_SURROUNDINGS": "Verify surrounding tree species, shadow fall (Chaya Vedh), and road obstructions.", "ORIENTATION": "Confirm magnetic declination and plot axis alignment against True North.",
    "REMEDY": "Review cited remedial steps and conflict flags before making structural changes.",
}

_ZONE_MEANING: Mapping[str, str] = {
    "CUT": "{z} covers less area ({s:.2f}%) than the dynamic lower balance line, so its qualities are under-represented.",
    "EXTENSION": "{z} covers more area ({s:.2f}%) than the dynamic upper balance line, so its qualities are amplified.",
    "BALANCED": "{z} sits within the healthy area band at {s:.2f}% (equal-angle baseline is 6.25%).",
}


@lru_cache(maxsize=1)
def load_glossary() -> List[Dict[str, str]]:
    """Parse docs/GLOSSARY.md read-only into structured term definitions."""
    if not GLOSSARY_PATH.is_file():
        return []
    entries: List[Dict[str, str]] = []
    for raw in GLOSSARY_PATH.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line.startswith("|") or line.startswith(("| Term", "| ---")):
            continue
        match = _ROW_RE.match(line)
        if not match:
            continue
        entries.append({"term": match.group(1).replace("`", "").strip(), "definition": match.group(2).replace("`", "").strip(), "citation": match.group(3).replace("`", "").strip()})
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


def _not_found(focus_type: str, focus_id: str, msg: str) -> Dict[str, Any]:
    return {"focus_type": focus_type, "focus_id": focus_id, "headline": msg, "mode": "offline_grounded", "glossary_terms_used": []}


def _rule_fix_text(rule: Mapping[str, Any]) -> str:
    recs = (rule.get("recommendations") or {}).get("remedies") or []
    if recs and recs[0] != "NONE":
        return str(recs[0])
    return _PLAIN_FIX.get(str(rule.get("domain", "")), "Review the source quote and active tradition settings.")


def _explain_single_rule(report: Mapping[str, Any], rule_id: str) -> Dict[str, Any]:
    rid = rule_id.upper()
    rule = load_registry().rules_by_id.get(rid)
    if not rule:
        return _not_found("rule", rid, f"Rule {rid} was not found in the registry.")
    verdict = next((v for v in report.get("rule_verdicts", []) if v["rule_id"] == rid), None)
    ev_data = verdict["computed_evidence"] if verdict else {}
    rationale = str(rule.get("book_rationale") or rule["evaluation"].get("effect_summary", ""))
    st = verdict["status"] if verdict else "NOT_RUN"
    sev = verdict["severity"] if verdict else rule["evaluation"].get("severity", "INFO")
    why = f"Evaluated under {rule.get('tradition_profile', '')} with evidence: {json.dumps(ev_data, sort_keys=True)}" if verdict else "Outside active tradition profile."
    return {
        "focus_type": "rule", "focus_id": rid, "mode": "offline_grounded",
        "headline": f"{rid} ({st} · {sev}): {rule.get('title', '')}", "what_this_means": rationale,
        "why_it_triggered": why, "what_to_do_next": _rule_fix_text(rule), "citation": rule["citation"],
        "verbatim_quote": rule["verbatim_quote"], "conflicts_with": list(rule.get("conflicts_with", [])),
        "cited_rule_ids": [rid], "glossary_terms_used": _match_glossary(f"{rule.get('title', '')} {rationale}"),
    }


def _defect_rule_ids(defs: List[str]) -> List[str]:
    return [m for d in defs for m in _RULE_ID_RE.findall(d)]


def _fmt_colors(vals: Any) -> str:
    return ", ".join(vals or []) or "none"


def _explain_room(report: Mapping[str, Any], room_id: str) -> Dict[str, Any]:
    rec = next((r for r in report.get("room_color_recommendations", []) if r["room_id"] == room_id), None)
    if not rec:
        return _not_found("room", room_id, f"Room '{room_id}' was not found in the audit report.")
    defs = rec.get("active_defects") or []
    clash_note = f"{len(defs)} color clash(es) detected." if defs else "No active color clashes detected."
    return {
        "focus_type": "room", "focus_id": room_id, "mode": "offline_grounded",
        "headline": f"Room {room_id} in {rec['zone_16']} ({rec['element_5']} element) — {clash_note}",
        "what_this_means": f"Under the active color mode, {rec['zone_16']} maps to {rec['element_5']}. Allowed: {_fmt_colors(rec.get('allowed_colors'))}. Forbidden: {_fmt_colors(rec.get('forbidden_colors'))}.",
        "why_it_triggered": "; ".join(defs) if defs else "All assigned room colors align with active zone/element rules.",
        "what_to_do_next": "Click a Recommended or Alternative swatch in Colors to preview a What-If fix before applying.",
        "cited_rule_ids": _defect_rule_ids(defs), "glossary_terms_used": _match_glossary(f"{rec['element_5']} {rec['zone_16']} Vastu"),
    }


def _explain_zone(report: Mapping[str, Any], zone_code: str) -> Dict[str, Any]:
    gs = report.get("geometry_summary") or {}
    z = zone_code.upper()
    share = (gs.get("zone_area_shares_pct") or {}).get(z)
    if share is None:
        return _not_found("zone", z, f"Zone '{z}' was not found.")
    flag = (gs.get("zone_balance_flags") or {}).get(z, "BALANCED")
    meaning = _ZONE_MEANING.get(flag, "{z} area share is {s:.2f}%.").format(z=z, s=share)
    next_step = "Toggle gridding_method to COMPARE_BOTH in Settings to compare equal-angle Shakti Chakra vs 81-Padvinyaas area shares." if flag != "BALANCED" else "No balance correction required for this zone."
    return {
        "focus_type": "zone", "focus_id": z, "mode": "offline_grounded",
        "headline": f"Zone {z}: {share:.2f}% ({flag})", "what_this_means": meaning,
        "why_it_triggered": f"Computed using {gs.get('gridding_method', '')} anchored at True North {gs.get('true_north_deg', 0)}°.",
        "what_to_do_next": next_step, "cited_rule_ids": ["RULE-BK02-0002", "RULE-BK02-0003"],
        "glossary_terms_used": _match_glossary("Brahmasthana Vastu"),
    }


def _explain_ayadi(report: Mapping[str, Any]) -> Dict[str, Any]:
    ay = report.get("ayadi_summary")
    if not ay:
        return {
            "focus_type": "ayadi", "focus_id": "summary", "mode": "offline_grounded",
            "headline": "Ayadi calculations are not active in the current preset.",
            "what_this_means": "Ayadi Shadvarga uses classical building dimensions (in Hasta) to compute six auspicious proportion remainders.",
            "why_it_triggered": "Switch preset to CLASSICAL_NIRANJAN_BABU or open the Ayadi tab directly to run them.",
            "what_to_do_next": "Open the Ayadi tab and sync dimensions from your active floor plan.",
            "cited_rule_ids": ["RULE-BK01-0052", "RULE-BK01-0056"],
            "glossary_terms_used": _match_glossary("Ayadi Shadvarga Hasta Aya Vyaya Yoni"),
        }
    return {
        "focus_type": "ayadi", "focus_id": "summary", "mode": "offline_grounded",
        "headline": f"Ayadi ({ay['hasta_standard']}): Aya={ay['aya']}, Vyaya={ay['vyaya']}, Yoni={ay['yoni']} ({ay.get('yoni_name', '')})",
        "what_this_means": f"Using {ay['length_hasta']} × {ay['breadth_hasta']} hasta, Aya vs Vyaya is {ay.get('aya_vs_vyaya_status')}. Core four check: {'PASS' if ay.get('core_pass') else 'FAIL'}.",
        "why_it_triggered": f"Vara ({ay.get('vara')}) and Tithi ({ay.get('tithi')}) used parameter c={ay.get('ayadi_c_parameter')} {ay.get('c_citation', '[BK-01 | p.051]')}.",
        "what_to_do_next": "Compare ACHARYA_18IN (45.72 cm) vs MAYAMATA_72CM (72 cm) in the Ayadi tab to inspect the 1.57× unit sensitivity (ADR-002).",
        "cited_rule_ids": ["RULE-BK01-0051", "RULE-BK01-0052", "RULE-BK01-0054", "RULE-BK01-0056", "RULE-BK01-0059", "RULE-BK01-0060"],
        "glossary_terms_used": _match_glossary("Ayadi Shadvarga Aya Vyaya Yoni Vara Tithi Hasta"),
    }


def _top_priorities(defects: List[Dict[str, Any]]) -> List[Dict[str, str]]:
    rules = load_registry().rules_by_id
    return [
        {
            "rule_id": v["rule_id"], "severity": v["severity"], "citation": v["citation"],
            "what_happened": v["effect_summary"],
            "why_it_matters": f"Flagged under {v['tradition_profile']} ({v['evaluation_mode']}).",
            "easiest_fix": _PLAIN_FIX.get(rules.get(v["rule_id"], {}).get("domain", ""), "Open Remedies tab for prioritized options."),
        }
        for v in defects[:5]
    ]


def _overview_headline(defects: List[Dict[str, Any]], ideals: List[Dict[str, Any]], total: int, hi_crit: int, zd_count: int) -> str:
    if defects:
        return f"{len(defects)} defect(s) found ({hi_crit} critical/high) across {total} evaluated rules — {zd_count} zero-demolition fix option(s) available."
    return f"Zero defects found across {total} evaluated rules — {len(ideals)} ideal alignments confirmed."


def _sorted_defects(verdicts: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    return sorted((v for v in verdicts if v["status"] == "DEFECT"), key=lambda v: (_SEV_RANK.get(v["severity"], 9), v["rule_id"]))


def _overview_steps(gs: Mapping[str, Any], cfg: Mapping[str, Any], sm: Mapping[str, Any], count: int) -> List[str]:
    cx, cy = gs.get("centroid_xy", [0, 0])
    return [
        f"Found plot centroid at ({cx}, {cy}) with True North set to {gs.get('true_north_deg', 0)}°.",
        f"Ran {count} cited rules under preset {cfg.get('preset', '')} ({cfg.get('gridding_method', '')}).",
        f"Compared {sm.get('merit_count', 0)} positive alignments against {sm.get('demerit_count', 0)} defects ({sm.get('balance_verdict', '')}).",
    ]


def _count_zero_dem(report: Mapping[str, Any]) -> int:
    return sum(1 for r in (report.get("remedy_plan") or []) if r.get("remedy_type") == "ZERO_DEMOLITION")


def _overview_metrics(audit_report: Mapping[str, Any]) -> tuple[List[Dict[str, Any]], List[Dict[str, Any]], int, int]:
    verdicts = audit_report.get("rule_verdicts") or []
    sc = (audit_report.get("summary_metrics") or {}).get("severity_counts") or {}
    defects = _sorted_defects(verdicts)
    ideals = [v for v in verdicts if v["status"] == "IDEAL"]
    return defects, ideals, len(verdicts), int(sc.get("CRITICAL", 0)) + int(sc.get("HIGH", 0))


def _build_overview_explanation(audit_report: Mapping[str, Any]) -> Dict[str, Any]:
    cfg, gs, sm = audit_report.get("active_config") or {}, audit_report.get("geometry_summary") or {}, audit_report.get("summary_metrics") or {}
    defects, ideals, total, hi_crit = _overview_metrics(audit_report)
    priorities = _top_priorities(defects)
    whats_working = [{"rule_id": v["rule_id"], "citation": v["citation"], "summary": v["effect_summary"]} for v in ideals[:3]]
    gloss = _match_glossary(" ".join([*(p["what_happened"] for p in priorities), "Brahmasthana Shakti Vastu Ayadi Mahadwara"]))
    return {
        "focus_type": "overview", "mode": "offline_grounded",
        "headline": _overview_headline(defects, ideals, total, hi_crit, _count_zero_dem(audit_report)),
        "how_it_worked": _overview_steps(gs, cfg, sm, total), "top_priorities": priorities,
        "cited_rule_ids": [v["rule_id"] for v in defects[:5]], "whats_working": whats_working, "glossary_terms_used": gloss,
    }


def explain_audit_offline(audit_report: Mapping[str, Any], focus_type: Optional[str] = None, focus_id: Optional[str] = None) -> Dict[str, Any]:
    """Deterministically translate an AuditReport (or focused item) into plain English."""
    if focus_type == "rule" and focus_id:
        return _explain_single_rule(audit_report, focus_id)
    if focus_type == "room" and focus_id:
        return _explain_room(audit_report, focus_id)
    if focus_type == "zone" and focus_id:
        return _explain_zone(audit_report, focus_id)
    return _explain_ayadi(audit_report) if focus_type == "ayadi" else _build_overview_explanation(audit_report)


def _qa_colors(report: Mapping[str, Any]) -> Dict[str, Any]:
    flagged = [r for r in (report.get("room_color_recommendations") or []) if r.get("active_defects")]
    if not flagged:
        return {"mode": "offline_grounded", "answer": "No room colors currently clash under your active color_precedence_mode. Click any swatch in the Colors tab to preview What-If changes.", "cited_rule_ids": ["RULE-BK03-0021"]}
    lines = [f"- {r['room_id']} ({r['zone_16']}/{r['element_5']}): {'; '.join(r['active_defects'])}. Try: {', '.join(r['allowed_colors'][:4])}." for r in flagged[:5]]
    cids = sorted({m for r in flagged for d in r["active_defects"] for m in _RULE_ID_RE.findall(d)}) or ["RULE-BK03-0016"]
    return {"mode": "offline_grounded", "answer": "Flagged room colors:\n" + "\n".join(lines), "cited_rule_ids": cids}


def _qa_entrance(report: Mapping[str, Any]) -> Optional[Dict[str, Any]]:
    eps = (report.get("geometry_summary") or {}).get("entrance_padas") or []
    main = next((e for e in eps if e.get("is_main_entrance")), eps[0] if eps else None)
    if not main:
        return None
    msg = f"Main opening '{main['opening_id']}' sits at {main['azimuth_deg']}° in pada {main['pada_32']} (boundary straddle: {main['straddles_boundary']}). Toggle north_anchor_mode or mahadwara_counting_order in Settings to compare school rulings."
    return {"mode": "offline_grounded", "answer": msg, "cited_rule_ids": ["RULE-BK02-0006", "RULE-BK03-0010"]}


def _qa_remedies(report: Mapping[str, Any]) -> Dict[str, Any]:
    ov = _build_overview_explanation(report)
    lines = [f"- [{p['severity']}] {p['rule_id']} ({p['citation']}): {p['what_happened']} -> {p['easiest_fix']}" for p in ov["top_priorities"]]
    return {"mode": "offline_grounded", "answer": f"{ov['headline']}\n" + ("\n".join(lines) if lines else "Everything evaluated looks balanced."), "cited_rule_ids": ov["cited_rule_ids"]}


def _qa_zones(report: Mapping[str, Any]) -> Dict[str, Any]:
    flags = (report.get("geometry_summary") or {}).get("zone_balance_flags") or {}
    cuts = [z for z, f in flags.items() if f == "CUT"]
    exts = [z for z, f in flags.items() if f == "EXTENSION"]
    msg = f"CUT zones (< dynamic lower line): {', '.join(cuts) or 'none'}. EXTENDED zones (> upper line): {', '.join(exts) or 'none'}. Open the Zones tab for exact percentages vs 6.25%."
    return {"mode": "offline_grounded", "answer": msg, "cited_rule_ids": ["RULE-BK02-0002", "RULE-BK02-0003"]}


def _offline_qa(question: str, report: Mapping[str, Any]) -> Dict[str, Any]:
    q = question.lower().strip()
    explicit = [m.upper() for m in _RULE_ID_RE.findall(q)]
    if explicit:
        ex = _explain_single_rule(report, explicit[0])
        return {"mode": "offline_grounded", "answer": f"{ex['headline']}\n\n{ex['what_this_means']}\nNext step: {ex['what_to_do_next']}", "cited_rule_ids": ex["cited_rule_ids"]}
    topics = (
        (("color", "colour", "paint", "wall"), _qa_colors),
        (("entrance", "door", "pada", "mahadwara"), _qa_entrance),
        (("remedy", "remedies", "fix first", "first", "biggest", "summary", "summarize", "issue"), _qa_remedies),
        (("bar", "zone", "cut", "extension"), _qa_zones),
    )
    for keywords, handler in topics:
        if any(k in q for k in keywords):
            result = handler(report)
            if result is not None:
                return result
    if any(k in q for k in ("ayadi", "hasta", "yoni", "vara", "tithi")):
        ay = _explain_ayadi(report)
        return {"mode": "offline_grounded", "answer": f"{ay['headline']}\n{ay['what_this_means']}\n{ay['why_it_triggered']}", "cited_rule_ids": ay["cited_rule_ids"]}
    ov = _build_overview_explanation(report)
    return {"mode": "offline_grounded", "answer": f"{ov['headline']}\n\nAsk about: biggest issues, room colors, entrance pada, zone bar chart, remedies, Ayadi, or a specific RULE-BKXX-XXXX ID.", "cited_rule_ids": ov["cited_rule_ids"]}


def _resolve_llm_config(llm_config: Optional[Mapping[str, Any]]) -> Optional[Dict[str, str]]:
    cfg = llm_config or {}
    base_url = str(cfg.get("base_url") or os.getenv("VASTU_AI_BASE_URL") or "").strip().rstrip("/")
    if not base_url:
        return None
    return {
        "base_url": base_url,
        "api_key": str(cfg.get("api_key") or os.getenv("VASTU_AI_API_KEY") or "").strip(),
        "model": str(cfg.get("model") or os.getenv("VASTU_AI_MODEL") or "llama3.2").strip(),
    }


def _build_llm_payload(resolved: Dict[str, str], report: Mapping[str, Any], question: str) -> Dict[str, Any]:
    compact = {
        "active_config": report.get("active_config"),
        "summary_metrics": report.get("summary_metrics"),
        "defects": [v for v in (report.get("rule_verdicts") or []) if v["status"] == "DEFECT"][:15],
        "colors": report.get("room_color_recommendations"),
        "remedies": (report.get("remedy_plan") or [])[:10],
        "ayadi": report.get("ayadi_summary"),
    }
    sys_prompt = (
        "You are VastuTool's strictly grounded explainer. Explain ONLY facts present in the supplied "
        "AuditReport JSON. Never invent Vastu rules, remedies, or scores not in the JSON. Always cite "
        "exact RULE-BKXX-XXXX identifiers when mentioning a finding. Answer clearly in plain English."
    )
    return {
        "model": resolved["model"], "temperature": 0.1,
        "messages": [{"role": "system", "content": sys_prompt}, {"role": "user", "content": f"AuditReport:\n{json.dumps(compact, sort_keys=True)}\n\nQuestion: {question}"}],
    }


def answer_question(question: str, audit_report: Mapping[str, Any], llm_config: Optional[Mapping[str, Any]] = None) -> Dict[str, Any]:
    """Answer strictly grounded in AuditReport (offline default, opt-in BYOK LLM)."""
    resolved = _resolve_llm_config(llm_config)
    if not resolved:
        return _offline_qa(question, audit_report)
    headers = {"Content-Type": "application/json"}
    if resolved["api_key"]:
        headers["Authorization"] = f"Bearer {resolved['api_key']}"
    try:
        with httpx.Client(timeout=20.0) as client:
            resp = client.post(f"{resolved['base_url']}/chat/completions", headers=headers, json=_build_llm_payload(resolved, audit_report, question))
            resp.raise_for_status()
            text = str(resp.json()["choices"][0]["message"]["content"]).strip()
            return {"mode": "byok_llm", "model": resolved["model"], "answer": text, "cited_rule_ids": sorted({m.upper() for m in _RULE_ID_RE.findall(text)})}
    except (httpx.HTTPError, OSError, ConnectionError, KeyError, ValueError, TypeError) as exc:
        fb = _offline_qa(question, audit_report)
        fb["notice"] = f"LLM endpoint unavailable ({type(exc).__name__}); answered via offline grounded engine."
        return fb
