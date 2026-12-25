"""Verified loader and index for rules/rules_registry.json."""

from __future__ import annotations

import hashlib
import json
import pathlib
from dataclasses import dataclass
from functools import lru_cache
from typing import Any, Dict, Mapping, Tuple

REPO_ROOT = pathlib.Path(__file__).resolve().parents[2]
REGISTRY_PATH = REPO_ROOT / "rules" / "rules_registry.json"


class RegistryIntegrityError(RuntimeError):
    """Raised when rules/rules_registry.json fails SHA-256 verification."""


@dataclass(frozen=True)
class RuleRegistry:
    schema_version: str
    content_sha256: str
    total_rules: int
    per_book_counts: Mapping[str, int]
    rules_by_id: Mapping[str, Dict[str, Any]]
    rules_by_book: Mapping[str, Tuple[Dict[str, Any], ...]]
    rules_by_domain: Mapping[str, Tuple[Dict[str, Any], ...]]

    def get(self, rule_id: str) -> Dict[str, Any]:
        return self.rules_by_id[rule_id]

    def modern_rule_ids(self) -> Tuple[str, ...]:
        return tuple(
            sorted(
                rid
                for rid in self.rules_by_id
                if rid.startswith(("RULE-BK02-", "RULE-BK03-", "RULE-BK04-", "RULE-BK05-"))
            )
        )


def _compute_rules_sha256(rules: list[Dict[str, Any]]) -> str:
    payload = json.dumps(rules, indent=2, sort_keys=True, ensure_ascii=False).encode("utf-8")
    return hashlib.sha256(payload).hexdigest()


@lru_cache(maxsize=1)
def load_registry(path: pathlib.Path | None = None) -> RuleRegistry:
    target = path or REGISTRY_PATH
    data = json.loads(target.read_text(encoding="utf-8"))
    rules: list[Dict[str, Any]] = data["rules"]
    actual_sha = _compute_rules_sha256(rules)
    expected_sha = data["content_sha256"]
    if actual_sha != expected_sha:
        raise RegistryIntegrityError(
            f"SHA-256 mismatch in {target.name}: computed={actual_sha} expected={expected_sha}"
        )

    by_id: Dict[str, Dict[str, Any]] = {}
    by_book_tmp: Dict[str, list[Dict[str, Any]]] = {}
    by_domain_tmp: Dict[str, list[Dict[str, Any]]] = {}
    for rule in sorted(rules, key=lambda r: r["rule_id"]):
        rid = rule["rule_id"]
        by_id[rid] = rule
        book = rid.split("-")[1]
        by_book_tmp.setdefault(book, []).append(rule)
        by_domain_tmp.setdefault(rule["domain"], []).append(rule)

    return RuleRegistry(
        schema_version=data["schema_version"],
        content_sha256=expected_sha,
        total_rules=data["total_rules"],
        per_book_counts=dict(data["per_book_counts"]),
        rules_by_id=by_id,
        rules_by_book={k: tuple(v) for k, v in sorted(by_book_tmp.items())},
        rules_by_domain={k: tuple(v) for k, v in sorted(by_domain_tmp.items())},
    )
