"""Mode 2 grounded OpenAI-compatible LLM adapter, probe tester, and safe fallback."""

from __future__ import annotations

import json
import os
import time
from dataclasses import dataclass
from typing import Any, Dict, List, Mapping, Optional, Sequence

import httpx

from .explainer_verify import verify_llm_grounding

_SYSTEM_PROMPT = (
    "You are VastuTool's strictly grounded architectural explainer. "
    "Explain ONLY facts, numbers, rooms, zones, colors, remedies, conflicts, ADRs, and rules present in the supplied EvidencePacket JSON. "
    "Cite exact RULE-BKXX-XXXX, CONFLICT-XXX, and ADR-XXX identifiers directly from EvidencePacket.allowed_ids. "
    "If asked about anything absent from EvidencePacket, explicitly state the deterministic audit did not evaluate or report it. "
    "Write clearly in calm plain English, defining Sanskrit terms using ONLY EvidencePacket.glossary_terms."
)
_LLM_ERRORS = (httpx.HTTPError, OSError, ConnectionError, KeyError, ValueError, TypeError)


@dataclass(frozen=True)
class LlmConfig:
    base_url: str
    api_key: str
    model: str
    temperature: float = 0.1


def _clamp_temp(value: Any) -> float:
    try:
        parsed = float(value if value is not None else 0.1)
    except (TypeError, ValueError):
        parsed = 0.1
    return round(max(0.0, min(0.3, parsed)), 2)


def _pick_str(cfg: Mapping[str, Any], key: str, env_key: str, default: str = "") -> str:
    return str(cfg.get(key) or os.getenv(env_key) or default).strip()


def resolve_llm_config(override: Optional[Mapping[str, Any]]) -> Optional[LlmConfig]:
    """Resolve OpenAI-compatible LLM settings: request override -> env vars -> None."""
    cfg = override or {}
    base_url = _pick_str(cfg, "base_url", "VASTU_AI_BASE_URL").rstrip("/")
    if not base_url:
        return None
    return LlmConfig(
        base_url=base_url,
        api_key=_pick_str(cfg, "api_key", "VASTU_AI_API_KEY"),
        model=_pick_str(cfg, "model", "VASTU_AI_MODEL", "llama3.2"),
        temperature=_clamp_temp(cfg.get("temperature")),
    )


PROVIDER_PRESETS: tuple[Dict[str, str], ...] = (
    {"id": "ollama", "label": "Ollama Local", "base_url": "http://127.0.0.1:11434/v1", "model": "llama3.2"},
    {"id": "groq", "label": "Groq", "base_url": "https://api.groq.com/openai/v1", "model": "llama-3.3-70b-versatile"},
    {"id": "gemini", "label": "Gemini", "base_url": "https://generativelanguage.googleapis.com/v1beta/openai", "model": "gemini-2.0-flash"},
    {"id": "openrouter", "label": "OpenRouter", "base_url": "https://openrouter.ai/api/v1", "model": "meta-llama/llama-3.3-70b-instruct"},
    {"id": "custom", "label": "Custom", "base_url": "", "model": ""},
)


def env_llm_status() -> Dict[str, Any]:
    """Report env-var LLM configuration status without ever exposing secrets."""
    base = str(os.getenv("VASTU_AI_BASE_URL") or "").strip()
    model = str(os.getenv("VASTU_AI_MODEL") or "").strip() if base else ""
    return {
        "env_configured": bool(base),
        "env_model": model or None,
        "provider_presets": [dict(p) for p in PROVIDER_PRESETS],
    }


def _auth_headers(api_key: str) -> Dict[str, str]:
    headers = {"Content-Type": "application/json"}
    if api_key:
        headers["Authorization"] = f"Bearer {api_key}"
    return headers


def _redact_secret(message: str, api_key: str) -> str:
    return message.replace(api_key, "[REDACTED]") if api_key else message


def _sanitize_history(history: Optional[Sequence[Mapping[str, Any]]]) -> List[Dict[str, str]]:
    turns: List[Dict[str, str]] = []
    for item in list(history or [])[-6:]:
        role = str(item.get("role", "")).lower()
        content = str(item.get("content") or item.get("text") or "").strip()
        if role in ("user", "assistant") and content:
            turns.append({"role": role, "content": content[:1200]})
    return turns


