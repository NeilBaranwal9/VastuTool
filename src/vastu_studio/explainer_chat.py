"""Grounded Q&A engine (offline keyword routing + optional BYOK OpenAI-compatible LLM)."""

from __future__ import annotations

import json
import os
import re
from typing import Any, Callable, Dict, Mapping, Optional

import httpx

RULE_ID_RE = re.compile(r"RULE-BK0[1-6]-\d{4}", re.IGNORECASE)


def _format_color_defect(r: Mapping[str, Any]) -> str:
    return f"- {r['room_id']} ({r['zone_16']}/{r['element_5']}): {'; '.join(r['active_defects'])}. Try: {', '.join(r['allowed_colors'][:4])}."


def _extract_defect_rule_ids(flagged: list[Mapping[str, Any]]) -> list[str]:
    return sorted({m for r in flagged for d in r["active_defects"] for m in RULE_ID_RE.findall(d)}) or ["RULE-BK03-0016"]


def _qa_colors(report: Mapping[str, Any], _overview: Callable, _rule: Callable, _ayadi: Callable) -> Dict[str, Any]:
    flagged = [r for r in (report.get("room_color_recommendations") or []) if r.get("active_defects")]
    if not flagged:
        msg = "No room colors currently clash under your active color_precedence_mode. Click any swatch in the Colors tab to preview What-If changes."
        return {"mode": "offline_grounded", "answer": msg, "cited_rule_ids": ["RULE-BK03-0021"]}
    return {"mode": "offline_grounded", "answer": "Flagged room colors:\n" + "\n".join(_format_color_defect(r) for r in flagged[:5]), "cited_rule_ids": _extract_defect_rule_ids(flagged)}


def _qa_entrance(report: Mapping[str, Any], _overview: Callable, _rule: Callable, _ayadi: Callable) -> Optional[Dict[str, Any]]:
    eps = (report.get("geometry_summary") or {}).get("entrance_padas") or []
    main = next((e for e in eps if e.get("is_main_entrance")), eps[0] if eps else None)
    if not main:
        return None
    msg = (
        f"Main opening '{main['opening_id']}' sits at {main['azimuth_deg']}° in pada {main['pada_32']} "
        f"(boundary straddle: {main['straddles_boundary']}). Toggle north_anchor_mode or mahadwara_counting_order in Settings to compare school rulings."
    )
    return {"mode": "offline_grounded", "answer": msg, "cited_rule_ids": ["RULE-BK02-0006", "RULE-BK03-0010"]}


def _qa_remedies(report: Mapping[str, Any], overview_fn: Callable, _rule: Callable, _ayadi: Callable) -> Dict[str, Any]:
    ov = overview_fn(report)
    lines = [f"- [{p['severity']}] {p['rule_id']} ({p['citation']}): {p['what_happened']} -> {p['easiest_fix']}" for p in ov["top_priorities"]]
    return {"mode": "offline_grounded", "answer": f"{ov['headline']}\n" + ("\n".join(lines) if lines else "Everything evaluated looks balanced."), "cited_rule_ids": ov["cited_rule_ids"]}


def _zones_with_flag(flags: Mapping[str, Any], want: str) -> str:
    return ", ".join(z for z, f in flags.items() if f == want) or "none"


def _qa_zones(report: Mapping[str, Any], _overview: Callable, _rule: Callable, _ayadi: Callable) -> Dict[str, Any]:
    flags = (report.get("geometry_summary") or {}).get("zone_balance_flags") or {}
    msg = f"CUT zones (< dynamic lower line): {_zones_with_flag(flags, 'CUT')}. EXTENDED zones (> upper line): {_zones_with_flag(flags, 'EXTENSION')}. Open the Zones tab for exact percentages vs 6.25%."
    return {"mode": "offline_grounded", "answer": msg, "cited_rule_ids": ["RULE-BK02-0002", "RULE-BK02-0003"]}


def _qa_ayadi(report: Mapping[str, Any], _overview: Callable, _rule: Callable, ayadi_fn: Callable) -> Dict[str, Any]:
    ay = ayadi_fn(report)
    return {"mode": "offline_grounded", "answer": f"{ay['headline']}\n{ay['what_this_means']}\n{ay['why_it_triggered']}", "cited_rule_ids": ay["cited_rule_ids"]}


