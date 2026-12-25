"""Shared corpus, handbook, SRS, and schema checks for scripts/verify_stage1..6 and 12a."""

from __future__ import annotations

import collections
import importlib.util
import json
import pathlib
import re
from typing import Dict, List, Set, Tuple

from _verify_common import (
    REPO_ROOT,
    check_banned,
    collect_descriptions,
    collect_schema_leaves,
    extract_yaml_fences,
    norm_ws,
)
import yaml
from jsonschema import Draft202012Validator

DOCS = REPO_ROOT / "docs"
SCHEMAS = REPO_ROOT / "schemas"
HANDBOOK_PATH = DOCS / "VASTU_RULES_HANDBOOK.md"
SRS_PATH = DOCS / "SRS.md"
STATE_PATH = DOCS / "STATE.md"
RULES_PATH = REPO_ROOT / "rules" / "rules_registry.json"
CONFLICTS_PATH = DOCS / "CONFLICTS_LOG.md"
OQ_PATH = DOCS / "OPEN_QUESTIONS.md"
ADR_PATH = DOCS / "ADR.md"

PAGE_DIRS = {f"BK-0{i}": REPO_ROOT / "workspace" / f"bk0{i}_pages" for i in range(1, 7)}


def _load_page_norm(cache: Dict[Tuple[str, int], str], bk_key: str, pg: int) -> str:
    key = (bk_key, pg)
    if key not in cache:
        pfile = PAGE_DIRS[bk_key] / f"page_{pg:03d}.txt"
        cache[key] = norm_ws(pfile.read_text(encoding="utf-8")) if pfile.is_file() else ""
    return cache[key]


def load_handbook_rules(errors: List[str]) -> Tuple[List[dict], int, Dict[str, int]]:
    """Parse every ```yaml block in VASTU_RULES_HANDBOOK.md and flag duplicate/mixed fences."""
    fences = extract_yaml_fences(HANDBOOK_PATH.read_text(encoding="utf-8"))
    all_rules: List[dict] = []
    seen_ids: Set[str] = set()
    by_book: Dict[str, int] = collections.Counter()
    for f_idx, (line_no, body) in enumerate(fences, 1):
        try:
            parsed = yaml.safe_load(body)
        except yaml.YAMLError as exc:
            errors.append(f"Invalid YAML in fence #{f_idx} (line {line_no}): {exc}")
            continue
        if not isinstance(parsed, list):
            errors.append(f"YAML fence #{f_idx} (line {line_no}) is not a list")
            continue
        fence_books: Set[str] = set()
        for item in parsed:
            rid = str(item.get("rule_id", ""))
            if rid in seen_ids:
                errors.append(f"Duplicate rule_id: {rid}")
            seen_ids.add(rid)
            prefix = rid.split("-")[1]
            fence_books.add(prefix)
            by_book[prefix] += 1
            all_rules.append(item)
        if len(fence_books) != 1:
            errors.append(f"Mixed-book YAML fence #{f_idx} (line {line_no}): {sorted(fence_books)}")
    return all_rules, len(fences), dict(sorted(by_book.items()))


def _rule_scan_text(rule: dict) -> str:
    recs = rule.get("recommendations", {})
    return " ".join([
        str(rule.get("condition_expression", "")),
        str(rule.get("evaluation", {}).get("effect_summary", "")),
        " ".join(str(x) for x in recs.get("allowed_values", [])),
        " ".join(str(x) for x in recs.get("forbidden_values", [])),
        " ".join(str(x) for x in recs.get("remedies", [])),
    ])


def verify_rule_quotes_and_banned(all_rules: List[dict], banned_books: Set[str], errors: List[str]) -> None:
    """Verify verbatim quotes exist on page +/- 1 across workspace/bk0*_pages."""
    cache: Dict[Tuple[str, int], str] = {}
    for rule in all_rules:
        rid, pg = str(rule["rule_id"]), int(rule["source_page"])
        bk_code = rid.split("-")[1]
        bk_key = f"BK-{bk_code[2:]}"
        quote = norm_ws(str(rule.get("verbatim_quote", "")))
        if not quote or not any(quote in _load_page_norm(cache, bk_key, adj) for adj in (pg, pg - 1, pg + 1)):
            errors.append(f"Verbatim quote mismatch for {rid} ({bk_key} p.{pg})")
        if bk_code in banned_books:
            check_banned(_rule_scan_text(rule), rid, errors)


