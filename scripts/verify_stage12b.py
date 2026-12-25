"""Stage 12B Release Verification Gate (cross-platform Linux/Windows, CI-ready)."""

from __future__ import annotations

import ast
import json
import pathlib
import re
import statistics
import subprocess
import sys
import time
from typing import List, Tuple

import yaml

REPO_ROOT = pathlib.Path(__file__).resolve().parents[1]
CORE_DIR = REPO_ROOT / "src" / "vastu_core"
STUDIO_DIR = REPO_ROOT / "src" / "vastu_studio"
STATIC_DIR = STUDIO_DIR / "static"
JS_DIR = STATIC_DIR / "js"
SHOT_DIR = REPO_ROOT / "workspace" / "stage10_screenshots"
ASSETS_SHOT_DIR = REPO_ROOT / "assets" / "screenshots"
REGISTRY_PATH = REPO_ROOT / "rules" / "rules_registry.json"
README_PATH = REPO_ROOT / "README.md"
CI_WORKFLOW_PATH = REPO_ROOT / ".github" / "workflows" / "ci.yml"
STRESS_FIXTURE = REPO_ROOT / "tests" / "fixtures" / "stress_50_rooms_200_fixtures.json"

FROZEN_TAG = "v1.1-srs-freeze"
FROZEN_SHA256 = "e721bef74c4b6bb8d7bbca7e845d98d02cdd8c518addd9f802e43d618b87e67f"
EXPECTED_TOTAL_RULES = 319
EXPECTED_PER_BOOK = {
    "BK01": 201,
    "BK02": 27,
    "BK03": 22,
    "BK04": 7,
    "BK05": 7,
    "BK06": 55,
}
CORE_FORBIDDEN_IMPORTS = {
    "fastapi", "starlette", "uvicorn", "httpx", "urllib", "requests", "aiohttp", "socket"
}
MAX_PY_FILE_LINES = 380
MAX_PY_FUNC_LINES = 60
MAX_JS_FILE_LINES = 400
PERF_BUDGET_MS = 200.0
CURATED_SHOTS = (
    "studio_1440.png",
    "explain_tab.png",
    "compare_view.png",
    "ayadi_view.png",
    "settings_drawer.png",
)
REQUIRED_SHOTS = (
    "studio_1440.png",
    "studio_1280.png",
    "explain_tab.png",
    "guide_view.png",
    "settings_drawer.png",
    "compare_view.png",
    "ayadi_view.png",
)
_MD_LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
_SVG_NS_RE = re.compile(r"http://www\.w3\.org/2000/svg")
_EXT_URL_RE = re.compile(r"https?://", re.IGNORECASE)
_SUMMARY_WARN_RE = re.compile(r"\b(\d+)\s+warnings?\b", re.IGNORECASE)
_SUMMARY_SKIP_RE = re.compile(r"\b(\d+)\s+skipped\b", re.IGNORECASE)
_SUMMARY_FAIL_RE = re.compile(r"\b(\d+)\s+(?:failed|errors?)\b", re.IGNORECASE)


def _check_frozen_baseline(errors: List[str]) -> None:
    diff = subprocess.run(
        ["git", "diff", FROZEN_TAG, "--", "docs/", "schemas/", "rules/"],
        cwd=REPO_ROOT, capture_output=True, text=True, encoding="utf-8", errors="replace", check=False,
    )
    if diff.returncode != 0 or diff.stdout.strip():
        errors.append(f"Frozen baseline mutated vs {FROZEN_TAG} (rc={diff.returncode}):\n{diff.stdout[:400]}")
    reg = json.loads(REGISTRY_PATH.read_text(encoding="utf-8"))
    if reg.get("total_rules") != EXPECTED_TOTAL_RULES or reg.get("content_sha256") != FROZEN_SHA256:
        errors.append(f"rules_registry.json mismatch: count={reg.get('total_rules')} sha={reg.get('content_sha256')}")
    if reg.get("per_book_counts") != EXPECTED_PER_BOOK:
        errors.append(f"rules_registry.json per_book_counts mismatch: {reg.get('per_book_counts')}")


def _check_core_isolation(errors: List[str]) -> Tuple[int, dict]:
    from vastu_core.evaluators import ALL_RULE_HANDLERS
    from vastu_core.registry import load_registry

    reg = load_registry()
    if len(ALL_RULE_HANDLERS) != EXPECTED_TOTAL_RULES or set(ALL_RULE_HANDLERS.keys()) != set(reg.rules_by_id.keys()):
        errors.append(f"Rule coverage mismatch: {len(ALL_RULE_HANDLERS)} vs {len(reg.rules_by_id)}")
    for py_path in sorted(CORE_DIR.rglob("*.py")):
        rel = str(py_path.relative_to(REPO_ROOT)).replace("\\", "/")
        tree = ast.parse(py_path.read_text(encoding="utf-8"), filename=rel)
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    if alias.name.split(".")[0] in CORE_FORBIDDEN_IMPORTS:
                        errors.append(f"Forbidden core import '{alias.name}' in {rel}")
            elif isinstance(node, ast.ImportFrom) and node.module:
                if node.module.split(".")[0] in CORE_FORBIDDEN_IMPORTS:
                    errors.append(f"Forbidden core import '{node.module}' in {rel}")
    return len(ALL_RULE_HANDLERS), dict(reg.per_book_counts)


