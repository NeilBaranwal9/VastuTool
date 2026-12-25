#!/usr/bin/env python3
"""Deterministically compile BK-01..BK-06 rules into rules/rules_registry.json."""

from __future__ import annotations

import hashlib
import json
import pathlib
from typing import Any, Dict, List, Tuple

from _verify_common import extract_yaml_fences
import yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent
HANDBOOK_PATH = ROOT / "docs" / "VASTU_RULES_HANDBOOK.md"
ALIAS_MAP_PATH = ROOT / "schemas" / "field_alias_map.json"
OUT_PATH = ROOT / "rules" / "rules_registry.json"


def extract_yaml_rules(markdown_text: str) -> List[Dict[str, Any]]:
    rules: List[Dict[str, Any]] = []
    for fence_idx, (_line_no, body) in enumerate(extract_yaml_fences(markdown_text), 1):
        parsed = yaml.safe_load(body)
        if not isinstance(parsed, list):
            raise ValueError(f"YAML fence #{fence_idx} did not parse as a list")
        for item in parsed:
            if not isinstance(item, dict) or "rule_id" not in item:
                raise ValueError(f"Invalid rule entry in YAML fence #{fence_idx}")
            rules.append(item)
    return rules


def _resolve_canonical_inputs(rid: str, raw_inputs: List[str], alias_map: Dict[str, Dict[str, str]]) -> List[Dict[str, str]]:
    pairs = set()
    for field in raw_inputs:
        if field not in alias_map:
            raise KeyError(f"{rid}: unmapped input field {field!r}")
        entry = alias_map[field]
        pairs.add((entry["target_schema"], entry["canonical_path"]))
    return [{"canonical_path": cp, "target_schema": ts} for ts, cp in sorted(pairs)]


def _normalize_conflicts(raw: Any) -> List[str]:
    if isinstance(raw, list):
        return sorted(str(c) for c in raw if c != "NONE")
    if isinstance(raw, str) and raw != "NONE":
        return [raw]
    return []


def _compile_one_rule(item: Dict[str, Any], alias_map: Dict[str, Dict[str, str]]) -> Tuple[Dict[str, Any], str]:
    rid = str(item["rule_id"])
    raw_inputs = list(item.get("inputs_required", []))
    det_status = str(item.get("determinism_status", ""))
    exec_tier = "STRICT_DETERMINISTIC" if det_status == "FULLY_DETERMINISTIC" else "ADVISORY_NEEDS_QUANTIFICATION"
    compiled = {
        "book_rationale": str(item.get("book_rationale", "")),
        "canonical_inputs": _resolve_canonical_inputs(rid, raw_inputs, alias_map),
        "citation": str(item.get("citation", "")),
        "condition_expression": str(item.get("condition_expression", "")),
        "conflicts_with": _normalize_conflicts(item.get("conflicts_with", [])),
        "determinism_status": det_status,
        "domain": str(item.get("domain", "")),
        "evaluation": item.get("evaluation", {}),
        "exceptions": item.get("exceptions", []),
        "execution_tier": exec_tier,
        "formula_expression": str(item.get("formula_expression", "NONE")),
        "raw_inputs_required": raw_inputs,
        "recommendations": item.get("recommendations", {}),
        "rule_id": rid,
        "source_page": int(item["source_page"]),
        "title": str(item.get("title", "")),
        "tradition_profile": str(item.get("tradition_profile", "")),
        "verbatim_quote": str(item.get("verbatim_quote", "")),
    }
    return compiled, exec_tier


def compile_registry() -> Dict[str, Any]:
    alias_map: Dict[str, Dict[str, str]] = json.loads(ALIAS_MAP_PATH.read_text(encoding="utf-8"))
    raw_rules = extract_yaml_rules(HANDBOOK_PATH.read_text(encoding="utf-8"))
    if len(raw_rules) < 264:
        raise ValueError(f"Expected >= 264 rules (BK-01..BK-06), found {len(raw_rules)}")

    compiled_rules: List[Dict[str, Any]] = []
    seen: set[str] = set()
    tier_counts = {"ADVISORY_NEEDS_QUANTIFICATION": 0, "STRICT_DETERMINISTIC": 0}
    per_book: Dict[str, int] = {}

    for item in raw_rules:
        rid = str(item["rule_id"])
        if rid in seen:
            raise ValueError(f"Duplicate rule_id: {rid}")
        seen.add(rid)
        rule, tier = _compile_one_rule(item, alias_map)
        compiled_rules.append(rule)
        tier_counts[tier] += 1
        prefix = rid.split("-")[1]
        per_book[prefix] = per_book.get(prefix, 0) + 1

    compiled_rules.sort(key=lambda r: str(r["rule_id"]))
    rules_bytes = json.dumps(compiled_rules, indent=2, sort_keys=True, ensure_ascii=False).encode("utf-8")
    return {
        "content_sha256": hashlib.sha256(rules_bytes).hexdigest(),
        "execution_tier_counts": tier_counts,
        "per_book_counts": dict(sorted(per_book.items())),
        "rules": compiled_rules,
        "schema_version": "1.1.0",
        "total_rules": len(compiled_rules),
    }


def main() -> int:
    registry = compile_registry()
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUT_PATH.write_text(json.dumps(registry, indent=2, sort_keys=True, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    print(f"Compiled {registry['total_rules']} rules -> {OUT_PATH.relative_to(ROOT)} sha256={registry['content_sha256']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
