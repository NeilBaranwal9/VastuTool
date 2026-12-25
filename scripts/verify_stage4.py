#!/usr/bin/env python3
"""Stage 4 Cumulative Verification Gate (BK-01 + BK-02 + BK-03 + BK-04).

Checks:
1. Cumulative Regression Gate:
   - BK-01: exact 201 rules, RAW/Handbook parity, 201/201 quote matches, 125 FR-BK01-*
   - BK-02: exact 27 rules, RAW/Handbook parity, 27/27 quote matches, 13 FR-BK02-*
   - BK-03: exact 22 rules, RAW/Handbook parity, 22/22 quote matches, 4 FR-BK03-*
   - CONFLICT-001..013 intact in CONFLICTS_LOG.md
2. Stage 1-4 Batch Coverage (zero PENDING; column-2 max pages match all 4 manifests)
3. BK-04 Rule Integrity, YAML Fence Hygiene & Verbatim Quote Check:
   - RAW/Handbook parity, zero duplicate IDs, zero sequential gaps
   - Every ```yaml fenced block in VASTU_RULES_HANDBOOK.md parses cleanly via PyYAML
     with zero mixed-book rule IDs inside the same fenced block
   - Every RULE-BK04-* verbatim_quote matches page_{source_page:03d}.txt (or ±1 adjacent)
4. Banned Vague Word Scan (BK-01..BK-04 rule fields + ALL of SRS.md Section 4)
5. Conflict Log & Traceability Integrity (all cited conflicts in log & SRS; all rules in SRS)
6. Input Schema Coverage (all inputs_required across BK-01..BK-04 exist in SRS.md Section 3;
   prints BK-04 reused vs new counts)
7. No Premature App Code (only the 8 allowed .py scripts in scripts/; zero forbidden app files)
"""

from __future__ import annotations

import collections
import json
import pathlib
import re
from typing import Dict, List, Set, Tuple

import yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
BK01_PAGES = ROOT / "workspace" / "bk01_pages"
BK02_PAGES = ROOT / "workspace" / "bk02_pages"
BK03_PAGES = ROOT / "workspace" / "bk03_pages"
BK04_PAGES = ROOT / "workspace" / "bk04_pages"

REQUIRED_FILES = [
    DOCS / "SRS.md",
    DOCS / "VASTU_RULES_HANDBOOK.md",
    DOCS / "STATE.md",
    DOCS / "BOOK_INVENTORY.md",
    DOCS / "OPEN_QUESTIONS.md",
    DOCS / "GLOSSARY.md",
    DOCS / "CONFLICTS_LOG.md",
    DOCS / "RAW_EXTRACTIONS" / "BK-01_raw.md",
    DOCS / "RAW_EXTRACTIONS" / "BK-02_raw.md",
    DOCS / "RAW_EXTRACTIONS" / "BK-03_raw.md",
    DOCS / "RAW_EXTRACTIONS" / "BK-04_raw.md",
]

ALLOWED_PY_FILES = {
    (ROOT / "scripts" / "extract_bk01.py").resolve(),
    (ROOT / "scripts" / "verify_stage1.py").resolve(),
    (ROOT / "scripts" / "extract_bk02.py").resolve(),
    (ROOT / "scripts" / "verify_stage2.py").resolve(),
    (ROOT / "scripts" / "extract_bk03.py").resolve(),
    (ROOT / "scripts" / "verify_stage3.py").resolve(),
    (ROOT / "scripts" / "extract_bk04.py").resolve(),
    (ROOT / "scripts" / "verify_stage4.py").resolve(),
}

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


