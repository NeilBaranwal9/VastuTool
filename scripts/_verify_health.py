"""AST modularity, JS hygiene, offline safety, pytest, and benchmark gates."""

from __future__ import annotations

import ast
import json
import pathlib
import re
import statistics
import subprocess
import sys
import time
from typing import Dict, Iterable, List, Sequence, Tuple

REPO_ROOT = pathlib.Path(__file__).resolve().parents[1]
SVG_NS_RE = re.compile(r"http://www\.w3\.org/2000/svg")
EXT_URL_RE = re.compile(r"https?://", re.IGNORECASE)
WARN_RE = re.compile(r"\b(\d+)\s+warnings?\b", re.IGNORECASE)
SKIP_RE = re.compile(r"\b(\d+)\s+skipped\b", re.IGNORECASE)
FAIL_RE = re.compile(r"\b(\d+)\s+(?:failed|errors?)\b", re.IGNORECASE)
CORE_FORBIDDEN_IMPORTS = frozenset({
    "fastapi", "starlette", "uvicorn", "httpx", "urllib", "requests", "aiohttp", "socket"
})


def _cc_delta(child: ast.AST) -> int:
    if isinstance(child, (ast.If, ast.For, ast.AsyncFor, ast.While, ast.ExceptHandler, ast.With, ast.AsyncWith, ast.IfExp)):
        return 1
    if isinstance(child, ast.BoolOp):
        return len(child.values) - 1
    return 1 + len(child.ifs) if isinstance(child, ast.comprehension) else 0


def cc_of_node(node: ast.AST) -> int:
    """Compute AST cyclomatic complexity matching Repowise markers."""
    return 1 + sum(_cc_delta(child) for child in ast.walk(node))


def max_nesting_depth(node: ast.AST, depth: int = 0) -> int:
    """Compute max control-flow nesting depth inside an AST node."""
    best = depth
    for child in ast.iter_child_nodes(node):
        next_d = depth + 1 if isinstance(child, (ast.If, ast.For, ast.AsyncFor, ast.While, ast.Try, ast.With, ast.AsyncWith)) else depth
        best = max(best, max_nesting_depth(child, next_d))
    return best


def _imported_roots(tree: ast.AST) -> List[str]:
    roots: List[str] = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            roots.extend(alias.name.split(".")[0] for alias in node.names)
        elif isinstance(node, ast.ImportFrom) and node.module:
            roots.append(node.module.split(".")[0])
    return roots


def check_core_isolation(core_dir: pathlib.Path, expected_total: int, errors: List[str]) -> Tuple[int, Dict[str, int]]:
    """Verify 100% rule handler registration and zero network/web imports in vastu_core."""
    from vastu_core.evaluators import ALL_RULE_HANDLERS
    from vastu_core.registry import load_registry

    reg = load_registry()
    if len(ALL_RULE_HANDLERS) != expected_total or set(ALL_RULE_HANDLERS.keys()) != set(reg.rules_by_id.keys()):
        errors.append(f"Rule coverage mismatch: {len(ALL_RULE_HANDLERS)} vs {len(reg.rules_by_id)}")
    for py_path in sorted(core_dir.rglob("*.py")):
        rel = py_path.relative_to(REPO_ROOT).as_posix()
        tree = ast.parse(py_path.read_text(encoding="utf-8"), filename=rel)
        errors.extend(f"Forbidden core import '{m}' in {rel}" for m in _imported_roots(tree) if m in CORE_FORBIDDEN_IMPORTS)
    return len(ALL_RULE_HANDLERS), dict(reg.per_book_counts)


def check_static_offline(static_dir: pathlib.Path, errors: List[str]) -> None:
    """Verify zero external HTTP/HTTPS URLs inside Studio static HTML, CSS, and JS."""
    for ext in ("*.html", "*.css", "*.js"):
        for fpath in sorted(static_dir.rglob(ext)):
            cleaned = SVG_NS_RE.sub("", fpath.read_text(encoding="utf-8"))
            if EXT_URL_RE.search(cleaned):
                errors.append(f"External URL reference found in {fpath.relative_to(REPO_ROOT).as_posix()}")


def _check_func_node(node: ast.FunctionDef | ast.AsyncFunctionDef, rel: str, caps: Dict[str, int], stats: Dict[str, Tuple[int, str]], errors: List[str]) -> None:
    flen = (node.end_lineno or node.lineno) - node.lineno + 1
    cc, nest = cc_of_node(node), max_nesting_depth(node)
    label = f"{rel}:{node.name}"
    stats["fn"] = max(stats["fn"], (flen, label))
    stats["cc"] = max(stats["cc"], (cc, label))
    stats["nest"] = max(stats["nest"], (nest, label))
    if flen > caps["py_fn"]:
        errors.append(f"Function exceeds {caps['py_fn']} lines: {label} ({flen})")
    if cc > caps["cc"]:
        errors.append(f"CC exceeds {caps['cc']}: {label} ({cc})")
    if nest > caps["nest"]:
        errors.append(f"Nesting exceeds {caps['nest']}: {label} ({nest})")


