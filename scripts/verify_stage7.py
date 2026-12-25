#!/usr/bin/env python3
"""Stage 7 (Milestone 1) Cumulative Verification Gate.

Checks:
1. Frozen Baseline Integrity (264 rules, SHA-256 match, 3 JSON Schemas parse,
   empty `git diff v1.0-srs-freeze -- docs/ schemas/ rules/`)
2. 63/63 Modern Rule Registration Check (BK-02..BK-05 handlers match registry)
3. Full pytest -v Gate (exit code 0, 0 failed, 0 skipped)
4. End-to-End CLI & Determinism Check (two runs -> workspace/ -> valid AuditReport, identical SHA-256)
5. Performance Gate (stress_50_rooms_200_fixtures.json median < 200.0 ms over 5 runs)
6. Code-Health & Modularity AST Check (files <= 380 lines, functions <= 75 lines,
   no TODO/TBD/NotImplementedError/bare pass, no network imports)
"""

from __future__ import annotations

import ast
import hashlib
import json
import pathlib
import re
import statistics
import subprocess
import sys
import time
from typing import List

from vastu_core.engine import run_audit
from vastu_core.evaluators import MODERN_RULE_HANDLERS
from vastu_core.registry import load_registry
from vastu_core.validation import validate_audit_report

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC_DIR = ROOT / "src" / "vastu_core"
EXPECTED_SHA = "fe7ed992b2a02173cd3b02d5585f779bc4fc1376acd5f681ab162b72a5be6ea1"
FORBIDDEN_IMPORTS = {"urllib", "requests", "httpx", "aiohttp", "socket"}


def check_frozen_baseline(errors: List[str]) -> None:
    reg = load_registry()
    if reg.total_rules != 264:
        errors.append(f"[FROZEN_RULES] Expected 264 rules, got {reg.total_rules}")
    if reg.content_sha256 != EXPECTED_SHA:
        errors.append(f"[FROZEN_SHA] Expected {EXPECTED_SHA}, got {reg.content_sha256}")
    for fname in ("property_input.schema.json", "engine_config.schema.json", "audit_report.schema.json"):
        p = ROOT / "schemas" / fname
        try:
            json.loads(p.read_text(encoding="utf-8"))
        except Exception as exc:
            errors.append(f"[SCHEMA_PARSE] {fname}: {exc}")
    diff_proc = subprocess.run(
        ["git", "diff", "v1.0-srs-freeze", "--", "docs/", "schemas/", "rules/"],
        cwd=ROOT, capture_output=True, text=True, check=False,
    )
    if diff_proc.returncode != 0:
        errors.append(f"[GIT_DIFF] Failed: {diff_proc.stderr.strip()}")
    elif diff_proc.stdout.strip():
        errors.append("[FROZEN_MUTATED] Non-empty diff against v1.0-srs-freeze in docs/, schemas/, or rules/")


def check_rule_registration(errors: List[str]) -> int:
    reg = load_registry()
    expected = set(reg.modern_rule_ids())
    actual = set(MODERN_RULE_HANDLERS.keys())
    missing = sorted(expected - actual)
    unknown = sorted(actual - expected)
    if missing:
        errors.append(f"[MISSING_HANDLERS] {missing}")
    if unknown:
        errors.append(f"[UNKNOWN_HANDLERS] {unknown}")
    return len(actual & expected)


def check_pytest(errors: List[str]) -> str:
    proc = subprocess.run([sys.executable, "-m", "pytest", "-v"], cwd=ROOT, capture_output=True, text=True, check=False)
    lines = proc.stdout.strip().splitlines()
    summary = lines[-1] if lines else "(no output)"
    if proc.returncode != 0:
        errors.append(f"[PYTEST_FAIL] {summary}\n{proc.stdout}\n{proc.stderr}")
    elif re.search(r"\b\d+\s+skipped\b", summary):
        errors.append(f"[PYTEST_SKIPPED] Skipped tests detected: {summary}")
    return summary


def check_cli_determinism(errors: List[str]) -> str:
    fixture = ROOT / "tests" / "fixtures" / "square_10x10_north0.json"
    out1 = ROOT / "workspace" / "stage7_cli_run1.json"
    out2 = ROOT / "workspace" / "stage7_cli_run2.json"
    for out in (out1, out2):
        proc = subprocess.run(
            [sys.executable, "-m", "vastu_core", "audit", "--input", str(fixture), "--preset", "MODERN_16ZONE_DEFAULT", "--output", str(out)],
            cwd=ROOT, capture_output=True, text=True, check=False,
        )
        if proc.returncode != 0:
            errors.append(f"[CLI_FAIL] {proc.stderr.strip()}")
            return ""
    b1, b2 = out1.read_bytes(), out2.read_bytes()
    h1 = hashlib.sha256(b1).hexdigest()
    h2 = hashlib.sha256(b2).hexdigest()
    if h1 != h2:
        errors.append(f"[NON_DETERMINISTIC] {h1} != {h2}")
    validate_audit_report(json.loads(b1.decode("utf-8")))
    validate_audit_report(json.loads(b2.decode("utf-8")))
    return h1