def build_grounding_messages(
    packet: Mapping[str, Any],
    question: Optional[str],
    history: Optional[Sequence[Mapping[str, Any]]] = None,
) -> List[Dict[str, str]]:
    """Build strictly grounded chat-completions message array over EvidencePacket."""
    pkt_json = json.dumps(packet, sort_keys=True, ensure_ascii=False)
    prompt = (question or "").strip() or "Synthesize a concise, plain-English explanation of this EvidencePacket."
    messages: List[Dict[str, str]] = [{"role": "system", "content": _SYSTEM_PROMPT}]
    messages.extend(_sanitize_history(history))
    messages.append({"role": "user", "content": f"EvidencePacket:\n{pkt_json}\n\nRequest: {prompt}"})
    return messages


def _verified_rule_proofs(packet: Mapping[str, Any], verified_ids: List[str]) -> List[Dict[str, str]]:
    want = set(verified_ids)
    proofs: List[Dict[str, str]] = []
    for item in (*packet["verdicts"], *packet["strengths"]):
        if item["rule_id"] in want:
            proofs.append({"rule_id": item["rule_id"], "citation": item["citation"], "status": item["status"], "severity": item["severity"]})
    return proofs


def call_llm_synthesis(
    resolved: LlmConfig,
    packet: Mapping[str, Any],
    question: Optional[str],
    history: Optional[Sequence[Mapping[str, Any]]] = None,
) -> Dict[str, Any]:
    """Call OpenAI-compatible /chat/completions and verify grounding citations."""
    payload = {"model": resolved.model, "temperature": resolved.temperature, "messages": build_grounding_messages(packet, question, history)}
    with httpx.Client(timeout=20.0) as client:
        resp = client.post(f"{resolved.base_url}/chat/completions", headers=_auth_headers(resolved.api_key), json=payload)
        resp.raise_for_status()
        text = str(resp.json()["choices"][0]["message"]["content"]).strip()
    if not text:
        raise ValueError("LLM returned empty content")
    report = verify_llm_grounding(text, packet)
    notice = None if report["verified"] else f"Unverified citations detected and flagged: {', '.join(report['unverified_citations'])}"
    return {
        "text": text,
        "model": resolved.model,
        "grounding_report": report,
        "verified_rule_proofs": _verified_rule_proofs(packet, report["verified_citations"]),
        "notice": notice,
    }


def _probe_endpoint(client: httpx.Client, resolved: LlmConfig) -> int:
    resp = client.get(f"{resolved.base_url}/models", headers=_auth_headers(resolved.api_key))
    if resp.status_code in (404, 405):
        probe_body = {"model": resolved.model, "temperature": 0.0, "max_tokens": 8, "messages": [{"role": "user", "content": "ping"}]}
        resp = client.post(f"{resolved.base_url}/chat/completions", headers=_auth_headers(resolved.api_key), json=probe_body)
    resp.raise_for_status()
    return int(resp.status_code)


def test_llm_connection(override: Optional[Mapping[str, Any]]) -> Dict[str, Any]:
    """Validate an OpenAI-compatible endpoint with 8s timeout and zero key leakage."""
    resolved = resolve_llm_config(override)
    if not resolved:
        return {"ok": False, "endpoint": "", "model": "", "latency_ms": 0.0, "error": "No base_url configured."}
    t0 = time.perf_counter()
    try:
        with httpx.Client(timeout=8.0) as client:
            _probe_endpoint(client, resolved)
        return {"ok": True, "endpoint": resolved.base_url, "model": resolved.model, "latency_ms": round((time.perf_counter() - t0) * 1000.0, 2), "error": None}
    except _LLM_ERRORS as exc:
        err = _redact_secret(f"{type(exc).__name__}: {exc}", resolved.api_key)
        return {"ok": False, "endpoint": resolved.base_url, "model": resolved.model, "latency_ms": round((time.perf_counter() - t0) * 1000.0, 2), "error": err}


def llm_error_tuple() -> tuple[type[BaseException], ...]:
    """Expose narrowed exception tuple for safe caller fallback."""
    return _LLM_ERRORS
