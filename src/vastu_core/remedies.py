"""Prioritized remedy planner with cross-rule anti-color safety checks (CONFLICT-006)."""

from __future__ import annotations

from typing import Any, Dict, List, Mapping, Sequence, Tuple

from .evaluators.tables_bk03 import BK03_COLOR_MATRICES
from .models import SEVERITY_ORDER, ZONE_16_TO_ELEMENT

COLOR_TOKENS: Tuple[str, ...] = ("BLUE", "GREEN", "RED", "YELLOW", "WHITE", "BLACK")


def _extract_color_token(text: str) -> str | None:
    upper = text.upper()
    for token in COLOR_TOKENS:
        if token in upper:
            return token
    return None


def _remedy_type_for_rule(rule_id: str, text: str) -> str:
    upper = text.upper()
    zd_kw = (
        "TAPE", "STRIP", "IDOL", "PLANT", "LAMP", "BOWL", "MIRROR", "MARKER",
        "REPAINT", "COVER", "BULB", "PAINT", "CURTAIN", "GRILL", "SPOTLIGHT",
        "LANTERN", "PYRAMID", "YANTRA", "ARTWORK",
    )
    if rule_id.startswith("RULE-BK01-"):
        if any(kw in upper for kw in zd_kw):
            return "ZERO_DEMOLITION"
        return "STRUCTURAL"
    if any(kw in upper for kw in zd_kw):
        return "ZERO_DEMOLITION"
    if rule_id.startswith("RULE-BK02-"):
        return "ZERO_DEMOLITION"
    if rule_id.startswith("RULE-BK05-"):
        return "ZERO_DEMOLITION"
    return "STRUCTURAL"


def _allowed_by_mode(rem_type: str, config: Mapping[str, Any]) -> bool:
    allow_zd = bool(config.get("allow_zero_demolition_remedies", True))
    mode = str(config.get("remedy_mode", "BOTH"))
    if rem_type == "ZERO_DEMOLITION" and not allow_zd:
        return False
    if mode == "ZERO_DEMOLITION_ONLY" and rem_type != "ZERO_DEMOLITION":
        return False
    if mode == "STRUCTURAL_ONLY" and rem_type != "STRUCTURAL":
        return False
    return True


def _detect_color_conflict(text: str, zone_16: str | None) -> bool:
    if not zone_16:
        return False
    token = _extract_color_token(text)
    if not token:
        return False
    if token == "BLACK" and ZONE_16_TO_ELEMENT.get(zone_16) == "FIRE":
        return True
    mat = BK03_COLOR_MATRICES.get(token)
    return bool(mat and zone_16 in mat["forbid"])


def _target_zone_from_verdict(verdict: Mapping[str, Any]) -> str | None:
    ev = verdict.get("computed_evidence") or {}
    for key in ("clashes", "violations", "defects", "misaligned", "black_in_fire_zones"):
        items = ev.get(key)
        if isinstance(items, list) and items and isinstance(items[0], dict) and items[0].get("zone_16"):
            return str(items[0]["zone_16"])
    return None


def _target_id_from_verdict(verdict: Mapping[str, Any]) -> str | None:
    ev = verdict.get("computed_evidence") or {}
    for key in ("clashes", "violations", "defects", "misaligned", "matches"):
        items = ev.get(key)
        if isinstance(items, list) and items and isinstance(items[0], dict):
            return str(items[0].get("room_id") or items[0].get("opening_id") or items[0].get("fixture_id") or "")
    return None


def _candidates_for_verdict(
    verdict: Mapping[str, Any],
    rule: Mapping[str, Any],
    config: Mapping[str, Any],
) -> List[Tuple[Tuple[int, str, str], Dict[str, Any]]]:
    if verdict["status"] not in ("DEFECT", "REMEDY"):
        return []
    rems = [r for r in (rule.get("recommendations", {}).get("remedies") or []) if r and r != "NONE"]
    if not rems:
        return []
    rid = str(verdict["rule_id"])
    target_zone = _target_zone_from_verdict(verdict)
    target_id = _target_id_from_verdict(verdict) or None
    sev_rank = -SEVERITY_ORDER.get(str(verdict["severity"]), 1)
    out = []
    for rem_text in rems:
        rem_type = _remedy_type_for_rule(rid, rem_text)
        if _allowed_by_mode(rem_type, config):
            out.append(((sev_rank, str(rule["domain"]), rid), {
                "remedy_type": rem_type, "priority": 1, "target_id": target_id,
                "description": str(rem_text), "cross_rule_conflict_flag": _detect_color_conflict(rem_text, target_zone),
                "rule_citations": [str(rule["citation"])],
            }))
    return out


def build_remedy_plan(
    verdicts: Sequence[Mapping[str, Any]],
    rules_by_id: Mapping[str, Mapping[str, Any]],
    config: Mapping[str, Any],
) -> List[Dict[str, Any]]:
    """Build deterministically prioritized, conflict-checked remedies from DEFECT/REMEDY verdicts."""
    candidates: List[Tuple[Tuple[int, str, str], Dict[str, Any]]] = []
    for verdict in verdicts:
        candidates.extend(_candidates_for_verdict(verdict, rules_by_id[str(verdict["rule_id"])], config))
    candidates.sort(key=lambda pair: pair[0])
    return [{**item, "priority": idx} for idx, (_k, item) in enumerate(candidates, 1)]