def norm_ws(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip().lower()


def unquote(value: str) -> str:
    value = value.strip()
    if len(value) >= 2 and value[0] == '"' and value[-1] == '"':
        return value[1:-1].replace('\\"', '"').replace("\\\\", "\\")
    if len(value) >= 2 and value[0] == "'" and value[-1] == "'":
        return value[1:-1].replace("''", "'")
    return value


def extract_yaml_fences(markdown_text: str) -> List[Tuple[int, str]]:
    """Return list of (start_line, fence_body) for every ```yaml ... ``` block."""
    fences: List[Tuple[int, str]] = []
    lines = markdown_text.splitlines()
    in_yaml = False
    start_line = 0
    buf: List[str] = []
    for idx, line in enumerate(lines, 1):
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


def extract_rule_blocks(markdown_text: str, prefix: str) -> List[Tuple[str, str]]:
    blocks: List[Tuple[str, str]] = []
    current_id = None
    current_lines: List[str] = []
    in_yaml = False
    id_re = re.compile(rf'^-\s+rule_id:\s*"?({re.escape(prefix)}-\d{{4}})"?\s*$')
    any_id_re = re.compile(r'^-\s+rule_id:\s*"?(RULE-BK\d{2}-\d{4})"?\s*$')

    for line in markdown_text.splitlines():
        stripped = line.strip()
        if stripped.startswith("```"):
            if in_yaml:
                if current_id is not None:
                    blocks.append((current_id, "\n".join(current_lines)))
                    current_id = None
                    current_lines = []
                in_yaml = False
            elif stripped.startswith("```yaml"):
                in_yaml = True
            continue
        if not in_yaml:
            continue
        m_any = any_id_re.match(line)
        if m_any:
            if current_id is not None:
                blocks.append((current_id, "\n".join(current_lines)))
            m_pref = id_re.match(line)
            if m_pref:
                current_id = m_pref.group(1)
                current_lines = [line]
            else:
                current_id = None
                current_lines = []
        elif current_id is not None:
            current_lines.append(line)

    if current_id is not None:
        blocks.append((current_id, "\n".join(current_lines)))
    return blocks


def parse_rule_fields(block_text: str) -> Dict[str, object]:
    fields: Dict[str, object] = {}
    lines = block_text.splitlines()
    i = 0
    while i < len(lines):
        m = re.match(r"^(?:-\s+|\s{2})([a-z_]+):\s*(.*)$", lines[i])
        if not m:
            i += 1
            continue
        key, rest = m.group(1), m.group(2).strip()
        if key in {"inputs_required", "evaluation", "recommendations"} and rest == "":
            sub_lines: List[str] = []
            i += 1
            while i < len(lines) and (lines[i].startswith("    ") or lines[i].strip() == ""):
                if lines[i].strip() != "":
                    sub_lines.append(lines[i])
                i += 1
            if key == "inputs_required":
                items = []
                for sl in sub_lines:
                    sm = re.match(r"^\s+-\s*(.+?)\s*$", sl)
                    if sm:
                        items.append(unquote(sm.group(1)))
                fields[key] = items
            else:
                fields[key] = "\n".join(sub_lines)
            continue
        if key == "conflicts_with":
            fields[key] = re.findall(r"CONFLICT-\d{3}", rest) if "CONFLICT-" in rest else []
            fields["conflicts_with_raw"] = rest
            i += 1
            continue
        fields[key] = unquote(rest)
        i += 1
    return fields


def load_pages(page_dir: pathlib.Path, total_pages: int, errors: List[str]) -> Dict[int, str]:
    texts: Dict[int, str] = {}
    for p in range(1, total_pages + 1):
        pp = page_dir / f"page_{p:03d}.txt"
        if not pp.exists():
            errors.append(f"[MISSING_PAGE] {pp.relative_to(ROOT)}")
            texts[p] = ""
        else:
            texts[p] = norm_ws(pp.read_text(encoding="utf-8", errors="replace"))
    return texts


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


def audit_book(
    book_id: str,
    hb_blocks: List[Tuple[str, str]],
    raw_blocks: List[Tuple[str, str]],
    page_texts: Dict[int, str],
    require_conflicts_field: bool,
    errors: List[str],
    warnings: List[str],
) -> Tuple[Set[str], collections.Counter, Set[str], Set[str], int, int]:
    hb_ids = [rid for rid, _ in hb_blocks]
    raw_ids = [rid for rid, _ in raw_blocks]

    for label, id_list in (("Handbook", hb_ids), ("RAW", raw_ids)):
        dups = [k for k, v in collections.Counter(id_list).items() if v > 1]
        if dups:
            errors.append(f"[DUPLICATE_RULE_ID:{book_id}] {label}: {dups}")

    hb_set, raw_set = set(hb_ids), set(raw_ids)
    if hb_set != raw_set:
        if raw_set - hb_set:
            errors.append(f"[PARITY_MISMATCH:{book_id}] In RAW not Handbook: {sorted(raw_set - hb_set)}")
        if hb_set - raw_set:
            errors.append(f"[PARITY_MISMATCH:{book_id}] In Handbook not RAW: {sorted(hb_set - raw_set)}")

    if hb_set:
        nums = sorted(int(r.split("-")[-1]) for r in hb_set)
        gaps = sorted(set(range(1, max(nums) + 1)) - set(nums))
        if gaps:
            errors.append(f"[RULE_ID_GAP:{book_id}] Missing sequential IDs: {gaps}")

    det_counts: collections.Counter = collections.Counter()
    inputs_set: Set[str] = set()
    conflicts_cited: Set[str] = set()
    exact_hits = 0
    adj_hits = 0

    for rid, block in hb_blocks:
        f = parse_rule_fields(block)
        det_counts[str(f.get("determinism_status", ""))] += 1

        req_keys = ("source_page", "citation", "verbatim_quote", "condition_expression", "inputs_required")
        for rk in req_keys:
            if not f.get(rk):
                errors.append(f"[MISSING_FIELD:{book_id}] {rid}: missing '{rk}'")
        if require_conflicts_field and "conflicts_with_raw" not in f:
            errors.append(f"[MISSING_FIELD:{book_id}] {rid}: missing 'conflicts_with'")

        c_list = f.get("conflicts_with")
        if isinstance(c_list, list):
            conflicts_cited.update(c_list)

        sp_str = str(f.get("source_page", ""))
        if not sp_str.isdigit():
            errors.append(f"[INVALID_PAGE:{book_id}] {rid}: source_page='{sp_str}'")
            sp = 0
        else:
            sp = int(sp_str)
            exp_cit = f"[{book_id} | p.{sp:03d}]"
            if str(f.get("citation", "")) != exp_cit:
                errors.append(f"[CITATION_MISMATCH:{book_id}] {rid}: '{f.get('citation')}' != '{exp_cit}'")

        vq = str(f.get("verbatim_quote", ""))
        vq_norm = norm_ws(vq)
        if vq_norm and sp > 0:
            wc = len(vq_norm.split())
            if wc < 6 or wc > 20:
                warnings.append(f"[QUOTE_LEN:{book_id}] {rid}: {wc} words (target 6-20)")
            if vq_norm in page_texts.get(sp, ""):
                exact_hits += 1
            elif (vq_norm in page_texts.get(sp - 1, "")) or (vq_norm in page_texts.get(sp + 1, "")):
                adj_hits += 1
                warnings.append(f"[QUOTE_ADJ:{book_id}] {rid}: found adjacent to p.{sp:03d}")
            else:
                errors.append(f"[QUOTE_MISMATCH:{book_id}] {rid} (p.{sp:03d}): {vq!r}")

        inps = f.get("inputs_required")
        if isinstance(inps, list):
            inputs_set.update(inps)

        for scan_key in ("condition_expression", "evaluation", "recommendations"):
            val = f.get(scan_key)
            if isinstance(val, str) and val:
                check_banned(val, f"{rid}.{scan_key}", errors)

    return hb_set, det_counts, inputs_set, conflicts_cited, exact_hits, adj_hits


def main() -> int:
    errors: List[str] = []
    warnings: List[str] = []

    for path in REQUIRED_FILES:
        if not path.exists():
            errors.append(f"[MISSING_FILE] {path.relative_to(ROOT)}")
        elif path.stat().st_size == 0:
            errors.append(f"[EMPTY_FILE] {path.relative_to(ROOT)}")

    m1 = json.loads((BK01_PAGES / "manifest.json").read_text(encoding="utf-8"))
    m2 = json.loads((BK02_PAGES / "manifest.json").read_text(encoding="utf-8"))
    m3 = json.loads((BK03_PAGES / "manifest.json").read_text(encoding="utf-8"))
    m4 = json.loads((BK04_PAGES / "manifest.json").read_text(encoding="utf-8"))
    p1_total = int(m1["total_pages"])
    p2_total = int(m2["total_pages"])
    p3_total = int(m3["total_pages"])
    p4_total = int(m4["total_pages"])

    # Check 2: Batch coverage across Stages 1-4 (strictly column 2)
    state_text = (DOCS / "STATE.md").read_text(encoding="utf-8")
    if re.search(r"\|\s*PENDING\s*\|", state_text):
        errors.append("[BATCH_COVERAGE] Found PENDING batch(es) in docs/STATE.md")

    s1_part, _, rest1 = state_text.partition("## Stage 2 Batches")
    s2_part, _, rest2 = rest1.partition("## Stage 3 Batches")
    s3_part, _, s4_part = rest2.partition("## Stage 4 Batches")
    s1_max = max_page_from_table(s1_part)
    s2_max = max_page_from_table(s2_part)
    s3_max = max_page_from_table(s3_part)
    s4_max = max_page_from_table(s4_part)
    for label, got, exp in (
        ("S1", s1_max, p1_total),
        ("S2", s2_max, p2_total),
        ("S3", s3_max, p3_total),
        ("S4", s4_max, p4_total),
    ):
        if got != exp:
            errors.append(f"[BATCH_COVERAGE:{label}] STATE max page ({got}) != {exp}")

    hb_text = (DOCS / "VASTU_RULES_HANDBOOK.md").read_text(encoding="utf-8")
    raw1_text = (DOCS / "RAW_EXTRACTIONS" / "BK-01_raw.md").read_text(encoding="utf-8")
    raw2_text = (DOCS / "RAW_EXTRACTIONS" / "BK-02_raw.md").read_text(encoding="utf-8")
    raw3_text = (DOCS / "RAW_EXTRACTIONS" / "BK-03_raw.md").read_text(encoding="utf-8")
    raw4_text = (DOCS / "RAW_EXTRACTIONS" / "BK-04_raw.md").read_text(encoding="utf-8")
    srs_text = (DOCS / "SRS.md").read_text(encoding="utf-8")
    conflicts_text = (DOCS / "CONFLICTS_LOG.md").read_text(encoding="utf-8")
    oq_text = (DOCS / "OPEN_QUESTIONS.md").read_text(encoding="utf-8")

    # Check 3b: Strict YAML fence parsing & zero mixed-book rule IDs inside any fence
    yaml_fences = extract_yaml_fences(hb_text)
    if not yaml_fences:
        errors.append("[YAML_FENCE] No ```yaml fenced blocks found in VASTU_RULES_HANDBOOK.md")
    for start_line, body in yaml_fences:
        try:
            parsed = yaml.safe_load(body)
        except yaml.YAMLError as exc:
            errors.append(f"[YAML_PARSE_ERROR] VASTU_RULES_HANDBOOK.md fence at line {start_line}: {exc}")
            continue
        if isinstance(parsed, list):
            prefixes = {
                m.group(1)
                for item in parsed
                if isinstance(item, dict) and isinstance(item.get("rule_id"), str)
                for m in [re.match(r"^(RULE-BK\d{2})-\d{4}$", item["rule_id"])]
                if m
            }
            if len(prefixes) > 1:
                errors.append(
                    f"[MIXED_BOOK_FENCE] VASTU_RULES_HANDBOOK.md fence at line {start_line} mixes {sorted(prefixes)}"
                )
        else:
            errors.append(
                f"[YAML_SCHEMA_WARN] VASTU_RULES_HANDBOOK.md fence at line {start_line} parsed as {type(parsed).__name__}, expected list"
            )

    pt1 = load_pages(BK01_PAGES, p1_total, errors)
    pt2 = load_pages(BK02_PAGES, p2_total, errors)
    pt3 = load_pages(BK03_PAGES, p3_total, errors)
    pt4 = load_pages(BK04_PAGES, p4_total, errors)

    # Check 1: Stages 1-3 Regression Gate
    bk1_set, bk1_det, bk1_inputs, _, bk1_exact, bk1_adj = audit_book(
        "BK-01",
        extract_rule_blocks(hb_text, "RULE-BK01"),
        extract_rule_blocks(raw1_text, "RULE-BK01"),
        pt1,
        False,
        errors,
        warnings,
    )
    if len(bk1_set) != 201:
        errors.append(f"[STAGE1_REGRESSION] Expected 201 BK-01 rules, found {len(bk1_set)}")

    bk2_set, bk2_det, bk2_inputs, bk2_conflicts, bk2_exact, bk2_adj = audit_book(
        "BK-02",
        extract_rule_blocks(hb_text, "RULE-BK02"),
        extract_rule_blocks(raw2_text, "RULE-BK02"),
        pt2,
        True,
        errors,
        warnings,
    )
    if len(bk2_set) != 27:
        errors.append(f"[STAGE2_REGRESSION] Expected 27 BK-02 rules, found {len(bk2_set)}")

    bk3_set, bk3_det, bk3_inputs, bk3_conflicts, bk3_exact, bk3_adj = audit_book(
        "BK-03",
        extract_rule_blocks(hb_text, "RULE-BK03"),
        extract_rule_blocks(raw3_text, "RULE-BK03"),
        pt3,
        True,
        errors,
        warnings,
    )
    if len(bk3_set) != 22:
        errors.append(f"[STAGE3_REGRESSION] Expected 22 BK-03 rules, found {len(bk3_set)}")

    # Check 3: BK-04 Rule Integrity & Verbatim Quote Check
    bk4_set, bk4_det, bk4_inputs, bk4_conflicts, bk4_exact, bk4_adj = audit_book(
        "BK-04",
        extract_rule_blocks(hb_text, "RULE-BK04"),
        extract_rule_blocks(raw4_text, "RULE-BK04"),
        pt4,
        True,
        errors,
        warnings,
    )

    # Check 4: Banned words in ALL of SRS Section 4
    sec3_m = re.search(r"## 3\. Input Data Model.*?(?=## 4\. Functional Requirements)", srs_text, re.S)
    sec4_m = re.search(r"## 4\. Functional Requirements.*?(?=## 5\. Non-Functional Requirements)", srs_text, re.S)
    sec3_text = sec3_m.group(0) if sec3_m else ""
    sec4_text = sec4_m.group(0) if sec4_m else ""
    if not sec3_text:
        errors.append("[SRS_SECTION] Missing Section 3")
    if not sec4_text:
        errors.append("[SRS_SECTION] Missing Section 4")
    else:
        check_banned(sec4_text, "SRS.md Section 4", errors)

    # FR counts & regression
    fr1_ids = re.findall(r"^####\s*`(FR-BK01-\d{3})`", srs_text, flags=re.M)
    fr2_ids = re.findall(r"^####\s*`(FR-BK02-\d{3})`", srs_text, flags=re.M)
    fr3_ids = re.findall(r"^####\s*`(FR-BK03-\d{3})`", srs_text, flags=re.M)
    fr4_ids = re.findall(r"^####\s*`(FR-BK04-\d{3})`", srs_text, flags=re.M)
    if len(set(fr1_ids)) != 125:
        errors.append(f"[STAGE1_REGRESSION] Expected 125 FR-BK01-*, found {len(set(fr1_ids))}")
    if len(set(fr2_ids)) != 13:
        errors.append(f"[STAGE2_REGRESSION] Expected 13 FR-BK02-*, found {len(set(fr2_ids))}")
    if len(set(fr3_ids)) != 4:
        errors.append(f"[STAGE3_REGRESSION] Expected 4 FR-BK03-*, found {len(set(fr3_ids))}")
    if len(fr4_ids) != len(set(fr4_ids)):
        errors.append("[DUPLICATE_FR_ID:BK-04] Duplicate FR-BK04-* IDs")
    if fr4_ids:
        fr4_nums = sorted(int(x.split("-")[-1]) for x in set(fr4_ids))
        gaps4 = sorted(set(range(1, max(fr4_nums) + 1)) - set(fr4_nums))
        if gaps4:
            errors.append(f"[FR_ID_GAP:BK-04] Missing sequential FR-BK04 IDs: {gaps4}")

    # Check 5: Conflict Log & Traceability Integrity
    log_conflicts = set(re.findall(r"^\|\s*`(CONFLICT-\d{3})`\s*\|", conflicts_text, flags=re.M))
    required_prior_conflicts = {f"CONFLICT-{i:03d}" for i in range(1, 14)}
    missing_prior = sorted(required_prior_conflicts - log_conflicts)
    if missing_prior:
        errors.append(f"[PRIOR_CONFLICT_REGRESSION] Missing CONFLICT-001..013: {missing_prior}")

    all_cited_conflicts = bk2_conflicts | bk3_conflicts | bk4_conflicts
    missing_in_log = sorted(all_cited_conflicts - log_conflicts)
    if missing_in_log:
        errors.append(f"[CONFLICT_LOG] Cited in rules but missing in CONFLICTS_LOG.md: {missing_in_log}")
    missing_in_srs_conf = sorted(c for c in log_conflicts if c not in srs_text)
    if missing_in_srs_conf:
        errors.append(f"[CONFLICT_SRS] In CONFLICTS_LOG.md but missing in SRS.md: {missing_in_srs_conf}")

    for label, rset in (("BK-01", bk1_set), ("BK-02", bk2_set), ("BK-03", bk3_set), ("BK-04", bk4_set)):
        miss = sorted(r for r in rset if r not in srs_text)
        if miss:
            errors.append(f"[TRACEABILITY:{label}] Missing in SRS.md: {miss}")

    # Check 6: Input Schema Coverage
    prior_inputs = bk1_inputs | bk2_inputs | bk3_inputs
    all_inputs = prior_inputs | bk4_inputs
    missing_inputs = sorted(inp for inp in all_inputs if inp not in sec3_text)
    if missing_inputs:
        errors.append(f"[INPUT_SCHEMA_GAP] Missing from SRS.md Section 3: {missing_inputs}")

    bk4_reused = sorted(bk4_inputs & prior_inputs)
    bk4_new = sorted(bk4_inputs - prior_inputs)

    # Check 7: No Premature App Code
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

    # Open Questions summary
    oq_rows = re.findall(r"^\|\s*`(OQ-\d+)`\s*\|\s*`([A-Z]+)`\s*\|(.*)$", oq_text, flags=re.M)
    oq_by_sev = collections.Counter(r[1] for r in oq_rows)
    blocker_active = [
        r[0]
        for r in oq_rows
        if r[1] == "BLOCKER" and "RESOLVED" not in r[2].upper() and "ANSWERED_IN_BK03_PROFILE" not in r[2].upper() and "ANSWERED_IN_BK04_PROFILE" not in r[2].upper()
    ]
    blocker_resolved = [
        r[0]
        for r in oq_rows
        if r[1] == "BLOCKER"
        and (
            "RESOLVED" in r[2].upper()
            or "ANSWERED_IN_BK03_PROFILE" in r[2].upper()
            or "ANSWERED_IN_BK04_PROFILE" in r[2].upper()
        )
    ]

    combined_det = bk1_det + bk2_det + bk3_det + bk4_det
    print("=== STAGE 4 VERIFICATION SUMMARY ===")
    print(f"BK-01 pages (S1 gate) : {s1_max} / {p1_total}")
    print(f"BK-02 pages (S2 gate) : {s2_max} / {p2_total}")
    print(f"BK-03 pages (S3 gate) : {s3_max} / {p3_total}")
    print(
        f"BK-04 pages           : {s4_max} / {p4_total} "
        f"(native={m4['native_pages']}, native+image_ocr={m4['native_plus_image_ocr_pages']}, ocr={m4['ocr_pages']})"
    )
    print(f"YAML fences verified  : {len(yaml_fences)}")
    print(f"BK-01 rules           : {len(bk1_set)} {dict(bk1_det)} quotes(exact={bk1_exact}, adj={bk1_adj})")
    print(f"BK-02 rules           : {len(bk2_set)} {dict(bk2_det)} quotes(exact={bk2_exact}, adj={bk2_adj})")
    print(f"BK-03 rules           : {len(bk3_set)} {dict(bk3_det)} quotes(exact={bk3_exact}, adj={bk3_adj})")
    print(f"BK-04 rules           : {len(bk4_set)} {dict(bk4_det)} quotes(exact={bk4_exact}, adj={bk4_adj})")
    print(f"Combined rules        : {len(bk1_set) + len(bk2_set) + len(bk3_set) + len(bk4_set)} {dict(combined_det)}")
    print(
        f"FR counts             : BK-01={len(set(fr1_ids))}, BK-02={len(set(fr2_ids))}, "
        f"BK-03={len(set(fr3_ids))}, BK-04={len(set(fr4_ids))}, "
        f"total={len(set(fr1_ids)) + len(set(fr2_ids)) + len(set(fr3_ids)) + len(set(fr4_ids))}"
    )
    print(f"Conflicts logged      : {len(log_conflicts)} {sorted(log_conflicts)}")
    print(
        f"Unique inputs_required: total={len(all_inputs)} "
        f"(S1-S3={len(prior_inputs)}, BK-04 reused={len(bk4_reused)}, BK-04 new={len(bk4_new)})"
    )
    print(f"  BK-04 reused fields : {bk4_reused}")
    print(f"  BK-04 new fields    : {bk4_new}")
    print(f"Open Questions (OQ)   : {len(oq_rows)} {dict(oq_by_sev)}")
    print(f"BLOCKER active/resvd  : {len(blocker_active)} active {blocker_active}, {len(blocker_resolved)} resolved {blocker_resolved}")
    print(f"Warnings              : {len(warnings)}")
    for w in warnings:
        print(f"  WARN: {w}")
    print(f"Errors                : {len(errors)}")
    for e in errors:
        print(f"  FAIL: {e}")

    if errors:
        print("STAGE 4 VERIFICATION FAILED")
        return 1
    print("STAGE 4 VERIFICATION PASSED")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