_TOPICS = (
    (("color", "colour", "paint", "wall"), _qa_colors),
    (("entrance", "door", "pada", "mahadwara"), _qa_entrance),
    (("remedy", "remedies", "fix first", "first", "biggest", "summary", "summarize", "issue"), _qa_remedies),
    (("bar", "zone", "cut", "extension"), _qa_zones),
    (("ayadi", "hasta", "yoni", "vara", "tithi"), _qa_ayadi),
)


def offline_qa(question: str, report: Mapping[str, Any], overview_fn: Callable, rule_fn: Callable, ayadi_fn: Callable) -> Dict[str, Any]:
    """Answer deterministically against AuditReport facts with zero network access."""
    q = question.lower().strip()
    explicit = [m.upper() for m in RULE_ID_RE.findall(q)]
    if explicit:
        ex = rule_fn(report, explicit[0])
        return {"mode": "offline_grounded", "answer": f"{ex['headline']}\n\n{ex['what_this_means']}\nNext step: {ex['what_to_do_next']}", "cited_rule_ids": ex["cited_rule_ids"]}
    for keywords, handler in _TOPICS:
        if any(k in q for k in keywords) and (result := handler(report, overview_fn, rule_fn, ayadi_fn)) is not None:
            return result
    ov = overview_fn(report)
    msg = f"{ov['headline']}\n\nAsk about: biggest issues, room colors, entrance pada, zone bar chart, remedies, Ayadi, or a specific RULE-BKXX-XXXX ID."
    return {"mode": "offline_grounded", "answer": msg, "cited_rule_ids": ov["cited_rule_ids"]}


def _env_or_cfg(cfg: Mapping[str, Any], key: str, env_name: str, default: str = "") -> str:
    return str(cfg.get(key) or os.getenv(env_name) or default).strip()


def resolve_llm_config(llm_config: Optional[Mapping[str, Any]]) -> Optional[Dict[str, str]]:
    """Resolve optional BYOK LLM connection settings from payload or env vars."""
    cfg = llm_config or {}
    base_url = _env_or_cfg(cfg, "base_url", "VASTU_AI_BASE_URL").rstrip("/")
    if not base_url:
        return None
    return {
        "base_url": base_url,
        "api_key": _env_or_cfg(cfg, "api_key", "VASTU_AI_API_KEY"),
        "model": _env_or_cfg(cfg, "model", "VASTU_AI_MODEL", "llama3.2"),
    }


def build_llm_payload(resolved: Dict[str, str], report: Mapping[str, Any], question: str) -> Dict[str, Any]:
    """Build strictly grounded chat-completions payload scoped to AuditReport facts."""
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


def run_llm_or_fallback(question: str, report: Mapping[str, Any], llm_config: Optional[Mapping[str, Any]], fallback_fn: Callable) -> Dict[str, Any]:
    """Call BYOK OpenAI-compatible endpoint if configured; otherwise fall back cleanly."""
    resolved = resolve_llm_config(llm_config)
    if not resolved:
        return fallback_fn()
    headers = {"Content-Type": "application/json"}
    if resolved["api_key"]:
        headers["Authorization"] = f"Bearer {resolved['api_key']}"
    try:
        with httpx.Client(timeout=20.0) as client:
            resp = client.post(f"{resolved['base_url']}/chat/completions", headers=headers, json=build_llm_payload(resolved, report, question))
            resp.raise_for_status()
            text = str(resp.json()["choices"][0]["message"]["content"]).strip()
            return {"mode": "byok_llm", "model": resolved["model"], "answer": text, "cited_rule_ids": sorted({m.upper() for m in RULE_ID_RE.findall(text)})}
    except (httpx.HTTPError, OSError, ConnectionError, KeyError, ValueError, TypeError) as exc:
        fb = fallback_fn()
        fb["notice"] = f"LLM endpoint unavailable ({type(exc).__name__}); answered via offline grounded engine."
        return fb
