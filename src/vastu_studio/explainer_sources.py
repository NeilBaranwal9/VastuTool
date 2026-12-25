"""Read-only dynamic source loaders for GLOSSARY, CONFLICTS_LOG, ADR, and rule registry."""

from __future__ import annotations

import pathlib
import re
from dataclasses import dataclass
from functools import lru_cache
from typing import Any, Dict, List

from vastu_core.registry import load_registry

REPO_ROOT = pathlib.Path(__file__).resolve().parents[2]
DOCS_DIR = REPO_ROOT / "docs"
GLOSSARY_PATH = DOCS_DIR / "GLOSSARY.md"
CONFLICTS_PATH = DOCS_DIR / "CONFLICTS_LOG.md"
ADR_PATH = DOCS_DIR / "ADR.md"

_GLOSSARY_ROW_RE = re.compile(r"^\|\s*`?([^|`]+?)`?\s*\|\s*(.+?)\s*\|\s*(.+?)\s*\|\s*$")
_CONFLICT_ROW_RE = re.compile(r"^\|\s*`?(CONFLICT-\d{3})`?\s*\|\s*`?([^|`]+?)`?\s*\|\s*(.+?)\s*\|\s*(.+?)\s*\|\s*(.+?)\s*\|\s*`?([^|`]+?)`?\s*\|\s*$")
_ADR_HEAD_RE = re.compile(r"^##\s+`?(ADR-\d{3})`?\s+[—-]\s+(.+?)\s*$")
_CONFIG_FLAG_RE = re.compile(r"engine_config\.([a-z0-9_]+)")
_BULLET_RE = re.compile(r"^-\s+\*\*([^*]+?):\*\*\s*(.*)$")


@dataclass(frozen=True)
class GlossaryEntry:
    term: str
    definition: str
    citation: str

    def to_dict(self) -> Dict[str, str]:
        return {"term": self.term, "definition": self.definition, "citation": self.citation}


@dataclass(frozen=True)
class ConflictEntry:
    conflict_id: str
    domain: str
    position_a: str
    position_b: str
    config_flag: str
    status: str

    def to_dict(self) -> Dict[str, str]:
        return {
            "conflict_id": self.conflict_id,
            "domain": self.domain,
            "position_a": self.position_a,
            "position_b": self.position_b,
            "config_flag": self.config_flag,
            "status": self.status,
        }


@dataclass(frozen=True)
class AdrEntry:
    adr_id: str
    title: str
    status: str
    linked_oq: str
    decision: str
    config_flags: tuple[str, ...]
    flag_summary: str

    def to_dict(self) -> Dict[str, Any]:
        return {
            "adr_id": self.adr_id,
            "title": self.title,
            "status": self.status,
            "linked_oq": self.linked_oq,
            "decision": self.decision,
            "config_flags": list(self.config_flags),
            "flag_summary": self.flag_summary,
        }


def _clean_md(text: str) -> str:
    return text.replace("`", "").strip()


@lru_cache(maxsize=1)
def load_glossary() -> Dict[str, GlossaryEntry]:
    """Parse docs/GLOSSARY.md dynamically into an ordered dict keyed by normalized term."""
    if not GLOSSARY_PATH.is_file():
        return {}
    entries: Dict[str, GlossaryEntry] = {}
    for raw in GLOSSARY_PATH.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line.startswith("|") or line.startswith(("| Term", "| ---")):
            continue
        match = _GLOSSARY_ROW_RE.match(line)
        if match is None:
            continue
        term = _clean_md(match.group(1))
        entries[term.lower()] = GlossaryEntry(term=term, definition=_clean_md(match.group(2)), citation=_clean_md(match.group(3)))
    return entries


def list_glossary() -> List[Dict[str, str]]:
    """Return all parsed glossary terms as JSON-serializable dicts."""
    return [entry.to_dict() for entry in load_glossary().values()]


@lru_cache(maxsize=1)
def load_conflicts() -> Dict[str, ConflictEntry]:
    """Parse docs/CONFLICTS_LOG.md dynamically into ConflictEntry records."""
    if not CONFLICTS_PATH.is_file():
        return {}
    out: Dict[str, ConflictEntry] = {}
    for raw in CONFLICTS_PATH.read_text(encoding="utf-8").splitlines():
        match = _CONFLICT_ROW_RE.match(raw.strip())
        if match is None:
            continue
        cid = match.group(1)
        out[cid] = ConflictEntry(
            conflict_id=cid,
            domain=_clean_md(match.group(2)),
            position_a=_clean_md(match.group(3)),
            position_b=_clean_md(match.group(4)),
            config_flag=_clean_md(match.group(5)),
            status=_clean_md(match.group(6)),
        )
    return out


def _split_adr_sections(text: str) -> List[tuple[str, str, List[str]]]:
    sections: List[tuple[str, str, List[str]]] = []
    cur_id, cur_title, cur_lines = "", "", []
    for line in text.splitlines():
        head = _ADR_HEAD_RE.match(line.strip())
        if head:
            if cur_id:
                sections.append((cur_id, cur_title, cur_lines))
            cur_id, cur_title, cur_lines = head.group(1), _clean_md(head.group(2)), []
        elif cur_id:
            cur_lines.append(line)
    if cur_id:
        sections.append((cur_id, cur_title, cur_lines))
    return sections


def _parse_adr_body(adr_id: str, title: str, lines: List[str]) -> AdrEntry:
    fields: Dict[str, List[str]] = {}
    active = ""
    for raw in lines:
        bullet = _BULLET_RE.match(raw.strip())
        if bullet:
            active = bullet.group(1).strip().lower()
            fields[active] = [bullet.group(2).strip()]
        elif active and raw.strip() and not raw.strip().startswith("---"):
            fields[active].append(raw.strip())
    flag_text = _clean_md(" ".join(fields.get("engine config flag & default", [])))
    flags = tuple(sorted(set(_CONFIG_FLAG_RE.findall(flag_text))))
    return AdrEntry(
        adr_id=adr_id,
        title=title,
        status=_clean_md(" ".join(fields.get("status", []))),
        linked_oq=_clean_md(" ".join(fields.get("linked oq / conflicts", []))),
        decision=_clean_md(" ".join(fields.get("decision", []))),
        config_flags=flags,
        flag_summary=flag_text,
    )


@lru_cache(maxsize=1)
def load_adrs() -> Dict[str, AdrEntry]:
    """Parse docs/ADR.md dynamically into AdrEntry records."""
    if not ADR_PATH.is_file():
        return {}
    raw = ADR_PATH.read_text(encoding="utf-8")
    return {aid: _parse_adr_body(aid, title, lines) for aid, title, lines in _split_adr_sections(raw)}


def load_rules_map() -> Dict[str, Dict[str, Any]]:
    """Return read-only rule registry dictionary indexed by RULE-BKXX-XXXX."""
    return load_registry().rules_by_id


def source_counts() -> Dict[str, int]:
    """Return live counts across all dynamically loaded reference sources."""
    return {
        "rules": len(load_rules_map()),
        "glossary_terms": len(load_glossary()),
        "conflicts": len(load_conflicts()),
        "adrs": len(load_adrs()),
    }
