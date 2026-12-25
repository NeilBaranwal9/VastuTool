"""Stage 8 End-to-End Verification Gate (Milestone 2: 264/264 Deterministic Engine)."""

from __future__ import annotations

import ast
import hashlib
import json
import pathlib
import statistics
import subprocess
import sys
import time
from typing import List, Tuple

REPO_ROOT = pathlib.Path(__file__).resolve().parents[1]
SRC_DIR = REPO_ROOT / "src" / "vastu_core"
WORKSPACE = REPO_ROOT / "workspace"
REGISTRY_PATH = REPO_ROOT / "rules" / "rules_registry.json"
FROZEN_SHA256 = "fe7ed992b2a02173cd3b02d5585f779bc4fc1376acd5f681ab162b72a5be6ea1"
FORBIDDEN_IMPORTS = {"urllib", "requests", "httpx", "aiohttp", "socket"}
MAX_FILE_LINES = 380
MAX_FUNC_LINES = 75


def _sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _check_frozen_baseline(errors: List[str]) -> None:
    diff = subprocess.run(
        ["git", "diff", "v1.0-srs-freeze", "--", "docs/", "schemas/", "rules/"],
        cwd=REPO_ROOT, capture_output=True, text=True, check=False,
    )
    if diff.returncode != 0 or diff.stdout.strip():
        errors.append(f"Frozen baseline mutated vs v1.0-srs-freeze:\n{diff.stdout[:500]}")

    reg = json.loads(REGISTRY_PATH.read_text(encoding="utf-8"))
    if reg.get("total_rules") != 264 or len(reg.get("rules", [])) != 264:
        errors.append(f"Expected 264 rules in rules_registry.json, got {reg.get('total_rules')}")
    if reg.get("content_sha256") != FROZEN_SHA256:
        errors.append(f"rules_registry.json SHA-256 drift: {reg.get('content_sha256')}")
    for schema_name in ("property_input.schema.json", "engine_config.schema.json", "audit_report.schema.json"):
        json.loads((REPO_ROOT / "schemas" / schema_name).read_text(encoding="utf-8"))


def _check_rule_coverage(errors: List[str]) -> Tuple[int, dict]:
    from vastu_core.evaluators import ALL_RULE_HANDLERS
    from vastu_core.registry import load_registry

    reg = load_registry()
    expected = set(reg.rules_by_id.keys())
    actual = set(ALL_RULE_HANDLERS.keys())
    missing = sorted(expected - actual)
    unknown = sorted(actual - expected)
    if missing:
        errors.append(f"Missing rule handlers ({len(missing)}): {missing[:10]}")
    if unknown:
        errors.append(f"Unknown rule handlers ({len(unknown)}): {unknown[:10]}")
    per_book = {}
    for book in ("BK01", "BK02", "BK03", "BK04", "BK05"):
        per_book[book] = sum(1 for r in actual if f"-{book}-" in r)
    expected_books = {"BK01": 201, "BK02": 27, "BK03": 22, "BK04": 7, "BK05": 7}
    if per_book != expected_books:
        errors.append(f"Per-book rule count mismatch: got={per_book} expected={expected_books}")
    return len(actual), per_book


def _check_pytest(errors: List[str]) -> str:
    proc = subprocess.run([sys.executable, "-m", "pytest", "-v"], cwd=REPO_ROOT, capture_output=True, text=True, check=False)
    lines = [ln for ln in proc.stdout.splitlines() if ln.strip()]
    summary = lines[-1] if lines else "NO OUTPUT"
    if proc.returncode != 0:
        errors.append(f"pytest failed (exit={proc.returncode}):\n{proc.stdout[-1500:]}\n{proc.stderr[-500:]}")
    elif "skipped" in summary.lower():
        errors.append(f"pytest reported skipped tests: {summary}")
    return summary


def _check_cli_determinism(errors: List[str]) -> dict:
    from vastu_core.validation import validate_audit_report

    WORKSPACE.mkdir(parents=True, exist_ok=True)
    fix = REPO_ROOT / "tests" / "fixtures"
    cmds = {
        "audit_classical": [
            sys.executable, "-m", "vastu_core", "audit",
            "--input", str(fix / "classical_house_bk01.json"),
            "--preset", "CLASSICAL_NIRANJAN_BABU",
        ],
        "ayadi": [
            sys.executable, "-m", "vastu_core", "ayadi",
            "--length", "40", "--width", "27", "--unit", "HASTA",
            "--c-param", "HEIGHT", "--height", "8",
        ],
        "compare": [
            sys.executable, "-m", "vastu_core", "compare",
            "--input", str(fix / "square_10x10_north0.json"),
            "--presets", "MODERN_16ZONE_DEFAULT", "CLASSICAL_NIRANJAN_BABU",
        ],
        "what_if": [
            sys.executable, "-m", "vastu_core", "what-if",
            "--input", str(fix / "square_10x10_north0.json"),
            "--mutations", str(fix / "what_if_mutations_sample.json"),
            "--preset", "MODERN_16ZONE_DEFAULT",
        ],
    }
    hashes = {}
    for name, base_cmd in cmds.items():
        p1 = WORKSPACE / f"stage8_{name}_1.json"
        p2 = WORKSPACE / f"stage8_{name}_2.json"
        for out in (p1, p2):
            res = subprocess.run([*base_cmd, "--output", str(out)], cwd=REPO_ROOT, capture_output=True, text=True, check=False)
            if res.returncode != 0:
                errors.append(f"CLI {name} failed: {res.stderr}")
                return hashes
        h1, h2 = _sha256_bytes(p1.read_bytes()), _sha256_bytes(p2.read_bytes())
        if h1 != h2:
            errors.append(f"CLI determinism mismatch for {name}: {h1} != {h2}")
        hashes[name] = h1
        if name == "audit_classical":
            report = json.loads(p1.read_text(encoding="utf-8"))
            validate_audit_report(report)
            if "deferred_to_stage_8" in report.get("summary_metrics", {}):
                errors.append("deferred_to_stage_8 still present in classical audit report")
    return hashes


