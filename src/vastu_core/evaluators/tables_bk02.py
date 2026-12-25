"""Source-grounded lookup tables for BK-02 (Tables 2.6, 2.10, 2.11, and Astro-Vastu)."""

from __future__ import annotations

from typing import Mapping, Tuple

# Table 2.10 — normalized room types permitted per 16-zone (RULE-BK02-0005, [BK-02 | p.004])
BK02_TRADITION_SUITS: Mapping[str, frozenset[str]] = {
    "N": frozenset({"POOJA", "LIVING_ROOM", "DINING", "STUDY_ROOM", "HOME_OFFICE", "CASH_SAFE", "LOCKER", "BOREWELL", "MIRROR", "ADMIN_OFFICE", "PARKING", "OPEN_AREA", "LIBRARY"}),
    "NNE": frozenset({"MASTER_BEDROOM", "BEDROOM", "KIDS_BEDROOM", "POOJA", "LIVING_ROOM", "DINING", "STUDY_ROOM", "HOME_OFFICE", "BOREWELL", "MIRROR"}),
    "NE": frozenset({"POOJA", "LIVING_ROOM", "STUDY_ROOM", "BOREWELL", "MIRROR", "ADMIN_OFFICE", "OPEN_AREA"}),
    "ENE": frozenset({"POOJA", "LIVING_ROOM", "MIRROR"}),
    "E": frozenset({"GUEST_ROOM", "POOJA", "LIVING_ROOM", "HOME_OFFICE", "BOREWELL", "MIRROR", "ADMIN_OFFICE", "PARKING", "OPEN_AREA"}),
    "ESE": frozenset(),
    "SE": frozenset({"KITCHEN", "BOILER", "ELECTRICAL_PANEL", "GENERATOR", "TRANSFORMER", "CANTEEN", "SERVER_ROOM", "CHEMICAL_STORE"}),
    "SSE": frozenset({"KITCHEN", "MASTER_BEDROOM", "BEDROOM", "KIDS_BEDROOM", "GUEST_ROOM", "LIVING_ROOM", "DINING"}),
    "S": frozenset({"MASTER_BEDROOM", "BEDROOM", "KIDS_BEDROOM", "LIVING_ROOM", "DINING", "STAIRCASE", "HEAVY_MACHINERY", "CHEMICAL_STORE"}),
    "SSW": frozenset({"TOILET", "STAIRCASE", "RAW_MATERIAL_STORE", "STORAGE"}),
    "SW": frozenset({"MASTER_BEDROOM", "BEDROOM", "KIDS_BEDROOM", "GUEST_ROOM", "LIVING_ROOM", "DINING", "STUDY_ROOM", "HOME_OFFICE", "STAIRCASE", "HEAVY_MACHINERY", "RAW_MATERIAL_STORE"}),
    "WSW": frozenset({"MASTER_BEDROOM", "BEDROOM", "KIDS_BEDROOM", "LIVING_ROOM", "STUDY_ROOM", "STAIRCASE", "RAW_MATERIAL_STORE", "LIBRARY"}),
    "W": frozenset({"MASTER_BEDROOM", "BEDROOM", "KIDS_BEDROOM", "LIVING_ROOM", "DINING", "STUDY_ROOM", "STAIRCASE", "CASH_SAFE", "LOCKER", "HEAVY_MACHINERY", "LIBRARY"}),
    "WNW": frozenset({"TOILET", "GUEST_ROOM", "STAIRCASE", "FINISHED_GOODS"}),
    "NW": frozenset({"LIVING_ROOM", "DINING", "STAIRCASE", "FINISHED_GOODS", "PARKING", "COLD_STORAGE", "GUEST_ROOM"}),
    "NNW": frozenset({"FINISHED_GOODS"}),
}