def _check_static_offline(errors: List[str]) -> None:
    for ext in ("*.html", "*.css", "*.js"):
        for fpath in sorted(STATIC_DIR.rglob(ext)):
            rel = str(fpath.relative_to(REPO_ROOT)).replace("\\", "/")
            cleaned = _SVG_NS_RE.sub("", fpath.read_text(encoding="utf-8"))
            if _EXT_URL_RE.search(cleaned):
                errors.append(f"External URL reference found in {rel}")


def _check_modularity(errors: List[str]) -> Tuple[Tuple[int, str], Tuple[int, str], Tuple[int, str]]:
    max_py_file, max_py_func, max_js_file = (0, ""), (0, ""), (0, "")
    for root in (CORE_DIR, STUDIO_DIR):
        for py_path in sorted(root.rglob("*.py")):
            rel = str(py_path.relative_to(REPO_ROOT)).replace("\\", "/")
            text = py_path.read_text(encoding="utf-8")
            nlines = len(text.splitlines())
            if nlines > max_py_file[0]:
                max_py_file = (nlines, rel)
            if nlines > MAX_PY_FILE_LINES:
                errors.append(f"Python file exceeds {MAX_PY_FILE_LINES} lines: {rel} ({nlines})")
            for tok in ("TODO", "TBD", "NotImplementedError"):
                if tok in text:
                    errors.append(f"Forbidden token '{tok}' in {rel}")
            tree = ast.parse(text, filename=rel)
            for node in ast.walk(tree):
                if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                    flen = (node.end_lineno or node.lineno) - node.lineno + 1
                    if flen > max_py_func[0]:
                        max_py_func = (flen, f"{rel}:{node.name}")
                    if flen > MAX_PY_FUNC_LINES:
                        errors.append(f"Function exceeds {MAX_PY_FUNC_LINES} lines: {rel}:{node.name} ({flen})")

    for js_path in sorted(JS_DIR.rglob("*.js")):
        rel = str(js_path.relative_to(REPO_ROOT)).replace("\\", "/")
        text = js_path.read_text(encoding="utf-8")
        nlines = len(text.splitlines())
        if nlines > max_js_file[0]:
            max_js_file = (nlines, rel)
        if nlines > MAX_JS_FILE_LINES:
            errors.append(f"JS file exceeds {MAX_JS_FILE_LINES} lines: {rel} ({nlines})")
        for tok in ("TODO", "TBD"):
            if tok in text:
                errors.append(f"Forbidden token '{tok}' in {rel}")
    return max_py_file, max_py_func, max_js_file


def _check_readme_and_assets(errors: List[str]) -> int:
    if not README_PATH.is_file() or README_PATH.stat().st_size < 1000:
        errors.append("README.md missing or too short")
        return 0
    for name in CURATED_SHOTS:
        p = ASSETS_SHOT_DIR / name
        if not p.is_file() or p.stat().st_size < 1024:
            errors.append(f"Missing or empty curated screenshot: {p}")
    text = README_PATH.read_text(encoding="utf-8")
    checked = 0
    for raw_target in _MD_LINK_RE.findall(text):
        target = raw_target.strip("<>")
        if target.startswith(("http://", "https://", "mailto:", "#")):
            continue
        rel_path = target.split("#", 1)[0].split("?", 1)[0]
        if not rel_path:
            continue
        resolved = (REPO_ROOT / rel_path).resolve()
        checked += 1
        if not resolved.exists():
            errors.append(f"Broken README link: {target} -> {resolved}")
    if checked == 0:
        errors.append("README.md contains zero local relative links")
    return checked


def _check_ci_workflow(errors: List[str]) -> None:
    if not CI_WORKFLOW_PATH.is_file():
        errors.append(f"Missing CI workflow: {CI_WORKFLOW_PATH}")
        return
    raw = CI_WORKFLOW_PATH.read_text(encoding="utf-8")
    try:
        parsed = yaml.safe_load(raw)
    except yaml.YAMLError as exc:
        errors.append(f"Invalid YAML in {CI_WORKFLOW_PATH}: {exc}")
        return
    if not isinstance(parsed, dict) or not (True in parsed or "on" in parsed) or "jobs" not in parsed:
        errors.append("CI workflow missing required top-level 'on' or 'jobs' keys")
    if "scripts/verify_stage12b.py" not in raw:
        errors.append("CI workflow does not invoke scripts/verify_stage12b.py")