def verify_state_pending_empty(errors: List[str]) -> str:
    st_txt = STATE_PATH.read_text(encoding="utf-8")
    pending = [ln for ln in st_txt.splitlines() if ln.startswith("|") and "| PENDING |" in ln]
    if pending:
        errors.append(f"STATE.md has {len(pending)} PENDING rows (first: {pending[0]})")
    return st_txt


def _section_max_page(text: str) -> int:
    nums = [int(n) for ln in text.splitlines() if ln.startswith("|") for n in re.findall(r"p\.(\d{3,4})", ln)]
    return max(nums, default=0)


def verify_state_max_pages(expected_pages: Dict[str, int], errors: List[str]) -> Dict[str, int]:
    st_txt = verify_state_pending_empty(errors)
    sections: Dict[str, str] = {}
    cur = "BK-01"
    markers = {"## Stage 2": "BK-02", "## Stage 3": "BK-03", "## Stage 4": "BK-04", "## Stage 5": "BK-05", "## Stage 12A": "BK-06"}
    for line in st_txt.splitlines():
        cur = next((lbl for pfx, lbl in markers.items() if line.startswith(pfx)), cur)
        sections[cur] = sections.get(cur, "") + line + "\n"
    found_max = {bk: _section_max_page(sections.get(bk, "")) for bk in expected_pages}
    errors.extend(f"STATE.md {bk} max page {found_max[bk]} != expected {exp_p}" for bk, exp_p in expected_pages.items() if found_max[bk] != exp_p)
    return found_max


def verify_stage_corpus(
    stage_label: str,
    expected_books: Dict[str, int],
    expected_pages: Dict[str, int],
    check_bk_banned: Set[str],
    require_registry: bool = False,
) -> int:
    """Run standardized cumulative corpus checks for historical Stage 1..6 and 12A gates."""
    errors: List[str] = []
    max_pages = verify_state_max_pages(expected_pages, errors)
    all_rules, fence_count, by_book = load_handbook_rules(errors)
    for bk, exp_c in expected_books.items():
        if by_book.get(bk, 0) != exp_c:
            errors.append(f"Book {bk} count {by_book.get(bk, 0)} != expected {exp_c}")
    verify_rule_quotes_and_banned(all_rules, check_bk_banned, errors)
    srs_txt = SRS_PATH.read_text(encoding="utf-8")
    for rule in all_rules:
        rid = str(rule["rule_id"])
        if rid not in srs_txt:
            errors.append(f"Rule not traced in SRS.md: {rid}")
    if require_registry:
        verify_schemas_and_registry(all_rules, errors)
    print(f"=== {stage_label} VERIFICATION SUMMARY ===")
    print(f"Pages verified          : {max_pages}")
    print(f"YAML fences / Rules     : {fence_count} fences, {len(all_rules)} rules {by_book}")
    print(f"Errors                  : {len(errors)}")
    for err in errors:
        print(f"FAIL: {err}")
    if errors:
        return 1
    print(f"{stage_label} VERIFICATION PASSED")
    return 0


def _check_alias_map(all_rules: List[dict], schemas: Dict[str, dict], errors: List[str]) -> None:
    df = json.loads((SCHEMAS / "derived_fields.json").read_text(encoding="utf-8"))
    am = json.loads((SCHEMAS / "field_alias_map.json").read_text(encoding="utf-8"))
    leaf_map = {
        "property_input": collect_schema_leaves(schemas["property_input"]),
        "engine_config": collect_schema_leaves(schemas["engine_config"]),
        "derived_fields": set(df.keys()),
    }
    raw_inputs = {str(inp) for r in all_rules for inp in r.get("raw_inputs_required", r.get("inputs_required", []))}
    if set(am.keys()) != raw_inputs:
        errors.append(f"field_alias_map parity mismatch: {len(am)} vs {len(raw_inputs)}")
    for key, entry in am.items():
        bucket = leaf_map.get(entry.get("target_schema", ""))
        if bucket is None or entry.get("canonical_path") not in bucket:
            errors.append(f"Unresolved alias {key} -> {entry}")


