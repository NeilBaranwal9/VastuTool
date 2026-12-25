"""Shared markdown, schema, git, README, CI, and screenshot helpers for scripts/verify_stage*.py."""

from __future__ import annotations

import json
import pathlib
import re
import subprocess
from typing import Dict, List, Optional, Sequence, Set, Tuple

import yaml

from _verify_health import (
    REPO_ROOT,
    cc_of_node,
    check_core_isolation,
    check_modularity,
    check_pytest_zero_warn,
    check_static_offline,
    max_nesting_depth,
    measure_stress_benchmarks,
)

__all__ = [
    "REPO_ROOT", "norm_ws", "extract_yaml_fences", "extract_rule_blocks",
    "parse_rule_fields", "check_banned", "collect_schema_leaves", "collect_descriptions",
    "cc_of_node", "max_nesting_depth", "check_git_empty_diff", "check_registry_baseline",
    "check_core_isolation", "check_static_offline", "check_modularity",
    "check_readme_and_assets", "check_ci_workflow", "check_pytest_zero_warn",
    "measure_stress_benchmarks", "check_screenshots",
]

MD_LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")

BANNED_PATTERNS: Tuple[Tuple[str, str], ...] = (
    ("generally", r"\bgenerally\b"), ("usually", r"\busually\b"),
    ("often", r"\boften\b"), ("sometimes", r"\bsometimes\b"),
    ("may cause", r"\bmay\s+cause\b"), ("might", r"\bmight\b"),
    ("good vibes", r"\bgood\s+vibes\b"), ("positive energy", r"\bpositive\s+energy\b"),
    ("negative energy", r"\bnegative\s+energy\b"), ("try to", r"\btry\s+to\b"),
    ("if possible", r"\bif\s+possible\b"),
    ("recommended where possible", r"\brecommended\s+where\s+possible\b"),
    ("etc.", r"\betc\."), ("and so on", r"\band\s+so\s+on\b"),
    ("similarly", r"\bsimilarly\b"), ("TB" + "D", r"\bTB" + r"D\b"), ("TO" + "DO", r"\bTO" + r"DO\b"),
    ("repeat for remaining", r"\brepeat\s+for\s+remaining\b"),
)


def norm_ws(text: str) -> str:
    """Collapse whitespace and lowercase for verbatim quote matching."""
    return re.sub(r"\s+", " ", text).strip().lower()


def _step_yaml_fence(line: str, idx: int, st: list, fences: List[Tuple[int, str]]) -> None:
    stripped = line.strip()
    if not st[0] and stripped.startswith("```yaml"):
        st[:] = [True, idx, []]
    elif st[0] and stripped.startswith("```"):
        fences.append((st[1], "\n".join(st[2])))
        st[0] = False
    elif st[0]:
        st[2].append(line)


def extract_yaml_fences(markdown: str) -> List[Tuple[int, str]]:
    """Extract (start_line, body) for every ```yaml fenced block."""
    fences: List[Tuple[int, str]] = []
    st: list = [False, 0, []]
    for idx, line in enumerate(markdown.splitlines(), 1):
        _step_yaml_fence(line, idx, st, fences)
    if st[0]:
        fences.append((st[1], "\n".join(st[2])))
    return fences


def extract_rule_blocks(markdown: str) -> List[Tuple[str, str]]:
    """Extract (rule_id, block_text) entries from a markdown rules handbook."""
    blocks: List[Tuple[str, str]] = []
    lines = markdown.splitlines()
    idx = 0
    while idx < len(lines):
        match = re.match(r"^\s*-\s*rule_id:\s*\"?(RULE-BK\d{2}-\d{4})\"?", lines[idx])
        if not match:
            idx += 1
            continue
        rid, start = match.group(1), idx
        idx += 1
        while idx < len(lines) and not re.match(r"^\s*-\s*rule_id:|^\s*```|^#{1,4}\s", lines[idx]):
            idx += 1
        blocks.append((rid, "\n".join(lines[start:idx])))
    return blocks


def parse_rule_fields(block_text: str) -> Dict[str, object]:
    """Parse one rule YAML entry safely via PyYAML."""
    parsed = yaml.safe_load(block_text)
    if isinstance(parsed, list) and parsed and isinstance(parsed[0], dict):
        return parsed[0]
    return parsed if isinstance(parsed, dict) else {}


def check_banned(text: str, location: str, errors: List[str]) -> None:
    """Append error for any banned vague phrase detected in text."""
    for label, pattern in BANNED_PATTERNS:
        match = re.search(pattern, text, flags=re.IGNORECASE)
        if match:
            snip = text[max(0, match.start() - 25) : match.end() + 25].replace("\n", " ")
            errors.append(f"[BANNED] {location}: '{label}' -> ...{snip}...")


def _join_leaf(prefix: str, key: str) -> str:
    return f"{prefix}.{key}" if prefix else key


def _is_object_array(schema: dict) -> bool:
    items = schema.get("items")
    return schema.get("type") == "array" and isinstance(items, dict) and items.get("type") == "object"


