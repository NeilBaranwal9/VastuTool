#!/usr/bin/env python3
"""Stage 6 Cumulative Architecture Freeze Verification Gate (v1.0-srs-freeze).

Checks:
1. Cumulative Stage 1-5 Regression Gate (295 pages, 0 PENDING, 264 rules, 17 valid PyYAML
   fences with zero mixed-book IDs, 264/264 verbatim quotes, 149 FRs, 19 conflicts)
2. Zero Active Blockers & ADR Integrity Check (ADR-001..008 in docs/ADR.md; 6 former active
   BLOCKERs marked RESOLVED_BY_ADR in docs/OPEN_QUESTIONS.md; 0 active BLOCKERs)
3. JSON Schema Validity Check (Draft 2020-12 validation on 3 .schema.json files; engine_config
   defines every toggle required by ADR-001..007 & CONFLICT-001..019 + 5 named presets)
4. 100% Exhaustive 408-Field Alias Map Check (keys == exact 408 unique raw inputs_required;
   every target_schema + canonical_path resolves to a real schema leaf or derived field;
   leaf count <= 120 across property_input + engine_config)
5. Compiled Rules Registry Integrity & Determinism Check (recompiles via compile_rules.py
   in-memory and confirms byte-for-byte identity with rules/rules_registry.json, 264 rules,
   213 STRICT_DETERMINISTIC + 51 ADVISORY_NEEDS_QUANTIFICATION, 0 missing canonical_inputs)
6. Banned Vague Word Check (docs/ADR.md, SRS Sections 4 & 9, all rule fields, schema descriptions)
7. No Premature App Code Check (exact 12 allowed scripts in scripts/; zero app source files)
"""

from __future__ import annotations

import collections
import importlib.util
import json
import pathlib
import re
from typing import Dict, List, Set, Tuple

import yaml
from jsonschema import Draft202012Validator

ROOT = pathlib.Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
SCHEMAS = ROOT / "schemas"
RULES = ROOT / "rules"
PAGE_DIRS = {
    "BK-01": ROOT / "workspace" / "bk01_pages",
    "BK-02": ROOT / "workspace" / "bk02_pages",
    "BK-03": ROOT / "workspace" / "bk03_pages",
    "BK-04": ROOT / "workspace" / "bk04_pages",
    "BK-05": ROOT / "workspace" / "bk05_pages",
}

ALLOWED_PY_FILES = (
    {(ROOT / "scripts" / f"extract_bk0{i}.py").resolve() for i in range(1, 6)}
    | {(ROOT / "scripts" / f"verify_stage{i}.py").resolve() for i in range(1, 7)}
    | {(ROOT / "scripts" / "compile_rules.py").resolve()}
)

FORBIDDEN_EXTS = {".ts", ".tsx", ".js", ".jsx", ".go", ".rs", ".java", ".kt"}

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

REQUIRED_CONFIG_FLAGS = {
    "preset",
    "tradition_profile",
    "zone_model",
    "gridding_method",
    "north_anchor_mode",
    "color_precedence_mode",
    "allow_zero_demolition_remedies",
    "remedy_mode",
    "scoring_mode",
    "severity_weights",
    "hasta_standard",
    "custom_hasta_cm",
    "ayadi_c_parameter",
    "well_authority",
    "mahadwara_counting_order",
    "bk01_ch16_precedence",
    "include_advisory_rules",
}

REQUIRED_PRESETS = {
    "MODERN_16ZONE_DEFAULT",
    "CLASSICAL_NIRANJAN_BABU",
    "ELEMENTAL_COLOR_STRICT",
    "APPLIEDVASTU_APARTMENT",
    "DUAL_GRID_COMPARE",
}


def norm_ws(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip().lower()


def extract_yaml_fences(markdown_text: str) -> List[Tuple[int, str]]:
    fences: List[Tuple[int, str]] = []
    in_yaml = False
    start_line = 0
    buf: List[str] = []
    for idx, line in enumerate(markdown_text.splitlines(), 1):
        stripped = line.strip()
        if not in_yaml and stripped.startswith("```yaml"):
            in_yaml = True
            start_line = idx
            buf = []
        elif in_yaml and stripped.startswith("```"):
            fences.append((start_line, "\n".join(buf)))
            in_yaml = False
            buf = []
        elif in_yaml:
            buf.append(line)
    if in_yaml:
        fences.append((start_line, "\n".join(buf)))
    return fences


def check_banned(text: str, location: str, errors: List[str]) -> None:
    for label, pat in BANNED_PATTERNS:
        m = re.search(pat, text, flags=re.IGNORECASE)
        if m:
            snippet = text[max(0, m.start() - 30) : m.end() + 30].replace("\n", " ")
            errors.append(f"[BANNED_WORD] {location}: matched '{label}' -> ...{snippet}...")


def max_page_from_table(section_text: str) -> int:
    pages: List[int] = []
    for line in section_text.splitlines():
        if not line.startswith("|"):
            continue
        cols = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cols) >= 2:
            pages.extend(int(n) for n in re.findall(r"p\.(\d{3})", cols[1]))
    return max(pages) if pages else 0