# Table 2.6 / 2.11 — canonical color families (ADR-007 enum isolation; OQ-050 notes E/W absent)
BK02_ZONE_PALETTES: Mapping[str, Mapping[str, Tuple[str, ...]]] = {
    "N": {"use": ("GREEN", "BLUE"), "avoid": ("RED", "YELLOW")},
    "NNE": {"use": ("OFF_WHITE", "CREAM", "BLUE"), "avoid": ("RED", "ORANGE", "GREY")},
    "NE": {"use": ("WHITE", "YELLOW", "METALLIC_GOLD"), "avoid": ("RED", "BLACK", "GREY", "BROWN")},
    "ENE": {"use": ("GREEN", "BLUE"), "avoid": ("RED", "GREY", "BROWN")},
    "E": {"use": (), "avoid": ()},
    "ESE": {"use": ("GREEN", "CREAM", "GREY"), "avoid": ("RED", "ORANGE")},
    "SE": {"use": ("RED", "ORANGE", "PINK"), "avoid": ("BLUE", "BLACK", "GREEN")},
    "SSE": {"use": ("RED", "ORANGE", "BROWN"), "avoid": ("BLUE", "BLACK")},
    "S": {"use": ("RED", "METALLIC_GOLD"), "avoid": ("BLUE", "BLACK")},
    "SSW": {"use": ("YELLOW", "CREAM", "BROWN"), "avoid": ("BLUE", "GREEN", "RED")},
    "SW": {"use": ("YELLOW", "BROWN"), "avoid": ("BLUE", "GREEN", "RED")},
    "WSW": {"use": ("METALLIC_SILVER", "WHITE", "GREY", "CREAM"), "avoid": ("RED", "GREEN")},
    "W": {"use": (), "avoid": ()},
    "WNW": {"use": ("WHITE", "OFF_WHITE", "CREAM"), "avoid": ("RED", "BROWN")},
    "NW": {"use": ("WHITE", "METALLIC_SILVER"), "avoid": ("RED", "YELLOW")},
    "NNW": {"use": ("BLUE", "INDIGO", "WHITE"), "avoid": ("RED", "YELLOW")},
}

# Table 2.11 — metal strip remedies per zone (RULE-BK02-0011, RULE-BK02-0012)
BK02_ZONE_METAL_STRIPS: Mapping[str, str] = {
    "N": "STAINLESS_STEEL_ALUMINUM",
    "NNE": "STAINLESS_STEEL_ALUMINUM",
    "NE": "BRASS",
    "ENE": "STAINLESS_STEEL_ALUMINUM",
    "E": "NONE",
    "ESE": "STAINLESS_STEEL_ALUMINUM",
    "SE": "COPPER",
    "SSE": "COPPER",
    "S": "COPPER",
    "SSW": "BRASS",
    "SW": "BRASS",
    "WSW": "IRON_LEAD",
    "W": "NONE",
    "WNW": "STAINLESS_STEEL_ALUMINUM",
    "NW": "STAINLESS_STEEL_ALUMINUM",
    "NNW": "STAINLESS_STEEL_ALUMINUM",
}

BK02_ZONE_OBJECTS: Mapping[str, Tuple[str, ...]] = {
    "N": ("Lord Kuber Idol", "Green Money Plant", "Lush Green Forest Landscape Artwork"),
    "NNE": ("Lord Dhanvantari Idol / Healing Image", "Medicine Storage Sanctuary"),
    "SSE": ("Brass Sword (Talwar) / Shield", "Charging Bull"),
    "S": ("Award Trophies & Brand Accreditations", "Red Elephant"),
    "SSW": ("3-inch Yellow Tape or Brass Strip", "Enclosed Yellow/Grey Dustbin"),
    "NNW": ("Pair of Love Birds / Mandarin Ducks",),
}

ASTRO_SIGN_TO_ZONE: Mapping[str, str] = {
    "ARIES": "E", "TAURUS": "NW", "GEMINI": "NNW", "CANCER": "NNE",
    "LEO": "ENE", "VIRGO": "N", "LIBRA": "WSW", "SCORPIO": "SW",
    "SAGITTARIUS": "NE", "CAPRICORN": "S", "AQUARIUS": "W", "PISCES": "SE",
}