def verify_schemas_and_registry(all_rules: List[dict], errors: List[str]) -> str:
    """Validate Draft 2020-12 schemas, alias map parity, and byte-identical registry compilation."""
    schemas = {
        name: json.loads((SCHEMAS / f"{name}.schema.json").read_text(encoding="utf-8"))
        for name in ("property_input", "engine_config", "audit_report")
    }
    for name, sch in schemas.items():
        Draft202012Validator.check_schema(sch)
        for loc, desc in collect_descriptions(sch):
            check_banned(desc, f"{name}.schema:{loc}", errors)
    _check_alias_map(all_rules, schemas, errors)
    spec = importlib.util.spec_from_file_location("compile_rules", REPO_ROOT / "scripts" / "compile_rules.py")
    if not spec or not spec.loader:
        errors.append("Unable to load compile_rules.py")
        return ""
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    fresh = mod.compile_registry()
    if (json.dumps(fresh, indent=2, sort_keys=True, ensure_ascii=False) + "\n") != RULES_PATH.read_text(encoding="utf-8"):
        errors.append("rules/rules_registry.json does not match fresh compile_rules.py output")
    return str(fresh["content_sha256"])


def verify_active_blockers_zero(errors: List[str]) -> None:
    for line in OQ_PATH.read_text(encoding="utf-8").splitlines():
        if line.startswith("| `OQ-") and "| `BLOCKER` |" in line:
            if not any(tok in line for tok in ("RESOLVED_BY_ADR", "RESOLVED by", "ANSWERED_IN_BK")):
                errors.append(f"Active BLOCKER: {line[:100]}")


def verify_stage_release(
    stage_label: str,
    frozen_tag: str,
    frozen_sha: str,
    expected_total: int,
    per_book: Dict[str, int] | None,
    ci_script: str | None,
    shots: Tuple[str, ...],
    curated_shots: Tuple[str, ...] = (),
    caps: Dict[str, int] | None = None,
) -> int:
    """Shared release-gate runner used by verify_stage7..12b.py."""
    from _verify_common import (
        check_ci_workflow, check_core_isolation, check_git_empty_diff, check_modularity,
        check_pytest_zero_warn, check_readme_and_assets, check_registry_baseline,
        check_screenshots, check_static_offline, measure_stress_benchmarks,
    )

    errors: List[str] = []
    check_git_empty_diff(frozen_tag, ("docs/", "schemas/", "rules/"), "Frozen baseline", errors)
    check_registry_baseline(RULES_PATH, expected_total, frozen_sha, per_book, errors)
    total_rules, counts = check_core_isolation(REPO_ROOT / "src" / "vastu_core", expected_total, errors)
    check_static_offline(REPO_ROOT / "src" / "vastu_studio" / "static", errors)
    stats = check_modularity((REPO_ROOT / "src" / "vastu_core", REPO_ROOT / "src" / "vastu_studio"), REPO_ROOT / "src" / "vastu_studio" / "static" / "js", caps or {"py_file": 380, "py_fn": 60, "js_file": 400}, errors)
    if curated_shots:
        check_readme_and_assets(REPO_ROOT / "README.md", REPO_ROOT / "assets" / "screenshots", curated_shots, errors)
    if ci_script:
        check_ci_workflow(REPO_ROOT / ".github" / "workflows" / "ci.yml", ci_script, errors)
    pytest_summary = check_pytest_zero_warn(errors)
    bench_m, bench_c = measure_stress_benchmarks(REPO_ROOT / "tests" / "fixtures" / "stress_50_rooms_200_fixtures.json", 200.0, errors)
    if shots:
        check_screenshots(REPO_ROOT / "workspace" / "stage10_screenshots", shots, errors)
    print(f"=== {stage_label} VERIFICATION SUMMARY ===")
    print(f"Rules: {total_rules}/{expected_total} {counts} | Py: {stats['py_file'][0]}L/{stats['py_fn'][0]}L | JS: {stats['js_file'][0]}L | Perf: {bench_m:.2f}/{bench_c:.2f}ms")
    print(f"pytest: {pytest_summary} | Errors: {len(errors)}")
    for err in errors:
        print(f"FAIL: {err}")
    if not errors:
        print(f"{stage_label} VERIFICATION PASSED")
    return 1 if errors else 0
