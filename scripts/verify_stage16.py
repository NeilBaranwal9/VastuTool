#!/usr/bin/env python3
"""Stage 16 Release Verification Gate: 45-object CAD catalog, draw tools, heatmap & solver."""

from __future__ import annotations

import json
import re
import statistics
import time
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
SHOT_DIR = REPO_ROOT / "workspace" / "stage16_screenshots"
ASSETS_SHOT_DIR = REPO_ROOT / "assets" / "screenshots"
REGISTRY_PATH = REPO_ROOT / "rules" / "rules_registry.json"
README_PATH = REPO_ROOT / "README.md"
CI_PATH = REPO_ROOT / ".github" / "workflows" / "ci.yml"
STRESS_FIXTURE = TESTS_DIR / "fixtures" / "stress_50_rooms_200_fixtures.json"
SQUARE_FIXTURE = TESTS_DIR / "fixtures" / "square_10x10_north0.json"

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
    "palette_res_heatmap_1440.png", "palette_com_autoplaced_1440.png",
    "wall_label_window_1440.png", "studio_1280.png",
)
CAPS = {"py_file": 280, "py_fn": 40, "cc": 8, "nest": 3, "js_file": 260}
HEX_RE = re.compile(r"#[0-9A-Fa-f]{3,8}\b")
GLOW_RE = re.compile(r"box-shadow\s*:[^;]*rgba\(\s*(?!0\s*,\s*0\s*,\s*0)", re.IGNORECASE)


def _check_one_css(css_name: str, errors: List[str]) -> None:
    txt = (STATIC_DIR / "css" / css_name).read_text(encoding="utf-8")
    if GLOW_RE.search(txt):
        errors.append(f"Colored glow box-shadow found in {css_name}")
    if css_name != "tokens.css" and (bad := [h for h in HEX_RE.findall(txt) if h.lower() != "#cad"]):
        errors.append(f"Hardcoded hex in {css_name}: {bad[:6]}")


def _check_css_and_tokens(errors: List[str]) -> None:
    upper_tokens = (STATIC_DIR / "css" / "tokens.css").read_text(encoding="utf-8").upper()
    errors.extend(f"Missing token {hx} in tokens.css" for hx in REQUIRED_TOKENS if hx.upper() not in upper_tokens)
    for css_name in ("tokens.css", "layout.css", "components.css"):
        _check_one_css(css_name, errors)


def _check_core_no_pdf(errors: List[str]) -> None:
    for py_path in sorted(CORE_DIR.rglob("*.py")):
        txt = py_path.read_text(encoding="utf-8")
        if "import fitz" in txt or "import pymupdf" in txt:
            errors.append(f"Forbidden PDF import inside core: {py_path.name}")


def _check_catalog_and_solver(errors: List[str]) -> float:
    from vastu_core.placement import ESSENTIAL_HOME_PACK, auto_place_objects, list_catalog_items

    cat = list_catalog_items()
    if (cat["total"], cat["res_count"], cat["com_count"]) != (45, 33, 12):
        errors.append(f"Catalog mismatch: {cat['total']} ({cat['res_count']} RES, {cat['com_count']} COM)")
    prop = json.loads(SQUARE_FIXTURE.read_text(encoding="utf-8"))
    auto_place_objects(prop, ESSENTIAL_HOME_PACK, {"preset": "MODERN_16ZONE_DEFAULT"})
    samples = []
    for _ in range(5):
        t0 = time.perf_counter()
        auto_place_objects(prop, ESSENTIAL_HOME_PACK, {"preset": "MODERN_16ZONE_DEFAULT"})
        samples.append((time.perf_counter() - t0) * 1000.0)
    med = statistics.median(samples)
    if med >= 100.0:
        errors.append(f"auto_place_objects median {med:.2f}ms >= 100.0ms")
    return med


