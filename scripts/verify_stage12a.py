#!/usr/bin/env python3
"""Stage 12A Cumulative Verification Gate (BK-01..BK-06, SRS v1.1, Registry v1.1.0)."""

from __future__ import annotations

import collections
import importlib.util
import json
import pathlib
import re
import subprocess
from typing import Dict, List, Set, Tuple

import yaml
from jsonschema import Draft202012Validator

ROOT = pathlib.Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
SCHEMAS = ROOT / "schemas"
RULES_PATH = ROOT / "rules" / "rules_registry.json"
HANDBOOK_PATH = DOCS / "VASTU_RULES_HANDBOOK.md"
SRS_PATH = DOCS / "SRS.md"
STATE_PATH = DOCS / "STATE.md"
CONFLICTS_PATH = DOCS / "CONFLICTS_LOG.md"
OQ_PATH = DOCS / "OPEN_QUESTIONS.md"
ADR_PATH = DOCS / "ADR.md"

EXPECTED_BOOK_PAGES = {"BK-01": 160, "BK-02": 83, "BK-03": 10, "BK-04": 5, "BK-05": 37}
EXPECTED_PRIOR_RULES = {"BK01": 201, "BK02": 27, "BK03": 22, "BK04": 7, "BK05": 7}
PAGE_DIRS = {
    "BK-01": ROOT / "workspace" / "bk01_pages",
    "BK-02": ROOT / "workspace" / "bk02_pages",
    "BK-03": ROOT / "workspace" / "bk03_pages",
    "BK-04": ROOT / "workspace" / "bk04_pages",
    "BK-05": ROOT / "workspace" / "bk05_pages",
    "BK-06": ROOT / "workspace" / "bk06_pages",
}
BANNED_PATTERNS = [
    ("generally", r"\bgenerally\b"),
    ("usually", r"\busually\b"),
    ("often", r"\boften\b"),
    ("sometimes", r"\bsometimes\b"),
    ("may cause", r"\bmay\s+cause\b"),
    ("might", r"\bmight\b"),
    ("good vibes", r"\bgood\s+vibes\b"),
    ("positive energy", r"\bpositive\s+energy\b"),
    ("negative energy", r"\bnegative\s+energy\b"),
    ("try to", r"\btry\s+to\b"),
    ("if possible", r"\bif\s+possible\b"),
    ("recommended where possible", r"\brecommended\s+where\s+possible\b"),
    ("etc.", r"\betc\."),
    ("and so on", r"\band\s+so\s+on\b"),
    ("similarly", r"\bsimilarly\b"),
    ("TBD", r"\bTBD\b"),
    ("TODO", r"\bTODO\b"),
    ("repeat for remaining", r"\brepeat\s+for\s+remaining\b"),
]


