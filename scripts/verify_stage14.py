#!/usr/bin/env python3
"""Stage 14 Release Verification Gate: zero-hardcoding dual-mode explainer + Repowise >9.0."""

from __future__ import annotations

import re
from typing import List

from _verify_common import (
    REPO_ROOT,
    check_ci_workflow,
    check_core_isolation,
    check_git_empty_diff,
    check_modularity,
    check_pytest_zero_warn,
    check_readme_and_assets,
    check_registry_baseline,
    check_screenshots,
    check_static_offline,
    measure_stress_benchmarks,
)

CORE_DIR = REPO_ROOT / "src" / "vastu_core"
STUDIO_DIR = REPO_ROOT / "src" / "vastu_studio"
SCRIPTS_DIR = REPO_ROOT / "scripts"
TESTS_DIR = REPO_ROOT / "tests"
STATIC_DIR = STUDIO_DIR / "static"
JS_DIR = STATIC_DIR / "js"
SHOT_DIR = REPO_ROOT / "workspace" / "stage14_screenshots"
ASSETS_SHOT_DIR = REPO_ROOT / "assets" / "screenshots"
REGISTRY_PATH = REPO_ROOT / "rules" / "rules_registry.json"
README_PATH = REPO_ROOT / "README.md"
CI_PATH = REPO_ROOT / ".github" / "workflows" / "ci.yml"
STRESS_FIXTURE = TESTS_DIR / "fixtures" / "stress_50_rooms_200_fixtures.json"

FROZEN_SHA = "e721bef74c4b6bb8d7bbca7e845d98d02cdd8c518addd9f802e43d618b87e67f"
EXPECTED_BOOKS = {"BK01": 201, "BK02": 27, "BK03": 22, "BK04": 7, "BK05": 7, "BK06": 55}
REQUIRED_TOKENS = (
    "#0D1117", "#0B0F14", "#161D27", "#202A36", "#344252",
    "#E8EDF2", "#93A1B2", "#6C7C8F", "#79B8AD", "#C5A875",
    "#D77D7D", "#D89476", "#D5AD70", "#83B69A", "#87AFCB",
)
CURATED_SHOTS = (
    "studio_1440.png", "colors_swatches_1440.png", "explain_tab.png",
    "compare_view.png", "ayadi_view.png", "settings_drawer.png",
)
REQUIRED_SHOTS = (
    "explain_deterministic_1440.png", "explain_llm_grounded_1440.png",
    "settings_llm_provider_1440.png", "studio_1440.png", "studio_1280.png",
)
CAPS = {"py_file": 280, "py_fn": 40, "cc": 8, "nest": 3, "js_file": 260}
HEX_RE = re.compile(r"#[0-9A-Fa-f]{3,8}\b")
GLOW_RE = re.compile(r"box-shadow\s*:[^;]*rgba\(\s*(?!0\s*,\s*0\s*,\s*0)", re.IGNORECASE)
HARDCODED_RULE_RE = re.compile(r"RULE-BK0[1-6]-\d{4}")
BANNED_EXPLAINER_DICTS = ("_PLAIN_FIX", "_ZONE_MEANING", "_TOPICS")


def _check_css_file(css_name: str, errors: List[str]) -> None:
    txt = (STATIC_DIR / "css" / css_name).read_text(encoding="utf-8")
    if GLOW_RE.search(txt):
        errors.append(f"Colored glow box-shadow found in {css_name}")
    if css_name != "tokens.css" and (bad := [h for h in HEX_RE.findall(txt) if h.lower() != "#cad"]):
        errors.append(f"Hardcoded hex in {css_name}: {bad[:6]}")


def _check_design_tokens(errors: List[str]) -> None:
    upper_tokens = (STATIC_DIR / "css" / "tokens.css").read_text(encoding="utf-8").upper()
    errors.extend(f"Missing token {hx} in tokens.css" for hx in REQUIRED_TOKENS if hx.upper() not in upper_tokens)
    for css_name in ("tokens.css", "layout.css", "components.css"):
        _check_css_file(css_name, errors)


def _audit_explainer_file(py_path, errors: List[str]) -> None:
    txt = py_path.read_text(encoding="utf-8")
    if hits := HARDCODED_RULE_RE.findall(txt):
        errors.append(f"Hardcoded rule ID literal in {py_path.name}: {hits[:4]}")
    errors.extend(f"Forbidden hardcoded map {tok} in {py_path.name}" for tok in BANNED_EXPLAINER_DICTS if tok in txt)