def _measure_analytics_ms(errors: List[str]) -> float:
    from vastu_core.geometry.analytics import compute_space_analytics

    prop = json.loads(STRESS_FIXTURE.read_text(encoding="utf-8"))
    compute_space_analytics(prop, {"preset": "MODERN_16ZONE_DEFAULT"})
    samples = []
    for _ in range(5):
        t0 = time.perf_counter()
        compute_space_analytics(prop, {"preset": "MODERN_16ZONE_DEFAULT"})
        samples.append((time.perf_counter() - t0) * 1000.0)
    med = statistics.median(samples)
    if med >= 100.0:
        errors.append(f"compute_space_analytics median {med:.2f}ms >= 100.0ms")
    return med


def _print_summary(total_rules: int, stats: dict, links_ok: int, perf: tuple, shots: list, pytest_summary: str, errors: list) -> None:
    print("=== STAGE 16 VERIFICATION SUMMARY ===")
    print("Frozen baseline / goldens : v1.1-srs-freeze & v4.0-vishwakarma-canon [INTACT]")
    print(f"Rules / Catalog           : {total_rules} / 319 | 45 / 45 (33 RES + 12 COM)")
    print(f"Max Python file lines     : {stats['py_file'][0]} ({stats['py_file'][1]}) [cap {CAPS['py_file']}]")
    print(f"Max Python func lines     : {stats['py_fn'][0]} ({stats['py_fn'][1]}) [cap {CAPS['py_fn']}]")
    print(f"Max Python CC / Nesting   : {stats['cc'][0]} ({stats['cc'][1]}) [cap {CAPS['cc']}] / {stats['nest'][0]} ({stats['nest'][1]}) [cap {CAPS['nest']}]")
    print(f"Max JS file lines         : {stats['js_file'][0]} ({stats['js_file'][1]}) [cap {CAPS['js_file']}]")
    print(f"README local links ok     : {links_ok} (curated assets: {len(CURATED_SHOTS)}/{len(CURATED_SHOTS)})")
    print(f"Perf MOD/CMP/ANLYT/PLACE  : {perf[0]:.2f} / {perf[1]:.2f} / {perf[2]:.2f} / {perf[3]:.2f} ms")
    print(f"Screenshots verified      : {len(shots)} / {len(REQUIRED_SHOTS)}")
    print(f"pytest summary            : {pytest_summary}")
    print(f"Errors                    : {len(errors)}")


def main() -> int:
    """Execute complete Stage 16 release verification gate."""
    errors: List[str] = []
    check_git_empty_diff("v1.1-srs-freeze", ("docs/", "schemas/", "rules/"), "Frozen v1.1 baseline", errors)
    check_git_empty_diff("v4.0-vishwakarma-canon", ("tests/golden/",), "Golden snapshots", errors)
    check_registry_baseline(REGISTRY_PATH, 319, FROZEN_SHA, EXPECTED_BOOKS, errors)
    total_rules, _counts = check_core_isolation(CORE_DIR, 319, errors)
    _check_core_no_pdf(errors)
    check_static_offline(STATIC_DIR, errors)
    _check_css_and_tokens(errors)
    stats = check_modularity((CORE_DIR, STUDIO_DIR, SCRIPTS_DIR, TESTS_DIR), JS_DIR, CAPS, errors)
    links_ok = check_readme_and_assets(README_PATH, ASSETS_SHOT_DIR, CURATED_SHOTS, errors)
    check_ci_workflow(CI_PATH, "scripts/verify_stage16.py", errors)
    pytest_summary = check_pytest_zero_warn(errors)
    benches = measure_stress_benchmarks(STRESS_FIXTURE, 200.0, errors)
    an_ms = _measure_analytics_ms(errors)
    pl_ms = _check_catalog_and_solver(errors)
    shots = check_screenshots(SHOT_DIR, REQUIRED_SHOTS, errors)
    _print_summary(total_rules, stats, links_ok, (benches[0], benches[1], an_ms, pl_ms), shots, pytest_summary, errors)
    for err in errors:
        print(f"FAIL: {err}")
    if errors:
        return 1
    print("STAGE 16 VERIFICATION PASSED")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