def check_performance(errors: List[str]) -> float:
    payload = json.loads((ROOT / "tests" / "fixtures" / "stress_50_rooms_200_fixtures.json").read_text(encoding="utf-8"))
    run_audit(payload, preset="DUAL_GRID_COMPARE")
    samples: List[float] = []
    for _ in range(5):
        t0 = time.perf_counter()
        run_audit(payload, preset="DUAL_GRID_COMPARE")
        samples.append((time.perf_counter() - t0) * 1000.0)
    median_ms = statistics.median(samples)
    if median_ms >= 200.0:
        errors.append(f"[PERF_FAIL] Median {median_ms:.2f}ms >= 200.0ms ({[round(s, 2) for s in samples]})")
    return median_ms


def check_code_health(errors: List[str]) -> tuple[int, str, int, str]:
    max_file_lines = 0
    max_file_name = ""
    max_fn_lines = 0
    max_fn_name = ""
    for py_path in sorted(SRC_DIR.rglob("*.py")):
        rel = str(py_path.relative_to(ROOT)).replace("\\", "/")
        text = py_path.read_text(encoding="utf-8")
        line_count = len(text.splitlines())
        if line_count > max_file_lines:
            max_file_lines = line_count
            max_file_name = rel
        if line_count > 380:
            errors.append(f"[FILE_TOO_LONG] {rel}: {line_count} lines (> 380)")
        if re.search(r"\b(TODO|TBD)\b", text):
            errors.append(f"[BANNED_MARKER] {rel}: contains TODO or TBD")
        if "NotImplementedError" in text:
            errors.append(f"[NOT_IMPLEMENTED] {rel}: contains NotImplementedError")

        tree = ast.parse(text, filename=rel)
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    top = alias.name.split(".")[0]
                    if top in FORBIDDEN_IMPORTS:
                        errors.append(f"[FORBIDDEN_IMPORT] {rel}: import {alias.name}")
            elif isinstance(node, ast.ImportFrom) and node.module:
                top = node.module.split(".")[0]
                if top in FORBIDDEN_IMPORTS:
                    errors.append(f"[FORBIDDEN_IMPORT] {rel}: from {node.module}")
            elif isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                fn_len = (node.end_lineno or node.lineno) - node.lineno + 1
                if fn_len > max_fn_lines:
                    max_fn_lines = fn_len
                    max_fn_name = f"{rel}:{node.name}"
                if fn_len > 75:
                    errors.append(f"[FUNCTION_TOO_LONG] {rel}:{node.name}: {fn_len} lines (> 75)")
                if len(node.body) == 1 and isinstance(node.body[0], ast.Pass):
                    errors.append(f"[BARE_PASS_HANDLER] {rel}:{node.name}")
    return max_file_lines, max_file_name, max_fn_lines, max_fn_name


def main() -> int:
    errors: List[str] = []
    check_frozen_baseline(errors)
    reg_count = check_rule_registration(errors)
    cli_sha = check_cli_determinism(errors)
    perf_ms = check_performance(errors)
    max_fl, max_fn_file, max_fnl, max_fn_lbl = check_code_health(errors)
    pytest_summary = check_pytest(errors)

    print("=== STAGE 7 VERIFICATION SUMMARY ===")
    print(f"Modern rules registered : {reg_count} / 63")
    print(f"CLI determinism SHA-256 : {cli_sha}")
    print(f"Stress 50r/200f median  : {perf_ms:.2f} ms (< 200.0 ms)")
    print(f"Max file lines          : {max_fl} ({max_fn_file}) [cap 380]")
    print(f"Max function lines      : {max_fnl} ({max_fn_lbl}) [cap 75]")
    print(f"pytest summary          : {pytest_summary}")
    print(f"Errors                  : {len(errors)}")
    for e in errors:
        print(f"  FAIL: {e}")

    if errors:
        print("STAGE 7 VERIFICATION FAILED")
        return 1
    print("STAGE 7 VERIFICATION PASSED")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
