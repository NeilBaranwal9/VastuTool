"""Static definitions for the 45-object Residential & Commercial CAD catalog.

Every rule_id in RULE_HINTS is verified verbatim against rules/rules_registry.json.
Grounding tiers strictly separate explicit corpus rules from element-derived mappings.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, Tuple

DIRECT = "DIRECT_CORPUS_RULE"
DERIVED = "ELEMENT_AND_ACTIVITY_DERIVED"


@dataclass(frozen=True)
class CatalogItem:
    code: str
    name: str
    category: str  # RES | COM
    canonical_entity: str  # fixture | opening
    schema_type: str
    footprint_m: Tuple[float, float]
    element_affinity: str  # WATER | AIR | FIRE | EARTH | SPACE
    grounding_tier: str  # DIRECT_CORPUS_RULE | ELEMENT_AND_ACTIVITY_DERIVED
    priority: int  # lower = placed first in auto_place_objects


# Exact 33 Residential + 12 Commercial/Industrial = 45 objects.
CATALOG_ITEMS: Tuple[CatalogItem, ...] = (
    # --- RESIDENTIAL (33) ---
    CatalogItem("GAT", "Main Gate / Entrance", "RES", "opening", "GATE", (1.5, 0.2), "SPACE", DIRECT, 1),
    CatalogItem("TMP", "Temple / Pooja Mandir", "RES", "fixture", "POOJA_MANDIR", (0.9, 0.6), "WATER", DIRECT, 2),
    CatalogItem("STV", "Stove / Gas Burner", "RES", "fixture", "STOVE", (0.8, 0.6), "FIRE", DIRECT, 3),
    CatalogItem("TLT", "Toilet / WC", "RES", "fixture", "TOILET", (0.7, 0.7), "EARTH", DIRECT, 4),
    CatalogItem("TNK", "Water Tank", "RES", "fixture", "WATER_TANK", (1.2, 1.2), "WATER", DIRECT, 5),
    CatalogItem("SAF", "Safe / Cash Locker", "RES", "fixture", "SAFE", (0.6, 0.5), "EARTH", DIRECT, 6),
    CatalogItem("BED", "Bed", "RES", "fixture", "BED", (2.0, 1.8), "EARTH", DIRECT, 7),
    CatalogItem("WRD", "Wardrobe / Heavy Storage", "RES", "fixture", "WARDROBE", (1.8, 0.6), "EARTH", DIRECT, 8),
    CatalogItem("SNK", "Sink / Washbasin", "RES", "fixture", "SINK", (0.7, 0.5), "WATER", DIRECT, 9),
    CatalogItem("REF", "Refrigerator", "RES", "fixture", "FRIDGE", (0.75, 0.7), "AIR", DIRECT, 10),
    CatalogItem("SHW", "Shower", "RES", "fixture", "SHOWER", (0.9, 0.9), "WATER", DIRECT, 11),
    CatalogItem("BTH", "Bathtub", "RES", "fixture", "BATHTUB", (1.7, 0.8), "WATER", DIRECT, 12),
    CatalogItem("WSH", "Washing Machine", "RES", "fixture", "WASHING_MACHINE", (0.65, 0.65), "AIR", DIRECT, 13),
    CatalogItem("HTR", "Heater / Geyser", "RES", "fixture", "GEYSER", (0.5, 0.4), "FIRE", DIRECT, 14),
    CatalogItem("SMK", "Kitchen Chimney / Exhaust", "RES", "fixture", "EXHAUST", (0.8, 0.5), "FIRE", DIRECT, 15),
    CatalogItem("CAR", "Car Parking / Garage", "RES", "fixture", "PARKING", (2.6, 4.8), "AIR", DIRECT, 16),
    CatalogItem("DSK", "Study / Work Desk", "RES", "fixture", "STUDY_DESK", (1.2, 0.6), "WATER", DIRECT, 17),
    CatalogItem("BKS", "Bookshelf / Study Rack", "RES", "fixture", "BOOKSHELF", (1.0, 0.35), "SPACE", DIRECT, 18),
    CatalogItem("SOF", "Sofa / Seating", "RES", "fixture", "SOFA", (2.1, 0.9), "EARTH", DIRECT, 19),
    CatalogItem("DNT", "Dining Table", "RES", "fixture", "DINING_TABLE", (1.6, 0.9), "SPACE", DIRECT, 20),
    CatalogItem("CHR", "Chair", "RES", "fixture", "CHAIR", (0.55, 0.55), "AIR", DIRECT, 21),
    CatalogItem("OFC", "Office Chair / Home Office", "RES", "fixture", "OFFICE_CHAIR", (0.65, 0.65), "SPACE", DERIVED, 22),
    CatalogItem("TVU", "TV Unit", "RES", "fixture", "TV_UNIT", (1.5, 0.45), "FIRE", DERIVED, 23),
    CatalogItem("AIR", "Air Conditioner", "RES", "fixture", "AIR_CONDITIONER", (0.9, 0.3), "AIR", DERIVED, 24),
    CatalogItem("TRE", "Tree / Plant", "RES", "fixture", "TREE", (1.0, 1.0), "AIR", DIRECT, 25),
    CatalogItem("FNT", "Water Fountain", "RES", "fixture", "FOUNTAIN", (0.9, 0.9), "WATER", DIRECT, 26),
    CatalogItem("SHR", "Shoe Rack", "RES", "fixture", "SHOE_RACK", (0.9, 0.35), "EARTH", DIRECT, 27),
    CatalogItem("CLK", "Wall Clock", "RES", "fixture", "WALL_CLOCK", (0.4, 0.15), "WATER", DIRECT, 28),
    CatalogItem("BIN", "Dustbin / Trash", "RES", "fixture", "DUSTBIN", (0.4, 0.4), "EARTH", DIRECT, 29),
    CatalogItem("MUS", "Music / Audio System", "RES", "fixture", "AUDIO_SYSTEM", (0.8, 0.4), "AIR", DERIVED, 30),
    CatalogItem("MED", "Medicine Cabinet", "RES", "fixture", "MEDICINE_CABINET", (0.5, 0.25), "WATER", DIRECT, 31),
    CatalogItem("CRK", "Crockery Unit", "RES", "fixture", "CROCKERY_UNIT", (1.1, 0.45), "SPACE", DERIVED, 32),
    CatalogItem("CPU", "Computer / Workstation", "RES", "fixture", "COMPUTER", (0.9, 0.6), "FIRE", DERIVED, 33),
    # --- COMMERCIAL / INDUSTRIAL (12) ---
    CatalogItem("REG", "Cash Register / Reception", "COM", "fixture", "CASH_SAFE", (1.4, 0.7), "WATER", DIRECT, 10),
    CatalogItem("CNF", "Conference / Boardroom Table", "COM", "fixture", "CONFERENCE_TABLE", (2.8, 1.2), "EARTH", DIRECT, 11),
    CatalogItem("DGN", "DG Set / Generator", "COM", "fixture", "GENERATOR", (2.2, 1.2), "FIRE", DIRECT, 12),
    CatalogItem("TRF", "Transformer", "COM", "fixture", "TRANSFORMER", (1.8, 1.4), "FIRE", DIRECT, 13),
    CatalogItem("HTP", "HT Electrical Panel", "COM", "fixture", "ELECTRICAL_PANEL", (1.2, 0.7), "FIRE", DIRECT, 14),
    CatalogItem("SUB", "Electrical Substation", "COM", "fixture", "ELECTRICAL_PANEL", (2.4, 2.0), "FIRE", DIRECT, 15),
    CatalogItem("CHM", "Industrial Chimney / Furnace", "COM", "fixture", "BOILER", (1.8, 1.8), "FIRE", DIRECT, 16),
    CatalogItem("LTP", "LT Panel / Inverter / Battery", "COM", "fixture", "ELECTRICAL_PANEL", (1.0, 0.6), "FIRE", DERIVED, 17),
    CatalogItem("CHL", "Chiller / Cold Unit", "COM", "fixture", "COLD_STORAGE", (1.6, 1.2), "AIR", DERIVED, 18),
    CatalogItem("SOL", "Solar Panel Array", "COM", "fixture", "SOLAR_PANEL", (2.0, 1.4), "FIRE", DERIVED, 19),
    CatalogItem("STK", "Tower / Mast / Stack", "COM", "fixture", "HEAVY_MACHINERY", (1.4, 1.4), "EARTH", DERIVED, 20),
    CatalogItem("AMB", "Emergency / Ambulance Bay", "COM", "fixture", "PARKING", (2.8, 5.2), "AIR", DERIVED, 21),
)

# Per-item rule citations (verified in rules/rules_registry.json) & BK-01/BK-02/BK-06 zone sets.
# tuple layout: (ideal_zones, acceptable_zones, avoid_zones, rule_ids)
ProfileSpec = Tuple[Tuple[str, ...], Tuple[str, ...], Tuple[str, ...], Tuple[str, ...]]

_FIRE_CORE = (("SE", "SSE"), ("S", "NW"), ("NE", "NNE", "SW"))
_WATER_CORE = (("N", "NE", "NNE"), ("E", "ENE"), ("SE", "S", "SW"))
_EARTH_HEAVY = (("SW", "S", "SSW"), ("W", "WSW"), ("NE", "NNE", "N"))
_AIR_LIGHT = (("NW", "WNW", "E"), ("N", "NE"), ("SW", "SSW"))
_WASTE_BK02 = (("SSW", "WNW"), ("W", "NW"), ("NE", "SE", "SW"))

MODERN_SPECS: Dict[str, ProfileSpec] = {
    "GAT": (("N", "ENE", "E", "SE", "S", "W"), ("SSE", "NW", "NNW"), ("NE", "SSW", "SW", "WNW"), ("RULE-BK03-0011", "RULE-BK03-0012", "RULE-BK03-0013", "RULE-BK03-0014")),
    "TMP": (("NE", "N", "E"), ("NNE", "ENE"), ("SSW", "SW", "SE", "WNW"), ("RULE-BK02-0005", "RULE-BK03-0008")),
    "STV": (*_FIRE_CORE, ("RULE-BK02-0005", "RULE-BK03-0008", "RULE-BK03-0002")),
    "TLT": (*_WASTE_BK02, ("RULE-BK02-0005", "RULE-BK03-0009")),
    "TNK": (("N", "NE", "W"), ("NNE", "WSW", "NW"), ("SE", "SSE", "S", "SW"), ("RULE-BK02-0004", "RULE-BK03-0004", "RULE-BK03-0008")),
    "SAF": (("W", "N"), ("SW", "S", "WSW"), ("SSW", "WNW", "SE", "NE"), ("RULE-BK02-0005", "RULE-BK03-0008", "RULE-BK03-0009")),
    "BED": (("S", "SW", "W"), ("WSW", "SSE", "NNE"), ("NE", "SSW", "WNW", "ESE"), ("RULE-BK02-0005", "RULE-BK03-0009")),
    "WRD": (*_EARTH_HEAVY, ("RULE-BK02-0005", "RULE-BK03-0009")),
    "SNK": (*_WATER_CORE, ("RULE-BK02-0004", "RULE-BK03-0004", "RULE-BK03-0008")),
    "REF": (("NW", "SE", "W"), ("SSE", "S", "WNW"), ("NE", "NNE", "SW"), ("RULE-BK02-0004", "RULE-BK03-0008")),
    "SHW": (("N", "NE", "WNW"), ("E", "NNE", "NW"), ("SE", "S", "SW"), ("RULE-BK02-0004", "RULE-BK03-0004", "RULE-BK03-0008")),
    "BTH": (("N", "NE", "E"), ("NW", "WNW"), ("SE", "S", "SW"), ("RULE-BK02-0004", "RULE-BK03-0004", "RULE-BK03-0008")),
    "WSH": (("ESE", "WNW"), ("NW", "NNW"), ("NE", "NNE", "SW"), ("RULE-BK03-0008", "RULE-BK03-0009")),
    "HTR": (*_FIRE_CORE, ("RULE-BK02-0004", "RULE-BK03-0002", "RULE-BK03-0008")),
    "SMK": (*_FIRE_CORE, ("RULE-BK02-0004", "RULE-BK03-0002", "RULE-BK03-0008")),
    "CAR": (("NW", "E", "N"), ("WNW", "ENE"), ("NE", "SW", "SSW"), ("RULE-BK02-0005", "RULE-BK03-0009")),
    "DSK": (("W", "N", "E"), ("NE", "NNE", "SW"), ("SSW", "WNW", "ESE"), ("RULE-BK02-0005", "RULE-BK03-0008", "RULE-BK03-0009")),
    "BKS": (("W", "SW", "NE"), ("N", "WSW", "S"), ("SSW", "WNW", "SE"), ("RULE-BK02-0005", "RULE-BK03-0009")),
    "SOF": (("SW", "S", "W"), ("N", "E", "NW"), ("SSW", "ESE"), ("RULE-BK02-0005", "RULE-BK03-0009")),
    "DNT": (("W", "E", "N"), ("NW", "S", "SSE"), ("SSW", "WNW"), ("RULE-BK02-0005", "RULE-BK03-0008")),
    "CHR": (("W", "SW", "N"), ("E", "S", "NW"), ("SSW", "ESE"), ("RULE-BK02-0005", "RULE-BK03-0009")),
    "OFC": (("N", "E", "SW"), ("W", "NNE", "NE"), ("SSW", "WNW"), ("RULE-BK02-0005", "RULE-BK03-0008")),
    "TVU": (("SE", "E", "NW"), ("S", "W", "N"), ("NE", "SW"), ("RULE-BK02-0004", "RULE-BK03-0008")),
    "AIR": (("NW", "WNW", "N"), ("E", "W", "SE"), ("NE", "SW"), ("RULE-BK02-0004", "RULE-BK03-0005", "RULE-BK03-0009")),
    "TRE": (("E", "N", "ENE"), ("NW", "NNW"), ("SW", "SE", "NE"), ("RULE-BK03-0005", "RULE-BK03-0008")),
    "FNT": (*_WATER_CORE, ("RULE-BK03-0004", "RULE-BK03-0008")),
    "SHR": (("SW", "W", "NW"), ("WNW", "SSW"), ("NE", "NNE", "SE", "N"), ("RULE-BK02-0004", "RULE-BK03-0009")),
    "CLK": (("N", "E", "NE"), ("NNE", "ENE"), ("S", "SSW", "SW"), ("RULE-BK02-0004", "RULE-BK03-0008")),
    "BIN": (*_WASTE_BK02, ("RULE-BK02-0005", "RULE-BK03-0009")),
    "MUS": (("NW", "SE", "E"), ("W", "N", "NNW"), ("NE", "SW"), ("RULE-BK02-0004", "RULE-BK03-0009")),
    "MED": (("NNE", "NE", "N"), ("E", "ENE"), ("SSW", "SW", "SE", "WNW"), ("RULE-BK02-0005", "RULE-BK03-0008")),
    "CRK": (("W", "WSW", "NW"), ("S", "E", "SSE"), ("NE", "SSW"), ("RULE-BK02-0004", "RULE-BK03-0009")),
    "CPU": (("SE", "E", "W"), ("N", "NW", "NE"), ("SSW", "SW"), ("RULE-BK02-0004", "RULE-BK03-0002", "RULE-BK03-0008")),
    "REG": (("N", "W", "E"), ("NE", "SW"), ("SSW", "WNW", "SE"), ("RULE-BK02-0005", "RULE-BK03-0008")),
    "CNF": (("SW", "S", "W"), ("NW", "N", "E"), ("SSW", "WNW"), ("RULE-BK02-0005", "RULE-BK03-0009")),
    "DGN": (*_FIRE_CORE, ("RULE-BK02-0005", "RULE-BK03-0008")),
    "TRF": (*_FIRE_CORE, ("RULE-BK02-0005", "RULE-BK03-0008")),
    "HTP": (*_FIRE_CORE, ("RULE-BK02-0005", "RULE-BK03-0008")),
    "SUB": (*_FIRE_CORE, ("RULE-BK02-0005", "RULE-BK03-0008")),
    "CHM": (*_FIRE_CORE, ("RULE-BK02-0005", "RULE-BK03-0002")),
    "LTP": (*_FIRE_CORE, ("RULE-BK02-0005", "RULE-BK03-0002")),
    "CHL": (("NW", "WNW"), ("NNW", "W"), ("SE", "SSE", "S", "NE"), ("RULE-BK02-0005", "RULE-BK03-0009")),
    "SOL": (("SE", "S", "SSE"), ("SW", "W"), ("NE", "NNE", "N"), ("RULE-BK02-0004", "RULE-BK03-0002", "RULE-BK03-0008")),
    "STK": (*_EARTH_HEAVY, ("RULE-BK02-0005", "RULE-BK03-0003")),
    "AMB": (*_AIR_LIGHT, ("RULE-BK02-0005", "RULE-BK03-0005")),
}

# Explicit overrides only where classical texts diverge from modern 16-zone rules.
BK01_OVERRIDES: Dict[str, ProfileSpec] = {
    "TMP": (("NE", "N", "E"), ("NNE", "ENE"), ("SW", "SE", "S"), ("RULE-BK01-0131",)),
    "STV": (("SE",), ("NW",), ("NE", "SW", "N"), ("RULE-BK01-0121", "RULE-BK01-0122")),
    "TLT": (("NW",), ("SE",), ("NE", "SW"), ("RULE-BK01-0090", "RULE-BK01-0135")),
    "WSH": (("SE", "NW"), ("E", "N"), ("NE", "SW"), ("RULE-BK01-0114",)),
    "TNK": (("SW", "NE"), ("W", "N"), ("SE", "S"), ("RULE-BK01-0002", "RULE-BK01-0142")),
    "SAF": (("N", "SW"), ("W", "S"), ("SE", "NE"), ("RULE-BK01-0083", "RULE-BK01-0109")),
    "BED": (("SW", "S", "W"), ("NW", "E"), ("NE", "SE"), ("RULE-BK01-0109",)),
    "CAR": (("N", "E", "NW"), ("SE",), ("NE", "SW"), ("RULE-BK01-0086", "RULE-BK01-0143")),
    "GAT": (("N", "E", "S", "W"), ("NE", "NW"), ("SW", "SE"), ("RULE-BK01-0150",)),
    "HTR": (("SE",), ("S", "NW"), ("NE", "SW"), ("RULE-BK01-0113",)),
    "SNK": (("NE", "N", "E"), ("NNE", "NW"), ("SW", "SE"), ("RULE-BK01-0122",)),
    "DSK": (("E", "N", "NE"), ("W", "NW"), ("S", "SW"), ("RULE-BK01-0117",)),
    "SOF": (("SW", "S", "W"), ("N", "E"), ("NE",), ("RULE-BK01-0129",)),
    "REF": (("SE", "NW"), ("W", "S"), ("NE", "SW"), ("RULE-BK01-0125",)),
    "SHR": (("NW", "W"), ("SW", "S"), ("NE", "N", "E"), ("RULE-BK01-0149",)),
    "TRE": (("NW", "N", "E"), ("W", "S"), ("NE", "SW"), ("RULE-BK01-0163",)),
}

BK06_OVERRIDES: Dict[str, ProfileSpec] = {
    "TLT": (("SSW",), ("W", "S"), ("NE", "SW", "N", "E"), ("RULE-BK06-0041",)),
    "STV": (("SE",), ("SSE", "S"), ("NE", "SW", "N"), ("RULE-BK06-0041",)),
    "TMP": (("NE",), ("N", "E"), ("SW", "S", "SE"), ("RULE-BK06-0041",)),
    "MED": (("NNE", "NE"), ("E", "N"), ("SW", "SE", "S"), ("RULE-BK06-0041",)),
    "SHR": (("W", "NW"), ("SW", "S"), ("NE", "N", "E"), ("RULE-BK06-0028",)),
    "TNK": (("E", "N", "W"), ("NE", "NW"), ("SE", "S", "SW"), ("RULE-BK06-0046", "RULE-BK06-0047")),
    "GAT": (("N", "E", "S", "W"), ("NE",), ("SW", "SE", "NW"), ("RULE-BK06-0033",)),
    "BED": (("S", "SW", "W"), ("E", "N"), ("NE", "SE"), ("RULE-BK06-0031", "RULE-BK06-0053")),
}