def norm_ws(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip().lower()


def extract_yaml_fences(md: str) -> List[Tuple[int, str]]:
    fences: List[Tuple[int, str]] = []
    in_y = False
    start = 0
    buf: List[str] = []
    for i, ln in enumerate(md.splitlines(), 1):
        s = ln.strip()
        if not in_y and s.startswith("```yaml"):
            in_y, start, buf = True, i, []
        elif in_y and s.startswith("```"):
            fences.append((start, "\n".join(buf)))
            in_y = False
        elif in_y:
            buf.append(ln)
    if in_y:
        fences.append((start, "\n".join(buf)))
    return fences


def check_banned(text: str, loc: str, errors: List[str]) -> None:
    for label, pat in BANNED_PATTERNS:
        m = re.search(pat, text, flags=re.IGNORECASE)
        if m:
            snip = text[max(0, m.start() - 25) : m.end() + 25].replace("\n", " ")
            errors.append(f"[BANNED] {loc}: '{label}' -> ...{snip}...")


def collect_schema_leaves(schema: dict, defs: dict | None = None, prefix: str = "") -> Set[str]:
    if defs is None:
        defs = schema.get("$defs", {})
    if "$ref" in schema:
        ref = schema["$ref"]
        if ref.startswith("#/$defs/"):
            return collect_schema_leaves(defs[ref.split("/")[-1]], defs, prefix)
        return {prefix}
    t = schema.get("type")
    if t == "object" and "properties" in schema:
        out: Set[str] = set()
        for k, v in schema["properties"].items():
            p = f"{prefix}.{k}" if prefix else k
            out |= collect_schema_leaves(v, defs, p)
        return out
    if t == "array" and isinstance(schema.get("items"), dict) and schema["items"].get("type") == "object":
        return collect_schema_leaves(schema["items"], defs, f"{prefix}[]")
    return {prefix}


def collect_descriptions(obj, prefix: str = "") -> List[Tuple[str, str]]:
    out: List[Tuple[str, str]] = []
    if isinstance(obj, dict):
        if isinstance(obj.get("description"), str):
            out.append((prefix or "<root>", obj["description"]))
        for k, v in obj.items():
            if k != "description":
                out.extend(collect_descriptions(v, f"{prefix}.{k}" if prefix else k))
    elif isinstance(obj, list):
        for i, item in enumerate(obj):
            out.extend(collect_descriptions(item, f"{prefix}[{i}]"))
    return out


def verify_state_and_pages(errors: List[str]) -> Dict[str, int]:
    st_txt = STATE_PATH.read_text(encoding="utf-8")
    pending = [ln for ln in st_txt.splitlines() if ln.startswith("|") and "| PENDING |" in ln]
    if pending:
        errors.append(f"STATE.md has {len(pending)} PENDING rows (first: {pending[0]})")

    sections: Dict[str, str] = {}
    cur = "BK-01"
    for ln in st_txt.splitlines():
        if ln.startswith("## Stage 2"):
            cur = "BK-02"
        elif ln.startswith("## Stage 3"):
            cur = "BK-03"
        elif ln.startswith("## Stage 4"):
            cur = "BK-04"
        elif ln.startswith("## Stage 5"):
            cur = "BK-05"
        elif ln.startswith("## Stage 12A"):
            cur = "BK-06"
        sections.setdefault(cur, "")
        sections[cur] += ln + "\n"

    max_pages: Dict[str, int] = {}
    bk06_manifest = json.loads((PAGE_DIRS["BK-06"] / "manifest.json").read_text(encoding="utf-8"))
    expected = dict(EXPECTED_BOOK_PAGES)
    expected["BK-06"] = int(bk06_manifest["total_pages"])
    for bk, exp_p in expected.items():
        found = []
        for ln in sections.get(bk, "").splitlines():
            if ln.startswith("|"):
                cols = [c.strip() for c in ln.strip().strip("|").split("|")]
                if len(cols) >= 2:
                    found.extend(int(n) for n in re.findall(r"p\.(\d{3,4})", cols[1]))
        mp = max(found) if found else 0
        max_pages[bk] = mp
        if mp != exp_p:
            errors.append(f"STATE.md {bk} max page {mp} != expected {exp_p}")
    return max_pages


def verify_handbook_and_quotes(errors: List[str]) -> Tuple[List[dict], int, Dict[str, int]]:
    hb_txt = HANDBOOK_PATH.read_text(encoding="utf-8")
    fences = extract_yaml_fences(hb_txt)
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
            bk_prefix = rid.split("-")[1]  # BK01..BK06
            fence_books.add(bk_prefix)
            by_book[bk_prefix] += 1
            all_rules.append(item)
        if len(fence_books) != 1:
            errors.append(f"Mixed-book YAML fence #{f_idx} (line {line_no}): {sorted(fence_books)}")

    for bk, exp_c in EXPECTED_PRIOR_RULES.items():
        if by_book[bk] != exp_c:
            errors.append(f"Prior book {bk} rule count drifted: {by_book[bk]} != {exp_c}")

    # BK-06 sequential ID & RAW parity check
    raw_bk06_txt = (DOCS / "RAW_EXTRACTIONS" / "BK-06_raw.md").read_text(encoding="utf-8")
    raw_fences = extract_yaml_fences(raw_bk06_txt)
    raw_bk06_ids = [str(it["rule_id"]) for _, b in raw_fences for it in yaml.safe_load(b)]
    hb_bk06_ids = sorted(str(r["rule_id"]) for r in all_rules if str(r["rule_id"]).startswith("RULE-BK06-"))
    if sorted(raw_bk06_ids) != hb_bk06_ids:
        errors.append(f"BK-06 RAW vs Handbook parity mismatch: {len(raw_bk06_ids)} vs {len(hb_bk06_ids)}")
    expected_seq = [f"RULE-BK06-{i:04d}" for i in range(1, len(hb_bk06_ids) + 1)]
    if hb_bk06_ids != expected_seq:
        errors.append("BK-06 rule IDs have sequential gaps or numbering errors")

    # Verbatim quote check across ALL 6 books
    page_cache: Dict[Tuple[str, int], str] = {}

    def get_page_norm(bk_key: str, pg: int) -> str:
        k = (bk_key, pg)
        if k not in page_cache:
            pfile = PAGE_DIRS[bk_key] / f"page_{pg:03d}.txt"
            page_cache[k] = norm_ws(pfile.read_text(encoding="utf-8")) if pfile.is_file() else ""
        return page_cache[k]

    for rule in all_rules:
        rid = str(rule["rule_id"])
        bk_code = rid.split("-")[1]  # BK01..BK06
        bk_key = f"BK-{bk_code[2:]}"
        pg = int(rule["source_page"])
        q = norm_ws(str(rule["verbatim_quote"]))
        if not q or not any(q in get_page_norm(bk_key, adj) for adj in (pg, pg - 1, pg + 1)):
            errors.append(f"Verbatim quote mismatch for {rid} ({bk_key} p.{pg})")
        if bk_code == "BK06":
            recs = rule.get("recommendations", {})
            scan = " ".join([
                str(rule.get("condition_expression", "")),
                str(rule.get("evaluation", {}).get("effect_summary", "")),
                " ".join(str(x) for x in recs.get("allowed_values", [])),
                " ".join(str(x) for x in recs.get("forbidden_values", [])),
                " ".join(str(x) for x in recs.get("remedies", [])),
            ])
            check_banned(scan, rid, errors)

    return all_rules, len(fences), dict(sorted(by_book.items()))


def verify_srs_conflicts_oqs_adrs(all_rules: List[dict], errors: List[str]) -> Tuple[int, int, int, int]:
    srs_txt = SRS_PATH.read_text(encoding="utf-8")
    conf_txt = CONFLICTS_PATH.read_text(encoding="utf-8")
    oq_txt = OQ_PATH.read_text(encoding="utf-8")
    adr_txt = ADR_PATH.read_text(encoding="utf-8")

    prior_frs = set(re.findall(r"#### `(FR-BK0[1-5]-\d{3})`", srs_txt))
    bk06_frs = set(re.findall(r"#### `(FR-BK06-\d{3})`", srs_txt))
    if len(prior_frs) != 149:
        errors.append(f"Prior FR count drifted: {len(prior_frs)} != 149")
    if not bk06_frs:
        errors.append("No FR-BK06-* requirements found in SRS.md")

    # Banned words in FR-BK06 and ADR-009+
    s412_m = re.search(r"### 4\.12 .*?(?=\n## |\n### 4\.\d|\n---\n)", srs_txt, flags=re.S)
    if s412_m:
        check_banned(s412_m.group(0), "SRS Section 4.12 (FR-BK06)", errors)
    adr9_m = re.search(r"## `ADR-009`.*", adr_txt, flags=re.S)
    if adr9_m:
        check_banned(adr9_m.group(0), "docs/ADR.md (ADR-009+)", errors)

    # Prior conflicts & ADRs intact
    conf_ids = set(re.findall(r"\|\s*`(CONFLICT-\d{3})`\s*\|", conf_txt))
    for i in range(1, 20):
        if f"CONFLICT-{i:03d}" not in conf_ids:
            errors.append(f"Missing prior conflict CONFLICT-{i:03d}")
    adr_ids = set(re.findall(r"## `(ADR-\d{3})`", adr_txt))
    for i in range(1, 9):
        if f"ADR-{i:03d}" not in adr_ids:
            errors.append(f"Missing prior ADR ADR-{i:03d}")

    # Active blockers == 0
    active_blockers = []
    for ln in oq_txt.splitlines():
        if ln.startswith("| `OQ-") and "| `BLOCKER` |" in ln:
            if not any(tok in ln for tok in ("RESOLVED_BY_ADR", "RESOLVED by", "ANSWERED_IN_BK")):
                active_blockers.append(ln[:100])
    if active_blockers:
        errors.append(f"Active BLOCKERs found ({len(active_blockers)}): {active_blockers}")

    # Traceability: every rule + cited conflict referenced in SRS.md
    for rule in all_rules:
        rid = str(rule["rule_id"])
        if rid not in srs_txt:
            errors.append(f"Rule not traced in SRS.md: {rid}")
        cw = rule.get("conflicts_with", [])
        for c in (cw if isinstance(cw, list) else [cw]):
            if c and c != "NONE":
                if c not in conf_ids:
                    errors.append(f"{rid} cites unknown conflict {c}")
                if c not in srs_txt:
                    errors.append(f"Conflict {c} not referenced in SRS.md")

    return len(prior_frs), len(bk06_frs), len(conf_ids), len(adr_ids)


def verify_schemas_and_aliases(all_rules: List[dict], errors: List[str]) -> Tuple[int, int, int, int]:
    pi = json.loads((SCHEMAS / "property_input.schema.json").read_text(encoding="utf-8"))
    ec = json.loads((SCHEMAS / "engine_config.schema.json").read_text(encoding="utf-8"))
    ar = json.loads((SCHEMAS / "audit_report.schema.json").read_text(encoding="utf-8"))
    df = json.loads((SCHEMAS / "derived_fields.json").read_text(encoding="utf-8"))
    am = json.loads((SCHEMAS / "field_alias_map.json").read_text(encoding="utf-8"))

    for name, sch in (("property_input", pi), ("engine_config", ec), ("audit_report", ar)):
        Draft202012Validator.check_schema(sch)
        for loc, desc in collect_descriptions(sch):
            check_banned(desc, f"{name}.schema:{loc}", errors)

    if "BK-06:Classical_North_VishwakarmaPrakash" not in ec["properties"]["tradition_profile"]["enum"]:
        errors.append("engine_config missing BK-06 tradition_profile enum")
    if "CLASSICAL_NORTH_VISHWAKARMA" not in ec["properties"]["preset"]["enum"]:
        errors.append("engine_config missing CLASSICAL_NORTH_VISHWAKARMA preset")

    pi_leaves = collect_schema_leaves(pi)
    ec_leaves = collect_schema_leaves(ec)
    df_keys = set(df.keys())

    raw_inputs: Set[str] = {str(inp) for r in all_rules for inp in r.get("raw_inputs_required", r.get("inputs_required", []))}
    am_keys = set(am.keys())
    if am_keys != raw_inputs:
        missing = sorted(raw_inputs - am_keys)
        stale = sorted(am_keys - raw_inputs)
        if missing:
            errors.append(f"field_alias_map missing {len(missing)} inputs: {missing[:10]}")
        if stale:
            errors.append(f"field_alias_map has {len(stale)} stale inputs: {stale[:10]}")

    for k, entry in am.items():
        tsch = entry["target_schema"]
        cp = entry["canonical_path"]
        if tsch == "property_input" and cp not in pi_leaves:
            errors.append(f"Unresolved property_input alias {k} -> {cp}")
        elif tsch == "engine_config" and cp not in ec_leaves:
            errors.append(f"Unresolved engine_config alias {k} -> {cp}")
        elif tsch == "derived_fields" and cp not in df_keys:
            errors.append(f"Unresolved derived_fields alias {k} -> {cp}")
        elif tsch not in ("property_input", "engine_config", "derived_fields"):
            errors.append(f"Invalid target_schema {tsch} for alias {k}")

    return len(pi_leaves), len(ec_leaves), len(df_keys), len(am)


def verify_registry_and_diff(expected_total: int, errors: List[str]) -> str:
    spec = importlib.util.spec_from_file_location("compile_rules", ROOT / "scripts" / "compile_rules.py")
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    fresh = mod.compile_registry()
    fresh_bytes = json.dumps(fresh, indent=2, sort_keys=True, ensure_ascii=False) + "\n"
    disk_bytes = RULES_PATH.read_text(encoding="utf-8")
    if fresh_bytes != disk_bytes:
        errors.append("rules/rules_registry.json is not byte-identical to fresh compile_rules.py output")
    if int(fresh["total_rules"]) != expected_total:
        errors.append(f"Registry total_rules {fresh['total_rules']} != {expected_total}")
    bad_canon = [r["rule_id"] for r in fresh["rules"] if not r.get("canonical_inputs")]
    if bad_canon:
        errors.append(f"Rules missing canonical_inputs: {bad_canon[:10]}")

    diff = subprocess.run(
        ["git", "diff", "main", "--", "src/", "tests/", ".github/", "README.md", "USER_GUIDE.md"],
        cwd=ROOT, capture_output=True, text=True, encoding="utf-8", errors="replace", check=False,
    )
    if diff.returncode != 0 or diff.stdout.strip():
        errors.append(f"Forbidden app-code diff vs main detected:\n{diff.stdout[:400]}")
    return str(fresh["content_sha256"])


def main() -> int:
    errors: List[str] = []
    max_pages = verify_state_and_pages(errors)
    all_rules, fence_count, by_book = verify_handbook_and_quotes(errors)
    prior_frs, bk06_frs, conf_count, adr_count = verify_srs_conflicts_oqs_adrs(all_rules, errors)
    pi_n, ec_n, df_n, am_n = verify_schemas_and_aliases(all_rules, errors)
    sha256 = verify_registry_and_diff(len(all_rules), errors)

    bk06_rules = [r for r in all_rules if str(r["rule_id"]).startswith("RULE-BK06-")]
    det = sum(1 for r in bk06_rules if r["determinism_status"] == "FULLY_DETERMINISTIC")
    adv = len(bk06_rules) - det

    print("=== STAGE 12A VERIFICATION SUMMARY ===")
    print(f"Pages verified          : {max_pages} (total {sum(max_pages.values())})")
    print(f"YAML fences valid       : {fence_count} (0 mixed-book)")
    print(f"Rules per book          : {by_book} (total {len(all_rules)})")
    print(f"BK-06 breakdown         : {len(bk06_rules)} ({det} FULLY_DETERMINISTIC, {adv} NEEDS_QUANTIFICATION)")
    print(f"FRs                     : {prior_frs} prior + {bk06_frs} BK-06 = {prior_frs + bk06_frs}")
    print(f"Conflicts / ADRs        : {conf_count} conflicts / {adr_count} ADRs / 0 active BLOCKERs")
    print(f"Schemas                 : property_input={pi_n}, engine_config={ec_n}, derived={df_n}, aliases={am_n}")
    print(f"Registry content_sha256 : {sha256}")
    print(f"Errors                  : {len(errors)}")
    if errors:
        for e in errors:
            print(f"FAIL: {e}")
        return 1
    print("STAGE 12A VERIFICATION PASSED")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