ASTRO_SIGN_LORDS: Mapping[str, str] = {
    "ARIES": "MARS", "TAURUS": "VENUS", "GEMINI": "MERCURY", "CANCER": "MOON",
    "LEO": "SUN", "VIRGO": "MERCURY", "LIBRA": "VENUS", "SCORPIO": "MARS",
    "SAGITTARIUS": "JUPITER", "CAPRICORN": "SATURN", "AQUARIUS": "SATURN", "PISCES": "JUPITER",
}

COMBUSTION_ORBS: Mapping[str, float] = {
    "MOON": 12.0, "MARS": 17.0, "MERCURY": 14.0,
    "JUPITER": 11.0, "VENUS": 10.0, "SATURN": 15.0,
}

VIMSHOTTARI_YEARS: Mapping[str, int] = {
    "KETU": 7, "VENUS": 20, "SUN": 6, "MOON": 10, "MARS": 7,
    "RAHU": 18, "JUPITER": 16, "SATURN": 19, "MERCURY": 17,
}

PLANET_DIRECTIONS: Mapping[str, str] = {
    "MERCURY": "N", "JUPITER": "NE", "SUN": "E", "VENUS": "SE",
    "MARS": "S", "RAHU": "SW", "SATURN": "W", "MOON": "NW", "KETU": "CENTER",
}

ASTRO_SIGN_PADAS: Mapping[str, Tuple[str, ...]] = {
    "ARIES": ("E6",), "TAURUS": ("W7",), "SCORPIO": ("S7",),
    "CAPRICORN": ("S3", "S6"), "AQUARIUS": ("W6",), "PISCES": ("E7", "S2"),
}

PLANET_OBJECT_FAMILIES: Mapping[str, str] = {
    "KETU": "disposal/toilet", "MARS": "stove/heating", "SATURN": "storage/fridge",
    "JUPITER": "temple/heavy books", "MERCURY": "electronics/plants",
    "RAHU": "TV/clocks/CCTV", "SUN": "MCB/inverter", "MOON": "water dispenser/linen",
    "VENUS": "decor/furniture",
}

HOUSE_12_ROOMS: Mapping[int, str] = {
    4: "Entrance/Ground", 5: "Elevation/Gate", 6: "Foyer/Drawing",
    7: "FirstFloor/Dining/Lounge/Parents", 8: "Play/Children/Hobby/Gym", 9: "Kitchen",
    10: "SecondFloor/Bedroom/Meetings", 11: "Toilet/Dressing",
    12: "Meditation/Study/Grandparents", 1: "TopFloor/HomeOffice",
    2: "Party/Guest", 3: "IsolatedStorage",
}

DASHA_SYMBOLS: Mapping[str, Tuple[str, Tuple[str, ...]]] = {
    "VENUS": ("SE", ("Kamdhenu cow w/ calf", "love birds")),
    "SATURN": ("W", ("Nandi bull", "brass owl", "weighing scale")),
    "MERCURY": ("N", ("Kuber idol", "green forest", "dancing dolphins")),
    "JUPITER": ("NE", ("brass lion", "wisdom books")),
}

POSITIVE_ANGLES: Tuple[float, ...] = (30.0, 60.0, 120.0, 150.0)
HARD_HIT_ANGLES: Tuple[float, ...] = (45.0, 90.0, 135.0, 180.0)
HIT_ACTION_LABELS: Mapping[float, str] = {
    30.0: "ASSISTING", 150.0: "ASSISTING", 60.0: "SUPPORTIVE",
    120.0: "VERY_ESSENTIAL", 45.0: "PAUSING", 135.0: "PAUSING",
    90.0: "STOPPING", 180.0: "BLOCKING",
}
