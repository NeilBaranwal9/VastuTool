"""Public facade for Stage 14 zero-hardcoding dual-mode explainer."""

from __future__ import annotations

from typing import Any, Dict, Mapping, Optional, Sequence

from .explainer_llm import (
    call_llm_synthesis,
    env_llm_status,
    llm_error_tuple,
    resolve_llm_config,
    test_llm_connection,
)
from .explainer_offline import render_offline_answer, render_offline_explanation
from .explainer_packet import FocusSpec, build_evidence_packet
from .explainer_sources import list_glossary, source_counts


def load_glossary() -> list[Dict[str, str]]:
    """Return parsed docs/GLOSSARY.md entries read-only."""
    return list_glossary()


def get_explainer_status() -> Dict[str, Any]:
    """Return dynamically loaded reference counts and env LLM status (no secrets)."""
    return {"sources": source_counts(), **env_llm_status()}


def _fallback_payload(base: Dict[str, Any], reason: str) -> Dict[str, Any]:
    return {
        **base,
        "mode_used": "deterministic_fallback",
        "fallback_reason": reason,
        "notice": f"LLM unavailable ({reason}); answered deterministically from EvidencePacket.",
    }


def explain_audit(
    audit_report: Mapping[str, Any],
    focus: Optional[FocusSpec] = None,
    mode: str = "deterministic",
    llm_config: Optional[Mapping[str, Any]] = None,
) -> Dict[str, Any]:
    """Produce deterministic structured explanation, optionally adding verified LLM narrative."""
    packet = build_evidence_packet(audit_report, focus=focus)
    base = render_offline_explanation(packet)
    if mode != "llm":
        return base
    resolved = resolve_llm_config(llm_config)
    if not resolved:
        return _fallback_payload(base, "No LLM base_url configured")
    try:
        synth = call_llm_synthesis(resolved, packet, None)
    except llm_error_tuple() as exc:
        return _fallback_payload(base, type(exc).__name__)
    return {
        **base,
        "mode": "byok_llm",
        "mode_used": "llm",
        "model": synth["model"],
        "llm_narrative": synth["text"],
        "grounding_report": synth["grounding_report"],
        "verified_rule_proofs": synth["verified_rule_proofs"],
        "notice": synth["notice"],
    }


def answer_question(
    question: str,
    audit_report: Mapping[str, Any],
    *,
    mode: str = "deterministic",
    llm_config: Optional[Mapping[str, Any]] = None,
    history: Optional[Sequence[Mapping[str, Any]]] = None,
) -> Dict[str, Any]:
    """Answer user question strictly grounded in EvidencePacket (Mode 1 or Mode 2)."""
    packet = build_evidence_packet(audit_report, question=question)
    base = render_offline_answer(question, packet)
    resolved = resolve_llm_config(llm_config) if mode == "llm" else None
    if mode != "llm" or not resolved:
        return _fallback_payload(base, "No LLM base_url configured") if mode == "llm" else base
    try:
        synth = call_llm_synthesis(resolved, packet, question, history=history)
    except llm_error_tuple() as exc:
        return _fallback_payload(base, type(exc).__name__)
    return {
        **base,
        "mode": "byok_llm",
        "mode_used": "llm",
        "model": synth["model"],
        "answer": synth["text"],
        "cited_rule_ids": [p["rule_id"] for p in synth["verified_rule_proofs"]],
        "verified_rule_proofs": synth["verified_rule_proofs"],
        "grounding_report": synth["grounding_report"],
        "notice": synth["notice"],
    }


__all__ = [
    "FocusSpec",
    "answer_question",
    "build_evidence_packet",
    "explain_audit",
    "get_explainer_status",
    "load_glossary",
    "test_llm_connection",
]