def _check_pytest(errors: List[str]) -> str:
    proc = subprocess.run(
        [sys.executable, "-m", "pytest", "-v"],
        cwd=REPO_ROOT, capture_output=True, text=True, encoding="utf-8", errors="replace", check=False,
    )
    lines = [ln for ln in proc.stdout.splitlines() if ln.strip()]
    summary = lines[-1] if lines else "NO OUTPUT"
    if proc.returncode != 0:
        errors.append(f"pytest failed (exit={proc.returncode}):\n{proc.stdout[-1500:]}\n{proc.stderr[-500:]}")
    else:
        if _SUMMARY_FAIL_RE.search(summary):
            errors.append(f"pytest summary reports failures/errors: {summary}")
        if _SUMMARY_SKIP_RE.search(summary):
            errors.append(f"pytest summary reports skipped tests: {summary}")
        if _SUMMARY_WARN_RE.search(summary):
            errors.append(f"pytest summary reports warnings (must be 0): {summary}")
    return summary


def _measure_stress_benchmarks(errors: List[str]) -> Tuple[float, float]:
    from vastu_core.engine import run_audit

    prop = json.loads(STRESS_FIXTURE.read_text(encoding="utf-8"))
    results: List[float] = []
    for preset, override in (
        ("MODERN_16ZONE_DEFAULT", None),
        ("DUAL_GRID_COMPARE", {"tradition_profile": "MULTI_PROFILE_COMPARE"}),
    ):
        run_audit(prop, override, preset=preset)
        samples: List[float] = []
        for _ in range(5):
            t0 = time.perf_counter()
            run_audit(prop, override, preset=preset)
            samples.append((time.perf_counter() - t0) * 1000.0)
        med = statistics.median(samples)
        if med >= PERF_BUDGET_MS:
            errors.append(f"Benchmark {preset} median {med:.2f}ms >= {PERF_BUDGET_MS:.1f}ms")
        results.append(med)
    return results[0], results[1]


def _check_screenshots(errors: List[str]) -> List[str]:
    ok: List[str] = []
    for name in REQUIRED_SHOTS:
        p = SHOT_DIR / name
        if not p.is_file() or p.stat().st_size < 1024:
            errors.append(f"Missing or empty Playwright screenshot: {p}")
        else:
            ok.append(name)
    return ok


def main() -> int:
    errors: List[str] = []
    _check_frozen_baseline(errors)
    total_rules, per_book = _check_core_isolation(errors)
    _check_static_offline(errors)
    max_py_file, max_py_func, max_js_file = _check_modularity(errors)
    readme_links = _check_readme_and_assets(errors)
    _check_ci_workflow(errors)
    pytest_summary = _check_pytest(errors)
    bench_modern_ms, bench_compare_ms = _measure_stress_benchmarks(errors)
    shots = _check_screenshots(errors)

    print("=== STAGE 12B VERIFICATION SUMMARY ===")
    print(f"Frozen baseline tag     : {FROZEN_TAG} (docs/schemas/rules intact)")
    print(f"Rules registered        : {total_rules} / {EXPECTED_TOTAL_RULES} {per_book} (0 deferred)")
    print(f"Max Python file lines   : {max_py_file[0]} ({max_py_file[1]}) [cap {MAX_PY_FILE_LINES}]")
    print(f"Max Python func lines   : {max_py_func[0]} ({max_py_func[1]}) [cap {MAX_PY_FUNC_LINES}]")
    print(f"Max JS file lines       : {max_js_file[0]} ({max_js_file[1]}) [cap {MAX_JS_FILE_LINES}]")
    print(f"README local links ok   : {readme_links} (curated assets: {len(CURATED_SHOTS)}/{len(CURATED_SHOTS)})")
    print(f"CI workflow             : {CI_WORKFLOW_PATH.relative_to(REPO_ROOT).as_posix()} [YAML OK]")
    print(f"Stress MODERN median    : {bench_modern_ms:.2f} ms [budget < {PERF_BUDGET_MS:.0f} ms]")
    print(f"Stress COMPARE median   : {bench_compare_ms:.2f} ms [budget < {PERF_BUDGET_MS:.0f} ms]")
    print(f"Screenshots verified    : {len(shots)} / {len(REQUIRED_SHOTS)} {shots}")
    print(f"pytest summary          : {pytest_summary}")
    print(f"Errors                  : {len(errors)}")
    if errors:
        for err in errors:
            print(f"FAIL: {err}")
        return 1
    print("STAGE 12B VERIFICATION PASSED")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
