"""Source-grounded lookup tables for BK-06 (The Vishwakarma Prakash Retold)."""

from __future__ import annotations

from typing import FrozenSet, Mapping, Tuple

SOIL_BY_VARNA: Mapping[str, Tuple[str, str, str]] = {
    "BRAHMIN": ("WHITE", "PLEASANT", "SWEET"),
    "KSHATRIYA": ("RED", "BLOOD", "BITTER"),
    "VAISHYA": ("YELLOW", "HONEY", "SOUR"),
    "SHUDRA": ("BLACK", "ALCOHOL", "PUNGENT"),
}

LAMP_WICK_BY_VARNA: Mapping[str, str] = {
    "BRAHMIN": "E",
    "KSHATRIYA": "S",
    "VAISHYA": "W",
    "SHUDRA": "N",
}

FLOWER_BY_VARNA: Mapping[str, Tuple[str, str]] = {
    "BRAHMIN": ("WHITE", "E"),
    "KSHATRIYA": ("RED", "S"),
    "VAISHYA": ("YELLOW", "W"),
    "SHUDRA": ("BLACK", "N"),
}

AUSPICIOUS_PLOT_SHAPES: FrozenSet[str] = frozenset({
    "SQUARE", "RECTANGLE", "CIRCLE", "BHADRA_PEETH", "ELEPHANT",
    "LION", "BULL", "HORSE", "TRIDENT", "LINGA", "FLAG", "POT",
})

INAUSPICIOUS_PLOT_SHAPES: FrozenSet[str] = frozenset({
    "TRIANGLE", "VEHICLE", "BULLOCK_CART", "FAN", "MURAJ", "SNAKE",
    "FROG", "DONKEY", "PYTHON", "HERON", "TONG", "CLUB", "OWL",
    "CROW", "SWINE", "CAMEL", "GOAT", "BOW", "CHAMELEON", "CORPSE",
    "AXE", "SUPADA",
})

BAD_SITE_SYMPTOMS: FrozenSet[str] = frozenset({
    "LIGHTNING_STRIKE", "LIGHTNING_DAMAGE", "FIRE_ACCIDENT", "GRAVE_WEAR",
    "SNAKES", "SCORPIONS", "OWLS", "CROWS_7_NIGHTS", "PIGEONS", "HONEYCOMB",
})

BAD_LANDFORMS: FrozenSet[str] = frozenset({
    "RIVER_SCISSION", "BOULDERS", "BOULDERS_CENTER", "FOOTHILLS", "DEEP_PIT",
    "CROSSROADS", "BURIAL_SITE", "CREMATION_SITE", "BURIAL_CREMATION",
    "TERMITE_INFESTED", "TEMPLE_VICINITY", "TEMPLE_ADJACENT",
})

SLOPE_IDEAL_DIRS: FrozenSet[str] = frozenset({"E", "N", "NE"})
SLOPE_DEFECT_DIRS: FrozenSet[str] = frozenset({"SE", "S", "SW", "W", "NW"})

TIMBER_BAD_SOURCES: FrozenSet[str] = frozenset({
    "THORNY", "THORNY_WOOD", "MILKY", "MILKY_WOOD",
    "FRUIT_BEARING", "FRUIT_BEARING_WOOD",
    "GRAVEYARD", "GRAVEYARD_WOOD", "TEMPLE",
    "LIGHTNING_STRUCK", "LIGHTNING_STRUCK_WOOD",
})

VEDH_16_FLAWS: FrozenSet[str] = frozenset({
    "ANDHAK", "RUDHIR", "KUBJ", "KAAN", "BADHIR", "DIGVAKR",
    "CHIPIT", "VYANGH", "MURAJ", "KUTIL", "KUTAK", "SUPT",
    "SHANKHPAL", "VIKAT", "KANK", "KAINCAR",
})

BRAHM_VEDH_KEYS: FrozenSet[str] = frozenset({
    "KONA_VEDH", "DRAGA_VEDH", "CHIDR_VEDH",
    "CHAYA_VEDH", "RIJU_VEDH", "VANSH_VEDH",
})

DAND_SAFE_BUFFERS: Mapping[str, float] = {"N": 30.0, "W": 40.0, "S": 50.0}

