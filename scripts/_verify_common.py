"""Shared AST, markdown, schema, pytest, and benchmark helpers for scripts/verify_stage*.py."""

from __future__ import annotations

import ast
import json
import pathlib
import re
import statistics
import subprocess
import sys
import time
from typing import Dict, Iterable, List, Optional, Sequence, Set, Tuple

import yaml

REPO_ROOT = pathlib.Path(__file__).resolve().parents[1]
SVG_NS_RE = re.compile(r"http://www\.w3\.org/2000/svg")
EXT_URL_RE = re.compile(r"https?://", re.IGNORECASE)
MD_LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
WARN_RE = re.compile(r"\b(\d+)\s+warnings?\b", re.IGNORECASE)
SKIP_RE = re.compile(r"\b(\d+)\s+skipped\b", re.IGNORECASE)
FAIL_RE = re.compile(r"\b(\d+)\s+(?:failed|errors?)\b", re.IGNORECASE)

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

CORE_FORBIDDEN_IMPORTS = frozenset({
    "fastapi", "starlette", "uvicorn", "httpx", "urllib", "requests", "aiohttp", "socket"
})


def norm_ws(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip().lower()


def extract_yaml_fences(markdown: str) -> List[Tuple[int, str]]:
    """Extract (start_line, body) for every ```yaml fenced block."""
    fences: List[Tuple[int, str]] = []
    in_yaml, start, buf = False, 0, []
    for idx, line in enumerate(markdown.splitlines(), 1):
        stripped = line.strip()
        if not in_yaml and stripped.startswith("```yaml"):
            in_yaml, start, buf = True, idx, []
        elif in_yaml and stripped.startswith("```"):
            fences.append((start, "\n".join(buf)))
            in_yaml = False
        elif in_yaml:
            buf.append(line)
    if in_yaml:
        fences.append((start, "\n".join(buf)))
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
    for label, pattern in BANNED_PATTERNS:
        match = re.search(pattern, text, flags=re.IGNORECASE)
        if match:
            snip = text[max(0, match.start() - 25) : match.end() + 25].replace("\n", " ")
            errors.append(f"[BANNED] {location}: '{label}' -> ...{snip}...")


def _join_leaf(prefix: str, key: str) -> str:
    return f"{prefix}.{key}" if prefix else key


def collect_schema_leaves(schema: dict, defs: Optional[dict] = None, prefix: str = "") -> Set[str]:
    table = defs if defs is not None else schema.get("$defs", {})
    ref = schema.get("$ref")
    if isinstance(ref, str) and ref.startswith("#/$defs/"):
        return collect_schema_leaves(table[ref.split("/")[-1]], table, prefix)
    if schema.get("type") == "object" and "properties" in schema:
        return set().union(*(collect_schema_leaves(v, table, _join_leaf(prefix, k)) for k, v in schema["properties"].items()))
    items = schema.get("items")
    if schema.get("type") == "array" and isinstance(items, dict) and items.get("type") == "object":
        return collect_schema_leaves(items, table, f"{prefix}[]")
    return {prefix}


def collect_descriptions(obj: object, prefix: str = "") -> List[Tuple[str, str]]:
    found: List[Tuple[str, str]] = []
    if isinstance(obj, dict):
        if isinstance(obj.get("description"), str):
            found.append((prefix or "<root>", obj["description"]))
        for key, value in obj.items():
            if key != "description":
                found.extend(collect_descriptions(value, f"{prefix}.{key}" if prefix else key))
    elif isinstance(obj, list):
        for idx, item in enumerate(obj):
            found.extend(collect_descriptions(item, f"{prefix}[{idx}]"))
    return found


def cc_of_node(node: ast.AST) -> int:
    score = 1
    for child in ast.walk(node):
        if isinstance(child, (ast.If, ast.For, ast.AsyncFor, ast.While, ast.ExceptHandler, ast.With, ast.AsyncWith, ast.IfExp)):
            score += 1
        elif isinstance(child, ast.BoolOp):
            score += len(child.values) - 1
        elif isinstance(child, ast.comprehension):
            score += 1 + len(child.ifs)
    return score


def max_nesting_depth(node: ast.AST, depth: int = 0) -> int:
    best = depth
    for child in ast.iter_child_nodes(node):
        next_d = depth + 1 if isinstance(child, (ast.If, ast.For, ast.AsyncFor, ast.While, ast.Try, ast.With, ast.AsyncWith)) else depth
        best = max(best, max_nesting_depth(child, next_d))
    return best


def check_git_empty_diff(ref: str, paths: Sequence[str], label: str, errors: List[str]) -> None:
    proc = subprocess.run(
        ["git", "diff", ref, "--", *paths],
        cwd=REPO_ROOT, capture_output=True, text=True, encoding="utf-8", errors="replace", check=False,
    )
    if proc.returncode != 0 or proc.stdout.strip():
        errors.append(f"{label} mutated vs {ref} (rc={proc.returncode}):\n{proc.stdout[:400]}")


def check_registry_baseline(reg_path: pathlib.Path, total: int, sha256: str, per_book: Optional[Dict[str, int]], errors: List[str]) -> None:
    reg = json.loads(reg_path.read_text(encoding="utf-8"))
    if reg.get("total_rules") != total or reg.get("content_sha256") != sha256:
        errors.append(f"rules_registry.json mismatch: count={reg.get('total_rules')} sha={reg.get('content_sha256')}")
    if per_book is not None and reg.get("per_book_counts") != per_book:
        errors.append(f"rules_registry.json per_book_counts mismatch: {reg.get('per_book_counts')}")


def _imported_roots(tree: ast.AST) -> List[str]:
    roots: List[str] = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            roots.extend(alias.name.split(".")[0] for alias in node.names)
        elif isinstance(node, ast.ImportFrom) and node.module:
            roots.append(node.module.split(".")[0])
    return roots


def check_core_isolation(core_dir: pathlib.Path, expected_total: int, errors: List[str]) -> Tuple[int, Dict[str, int]]:
    from vastu_core.evaluators import ALL_RULE_HANDLERS
    from vastu_core.registry import load_registry

    reg = load_registry()
    if len(ALL_RULE_HANDLERS) != expected_total or set(ALL_RULE_HANDLERS.keys()) != set(reg.rules_by_id.keys()):
        errors.append(f"Rule coverage mismatch: {len(ALL_RULE_HANDLERS)} vs {len(reg.rules_by_id)}")
    for py_path in sorted(core_dir.rglob("*.py")):
        rel = str(py_path.relative_to(REPO_ROOT)).replace("\\", "/")
        tree = ast.parse(py_path.read_text(encoding="utf-8"), filename=rel)
        for mod in _imported_roots(tree):
            if mod in CORE_FORBIDDEN_IMPORTS:
                errors.append(f"Forbidden core import '{mod}' in {rel}")
    return len(ALL_RULE_HANDLERS), dict(reg.per_book_counts)


def check_static_offline(static_dir: pathlib.Path, errors: List[str]) -> None:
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
    if "cc" in caps and cc > caps["cc"]:
        errors.append(f"CC exceeds {caps['cc']}: {label} ({cc})")
    if "nest" in caps and nest > caps["nest"]:
        errors.append(f"Nesting exceeds {caps['nest']}: {label} ({nest})")


def _scan_py_file(py_path: pathlib.Path, caps: Dict[str, int], errors: List[str]) -> Dict[str, Tuple[int, str]]:
    rel = py_path.relative_to(REPO_ROOT).as_posix()
    text = py_path.read_text(encoding="utf-8")
    lines = len(text.splitlines())
    stats = {"file": (lines, rel), "fn": (0, ""), "cc": (0, ""), "nest": (0, "")}
    if lines > caps["py_file"]:
        errors.append(f"Python file exceeds {caps['py_file']} lines: {rel} ({lines})")
    forbidden_py_tokens = ("TO" + "DO", "TB" + "D", "NotImplemented" + "Error")
    errors.extend(f"Forbidden token '{tok}' in {rel}" for tok in forbidden_py_tokens if tok in text)
    for node in ast.walk(ast.parse(text, filename=rel)):
        if isinstance(node, ast.ExceptHandler) and node.type is None:
            errors.append(f"Bare except in {rel}:{node.lineno}")
        elif isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            _check_func_node(node, rel, caps, stats, errors)
    return stats


def check_modularity(py_roots: Iterable[pathlib.Path], js_dir: pathlib.Path, caps: Dict[str, int], errors: List[str]) -> Dict[str, Tuple[int, str]]:
    best = {"py_file": (0, ""), "py_fn": (0, ""), "cc": (0, ""), "nest": (0, ""), "js_file": (0, "")}
    for root in py_roots:
        for py_path in sorted(root.rglob("*.py")):
            res = _scan_py_file(py_path, caps, errors)
            best["py_file"] = max(best["py_file"], res["file"])
            best["py_fn"] = max(best["py_fn"], res["fn"])
            best["cc"] = max(best["cc"], res["cc"])
            best["nest"] = max(best["nest"], res["nest"])
    for js_path in sorted(js_dir.rglob("*.js")):
        rel = js_path.relative_to(REPO_ROOT).as_posix()
        text = js_path.read_text(encoding="utf-8")
        lines = len(text.splitlines())
        best["js_file"] = max(best["js_file"], (lines, rel))
        if lines > caps["js_file"]:
            errors.append(f"JS file exceeds {caps['js_file']} lines: {rel} ({lines})")
        for tok in ("TO" + "DO", "TB" + "D"):
            if tok in text:
                errors.append(f"Forbidden token '{tok}' in {rel}")
    return best


def check_readme_and_assets(readme_path: pathlib.Path, assets_dir: pathlib.Path, shots: Sequence[str], errors: List[str]) -> int:
    if not readme_path.is_file() or readme_path.stat().st_size < 1000:
        errors.append("README.md missing or too short")
        return 0
    for name in shots:
        p = assets_dir / name
        if not p.is_file() or p.stat().st_size < 1024:
            errors.append(f"Missing or empty curated screenshot: {p}")
    checked = 0
    for raw_target in MD_LINK_RE.findall(readme_path.read_text(encoding="utf-8")):
        target = raw_target.strip("<>").split("#", 1)[0].split("?", 1)[0]
        if not target or target.startswith(("http://", "https://", "mailto:")):
            continue
        checked += 1
        if not (REPO_ROOT / target).resolve().exists():
            errors.append(f"Broken README link: {target}")
    return checked


def check_ci_workflow(ci_path: pathlib.Path, expected_script: str, errors: List[str]) -> None:
    if not ci_path.is_file():
        errors.append(f"Missing CI workflow: {ci_path}")
        return
    raw = ci_path.read_text(encoding="utf-8")
    try:
        parsed = yaml.safe_load(raw)
    except yaml.YAMLError as exc:
        errors.append(f"Invalid YAML in {ci_path}: {exc}")
        return
    if not isinstance(parsed, dict) or not (True in parsed or "on" in parsed) or "jobs" not in parsed:
        errors.append("CI workflow missing required top-level 'on' or 'jobs' keys")
    if expected_script not in raw:
        errors.append(f"CI workflow does not invoke {expected_script}")


def check_pytest_zero_warn(errors: List[str]) -> str:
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


def check_screenshots(shot_dir: pathlib.Path, names: Sequence[str], errors: List[str]) -> List[str]:
    ok: List[str] = []
    for name in names:
        p = shot_dir / name
        if not p.is_file() or p.stat().st_size < 1024:
            errors.append(f"Missing or empty screenshot: {p}")
        else:
            ok.append(name)
    return ok