def _is_broad_except(node: ast.AST) -> bool:
    if not isinstance(node, ast.ExceptHandler):
        return False
    return node.type is None or (isinstance(node.type, ast.Name) and node.type.id == "Exception")


def _scan_py_file(py_path: pathlib.Path, caps: Dict[str, int], errors: List[str]) -> Dict[str, Tuple[int, str]]:
    rel = py_path.relative_to(REPO_ROOT).as_posix()
    text = py_path.read_text(encoding="utf-8")
    lines = len(text.splitlines())
    stats = {"file": (lines, rel), "fn": (0, ""), "cc": (0, ""), "nest": (0, "")}
    if lines > caps["py_file"]:
        errors.append(f"Python file exceeds {caps['py_file']} lines: {rel} ({lines})")
    bad_toks = ("TO" + "DO", "TB" + "D", "NotImplemented" + "Error")
    errors.extend(f"Forbidden token '{tok}' in {rel}" for tok in bad_toks if tok in text)
    for node in ast.walk(ast.parse(text, filename=rel)):
        if _is_broad_except(node):
            errors.append(f"Bare/broad except in {rel}:{node.lineno}")
        elif isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            _check_func_node(node, rel, caps, stats, errors)
    return stats


def _scan_js_file(js_path: pathlib.Path, caps: Dict[str, int], errors: List[str]) -> Tuple[int, str]:
    rel = js_path.relative_to(REPO_ROOT).as_posix()
    text = js_path.read_text(encoding="utf-8")
    lines = len(text.splitlines())
    if lines > caps["js_file"]:
        errors.append(f"JS file exceeds {caps['js_file']} lines: {rel} ({lines})")
    for tok in ("TO" + "DO", "TB" + "D", "innerHTML", "outerHTML", "insertAdjacentHTML"):
        if tok in text:
            errors.append(f"Forbidden JS token '{tok}' in {rel}")
    return (lines, rel)


def check_modularity(py_roots: Iterable[pathlib.Path], js_dir: pathlib.Path, caps: Dict[str, int], errors: List[str]) -> Dict[str, Tuple[int, str]]:
    """Scan Python and JS trees against file/function/CC/nesting/hygiene caps."""
    best = {"py_file": (0, ""), "py_fn": (0, ""), "cc": (0, ""), "nest": (0, ""), "js_file": (0, "")}
    for root in py_roots:
        for py_path in sorted(root.rglob("*.py")):
            res = _scan_py_file(py_path, caps, errors)
            for src_k, dst_k in (("file", "py_file"), ("fn", "py_fn"), ("cc", "cc"), ("nest", "nest")):
                best[dst_k] = max(best[dst_k], res[src_k])
    for js_path in sorted(js_dir.rglob("*.js")):
        best["js_file"] = max(best["js_file"], _scan_js_file(js_path, caps, errors))
    return best


def check_pytest_zero_warn(errors: List[str]) -> str:
    """Run full pytest suite requiring zero failures, zero skips, and zero warnings."""
    proc = subprocess.run(
        [sys.executable, "-m", "pytest", "-v"],
        cwd=REPO_ROOT, capture_output=True, text=True, encoding="utf-8", errors="replace", check=False,
    )
    lines = [ln for ln in proc.stdout.splitlines() if ln.strip()]
    summary = lines[-1] if lines else "NO OUTPUT"
    if proc.returncode != 0:
        errors.append(f"pytest failed (exit={proc.returncode}):\n{proc.stdout[-1200:]}\n{proc.stderr[-400:]}")
    elif FAIL_RE.search(summary) or SKIP_RE.search(summary) or WARN_RE.search(summary):
        errors.append(f"pytest summary not clean (0 fail/skip/warn required): {summary}")
    return summary


def measure_stress_benchmarks(fixture_path: pathlib.Path, budget_ms: float, errors: List[str]) -> Tuple[float, float]:
    """Measure median execution time over 5 warm runs for MODERN and MULTI_PROFILE_COMPARE."""
    from vastu_core.engine import run_audit

    prop = json.loads(fixture_path.read_text(encoding="utf-8"))
    medians: List[float] = []
    for preset, override in (("MODERN_16ZONE_DEFAULT", None), ("DUAL_GRID_COMPARE", {"tradition_profile": "MULTI_PROFILE_COMPARE"})):
        run_audit(prop, override, preset=preset)
        samples = []
        for _ in range(5):
            t0 = time.perf_counter()
            run_audit(prop, override, preset=preset)
            samples.append((time.perf_counter() - t0) * 1000.0)
        med = statistics.median(samples)
        if med >= budget_ms:
            errors.append(f"Benchmark {preset} median {med:.2f}ms >= {budget_ms:.1f}ms")
        medians.append(med)
    return medians[0], medians[1]
