#!/usr/bin/env python3
"""Stage 1 Verification Script for BK-01 (Handbook of Vastu).

Checks:
1. Batch coverage (no PENDING batches; max page == manifest.json total_pages)
2. Required deliverable file existence and non-emptiness
3. Rule integrity, sequential IDs, RAW/Handbook parity, and verbatim quote matching
4. Banned vague word scan in rule logic fields and SRS Section 4
5. Traceability: every RULE-BK01-XXXX referenced in SRS.md (and Section 4)
6. Input schema coverage: every inputs_required field appears in SRS.md Section 3
7. No premature application code or extra Python scripts
"""

from __future__ import annotations

import collections
import json
import pathlib
import re
import sys
from typing import Dict, List, Tuple

ROOT = pathlib.Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
PAGES_DIR = ROOT / "workspace" / "bk01_pages"

REQUIRED_FILES = [
    DOCS / "SRS.md",
    DOCS / "VASTU_RULES_HANDBOOK.md",
    DOCS / "STATE.md",
    DOCS / "BOOK_INVENTORY.md",
    DOCS / "OPEN_QUESTIONS.md",
    DOCS / "GLOSSARY.md",
    DOCS / "RAW_EXTRACTIONS" / "BK-01_raw.md",
]

ALLOWED_PY_FILES = {
    (ROOT / "scripts" / "extract_bk01.py").resolve(),
    (ROOT / "scripts" / "verify_stage1.py").resolve(),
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
        inner = value[1:-1]
        inner = inner.replace('\\"', '"').replace("\\\\", "\\")
        return inner
    if len(value) >= 2 and value[0] == "'" and value[-1] == "'":
        return value[1:-1].replace("''", "'")
    return value


def extract_rule_blocks(markdown_text: str) -> List[Tuple[str, str]]:
    """Split markdown YAML rule blocks starting with `- rule_id: "RULE-BK01-XXXX"`."""
    blocks: List[Tuple[str, str]] = []
    current_id = None
    current_lines: List[str] = []
    in_yaml = False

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
        m = re.match(r'^-\s+rule_id:\s*"?(RULE-BK01-\d{4})"?\s*$', line)
        if m:
            if current_id is not None:
                blocks.append((current_id, "\n".join(current_lines)))
            current_id = m.group(1)
            current_lines = [line]
        elif current_id is not None:
            current_lines.append(line)

    if current_id is not None:
        blocks.append((current_id, "\n".join(current_lines)))
    return blocks


def parse_rule_fields(block_text: str) -> Dict[str, object]:
    """Parse key Stage 1 fields from a rule YAML block without fragile third-party assumptions."""
    fields: Dict[str, object] = {}
    lines = block_text.splitlines()
    i = 0
    while i < len(lines):
        line = lines[i]
        m = re.match(r"^(?:-\s+|\s{2})([a-z_]+):\s*(.*)$", line)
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
                    sm = re.match(r'^\s+-\s*(.+?)\s*$', sl)
                    if sm:
                        items.append(unquote(sm.group(1)))
                fields[key] = items
            else:
                fields[key] = "\n".join(sub_lines)
            continue
        fields[key] = unquote(rest)
        i += 1
    return fields


def check_banned(text: str, location: str, errors: List[str]) -> None:
    for label, pat in BANNED_PATTERNS:
        m = re.search(pat, text, flags=re.IGNORECASE)
        if m:
            snippet = text[max(0, m.start() - 30) : m.end() + 30].replace("\n", " ")
            errors.append(f"[BANNED_WORD] {location}: matched '{label}' -> ...{snippet}...")


def main() -> int:
    errors: List[str] = []
    warnings: List[str] = []

    # 1. File existence & non-empty
    for path in REQUIRED_FILES:
        if not path.exists():
            errors.append(f"[MISSING_FILE] {path.relative_to(ROOT)}")
        elif path.stat().st_size == 0:
            errors.append(f"[EMPTY_FILE] {path.relative_to(ROOT)}")

    manifest_path = PAGES_DIR / "manifest.json"
    if not manifest_path.exists():
        errors.append("[MISSING_FILE] workspace/bk01_pages/manifest.json")
        print("\n".join(errors))
        return 1

    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    total_pages = int(manifest["total_pages"])

    # 2. Batch coverage in STATE.md
    state_text = (DOCS / "STATE.md").read_text(encoding="utf-8")
    if re.search(r"\|\s*PENDING\s*\|", state_text):
        errors.append("[BATCH_COVERAGE] Found PENDING batch(es) in docs/STATE.md")
    page_nums = [int(n) for n in re.findall(r"p\.(\d{3})", state_text)]
    max_state_page = max(page_nums) if page_nums else 0
    if max_state_page != total_pages:
        errors.append(
            f"[BATCH_COVERAGE] Highest page in STATE.md ({max_state_page}) != manifest total_pages ({total_pages})"
        )

    # Load all page texts normalized
    page_texts: Dict[int, str] = {}
    for p in range(1, total_pages + 1):
        pp = PAGES_DIR / f"page_{p:03d}.txt"
        if not pp.exists():
            errors.append(f"[MISSING_PAGE] {pp.relative_to(ROOT)}")
            page_texts[p] = ""
        else:
            page_texts[p] = norm_ws(pp.read_text(encoding="utf-8", errors="replace"))

    # 3. Rule Integrity & Verbatim Quote Check
    hb_text = (DOCS / "VASTU_RULES_HANDBOOK.md").read_text(encoding="utf-8")
    raw_text = (DOCS / "RAW_EXTRACTIONS" / "BK-01_raw.md").read_text(encoding="utf-8")
    srs_text = (DOCS / "SRS.md").read_text(encoding="utf-8")
    oq_text = (DOCS / "OPEN_QUESTIONS.md").read_text(encoding="utf-8")

    hb_blocks = extract_rule_blocks(hb_text)
    raw_blocks = extract_rule_blocks(raw_text)

    hb_ids = [rid for rid, _ in hb_blocks]
    raw_ids = [rid for rid, _ in raw_blocks]

    hb_dups = [k for k, v in collections.Counter(hb_ids).items() if v > 1]
    raw_dups = [k for k, v in collections.Counter(raw_ids).items() if v > 1]
    if hb_dups:
        errors.append(f"[DUPLICATE_RULE_ID] Handbook duplicates: {hb_dups}")
    if raw_dups:
        errors.append(f"[DUPLICATE_RULE_ID] Raw extraction duplicates: {raw_dups}")

    hb_set = set(hb_ids)
    raw_set = set(raw_ids)
    if hb_set != raw_set:
        if raw_set - hb_set:
            errors.append(f"[PARITY_MISMATCH] In RAW but missing in Handbook: {sorted(raw_set - hb_set)}")
        if hb_set - raw_set:
            errors.append(f"[PARITY_MISMATCH] In Handbook but missing in RAW: {sorted(hb_set - raw_set)}")

    if hb_ids:
        nums = sorted(int(rid.split("-")[-1]) for rid in hb_set)
        expected = set(range(1, max(nums) + 1))
        gaps = sorted(expected - set(nums))
        if gaps:
            errors.append(f"[RULE_ID_GAP] Missing sequential numbers: {gaps}")

    det_counts: collections.Counter[str] = collections.Counter()
    all_inputs: set[str] = set()
    quote_exact_hits = 0
    quote_adj_hits = 0

    for rid, block in hb_blocks:
        f = parse_rule_fields(block)
        det = str(f.get("determinism_status", ""))
        det_counts[det] += 1

        for req in ("source_page", "citation", "verbatim_quote", "condition_expression", "inputs_required"):
            val = f.get(req)
            if not val:
                errors.append(f"[MISSING_FIELD] {rid}: missing or empty '{req}'")

        sp_str = str(f.get("source_page", ""))
        if not sp_str.isdigit():
            errors.append(f"[INVALID_PAGE] {rid}: source_page='{sp_str}'")
            sp = 0
        else:
            sp = int(sp_str)
            expected_cit = f"[BK-01 | p.{sp:03d}]"
            if str(f.get("citation", "")) != expected_cit:
                errors.append(f"[CITATION_MISMATCH] {rid}: citation='{f.get('citation')}' != '{expected_cit}'")

        vq = str(f.get("verbatim_quote", ""))
        vq_norm = norm_ws(vq)
        if vq_norm and sp > 0:
            word_count = len(vq_norm.split())
            if word_count < 6 or word_count > 20:
                warnings.append(f"[QUOTE_LEN] {rid}: {word_count} words (target 6-20): {vq}")
            if vq_norm in page_texts.get(sp, ""):
                quote_exact_hits += 1
            elif (vq_norm in page_texts.get(sp - 1, "")) or (vq_norm in page_texts.get(sp + 1, "")):
                quote_adj_hits += 1
                warnings.append(f"[QUOTE_ADJACENT_PAGE] {rid}: found on page adjacent to {sp}")
            else:
                errors.append(f"[QUOTE_MISMATCH] {rid} (p.{sp:03d}): not found -> {vq!r}")

        inputs_list = f.get("inputs_required")
        if isinstance(inputs_list, list):
            for field_name in inputs_list:
                all_inputs.add(field_name)

        # 4a. Banned words in Handbook rule logic fields (excluding verbatim_quote / book_rationale)
        for scan_key in ("condition_expression", "evaluation", "recommendations"):
            val = f.get(scan_key)
            if isinstance(val, str) and val:
                check_banned(val, f"{rid}.{scan_key}", errors)

    # 4b. Banned words in SRS.md Section 4
    sec3_match = re.search(r"## 3\. Input Data Model.*?(?=## 4\. Functional Requirements)", srs_text, re.S)
    sec4_match = re.search(r"## 4\. Functional Requirements.*?(?=## 5\. Non-Functional Requirements)", srs_text, re.S)
    if not sec3_match:
        errors.append("[SRS_SECTION] Missing Section 3 in docs/SRS.md")
    if not sec4_match:
        errors.append("[SRS_SECTION] Missing Section 4 in docs/SRS.md")
    sec3_text = sec3_match.group(0) if sec3_match else ""
    sec4_text = sec4_match.group(0) if sec4_match else ""

    if sec4_text:
        check_banned(sec4_text, "SRS.md Section 4", errors)

    # 5. Traceability Check
    missing_in_srs = sorted(rid for rid in hb_set if rid not in srs_text)
    if missing_in_srs:
        errors.append(f"[TRACEABILITY_SRS] Rules missing from SRS.md: {missing_in_srs}")
    missing_in_sec4 = sorted(rid for rid in hb_set if rid not in sec4_text)
    if missing_in_sec4:
        errors.append(f"[TRACEABILITY_SEC4] Rules missing from SRS.md Section 4: {missing_in_sec4}")

    # 6. Input Schema Coverage Check
    missing_inputs = sorted(inp for inp in all_inputs if inp not in sec3_text)
    if missing_inputs:
        errors.append(f"[INPUT_SCHEMA_GAP] inputs_required missing from SRS.md Section 3: {missing_inputs}")

    # 7. No Premature App Code / Extra Python Files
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

    # Summary stats
    fr_ids = re.findall(r"^####\s*`(FR-BK01-\d{3})`", srs_text, flags=re.M)
    fr_dups = [k for k, v in collections.Counter(fr_ids).items() if v > 1]
    if fr_dups:
        errors.append(f"[DUPLICATE_FR_ID] SRS duplicates: {fr_dups}")
    fr_nums = sorted(int(x.split("-")[-1]) for x in set(fr_ids))
    fr_gaps = sorted(set(range(1, max(fr_nums) + 1)) - set(fr_nums)) if fr_nums else []
    if fr_gaps:
        errors.append(f"[FR_ID_GAP] Missing sequential FR numbers: {fr_gaps}")

    oq_rows = re.findall(r"^\|\s*`(OQ-\d+)`\s*\|\s*`([A-Z]+)`\s*\|(.*)$", oq_text, flags=re.M)
    oq_by_sev = collections.Counter(r[1] for r in oq_rows)
    blocker_active = [r[0] for r in oq_rows if r[1] == "BLOCKER" and "RESOLVED" not in r[2].upper()]
    blocker_resolved = [r[0] for r in oq_rows if r[1] == "BLOCKER" and "RESOLVED" in r[2].upper()]

    print("=== STAGE 1 VERIFICATION SUMMARY ===")
    print(f"Split pages processed : {max_state_page} / {total_pages}")
    print(f"Rules in Handbook/RAW : {len(hb_ids)} / {len(raw_ids)}")
    print(f"Determinism breakdown : {dict(det_counts)}")
    print(f"Quote matches         : exact={quote_exact_hits}, adjacent={quote_adj_hits}")
    print(f"Unique inputs_required: {len(all_inputs)}")
    print(f"Functional Reqs (FR)  : {len(fr_ids)} (max={max(fr_nums) if fr_nums else 0})")
    print(f"Open Questions (OQ)   : {len(oq_rows)} {dict(oq_by_sev)}")
    print(f"BLOCKER active/resvd  : {len(blocker_active)} active {blocker_active}, {len(blocker_resolved)} resolved {blocker_resolved}")
    print(f"Warnings              : {len(warnings)}")
    for w in warnings:
        print(f"  WARN: {w}")
    print(f"Errors                : {len(errors)}")
    for e in errors:
        print(f"  FAIL: {e}")

    if errors:
        print("STAGE 1 VERIFICATION FAILED")
        return 1
    print("STAGE 1 VERIFICATION PASSED")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