def collect_schema_leaves(schema: dict, defs: dict | None = None, prefix: str = "") -> List[str]:
    if defs is None:
        defs = schema.get("$defs", {})
    if "$ref" in schema:
        ref = schema["$ref"]
        if ref.startswith("#/$defs/"):
            return collect_schema_leaves(defs[ref.split("/")[-1]], defs, prefix)
        return [prefix]
    t = schema.get("type")
    if t == "object" and "properties" in schema:
        out: List[str] = []
        for k, v in schema["properties"].items():
            p = f"{prefix}.{k}" if prefix else k
            out.extend(collect_schema_leaves(v, defs, p))
        return out
    if t == "array" and isinstance(schema.get("items"), dict) and schema["items"].get("type") == "object":
        return collect_schema_leaves(schema["items"], defs, f"{prefix}[]")
    return [prefix]


def collect_schema_descriptions(obj, prefix: str = "") -> List[Tuple[str, str]]:
    out: List[Tuple[str, str]] = []
    if isinstance(obj, dict):
        if isinstance(obj.get("description"), str):
            out.append((prefix or "<root>", obj["description"]))
        for k, v in obj.items():
            if k == "description":
                continue
            out.extend(collect_schema_descriptions(v, f"{prefix}.{k}" if prefix else k))
    elif isinstance(obj, list):
        for i, item in enumerate(obj):
            out.extend(collect_schema_descriptions(item, f"{prefix}[{i}]"))
    return out


