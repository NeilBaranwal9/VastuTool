"""Stage 10 Cumulative Verification Gate (Obsidian Studio, CAD, Grounded Explainer, Auto-Port)."""

from __future__ import annotations

import ast
import json
import pathlib
import re
import subprocess
import sys
from typing import List, Tuple

REPO_ROOT = pathlib.Path(__file__).resolve().parents[1]
CORE_DIR = REPO_ROOT / "src" / "vastu_core"
STUDIO_DIR = REPO_ROOT / "src" / "vastu_studio"
STATIC_DIR = STUDIO_DIR / "static"
JS_DIR = STATIC_DIR / "js"
SHOT_DIR = REPO_ROOT / "workspace" / "stage10_screenshots"
REGISTRY_PATH = REPO_ROOT / "rules" / "rules_registry.json"
USER_GUIDE_PATH = REPO_ROOT / "USER_GUIDE.md"
FROZEN_SHA256 = "fe7ed992b2a02173cd3b02d5585f779bc4fc1376acd5f681ab162b72a5be6ea1"
CORE_FORBIDDEN_IMPORTS = {"fastapi", "starlette", "uvicorn", "httpx", "urllib", "requests", "aiohttp", "socket"}
MAX_PY_FILE_LINES = 380
MAX_PY_FUNC_LINES = 75
MAX_JS_FILE_LINES = 400
REQUIRED_SHOTS = (
    "studio_1440.png",
    "studio_1280.png",
    "explain_tab.png",
    "guide_view.png",
    "settings_drawer.png",
    "compare_view.png",
    "ayadi_view.png",
)


def _check_frozen_baseline(errors: List[str]) -> None:
    diff = subprocess.run(
        ["git", "diff", "v1.0-srs-freeze", "--", "docs/", "schemas/", "rules/"],
        cwd=REPO_ROOT, capture_output=True, text=True, check=False,
    )
    if diff.returncode != 0 or diff.stdout.strip():
        errors.append(f"Frozen baseline mutated vs v1.0-srs-freeze:\n{diff.stdout[:400]}")
    reg = json.loads(REGISTRY_PATH.read_text(encoding="utf-8"))
    if reg.get("total_rules") != 264 or reg.get("content_sha256") != FROZEN_SHA256:
        errors.append(f"rules_registry.json mismatch: count={reg.get('total_rules')} sha={reg.get('content_sha256')}")


def _check_core_isolation(errors: List[str]) -> int:
    from vastu_core.evaluators import ALL_RULE_HANDLERS
    from vastu_core.registry import load_registry

    reg = load_registry()
    if set(ALL_RULE_HANDLERS.keys()) != set(reg.rules_by_id.keys()):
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
    return len(ALL_RULE_HANDLERS)


def _check_static_offline(errors: List[str]) -> None:
    ext_re = re.compile(r"""(?:src|href|@import)\s*(?:=|\()\s*["']?https?://|fetch\(\s*["']https?://""", re.IGNORECASE)
    for ext in ("*.html", "*.css", "*.js"):
        for fpath in sorted(STATIC_DIR.rglob(ext)):
            rel = str(fpath.relative_to(REPO_ROOT)).replace("\\", "/")
            if ext_re.search(fpath.read_text(encoding="utf-8")):
                errors.append(f"External URL reference found in {rel}")


def _check_user_guide(errors: List[str]) -> None:
    if not USER_GUIDE_PATH.is_file() or USER_GUIDE_PATH.stat().st_size < 500:
        errors.append("USER_GUIDE.md missing or too short")
        return
    txt = USER_GUIDE_PATH.read_text(encoding="utf-8").lower()
    for kw in ("python -m vastu_studio", "north", "snap", "undo", "multi-floor", "ai explainer"):
        if kw not in txt:
            errors.append(f"USER_GUIDE.md missing required section keyword: '{kw}'")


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


def _check_pytest(errors: List[str]) -> str:
    proc = subprocess.run([sys.executable, "-m", "pytest", "-v"], cwd=REPO_ROOT, capture_output=True, text=True, check=False)
    lines = [ln for ln in proc.stdout.splitlines() if ln.strip()]
    summary = lines[-1] if lines else "NO OUTPUT"
    if proc.returncode != 0:
        errors.append(f"pytest failed (exit={proc.returncode}):\n{proc.stdout[-1500:]}\n{proc.stderr[-500:]}")
    elif "skipped" in summary.lower():
        errors.append(f"pytest reported skipped tests: {summary}")
    return summary


def _check_screenshots(errors: List[str]) -> List[str]:
    ok: List[str] = []
    for name in REQUIRED_SHOTS:
        p = SHOT_DIR / name
        if not p.is_file() or p.stat().st_size < 1024:
            errors.append(f"Missing or empty screenshot: {p}")
        else:
            ok.append(name)
    return ok


def main() -> int:
    errors: List[str] = []
    _check_frozen_baseline(errors)
    total_rules = _check_core_isolation(errors)
    _check_static_offline(errors)
    _check_user_guide(errors)
    max_py_file, max_py_func, max_js_file = _check_modularity(errors)
    pytest_summary = _check_pytest(errors)
    shots = _check_screenshots(errors)

    print("=== STAGE 10 VERIFICATION SUMMARY ===")
    print(f"Rules registered        : {total_rules} / 264 (0 deferred)")
    print(f"Max Python file lines   : {max_py_file[0]} ({max_py_file[1]}) [cap {MAX_PY_FILE_LINES}]")
    print(f"Max Python func lines   : {max_py_func[0]} ({max_py_func[1]}) [cap {MAX_PY_FUNC_LINES}]")
    print(f"Max JS file lines       : {max_js_file[0]} ({max_js_file[1]}) [cap {MAX_JS_FILE_LINES}]")
    print(f"Screenshots verified    : {len(shots)} / {len(REQUIRED_SHOTS)} {shots}")
    print(f"pytest summary          : {pytest_summary}")
    print(f"Errors                  : {len(errors)}")
    if errors:
        for err in errors:
            print(f"FAIL: {err}")
        return 1
    print("STAGE 10 VERIFICATION PASSED")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
