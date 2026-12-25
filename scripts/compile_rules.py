#!/usr/bin/env python3
"""Deterministically compile all rules (BK-01 through BK-06) from VASTU_RULES_HANDBOOK.md into rules/rules_registry.json.

Reads every verified standalone YAML fenced block in docs/VASTU_RULES_HANDBOOK.md and resolves
every raw inputs_required field via schemas/field_alias_map.json. Guarantees byte-identical
output across repeated executions (sorted keys, indent=2, UTF-8, LF line endings, zero timestamps).
"""

from __future__ import annotations

import hashlib
import json
import pathlib
import sys
from typing import Dict, List

import yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent
HANDBOOK_PATH = ROOT / "docs" / "VASTU_RULES_HANDBOOK.md"
ALIAS_MAP_PATH = ROOT / "schemas" / "field_alias_map.json"
OUT_PATH = ROOT / "rules" / "rules_registry.json"


def extract_yaml_rules(markdown_text: str) -> List[Dict[str, object]]:
    rules: List[Dict[str, object]] = []
    in_yaml = False
    buf: List[str] = []
    fence_count = 0
    for line in markdown_text.splitlines():
        stripped = line.strip()
        if not in_yaml and stripped.startswith("```yaml"):
            in_yaml = True
            buf = []
        elif in_yaml and stripped.startswith("```"):
            in_yaml = False
            fence_count += 1
            parsed = yaml.safe_load("\n".join(buf))
            if not isinstance(parsed, list):
                raise ValueError(f"YAML fence #{fence_count} did not parse as a list")
            for item in parsed:
                if not isinstance(item, dict) or "rule_id" not in item:
                    raise ValueError(f"Invalid rule entry in YAML fence #{fence_count}")
                rules.append(item)
        elif in_yaml:
            buf.append(line)
    if in_yaml:
        raise ValueError("Unclosed ```yaml fence in VASTU_RULES_HANDBOOK.md")
    return rules


def compile_registry() -> Dict[str, object]:
    hb_text = HANDBOOK_PATH.read_text(encoding="utf-8")
    alias_map: Dict[str, Dict[str, str]] = json.loads(ALIAS_MAP_PATH.read_text(encoding="utf-8"))
    raw_rules = extract_yaml_rules(hb_text)

    if len(raw_rules) < 264:
        raise ValueError(f"Expected >= 264 rules (BK-01..BK-06), found {len(raw_rules)}")

    compiled_rules: List[Dict[str, object]] = []
    seen_ids = set()
    strict_count = 0
    advisory_count = 0

    for item in raw_rules:
        rid = str(item["rule_id"])
        if rid in seen_ids:
            raise ValueError(f"Duplicate rule_id: {rid}")
        seen_ids.add(rid)

        raw_inputs = list(item.get("inputs_required", []))
        canon_pairs = set()
        for r_inp in raw_inputs:
            if r_inp not in alias_map:
                raise KeyError(f"{rid}: unmapped input field {r_inp!r}")
            entry = alias_map[r_inp]
            canon_pairs.add((entry["target_schema"], entry["canonical_path"]))

        canonical_inputs = [
            {"canonical_path": cpath, "target_schema": tsch}
            for tsch, cpath in sorted(canon_pairs)
        ]

        det_status = str(item.get("determinism_status", ""))
        if det_status == "FULLY_DETERMINISTIC":
            exec_tier = "STRICT_DETERMINISTIC"
            strict_count += 1
        else:
            exec_tier = "ADVISORY_NEEDS_QUANTIFICATION"
            advisory_count += 1

        conflicts_raw = item.get("conflicts_with", [])
        if isinstance(conflicts_raw, list):
            conflicts = [c for c in conflicts_raw if c != "NONE"]
        elif isinstance(conflicts_raw, str) and conflicts_raw != "NONE":
            conflicts = [conflicts_raw]
        else:
            conflicts = []

        compiled_rules.append(
            {
                "book_rationale": str(item.get("book_rationale", "")),
                "canonical_inputs": canonical_inputs,
                "citation": str(item.get("citation", "")),
                "condition_expression": str(item.get("condition_expression", "")),
                "conflicts_with": sorted(conflicts),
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
        )

    compiled_rules.sort(key=lambda r: str(r["rule_id"]))
    rules_bytes = json.dumps(compiled_rules, indent=2, sort_keys=True, ensure_ascii=False).encode("utf-8")
    content_sha256 = hashlib.sha256(rules_bytes).hexdigest()

    per_book: Dict[str, int] = {}
    for r in compiled_rules:
        prefix = str(r["rule_id"]).split("-")[1]  # BK01..BK06
        per_book[prefix] = per_book.get(prefix, 0) + 1

    return {
        "content_sha256": content_sha256,
        "execution_tier_counts": {
            "ADVISORY_NEEDS_QUANTIFICATION": advisory_count,
            "STRICT_DETERMINISTIC": strict_count,
        },
        "per_book_counts": dict(sorted(per_book.items())),
        "rules": compiled_rules,
        "schema_version": "1.1.0",
        "total_rules": len(compiled_rules),
    }


def main() -> int:
    registry = compile_registry()
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    rendered = json.dumps(registry, indent=2, sort_keys=True, ensure_ascii=False) + "\n"
    OUT_PATH.write_text(rendered, encoding="utf-8", newline="\n")
    print(f"Compiled {registry['total_rules']} rules -> {OUT_PATH.relative_to(ROOT)}")
    print(f"Per-book counts: {registry['per_book_counts']}")
    print(f"Execution tiers: {registry['execution_tier_counts']}")
    print(f"content_sha256 : {registry['content_sha256']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
