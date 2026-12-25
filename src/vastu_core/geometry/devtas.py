"""Source-grounded 45-Devta tables for BK-02 (1=Roga) and BK-05 (1=Surya) (CONFLICT-017)."""

from __future__ import annotations

from typing import Any, Dict, Mapping, Tuple

# Verbatim from docs/VASTU_RULES_HANDBOOK.md Table 2.8 (RULE-BK02-0009, RULE-BK02-0010)
BK02_DEVTAS_45: Tuple[Tuple[int, str, str, Tuple[str, ...], str], ...] = (
    (1, "Roga", "Outer", ("NW",), "Weakener"),
    (2, "Naga", "Outer", ("NW", "NNW"), "Attacker"),
    (3, "Mukhya", "Outer", ("NNW",), "Designer"),
    (4, "Bhallata", "Outer", ("NNW", "N"), "Merchandiser"),
    (5, "Soma", "Outer", ("N",), "Solutions"),
    (6, "Bhujaga", "Outer", ("N", "NNE"), "Doctor"),
    (7, "Aditi", "Outer", ("NNE",), "Caretaker"),
    (8, "Diti", "Outer", ("NNE", "NE"), "Restrainer"),
    (9, "Shikhi", "Outer", ("NE",), "Visionary"),
    (10, "Parjanya", "Outer", ("NE", "ENE"), "Fertiliser"),
    (11, "Jayanta", "Outer", ("ENE",), "Go-getter"),
    (12, "Mahendra", "Outer", ("ENE", "E"), "Manager"),
    (13, "Surya", "Outer", ("E",), "Regulator"),
    (14, "Satya", "Outer", ("E", "ESE"), "Judge"),
    (15, "Bhrisha", "Outer", ("ESE",), "Grinder"),
    (16, "Antariksha", "Outer", ("ESE", "SE"), "Expander"),
    (17, "Agni", "Outer", ("SE",), "Uplifter"),
    (18, "Pusha", "Outer", ("SE", "SSE"), "Navigator"),
    (19, "Vitatha", "Outer", ("SSE",), "Cruncher"),
    (20, "Grihakshata", "Outer", ("SSE", "S"), "Binder"),
    (21, "Yama", "Outer", ("S",), "Disciplinarian"),
    (22, "Gandharva", "Outer", ("S", "SSW"), "Artist"),
    (23, "Bhringaraja", "Outer", ("SSW",), "Cleaner"),
    (24, "Mriga", "Outer", ("SSW", "SW"), "Hunter"),
    (25, "Pitru", "Outer", ("SW",), "Ancestors"),
    (26, "Dauvarika", "Outer", ("SW", "WSW"), "Guardian"),
    (27, "Sugriva", "Outer", ("WSW",), "Grasper"),
    (28, "Pushpadanta", "Outer", ("WSW", "W"), "Guru"),
    (29, "Varuna", "Outer", ("W",), "Chief operator"),
    (30, "Asura", "Outer", ("W", "WNW"), "Undercover"),
    (31, "Shosha", "Outer", ("WNW",), "Drier"),
    (32, "Papayakshma", "Outer", ("WNW", "NW"), "Addiction"),
    (33, "Prithvidhara", "Inner", ("NNW", "N", "NNE"), "System architecture"),
    (34, "Aryama", "Inner", ("ENE", "E", "ESE"), "Liaison"),
    (35, "Vivasvan", "Inner", ("SSE", "S", "SSW"), "The king"),
    (36, "Mitra", "Inner", ("WSW", "W", "WNW"), "HR and people"),
    (37, "Apa", "Inner", ("NNE", "NE"), "Nutrients"),
    (38, "Apavatsa", "Inner", ("NE", "ENE"), "Vitamins"),
    (39, "Savitra", "Inner", ("ESE", "SE"), "Distributor"),
    (40, "Savita", "Inner", ("SE", "SSE"), "Sponsor"),
    (41, "Indra", "Inner", ("SSW", "SW"), "Chief executor"),
    (42, "Jaya", "Inner", ("SW", "WSW"), "Strategist"),
    (43, "Rudra", "Inner", ("WNW", "NW"), "Controller"),
    (44, "Rajayakshma", "Inner", ("NW", "NNW"), "Choker"),
    (45, "Brahma", "Centre", ("CENTER",), "The goal"),
)

