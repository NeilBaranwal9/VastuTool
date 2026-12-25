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


def _first_dict_entry(ev: Mapping[str, Any], keys: Tuple[str, ...]) -> Mapping[str, Any] | None:
    for key in keys:
        items = ev.get(key)
        if isinstance(items, list) and items and isinstance(items[0], dict):
            return items[0]
    return None


def _target_zone_from_verdict(verdict: Mapping[str, Any]) -> str | None:
    entry = _first_dict_entry(verdict.get("computed_evidence") or {}, ("clashes", "violations", "defects", "misaligned", "black_in_fire_zones"))
    return str(entry["zone_16"]) if (entry and entry.get("zone_16")) else None


def _target_id_from_verdict(verdict: Mapping[str, Any]) -> str | None:
    entry = _first_dict_entry(verdict.get("computed_evidence") or {}, ("clashes", "violations", "defects", "misaligned", "matches"))
    if not entry:
        return None
    for field in ("room_id", "opening_id", "fixture_id"):
        if entry.get(field):
            return str(entry[field])
    return ""


def _build_remedy_item(rid: str, rem_text: str, rule: Mapping[str, Any], target_id: str | None, target_zone: str | None) -> Dict[str, Any]:
    return {
        "remedy_type": _remedy_type_for_rule(rid, rem_text),
        "priority": 1,
        "target_id": target_id,
        "description": str(rem_text),
        "cross_rule_conflict_flag": _detect_color_conflict(rem_text, target_zone),
        "rule_citations": [str(rule["citation"])],
    }


def _valid_remedies(rule: Mapping[str, Any]) -> List[str]:
    return [str(t) for t in (rule.get("recommendations", {}).get("remedies") or []) if t and t != "NONE"]


def _candidates_for_verdict(
    verdict: Mapping[str, Any],
    rule: Mapping[str, Any],
    config: Mapping[str, Any],
) -> List[Tuple[Tuple[int, str, str], Dict[str, Any]]]:
    if verdict["status"] not in ("DEFECT", "REMEDY"):
        return []
    rid, target_zone = str(verdict["rule_id"]), _target_zone_from_verdict(verdict)
    target_id = _target_id_from_verdict(verdict) or None
    sort_key = (-SEVERITY_ORDER.get(str(verdict["severity"]), 1), str(rule["domain"]), rid)
    items = [_build_remedy_item(rid, text, rule, target_id, target_zone) for text in _valid_remedies(rule)]
    return [(sort_key, it) for it in items if _allowed_by_mode(it["remedy_type"], config)]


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
