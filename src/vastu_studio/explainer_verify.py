"""Deterministic post-generation citation & grounding verifier."""

from __future__ import annotations

from typing import Any, Dict, List, Mapping, Set

from .explainer_packet import ADR_ID_RE, CONFLICT_ID_RE, RULE_ID_RE
from .explainer_sources import load_adrs, load_conflicts, load_rules_map


def extract_citation_tokens(text: str) -> Dict[str, List[str]]:
    """Extract sorted unique RULE-BK*, CONFLICT-*, and ADR-* IDs from text."""
    return {
        "rules": sorted({m.upper() for m in RULE_ID_RE.findall(text)}),
        "conflicts": sorted({m.upper() for m in CONFLICT_ID_RE.findall(text)}),
        "adrs": sorted({m.upper() for m in ADR_ID_RE.findall(text)}),
    }


def _classify_ids(found: List[str], in_packet: Set[str], in_corpus: Set[str]) -> tuple[List[str], List[str], List[str]]:
    verified: List[str] = []
    outside: List[str] = []
    fabricated: List[str] = []
    for cid in found:
        if cid in in_packet:
            verified.append(cid)
        elif cid in in_corpus:
            outside.append(cid)
        else:
            fabricated.append(cid)
    return verified, outside, fabricated


def verify_llm_grounding(text: str, packet: Mapping[str, Any]) -> Dict[str, Any]:
    """Verify every cited ID in LLM output exists inside the active EvidencePacket."""
    found = extract_citation_tokens(text)
    allowed = packet["allowed_ids"]
    corpus = {
        "rules": set(load_rules_map().keys()),
        "conflicts": set(load_conflicts().keys()),
        "adrs": set(load_adrs().keys()),
    }
    verified: List[str] = []
    outside: List[str] = []
    fabricated: List[str] = []
    for kind in ("rules", "conflicts", "adrs"):
        ok, out, fab = _classify_ids(found[kind], set(allowed.get(kind) or []), corpus[kind])
        verified.extend(ok)
        outside.extend(out)
        fabricated.extend(fab)
    unverified = sorted(outside + fabricated)
    return {
        "verified": len(unverified) == 0,
        "verified_citations": sorted(verified),
        "unverified_citations": unverified,
        "unverified_details": {"outside_packet": sorted(outside), "fabricated": sorted(fabricated)},
        "packet_sha256": str(packet["packet_sha256"]),
    }


def verified_report_for_deterministic(packet: Mapping[str, Any]) -> Dict[str, Any]:
    """Return canonical grounding report for pure deterministic Mode 1 outputs."""
    allowed = packet["allowed_ids"]
    all_ids = sorted([*allowed["rules"], *allowed["conflicts"], *allowed["adrs"]])
    return {
        "verified": True,
        "verified_citations": all_ids,
        "unverified_citations": [],
        "unverified_details": {"outside_packet": [], "fabricated": []},
        "packet_sha256": str(packet["packet_sha256"]),
    }