# Verbatim order from BK-05 [p.010] (RULE-BK05-0002; duplicate 'Indra' at #32 & #36 preserved, OQ-065)
BK05_DEVTAS_45: Tuple[Tuple[int, str, str, Tuple[str, ...], str], ...] = (
    (1, "Surya", "Outer", ("E",), "BK-05 #1"),
    (2, "Satya", "Outer", ("E", "ESE"), "BK-05 #2"),
    (3, "Bhrisha", "Outer", ("ESE",), "BK-05 #3"),
    (4, "Akash", "Outer", ("ESE", "SE"), "BK-05 #4"),
    (5, "Anil", "Outer", ("SE",), "BK-05 #5"),
    (6, "Pusha", "Outer", ("SE", "SSE"), "BK-05 #6"),
    (7, "Vitatha", "Outer", ("SSE",), "BK-05 #7"),
    (8, "Grihakshat", "Outer", ("SSE", "S"), "BK-05 #8"),
    (9, "Yama", "Outer", ("S",), "BK-05 #9"),
    (10, "Gandharva", "Outer", ("S", "SSW"), "BK-05 #10"),
    (11, "Bhringraj", "Outer", ("SSW",), "BK-05 #11"),
    (12, "Mrigaha", "Outer", ("SSW", "SW"), "BK-05 #12"),
    (13, "Pitra", "Outer", ("SW",), "BK-05 #13"),
    (14, "Dauwarik", "Outer", ("SW", "WSW"), "BK-05 #14"),
    (15, "Sugriv", "Outer", ("WSW",), "BK-05 #15"),
    (16, "Pushpadant", "Outer", ("WSW", "W"), "BK-05 #16"),
    (17, "Varun", "Outer", ("W",), "BK-05 #17"),
    (18, "Asura", "Outer", ("W", "WNW"), "BK-05 #18"),
    (19, "Shosha", "Outer", ("WNW",), "BK-05 #19"),
    (20, "Paapyakshma", "Outer", ("WNW", "NW"), "BK-05 #20"),
    (21, "Roga", "Outer", ("NW",), "BK-05 #21"),
    (22, "Naga", "Outer", ("NW", "NNW"), "BK-05 #22"),
    (23, "Mukhya", "Outer", ("NNW",), "BK-05 #23"),
    (24, "Bhallat", "Outer", ("NNW", "N"), "BK-05 #24"),
    (25, "Soma", "Outer", ("N",), "BK-05 #25"),
    (26, "Bhujang", "Outer", ("N", "NNE"), "BK-05 #26"),
    (27, "Aditi", "Outer", ("NNE",), "BK-05 #27"),
    (28, "Diti", "Outer", ("NNE", "NE"), "BK-05 #28"),
    (29, "Shikhi", "Outer", ("NE",), "BK-05 #29"),
    (30, "Parjanya", "Outer", ("NE", "ENE"), "BK-05 #30"),
    (31, "Jayant", "Outer", ("ENE",), "BK-05 #31"),
    (32, "Indra", "Outer", ("ENE", "E"), "BK-05 #32 (duplicate label Indra, OQ-065)"),
    (33, "Savita", "Inner", ("SE", "SSE"), "BK-05 #33"),
    (34, "Savitra", "Inner", ("ESE", "SE"), "BK-05 #34"),
    (35, "Vivaswan", "Inner", ("SSE", "S", "SSW"), "BK-05 #35"),
    (36, "Indra", "Inner", ("SSW", "SW"), "BK-05 #36 (duplicate label Indra, OQ-065)"),
    (37, "Jaya", "Inner", ("SW", "WSW"), "BK-05 #37"),
    (38, "Mitra", "Inner", ("WSW", "W", "WNW"), "BK-05 #38"),
    (39, "Rudra", "Inner", ("WNW", "NW"), "BK-05 #39"),
    (40, "Rudrajaya", "Inner", ("NW", "NNW"), "BK-05 #40"),
    (41, "Bhudhar", "Inner", ("NNW", "N", "NNE"), "BK-05 #41"),
    (42, "Aapha", "Inner", ("NNE", "NE"), "BK-05 #42"),
    (43, "Aapavatsa", "Inner", ("NE", "ENE"), "BK-05 #43"),
    (44, "Aryama", "Inner", ("ENE", "E", "ESE"), "BK-05 #44"),
    (45, "Brahma", "Centre", ("CENTER",), "BK-05 #45"),
)


def devta_table_for_profile(tradition_profile: str) -> Tuple[Tuple[int, str, str, Tuple[str, ...], str], ...]:
    if tradition_profile == "BK-05:Modern_Apartment_AppliedVastu":
        return BK05_DEVTAS_45
    return BK02_DEVTAS_45


def map_devtas_to_zones(
    tradition_profile: str,
    zone_balance_flags: Mapping[str, str],
) -> Tuple[Mapping[str, Any], ...]:
    """Attach zone-level imbalance care triggers to all 45 Devtas."""
    scheme = "BK-05" if tradition_profile == "BK-05:Modern_Apartment_AppliedVastu" else "BK-02"
    table = devta_table_for_profile(tradition_profile)
    records: list[Dict[str, Any]] = []
    for idx, name, ring, zones, role in table:
        needs_care = any(zone_balance_flags.get(z) in ("CUT", "EXTENSION") for z in zones)
        records.append(
            {
                "index": idx,
                "name": name,
                "ring": ring,
                "zones": list(zones),
                "role": role,
                "numbering_scheme": scheme,
                "needs_care": needs_care,
            }
        )
    return tuple(records)
