"""Pure-Python deterministic 45-object CAD catalog and auto-placement solver."""

from .catalog import (
    CATALOG_BY_CODE,
    COMMERCIAL_PACK,
    ESSENTIAL_HOME_PACK,
    build_placement_entity,
    get_catalog_item,
    list_catalog_items,
)
from .catalog_data import CATALOG_ITEMS, CatalogItem
from .solver import auto_place_objects, evaluate_object_zones

__all__ = [
    "CATALOG_ITEMS",
    "CATALOG_BY_CODE",
    "CatalogItem",
    "ESSENTIAL_HOME_PACK",
    "COMMERCIAL_PACK",
    "get_catalog_item",
    "list_catalog_items",
    "build_placement_entity",
    "evaluate_object_zones",
    "auto_place_objects",
]
