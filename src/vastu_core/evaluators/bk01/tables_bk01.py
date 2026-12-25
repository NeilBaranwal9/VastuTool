"""Compact source-grounded lookup tables for BK-01 (Handbook of Vastu)."""

from __future__ import annotations

from typing import Mapping, Tuple

# Chara Vastu seasonal gaze direction by lunar month [BK-01 | p.021-022]
CHARA_VASTU_GAZE: Mapping[str, str] = {
    "BHADRAPADA": "S", "ASHWAYUJA": "S", "KARTHIKA": "S", "KARTIKA": "S",
    "MARGASIRA": "W", "PUSHYA": "W", "MAGHA": "W",
    "PHALGUNA": "N", "CHAITRA": "N", "VAISHAKA": "N", "VAISAKHA": "N",
    "JYESHTA": "E", "ASHADA": "E", "SHRAVANA": "E", "SRAVANA": "E",
}

# Sankhu (gnomon) dimensions in angula [BK-01 | p.039]
SANKHU_SPECS: Mapping[str, Tuple[float, float, float]] = {
    "UTTAMA": (24.0, 6.0, 2.0),
    "MADHYAMA": (18.0, 5.0, 1.0),
    "ADHAMA": (12.0, 4.0, 0.5),
}

# Well outcomes per Brihat Samhita Table 13.03 [BK-01 | p.064]
WELL_BRIHAT_RESULTS: Mapping[str, Tuple[str, str]] = {
    "N": ("IDEAL", "Increase of wealth"),
    "NE": ("IDEAL", "Prosperity of children"),
    "E": ("DEFECT", "Loss of children"),
    "SE": ("DEFECT", "Danger from fire"),
    "S": ("DEFECT", "Fear of enemies"),
    "SW": ("DEFECT", "Quarrels among women"),
    "W": ("DEFECT", "Weakness of women in the family"),
    "NW": ("DEFECT", "Poverty"),
    "CENTER": ("DEFECT", "Disintegration of family"),
}

# Well outcomes per Mayamata Fig 13.03 [BK-01 | p.065]
WELL_MAYAMATA_RESULTS: Mapping[str, Tuple[str, str]] = {
    "N": ("IDEAL", "Happiness"),
    "NE": ("IDEAL", "Prosperity"),
    "E": ("IDEAL", "Wealth"),
    "W": ("IDEAL", "Success and happiness"),
    "NW": ("DEFECT", "Injuries, loss"),
    "SE": ("DEFECT", "Likely loss of son"),
    "S": ("DEFECT", "Bad for wife, untold suffering"),
    "SW": ("DEFECT", "Misfortune, sickness"),
    "CENTER": ("DEFECT", "Extremely bad"),
}

WELL_SUBZONE_IDEAL = frozenset({"N_OF_NE", "E_OF_NE"})
WELL_SUBZONE_DEFECT = frozenset({"W_OF_NW", "N_OF_NW", "S_OF_SW", "W_OF_SW", "S_OF_SE", "E_OF_SE", "CENTER"})

VEEDHI_SHOOLA_FAV = frozenset({"N_OF_NE", "E_OF_NE", "S_OF_SE", "W_OF_NW"})
VEEDHI_SHOOLA_UNFAV = frozenset({"E_OF_SE", "N_OF_NW", "W_OF_SW", "S_OF_SW"})

# Compound gate 4th-of-9 reference corner (Table 14.01) [BK-01 | p.066]
COMPOUND_GATE_REF: Mapping[str, str] = {"N": "W", "W": "S", "S": "E", "E": "N"}

# Classical room placement matrix [BK-01 | p.069]
BK01_ZONE_ROOMS: Mapping[str, Tuple[str, ...]] = {
    "N": ("TREASURY",),
    "NE": ("POOJA", "VERANDAH", "PORTICO"),
    "E": ("BATH", "DINING"),
    "SE": ("KITCHEN", "GARAGE"),
    "S": ("BEDROOM", "DINING"),
    "SW": ("MASTER_BEDROOM", "DRESSING_ROOM", "STORE_ASSETS"),
    "W": ("CHILDREN_ROOM", "STUDY_ROOM"),
    "NW": ("GRANARY", "TOILET", "ANIMAL_SHED", "GARAGE", "GUEST_ROOM"),
}

# Muhurtha sets [BK-01 | p.059]
MUHURTHA_MONTHS = frozenset({"CHAITRA", "VAISAKHA", "VAISHAKA", "SRAVANA", "SHRAVANA", "KARTIKA", "KARTHIKA", "MAGHA"})
MUHURTHA_NAKSHATRAS = frozenset({
    "ROHINI", "MRIGASIRA", "HASTA", "CHITTA", "UTTARA", "JYESHTA", "UTTARASHADA", "SRAVANA", "SHRAVANA",
})
MUHURTHA_TITHIS = frozenset({1, 2, 3, 5, 6, 7, 10, 11, 13, 15, 17, 19, 21, 23, 25, 27, 29})
MUHURTHA_WEEKDAYS = frozenset({"WEDNESDAY", "THURSDAY", "FRIDAY"})

PLANTING_NAKSHATRAS = frozenset({
    "ROHINI", "UTTARAPHALGUNA", "UTTARASHADA", "UTTARABHADRAPADA", "CHITRA", "ANURADHA",
    "MRIGASIRA", "REVATI", "MOOLA", "VISAKHA", "PUSHYA", "SRAVANA", "SHRAVANA", "ASWINI", "HASTA",
})

GRAFTING_SCHEDULE: Mapping[str, str] = {
    "NO_BRANCHES": "FEB_MAR",
    "GROWN_BRANCHES": "DEC_JAN",
    "LARGE_BRANCHES": "AUG_SEP",
}

GATE_SUBZONE_IDEAL_BY_FACING: Mapping[str, str] = {
    "N": "N_OF_NE", "E": "E_OF_NE", "W": "W_OF_NW", "S": "S_OF_SE",
}
SUBZONE_FORBIDDEN = frozenset({"S_OF_SW", "W_OF_SW", "N_OF_NW", "E_OF_SE"})
SUBZONE_FAV_MAIN = frozenset({"N_OF_NE", "E_OF_NE", "S_OF_SE", "W_OF_NW"})

PATHWAY_TYPES = frozenset({"SOSNISA", "SAAYAASRAYA", "SAAVASTAMBA", "SUSTHITA"})
DECORATION_MOTIFS = frozenset({"KULADEVATA", "LAKSHMI_ELEPHANTS", "COW_AND_CALF", "OM", "SWASTIKA"})
MANDALA_AUSPICIOUS_SQUARES = frozenset({"RAKSHASA", "PUSHPADANTA", "BHALLATA", "MAHENDRA"})
AGNI_APPEASEMENT_ITEMS = frozenset({
    "WICK_LAMP_UPWARD", "SPOTLIGHT_UPWARD", "LANTERN", "MIRROR_EAST_OF_SE", "ELECTRICAL_GADGET",
})
