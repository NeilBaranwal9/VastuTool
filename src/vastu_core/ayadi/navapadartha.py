"""BK-06 9-parameter area-based (Pind) Navapadartha Ayadi & ADR-011 bed ratios."""

from __future__ import annotations

from typing import Any, Dict, Mapping, Tuple

from .units import resolve_hasta_spec, to_hasta

# Remainder -> (name, direction, outcome, auspicious) [BK-06 | p.284-p.299]
AAY_TABLE_VKP: Mapping[int, Tuple[str, str, str, bool]] = {
    1: ("Dhvaj", "E", "Success in every venture", True),
    2: ("Dhoom", "SE", "Grief and pain", False),
    3: ("Simha", "S", "Auspicious (anger / fewer children)", True),
    4: ("Svaan", "SW", "Grief and pain", False),
    5: ("Vrish", "W", "Gain of cattle", True),
    6: ("Khaar", "NW", "Grief and pain", False),
    7: ("Gaj", "N", "Increase in property", True),
    0: ("Dhvaanksh", "NE", "Grief and pain", False),
}

# 7 weekdays mod 7 (0=Saturday per BK-06 p.303-p.304 worked example: 5859 % 7 = 0)
VAAR_TABLE_VKP: Mapping[int, Tuple[str, bool]] = {
    1: ("Sunday", False),
    2: ("Monday", True),
    3: ("Tuesday", False),
    4: ("Wednesday", True),
    5: ("Thursday", True),
    6: ("Friday", True),
    0: ("Saturday", False),
}

ANSH_9_TABLE: Mapping[int, Tuple[str, bool]] = {
    1: ("Sun", False),
    2: ("Moon", True),
    3: ("Mars", False),
    4: ("Rahu", False),
    5: ("Jupiter", True),
    6: ("Saturn", False),
    7: ("Mercury", True),
    8: ("Ketu", False),
    0: ("Venus", True),
}

DRAVYA_12_TABLE: Mapping[int, str] = {
    1: "Vastra", 2: "Enemy", 3: "Books", 4: "Money",
    5: "Grains", 6: "Earth", 7: "Family", 8: "Knowledge",
    9: "Cattle", 10: "Gardens", 11: "Dress/Makeup", 0: "Wealth",
}

IN_AUSPICIOUS_TITHIS_VKP = frozenset({4, 9, 14, 0})


def _pind_remainders(pind: int, aay_mode: str) -> Dict[str, Any]:
    if aay_mode == "PIND_MOD_8":
        aay, aay_citation = pind % 8, "[BK-06 | p.282]"
    elif aay_mode == "PIND_TIMES_9_MOD_8":
        aay, aay_citation = (pind * 9) % 8, "[BK-06 | p.301]"
    else:
        raise ValueError(f"Unsupported vkp_aay_formula_mode: {aay_mode}")
    vaar, ansh, dravya = (pind * 9) % 7, (pind * 6) % 9, (pind * 8) % 12
    rinh, nakshatra, tithi = (pind * 3) % 8, (pind * 8) % 27, (pind * 8) % 15
    yog, aayu = (pind * 4) % 27, (pind * 8) % 120
    aay_name, aay_dir, aay_outcome, aay_good = AAY_TABLE_VKP[aay]
    vaar_day, vaar_good = VAAR_TABLE_VKP[vaar]
    ansh_planet, ansh_good = ANSH_9_TABLE[ansh]
    aay_gt_rinh = aay > rinh
    tithi_good = tithi not in IN_AUSPICIOUS_TITHIS_VKP
    return {
        "vkp_aay_formula_mode": aay_mode, "aay_citation": aay_citation,
        "aay": aay, "aay_name": aay_name, "aay_direction": aay_dir,
        "aay_outcome": aay_outcome, "aay_auspicious": aay_good,
        "vaar": vaar, "vaar_day": vaar_day, "vaar_auspicious": vaar_good,
        "ansh": ansh, "ansh_planet": ansh_planet, "ansh_auspicious": ansh_good,
        "dravya": dravya, "dravya_name": DRAVYA_12_TABLE[dravya],
        "rinh": rinh, "aay_gt_rinh": aay_gt_rinh,
        "nakshatra": nakshatra, "tithi": tithi, "tithi_auspicious": tithi_good,
        "yog": yog, "aayu": aayu,
        "core_pass": aay_good and aay_gt_rinh and vaar_good and tithi_good,
    }


def compute_navapadartha(
    length: float,
    width: float,
    unit: str,
    config: Mapping[str, Any] | None = None,
) -> Dict[str, Any]:
    """Compute BK-06 9-parameter area-based Pind Ayadi (ADR-009, ADR-010, CONFLICT-020)."""
    if length <= 0 or width <= 0:
        raise ValueError("length and width must be positive numbers")
    cfg = config or {}
    std_cfg = dict(cfg)
    std_cfg.setdefault("hasta_standard", "VKP_24IN")
    hspec = resolve_hasta_spec(std_cfg)
    hasta_cm = float(hspec["hasta_cm"])

    l_hasta = to_hasta(length, unit, hasta_cm)
    b_hasta = to_hasta(width, unit, hasta_cm)
    l_int = max(1, int(round(l_hasta)))
    b_int = max(1, int(round(b_hasta)))
    pind = l_int * b_int
    aay_mode = str(cfg.get("vkp_aay_formula_mode", "PIND_TIMES_9_MOD_8")).upper()
    return {
        "hasta_standard": hspec["hasta_standard"],
        "hasta_cm": hspec["hasta_cm"],
        "length_hasta": round(l_hasta, 6),
        "breadth_hasta": round(b_hasta, 6),
        "length_hasta_int": l_int,
        "breadth_hasta_int": b_int,
        "pind": pind,
        "in_scope_11_to_32_hasta": 11 <= b_int <= 32,
        **_pind_remainders(pind, aay_mode),
    }


def evaluate_vkp_bed_proportions(
    length_in: float,
    width_in: float | None,
    height_in: float | None,
    mode: str = "STANDARD_HALF_QUARTER",
) -> Dict[str, Any]:
    """Evaluate BK-06 bed & chair dimensions across ADR-011 modes (p.514, p.519, p.1102)."""
    m = mode.upper()
    if m == "STANDARD_HALF_QUARTER":
        exp_w = length_in / 2.0
        exp_h = length_in / 4.0
        citation = "[BK-06 | p.514]"
    elif m == "HEIGHT_ONE_THIRD":
        exp_w = length_in / 2.0
        exp_h = length_in / 3.0
        citation = "[BK-06 | p.519]"
    elif m == "ROYAL_MINUS_EIGHTH":
        exp_w = (length_in / 2.0) - (length_in / 16.0)
        exp_h = length_in / 3.0
        citation = "[BK-06 | p.1102]"
    else:
        raise ValueError(f"Unsupported vkp_bed_proportion_mode: {mode}")

    w_ok = width_in is None or abs(width_in - exp_w) <= 1.0
    h_ok = height_in is None or abs(height_in - exp_h) <= 1.0
    universal_len = length_in in (81.0, 90.0)
    return {
        "mode": m,
        "citation": citation,
        "length_in": round(length_in, 4),
        "expected_width_in": round(exp_w, 4),
        "expected_height_in": round(exp_h, 4),
        "expected_chair_width_in": round(exp_w / 4.0, 4),
        "universal_length_ok": universal_len,
        "width_ok": w_ok,
        "height_ok": h_ok,
        "aligned": w_ok and h_ok,
    }