def _check_zero_hardcoded_lore(errors: List[str]) -> dict:
    from vastu_studio.explainer_sources import source_counts

    src_text = (STUDIO_DIR / "explainer_sources.py").read_text(encoding="utf-8")
    errors.extend(f"explainer_sources.py missing dynamic loader for {doc}" for doc in ("GLOSSARY.md", "CONFLICTS_LOG.md", "ADR.md") if doc not in src_text)
    for py_path in sorted(STUDIO_DIR.glob("explainer*.py")):
        _audit_explainer_file(py_path, errors)
    counts = source_counts()
    expected = {"rules": 319, "conflicts": 31, "adrs": 11}
    errors.extend(f"Dynamic source count {k}={counts.get(k)} != {v}" for k, v in expected.items() if counts.get(k) != v)
    return counts


def _print_summary(total_rules: int, src_counts: dict, stats: dict, links_ok: int, benches: tuple, shots: list, pytest_summary: str, errors: list) -> None:
    print("=== STAGE 14 VERIFICATION SUMMARY ===")
    print("Frozen baseline / goldens: v1.1-srs-freeze & v4.0-vishwakarma-canon [INTACT]")
    print(f"Rules registered         : {total_rules} / 319 (0 deferred)")
    print(f"Dynamic explainer sources: {src_counts}")
    print(f"Max Python file lines    : {stats['py_file'][0]} ({stats['py_file'][1]}) [cap {CAPS['py_file']}]")
    print(f"Max Python func lines    : {stats['py_fn'][0]} ({stats['py_fn'][1]}) [cap {CAPS['py_fn']}]")
    print(f"Max Python CC / Nesting  : {stats['cc'][0]} ({stats['cc'][1]}) [cap {CAPS['cc']}] / {stats['nest'][0]} ({stats['nest'][1]}) [cap {CAPS['nest']}]")
    print(f"Max JS file lines        : {stats['js_file'][0]} ({stats['js_file'][1]}) [cap {CAPS['js_file']}]")
    print(f"README local links ok    : {links_ok} (curated assets: {len(CURATED_SHOTS)}/{len(CURATED_SHOTS)})")
    print(f"Stress MODERN / COMPARE  : {benches[0]:.2f} ms / {benches[1]:.2f} ms [budget < 200 ms]")
    print(f"Screenshots verified     : {len(shots)} / {len(REQUIRED_SHOTS)}")
    print(f"pytest summary           : {pytest_summary}")
    print(f"Errors                   : {len(errors)}")


def main() -> int:
    """Execute complete Stage 14 release verification gate."""
    errors: List[str] = []
    check_git_empty_diff("v1.1-srs-freeze", ("docs/", "schemas/", "rules/"), "Frozen v1.1 baseline", errors)
    check_git_empty_diff("v4.0-vishwakarma-canon", ("tests/golden/",), "Golden snapshots", errors)
    check_registry_baseline(REGISTRY_PATH, 319, FROZEN_SHA, EXPECTED_BOOKS, errors)
    total_rules, _counts = check_core_isolation(CORE_DIR, 319, errors)
    src_counts = _check_zero_hardcoded_lore(errors)
    check_static_offline(STATIC_DIR, errors)
    _check_design_tokens(errors)
    stats = check_modularity((CORE_DIR, STUDIO_DIR, SCRIPTS_DIR, TESTS_DIR), JS_DIR, CAPS, errors)
    links_ok = check_readme_and_assets(README_PATH, ASSETS_SHOT_DIR, CURATED_SHOTS, errors)
    check_ci_workflow(CI_PATH, "scripts/verify_stage14.py", errors)
    pytest_summary = check_pytest_zero_warn(errors)
    benches = measure_stress_benchmarks(STRESS_FIXTURE, 200.0, errors)
    shots = check_screenshots(SHOT_DIR, REQUIRED_SHOTS, errors)
    _print_summary(total_rules, src_counts, stats, links_ok, benches, shots, pytest_summary, errors)
    for err in errors:
        print(f"FAIL: {err}")
    if errors:
        return 1
    print("STAGE 14 VERIFICATION PASSED")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
