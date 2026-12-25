"""Lookup helpers binding the 45-object CAD catalog to rules_registry.json."""

from __future__ import annotations

from typing import Any, Dict, List, Mapping, Tuple

from ..models import PADA_32
from ..registry import load_registry
from .catalog_data import (
    BK01_OVERRIDES,
    BK06_OVERRIDES,
    CATALOG_ITEMS,
    MODERN_SPECS,
    CatalogItem,
    ProfileSpec,
)

CATALOG_BY_CODE: Dict[str, CatalogItem] = {item.code: item for item in CATALOG_ITEMS}

ESSENTIAL_HOME_PACK: Tuple[str, ...] = ("GAT", "TMP", "STV", "SNK", "REF", "TLT", "BED", "SAF")
COMMERCIAL_PACK: Tuple[str, ...] = ("REG", "CNF", "DGN", "TRF", "HTP", "LTP", "SOL")

_DIR_8_MAP: Mapping[str, str] = {
    "N": "N", "NNE": "NE", "NE": "NE", "ENE": "E",
    "E": "E", "ESE": "SE", "SE": "SE", "SSE": "S",
    "S": "S", "SSW": "SW", "SW": "SW", "WSW": "W",
    "W": "W", "WNW": "W", "NW": "NW", "NNW": "N",
}


def zone_16_to_dir_8(zone_16: str) -> str:
    """Map a 16-zone code onto canonical 8-direction enum."""
    return _DIR_8_MAP.get(zone_16, "N")


def get_catalog_item(item_code: str) -> CatalogItem:
    """Return catalog item by 3-letter uppercase code, raising ValueError if unknown."""
    key = str(item_code or "").strip().upper()
    if key not in CATALOG_BY_CODE:
        raise ValueError(f"Unknown catalog item code: '{item_code}'")
    return CATALOG_BY_CODE[key]


def resolve_profile_spec(item_code: str, tradition_profile: str) -> ProfileSpec:
    """Resolve ideal, acceptable, avoid zone tuples and verified rule IDs for active profile."""
    code = get_catalog_item(item_code).code
    if "BK-06" in tradition_profile and code in BK06_OVERRIDES:
        return BK06_OVERRIDES[code]
    if "BK-01" in tradition_profile and code in BK01_OVERRIDES:
        return BK01_OVERRIDES[code]
    return MODERN_SPECS[code]


def resolve_citations(rule_ids: Tuple[str, ...]) -> List[str]:
    """Fetch exact source citations dynamically from rules_registry.json."""
    reg = load_registry()
    cites: List[str] = []
    for rid in rule_ids:
        if rid in reg.rules_by_id:
            cite = str(reg.get(rid).get("citation", ""))
            if cite and cite not in cites:
                cites.append(cite)
    return cites


def serialize_catalog_item(item: CatalogItem) -> Dict[str, Any]:
    """Serialize one catalog entry to a JSON-safe dictionary."""
    spec = MODERN_SPECS[item.code]
    return {
        "code": item.code,
        "name": item.name,
        "category": item.category,
        "canonical_entity": item.canonical_entity,
        "schema_type": item.schema_type,
        "footprint_m": list(item.footprint_m),
        "element_affinity": item.element_affinity,
        "grounding_tier": item.grounding_tier,
        "rule_ids": list(spec[3]),
        "citations": resolve_citations(spec[3]),
        "priority": item.priority,
    }


def list_catalog_items() -> Dict[str, Any]:
    """Return full 45-object catalog grouped into RES (33) and COM (12)."""
    all_items = [serialize_catalog_item(it) for it in CATALOG_ITEMS]
    res = [it for it in all_items if it["category"] == "RES"]
    com = [it for it in all_items if it["category"] == "COM"]
    return {
        "total": len(all_items),
        "res_count": len(res),
        "com_count": len(com),
        "items": all_items,
        "groups": {"RES": res, "COM": com},
        "packs": {
            "ESSENTIAL_HOME": list(ESSENTIAL_HOME_PACK),
            "COMMERCIAL_IND": list(COMMERCIAL_PACK),
        },
    }


def _nearest_wall_side(pt: Tuple[float, float], centroid: Tuple[float, float]) -> str:
    dx, dy = pt[0] - centroid[0], pt[1] - centroid[1]
    if abs(dx) >= abs(dy):
        return "E" if dx >= 0 else "W"
    return "N" if dy >= 0 else "S"


def build_placement_entity(item: CatalogItem, xy: Tuple[float, float], meta: Dict[str, Any]) -> Dict[str, Any]:
    """Construct a schema-valid property_input openings[] or fixtures[] dict for one placement."""
    px, py = round(float(xy[0]), 4), round(float(xy[1]), 4)
    zone_16 = str(meta["zone_16"])
    attrs = {
        "catalog_code": item.code,
        "category": item.category,
        "label": item.name,
        "rotation_deg": float(meta.get("rotation_deg", 0.0)),
        "footprint_m": list(item.footprint_m),
        "grounding_tier": item.grounding_tier,
    }
    if item.canonical_entity == "opening":
        wall_side = _nearest_wall_side((px, py), meta["centroid_xy"])
        return {
            "id": str(meta["entity_id"]),
            "kind": item.schema_type,
            "is_main_entrance": item.code == "GAT",
            "wall_side": wall_side,
            "midpoint_xy": [px, py],
            "attributes": attrs,
        }
    return {
        "id": str(meta["entity_id"]),
        "type": item.schema_type,
        "position_xy": [px, py],
        "direction_8": zone_16_to_dir_8(zone_16),
        "zone_16": zone_16,
        "element_5": item.element_affinity,
        "attributes": attrs,
    }


def ideal_padas_for_profile(tradition_profile: str) -> Tuple[str, ...]:
    """Return ideal 32-pada entrance codes for active school profile."""
    if "BK-06" in tradition_profile:
        return ("E2", "E3", "S4", "W5", "N3", "N4", "N5")
    if "BK-01" in tradition_profile:
        return ("N4", "N5", "E3", "E4", "S3", "W3")
    return tuple(p for p in PADA_32 if p in ("E3", "E4", "S2", "S3", "S4", "W3", "N3", "N4", "N5", "N8"))