def main() -> int:
    errors: List[str] = []

    # 1. File existence checks
    req_files = [
        DOCS / "SRS.md",
        DOCS / "ADR.md",
        DOCS / "VASTU_RULES_HANDBOOK.md",
        DOCS / "STATE.md",
        DOCS / "BOOK_INVENTORY.md",
        DOCS / "OPEN_QUESTIONS.md",
        DOCS / "GLOSSARY.md",
        DOCS / "CONFLICTS_LOG.md",
        SCHEMAS / "property_input.schema.json",
        SCHEMAS / "engine_config.schema.json",
        SCHEMAS / "audit_report.schema.json",
        SCHEMAS / "derived_fields.json",
        SCHEMAS / "field_alias_map.json",
        RULES / "rules_registry.json",
        ROOT / "scripts" / "compile_rules.py",
    ] + [DOCS / "RAW_EXTRACTIONS" / f"BK-0{i}_raw.md" for i in range(1, 6)]
    for rf in req_files:
        if not rf.exists() or rf.stat().st_size == 0:
            errors.append(f"[MISSING_OR_EMPTY] {rf.relative_to(ROOT)}")

    # Check 1: Stages 1-5 Regression Gate
    state_text = (DOCS / "STATE.md").read_text(encoding="utf-8")
    if re.search(r"\|\s*PENDING\s*\|", state_text):
        errors.append("[BATCH_COVERAGE] Found PENDING row in docs/STATE.md")

    manifests = {bid: json.loads((pdir / "manifest.json").read_text(encoding="utf-8")) for bid, pdir in PAGE_DIRS.items()}
    s1_p, _, r1 = state_text.partition("## Stage 2 Batches")
    s2_p, _, r2 = r1.partition("## Stage 3 Batches")
    s3_p, _, r3 = r2.partition("## Stage 4 Batches")
    s4_p, _, s5_p = r3.partition("## Stage 5 Batches")
    stage_max = {
        "BK-01": max_page_from_table(s1_p),
        "BK-02": max_page_from_table(s2_p),
        "BK-03": max_page_from_table(s3_p),
        "BK-04": max_page_from_table(s4_p),
        "BK-05": max_page_from_table(s5_p),
    }
    expected_pages = {"BK-01": 160, "BK-02": 83, "BK-03": 10, "BK-04": 5, "BK-05": 37}
    for bid, exp_p in expected_pages.items():
        if stage_max[bid] != exp_p or int(manifests[bid]["total_pages"]) != exp_p:
            errors.append(f"[PAGE_REGRESSION:{bid}] state={stage_max[bid]}, manifest={manifests[bid]['total_pages']}, exp={exp_p}")

    hb_text = (DOCS / "VASTU_RULES_HANDBOOK.md").read_text(encoding="utf-8")
    yaml_fences = extract_yaml_fences(hb_text)
    if len(yaml_fences) != 17:
        errors.append(f"[YAML_FENCE_COUNT] Expected 17 YAML fences, found {len(yaml_fences)}")

    hb_rules_by_book: Dict[str, Dict[str, dict]] = {b: {} for b in expected_pages}
    all_raw_inputs: Set[str] = set()
    page_texts: Dict[str, Dict[int, str]] = {}
    for bid, pdir in PAGE_DIRS.items():
        page_texts[bid] = {
            p: norm_ws((pdir / f"page_{p:03d}.txt").read_text(encoding="utf-8", errors="replace"))
            for p in range(1, expected_pages[bid] + 1)
        }

    for start_line, body in yaml_fences:
        try:
            parsed = yaml.safe_load(body)
        except yaml.YAMLError as exc:
            errors.append(f"[YAML_PARSE] Line {start_line}: {exc}")
            continue
        if not isinstance(parsed, list):
            errors.append(f"[YAML_LIST] Line {start_line}: expected list")
            continue
        prefixes = set()
        for item in parsed:
            rid = str(item.get("rule_id", ""))
            m = re.match(r"^RULE-(BK\d{2})-(\d{4})$", rid)
            if not m:
                errors.append(f"[INVALID_RULE_ID] {rid}")
                continue
            bk_key = f"{m.group(1)[:2]}-{m.group(1)[2:]}"
            prefixes.add(bk_key)
            if rid in hb_rules_by_book[bk_key]:
                errors.append(f"[DUPLICATE_RULE_ID] {rid}")
            hb_rules_by_book[bk_key][rid] = item
            for inp in item.get("inputs_required", []):
                all_raw_inputs.add(inp)
            sp = int(item.get("source_page", 0))
            vq_n = norm_ws(str(item.get("verbatim_quote", "")))
            if not vq_n or (vq_n not in page_texts[bk_key].get(sp, "")):
                errors.append(f"[QUOTE_MISMATCH] {rid} (p.{sp:03d})")
            for scan_k in ("condition_expression", "evaluation", "recommendations"):
                val = item.get(scan_k)
                if val:
                    check_banned(json.dumps(val, ensure_ascii=False), f"{rid}.{scan_k}", errors)
        if len(prefixes) > 1:
            errors.append(f"[MIXED_BOOK_FENCE] Line {start_line}: {sorted(prefixes)}")

    expected_rule_counts = {"BK-01": 201, "BK-02": 27, "BK-03": 22, "BK-04": 7, "BK-05": 7}
    for bid, exp_n in expected_rule_counts.items():
        if len(hb_rules_by_book[bid]) != exp_n:
            errors.append(f"[RULE_COUNT:{bid}] Found {len(hb_rules_by_book[bid])}, expected {exp_n}")
        raw_text = (DOCS / "RAW_EXTRACTIONS" / f"{bid}_raw.md").read_text(encoding="utf-8")
        raw_ids = set()
        for _, rbody in extract_yaml_fences(raw_text):
            rdata = yaml.safe_load(rbody) or []
            for ri in rdata:
                raw_ids.add(ri["rule_id"])
        if raw_ids != set(hb_rules_by_book[bid].keys()):
            errors.append(f"[RAW_PARITY:{bid}] diff={sorted(raw_ids ^ set(hb_rules_by_book[bid].keys()))}")

    srs_text = (DOCS / "SRS.md").read_text(encoding="utf-8")
    expected_frs = {"BK-01": 125, "BK-02": 13, "BK-03": 4, "BK-04": 3, "BK-05": 4}
    for bid, exp_n in expected_frs.items():
        frs = set(re.findall(rf"^####\s*`(FR-{bid.replace('-', '')}-\d{{3}})`", srs_text, flags=re.M))
        if len(frs) != exp_n:
            errors.append(f"[FR_COUNT:{bid}] Found {len(frs)}, expected {exp_n}")

    conflicts_text = (DOCS / "CONFLICTS_LOG.md").read_text(encoding="utf-8")
    log_conflicts = set(re.findall(r"^\|\s*`(CONFLICT-\d{3})`\s*\|", conflicts_text, flags=re.M))
    if log_conflicts != {f"CONFLICT-{i:03d}" for i in range(1, 20)}:
        errors.append(f"[CONFLICT_LOG] Expected 19 conflicts (001..019), found {sorted(log_conflicts)}")
    for c in sorted(log_conflicts):
        if c not in srs_text:
            errors.append(f"[CONFLICT_SRS] Missing {c} in SRS.md")

    # Check 2: Zero Active Blockers & ADR Integrity
    adr_text = (DOCS / "ADR.md").read_text(encoding="utf-8")
    for i in range(1, 9):
        if f"## `ADR-{i:03d}`" not in adr_text:
            errors.append(f"[MISSING_ADR] ADR-{i:03d} missing from docs/ADR.md")
    check_banned(adr_text, "docs/ADR.md", errors)

    oq_text = (DOCS / "OPEN_QUESTIONS.md").read_text(encoding="utf-8")
    oq_rows = re.findall(r"^\|\s*`(OQ-\d+)`\s*\|\s*`([A-Z]+)`\s*\|(.*)$", oq_text, flags=re.M)
    resolved_tokens = ("RESOLVED", "ANSWERED_IN_BK03_PROFILE", "ANSWERED_IN_BK04_PROFILE", "ANSWERED_IN_BK05_PROFILE", "RESOLVED_BY_ADR")
    active_blockers = [r[0] for r in oq_rows if r[1] == "BLOCKER" and not any(t in r[2].upper() for t in resolved_tokens)]
    if active_blockers:
        errors.append(f"[ACTIVE_BLOCKERS] Expected 0 active BLOCKERs, found {active_blockers}")
    for oq_id in ("OQ-003", "OQ-013", "OQ-021", "OQ-025", "OQ-031", "OQ-047"):
        matched = [r[2] for r in oq_rows if r[0] == oq_id]
        if not matched or "RESOLVED_BY_ADR" not in matched[0]:
            errors.append(f"[ADR_OQ_LINK] {oq_id} not marked RESOLVED_BY_ADR in OPEN_QUESTIONS.md")

    # Check 3: JSON Schema Validity & EngineConfig completeness
    pi = json.loads((SCHEMAS / "property_input.schema.json").read_text(encoding="utf-8"))
    ec = json.loads((SCHEMAS / "engine_config.schema.json").read_text(encoding="utf-8"))
    ar = json.loads((SCHEMAS / "audit_report.schema.json").read_text(encoding="utf-8"))
    df = json.loads((SCHEMAS / "derived_fields.json").read_text(encoding="utf-8"))
    am = json.loads((SCHEMAS / "field_alias_map.json").read_text(encoding="utf-8"))

    for name, sch in (("property_input", pi), ("engine_config", ec), ("audit_report", ar)):
        if sch.get("$schema") != "https://json-schema.org/draft/2020-12/schema":
            errors.append(f"[SCHEMA_DRAFT] {name}: expected Draft 2020-12")
        Draft202012Validator.check_schema(sch)
        for path, desc in collect_schema_descriptions(sch):
            check_banned(desc, f"{name}.schema.json:{path}", errors)

    ec_props = set(ec.get("properties", {}).keys())
    missing_flags = sorted(REQUIRED_CONFIG_FLAGS - ec_props)
    if missing_flags:
        errors.append(f"[CONFIG_FLAGS] Missing flags in engine_config.schema.json: {missing_flags}")
    preset_defs = set(ec.get("$defs", {}).get("presets", {}).get("const", {}).keys())
    missing_presets = sorted(REQUIRED_PRESETS - preset_defs)
    if missing_presets:
        errors.append(f"[CONFIG_PRESETS] Missing preset definitions: {missing_presets}")

    # Check 4: 100% Exhaustive 408-Field Alias Map Check
    pi_leaves = collect_schema_leaves(pi)
    ec_leaves = collect_schema_leaves(ec)
    df_keys = set(df.keys())
    pi_set, ec_set = set(pi_leaves), set(ec_leaves)
    if len(pi_set) + len(ec_set) > 120:
        errors.append(f"[SCHEMA_BLOAT] Combined canonical leaves {len(pi_set) + len(ec_set)} exceeds 120")

    if len(all_raw_inputs) != 408:
        errors.append(f"[RAW_INPUT_COUNT] Expected 408 unique raw inputs, found {len(all_raw_inputs)}")
    missing_aliases = sorted(all_raw_inputs - set(am.keys()))
    stale_aliases = sorted(set(am.keys()) - all_raw_inputs)
    if missing_aliases:
        errors.append(f"[ALIAS_MISSING] Missing keys in field_alias_map.json: {missing_aliases}")
    if stale_aliases:
        errors.append(f"[ALIAS_STALE] Stale keys in field_alias_map.json: {stale_aliases}")
    for rk, entry in am.items():
        tgt = entry.get("target_schema")
        cp = entry.get("canonical_path")
        valid_pool = pi_set if tgt == "property_input" else (ec_set if tgt == "engine_config" else (df_keys if tgt == "derived_fields" else set()))
        if cp not in valid_pool:
            errors.append(f"[ALIAS_BROKEN] {rk} -> {tgt}:{cp}")

    # Check 5: Compiled Rules Registry Integrity & Byte-Identical Determinism
    spec = importlib.util.spec_from_file_location("compile_rules", ROOT / "scripts" / "compile_rules.py")
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    fresh = mod.compile_registry()
    fresh_rendered = json.dumps(fresh, indent=2, sort_keys=True, ensure_ascii=False) + "\n"
    disk_rendered = (RULES / "rules_registry.json").read_text(encoding="utf-8")
    if fresh_rendered != disk_rendered:
        errors.append("[REGISTRY_DRIFT] rules/rules_registry.json is not byte-identical to fresh compile_rules.py output")
    if fresh["total_rules"] != 264:
        errors.append(f"[REGISTRY_COUNT] Expected 264, got {fresh['total_rules']}")
    if fresh["execution_tier_counts"] != {"ADVISORY_NEEDS_QUANTIFICATION": 51, "STRICT_DETERMINISTIC": 213}:
        errors.append(f"[REGISTRY_TIERS] Unexpected tier counts: {fresh['execution_tier_counts']}")
    for r in fresh["rules"]:
        if not r.get("canonical_inputs"):
            errors.append(f"[REGISTRY_NO_INPUTS] {r['rule_id']}")

    # Check 6: Banned words in SRS Sections 4 & 9
    sec4_m = re.search(r"## 4\. Functional Requirements.*?(?=## 5\. Non-Functional Requirements)", srs_text, re.S)
    sec9_m = re.search(r"## 9\. Frozen Engineering Architecture.*", srs_text, re.S)
    if not sec4_m:
        errors.append("[SRS_SECTION] Missing Section 4")
    else:
        check_banned(sec4_m.group(0), "SRS.md Section 4", errors)
    if not sec9_m:
        errors.append("[SRS_SECTION] Missing Section 9")
    else:
        check_banned(sec9_m.group(0), "SRS.md Section 9", errors)

    # Check 7: No premature app code
    for p in ROOT.rglob("*"):
        if not p.is_file():
            continue
        rel_parts = p.relative_to(ROOT).parts
        if ".git" in rel_parts or "workspace" in rel_parts or "__pycache__" in rel_parts:
            continue
        if p.suffix.lower() in FORBIDDEN_EXTS:
            errors.append(f"[FORBIDDEN_APP_FILE] {p.relative_to(ROOT)}")
        if p.suffix.lower() == ".py" and p.resolve() not in ALLOWED_PY_FILES:
            errors.append(f"[EXTRA_PY_FILE] {p.relative_to(ROOT)}")

    print("=== STAGE 6 FREEZE VERIFICATION SUMMARY ===")
    print(f"Corpus pages (S1-S5)  : {sum(stage_max.values())} / 295 ({stage_max})")
    print(f"YAML fences verified  : {len(yaml_fences)}")
    print(f"Rules compiled        : {fresh['total_rules']} {fresh['per_book_counts']}")
    print(f"Execution tiers       : {fresh['execution_tier_counts']}")
    print(f"content_sha256        : {fresh['content_sha256']}")
    print(f"FR counts intact      : {expected_frs} (total=149)")
    print(f"Conflicts intact      : {len(log_conflicts)} (CONFLICT-001..019)")
    print(f"Open Questions (OQ)   : {len(oq_rows)} (active BLOCKERs={len(active_blockers)})")
    print(f"Schema compression    : {len(all_raw_inputs)} raw -> property_input={len(pi_set)}, engine_config={len(ec_set)} (total={len(pi_set) + len(ec_set)} <= 120), derived={len(df_keys)}")
    print(f"Allowed scripts check : {len(ALLOWED_PY_FILES)} scripts allowed")
    print(f"Errors                : {len(errors)}")
    for e in errors:
        print(f"  FAIL: {e}")

    if errors:
        print("STAGE 6 VERIFICATION FAILED")
        return 1
    print("STAGE 6 VERIFICATION PASSED")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