# [BK-06 | p.1304-p.1306] Auspicious tree placement and forbidden side-species pairs
VRIKSHA_GOOD_SIDE: Mapping[str, str] = {
    "VAT": "E", "BANYAN": "E", "GULAR": "S", "PEEPAL": "W", "PILKHAN": "N",
}
VRIKSHA_BAD_PAIRS: FrozenSet[Tuple[str, str]] = frozenset({
    ("E", "PEEPAL"), ("E", "RAJVRIKSH"), ("E", "FRUIT_BEARING"),
    ("S", "PILKHAN"), ("S", "NEEM"), ("S", "MILK_SECRETING"),
    ("W", "BANYAN"), ("W", "VAT"), ("W", "MANGO"), ("W", "WATER_TREE"),
    ("N", "GULAR"), ("N", "BANANA"),
    ("NE", "MILK_SECRETING"), ("SE", "KADAMB"),
    ("SW", "THORNY"), ("NW", "FRUIT_BEARING"),
})
SHUBHA_VRIKSHA: FrozenSet[str] = frozenset({
    "COCONUT", "YELLOW_OLEANDER", "FLOWERS", "BEL", "POMEGRANATE", "SAFFRON",
})

# [BK-06 | p.938-p.944] 32-pada North Indian door verdicts (CONFLICT-026)
PADA_32_NORTH_IDEAL: FrozenSet[str] = frozenset({
    "E2", "E3", "S4", "W5", "N3", "N4", "N5",
})

BAD_DOOR_SHAPES: FrozenSet[str] = frozenset({
    "TRIANGLE", "VEHICLE", "SOOP", "BOW", "MURAJ", "ROUND",
})

FRONT_VEDH_OBSTRUCTIONS: FrozenSet[str] = frozenset({
    "ROAD", "TREE", "WELL", "POLE", "DRAIN", "TEMPLE", "GRAVEYARD",
})

# [BK-06 | p.342-p.345] Grihavinyas canonical rooms (CONFLICT-023, CONFLICT-024)
GRIHAVINYAS_IDEAL_ZONES: Mapping[str, FrozenSet[str]] = {
    "POOJA": frozenset({"NE"}),
    "BATH": frozenset({"E"}),
    "KITCHEN": frozenset({"SE"}),
    "MILK_PROCESSING": frozenset({"ESE"}),
    "STOREROOM": frozenset({"N"}),
    "STORE": frozenset({"N"}),
    "TOILET": frozenset({"SSW"}),
    "STUDY_ROOM": frozenset({"W", "WNW", "WSW"}),
    "GRIEF_ROOM": frozenset({"WNW"}),
    "RATIGHAR": frozenset({"NNW"}),
    "MEDICINE": frozenset({"NNE"}),
    "DELIVERY": frozenset({"SW"}),
}

# (E, S, W, N) boolean alind/verandah tuple -> (name, auspicious) [BK-06 | p.350-p.352]
EKSHAAL_16_TABLE: Mapping[Tuple[bool, bool, bool, bool], Tuple[str, bool]] = {
    (False, False, False, False): ("DHRUV", True),
    (True, False, False, False): ("DHANYA", True),
    (False, True, False, False): ("JAY", True),
    (True, True, False, False): ("NAND", False),
    (False, False, True, False): ("KHAR", False),
    (True, False, True, False): ("KAANT", True),
    (False, True, True, False): ("MANORAM", True),
    (True, True, True, False): ("SUVAKRA", True),
    (False, False, False, True): ("DURMUKH", False),
    (True, False, False, True): ("KRUR", False),
    (False, True, False, True): ("RIPUD", False),
    (True, True, False, True): ("DHANAD", True),
    (False, False, True, True): ("KSHAY", False),
    (True, False, True, True): ("AAKRAND", False),
    (False, True, True, True): ("VIPUL", True),
    (True, True, True, True): ("VIJAY", True),
}

RESERVOIR_SUPREME_SHAPES: FrozenSet[str] = frozenset({"TRIANGLE", "SQUARE", "CIRCLE"})
RESERVOIR_MEDIUM_SHAPES: FrozenSet[str] = frozenset({"BOW", "VASE", "PITCHER"})
RESERVOIR_POOR_SHAPES: FrozenSet[str] = frozenset({"SNAKE", "SERPENT", "FLAG"})

FLAG_COLORS_BY_DIR: Mapping[str, str] = {
    "E": "YELLOW", "SE": "WHITE", "S": "BLACK", "SW": "BLUE",
    "W": "CREAM", "NW": "GREEN", "N": "WHITE", "ENE": "WHITE", "WSW": "RED",
}

SHAILYA_ITEMS: FrozenSet[str] = frozenset({
    "BONES", "SKULL", "HAIR", "COAL", "ASH", "IRON", "WOOD", "DRY_GRASS",
})

NATURAL_BARRIERS: FrozenSet[str] = frozenset({
    "WALL", "RIVER", "LAKE", "MOUNTAIN", "WIDE_ROAD",
    "RUGGED_PATH", "DEEP_FOREST", "LOTUS_COLONY",
})

DIR_CLOCKWISE = ("N", "E", "S", "W")