def _check_performance(errors: List[str]) -> Tuple[float, float]:
    from vastu_core.engine import run_audit

    prop = json.loads((REPO_ROOT / "tests" / "fixtures" / "stress_50_rooms_200_fixtures.json").read_text(encoding="utf-8"))
    medians = []
    for preset, override in (
        ("MODERN_16ZONE_DEFAULT", None),
        ("DUAL_GRID_COMPARE", {"tradition_profile": "MULTI_PROFILE_COMPARE"}),
    ):
        run_audit(prop, override, preset=preset)
        times = []
        for _ in range(5):
            t0 = time.perf_counter()
            run_audit(prop, override, preset=preset)
            times.append((time.perf_counter() - t0) * 1000.0)
        med = statistics.median(times)
        medians.append(med)
        if med >= 200.0:
            errors.append(f"Performance gate failed for {preset}: median={med:.2f} ms >= 200.0 ms")
    return medians[0], medians[1]


def _check_ast_code_health(errors: List[str]) -> Tuple[Tuple[int, str], Tuple[int, str]]:
    max_file = (0, "")
    max_func = (0, "")
    for py_path in sorted(SRC_DIR.rglob("*.py")):
        rel = str(py_path.relative_to(REPO_ROOT)).replace("\\", "/")
        text = py_path.read_text(encoding="utf-8")
        lines = text.splitlines()
        if len(lines) > max_file[0]:
            max_file = (len(lines), rel)
        if len(lines) > MAX_FILE_LINES:
            errors.append(f"File exceeds {MAX_FILE_LINES} lines: {rel} ({len(lines)})")
        for token in ("TODO", "TBD", "NotImplementedError"):
            if token in text:
                errors.append(f"Forbidden token '{token}' in {rel}")
        tree = ast.parse(text, filename=rel)
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    if alias.name.split(".")[0] in FORBIDDEN_IMPORTS:
                        errors.append(f"Forbidden import '{alias.name}' in {rel}")
            elif isinstance(node, ast.ImportFrom) and node.module:
                if node.module.split(".")[0] in FORBIDDEN_IMPORTS:
                    errors.append(f"Forbidden import '{node.module}' in {rel}")
            elif isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                flen = (node.end_lineno or node.lineno) - node.lineno + 1
                if flen > max_func[0]:
                    max_func = (flen, f"{rel}:{node.name}")
                if flen > MAX_FUNC_LINES:
                    errors.append(f"Function exceeds {MAX_FUNC_LINES} lines: {rel}:{node.name} ({flen})")
                if len(node.body) == 1 and isinstance(node.body[0], ast.Pass):
                    errors.append(f"Bare pass handler: {rel}:{node.name}")
    return max_file, max_func


def main() -> int:
    errors: List[str] = []
    _check_frozen_baseline(errors)
    total_rules, per_book = _check_rule_coverage(errors)
    pytest_summary = _check_pytest(errors)
    cli_hashes = _check_cli_determinism(errors)
    med_mod, med_cmp = _check_performance(errors)
    max_file, max_func = _check_ast_code_health(errors)

    print("=== STAGE 8 VERIFICATION SUMMARY ===")
    print(f"Rules registered        : {total_rules} / 264 {per_book}")
    for k, v in cli_hashes.items():
        print(f"CLI SHA-256 [{k:<15}]: {v}")
    print(f"Stress MODERN median    : {med_mod:.2f} ms (< 200.0 ms)")
    print(f"Stress COMPARE median   : {med_cmp:.2f} ms (< 200.0 ms)")
    print(f"Max file lines          : {max_file[0]} ({max_file[1]}) [cap {MAX_FILE_LINES}]")
    print(f"Max function lines      : {max_func[0]} ({max_func[1]}) [cap {MAX_FUNC_LINES}]")
    print(f"pytest summary          : {pytest_summary}")
    print(f"Errors                  : {len(errors)}")
    if errors:
        for err in errors:
            print(f"FAIL: {err}")
        return 1
    print("STAGE 8 VERIFICATION PASSED")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