def collect_schema_leaves(schema: dict, defs: Optional[dict] = None, prefix: str = "") -> Set[str]:
    """Recursively collect dotted leaf field paths from a JSON Schema dict."""
    table = defs if defs is not None else schema.get("$defs", {})
    ref = schema.get("$ref")
    if isinstance(ref, str) and ref.startswith("#/$defs/"):
        return collect_schema_leaves(table[ref.split("/")[-1]], table, prefix)
    if schema.get("type") == "object" and "properties" in schema:
        return set().union(*(collect_schema_leaves(v, table, _join_leaf(prefix, k)) for k, v in schema["properties"].items()))
    return collect_schema_leaves(schema["items"], table, f"{prefix}[]") if _is_object_array(schema) else {prefix}


def _child_descriptions(obj: dict, prefix: str) -> List[Tuple[str, str]]:
    found: List[Tuple[str, str]] = []
    if isinstance(obj.get("description"), str):
        found.append((prefix or "<root>", obj["description"]))
    for key, value in obj.items():
        if key != "description":
            found.extend(collect_descriptions(value, _join_leaf(prefix, key)))
    return found


def collect_descriptions(obj: object, prefix: str = "") -> List[Tuple[str, str]]:
    """Collect every description string inside a nested JSON Schema object."""
    if isinstance(obj, dict):
        return _child_descriptions(obj, prefix)
    if isinstance(obj, list):
        out: List[Tuple[str, str]] = []
        for idx, item in enumerate(obj):
            out.extend(collect_descriptions(item, f"{prefix}[{idx}]"))
        return out
    return []


def check_git_empty_diff(ref: str, paths: Sequence[str], label: str, errors: List[str]) -> None:
    """Assert git diff against ref is completely empty for the given paths."""
    proc = subprocess.run(
        ["git", "diff", ref, "--", *paths],
        cwd=REPO_ROOT, capture_output=True, text=True, encoding="utf-8", errors="replace", check=False,
    )
    if proc.returncode != 0 or proc.stdout.strip():
        errors.append(f"{label} mutated vs {ref} (rc={proc.returncode}):\n{proc.stdout[:400]}")


def check_registry_baseline(reg_path: pathlib.Path, total: int, sha256: str, per_book: Optional[Dict[str, int]], errors: List[str]) -> None:
    """Assert rules_registry.json count, SHA-256, and per-book counts match baseline."""
    reg = json.loads(reg_path.read_text(encoding="utf-8"))
    if reg.get("total_rules") != total or reg.get("content_sha256") != sha256:
        errors.append(f"rules_registry.json mismatch: count={reg.get('total_rules')} sha={reg.get('content_sha256')}")
    if per_book is not None and reg.get("per_book_counts") != per_book:
        errors.append(f"rules_registry.json per_book_counts mismatch: {reg.get('per_book_counts')}")


def _missing_readme_links(readme_text: str, errors: List[str]) -> int:
    checked = 0
    for raw_target in MD_LINK_RE.findall(readme_text):
        target = raw_target.strip("<>").split("#", 1)[0].split("?", 1)[0]
        if not target or target.startswith(("http://", "https://", "mailto:")):
            continue
        checked += 1
        if not (REPO_ROOT / target).resolve().exists():
            errors.append(f"Broken README link: {target}")
    return checked


def check_readme_and_assets(readme_path: pathlib.Path, assets_dir: pathlib.Path, shots: Sequence[str], errors: List[str]) -> int:
    """Validate README exists, curated screenshots exist, and local markdown links resolve."""
    if not readme_path.is_file() or readme_path.stat().st_size < 1000:
        errors.append("README.md missing or too short")
        return 0
    errors.extend(f"Missing or empty curated screenshot: {assets_dir / n}" for n in shots if not (assets_dir / n).is_file() or (assets_dir / n).stat().st_size < 1024)
    return _missing_readme_links(readme_path.read_text(encoding="utf-8"), errors)


def _ci_has_on_and_jobs(parsed: object) -> bool:
    return isinstance(parsed, dict) and (True in parsed or "on" in parsed) and "jobs" in parsed


def check_ci_workflow(ci_path: pathlib.Path, expected_script: str, errors: List[str]) -> None:
    """Validate GitHub Actions CI YAML structure and expected gate invocation."""
    if not ci_path.is_file():
        errors.append(f"Missing CI workflow: {ci_path}")
        return
    raw = ci_path.read_text(encoding="utf-8")
    try:
        parsed = yaml.safe_load(raw)
    except yaml.YAMLError as exc:
        errors.append(f"Invalid YAML in {ci_path}: {exc}")
        return
    if not _ci_has_on_and_jobs(parsed):
        errors.append("CI workflow missing required top-level 'on' or 'jobs' keys")
    if expected_script not in raw:
        errors.append(f"CI workflow does not invoke {expected_script}")


def check_screenshots(shot_dir: pathlib.Path, names: Sequence[str], errors: List[str]) -> List[str]:
    """Verify every required Playwright screenshot exists and is non-empty."""
    ok: List[str] = []
    for name in names:
        p = shot_dir / name
        if not p.is_file() or p.stat().st_size < 1024:
            errors.append(f"Missing or empty screenshot: {p}")
        else:
            ok.append(name)
    return ok
