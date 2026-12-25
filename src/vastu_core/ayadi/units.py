"""Classical Manasara & Mayamata unit conversions (BK-01 p.045, ADR-002)."""

from __future__ import annotations

from typing import Any, Dict, Mapping

ACHARYA_ANGULA_CM = 1.905  # 3/4 inch = 0.75 * 2.54 cm [BK-01 | p.045]
ACHARYA_HASTA_CM = 45.72   # 24 angula = 18 in = 45.72 cm
VKP_ANGULA_CM = 2.54       # 1 ungal = 1.0 in [BK-06 | p.538, ADR-010]
VKP_HASTA_CM = 60.96       # 24 ungal = 24 in = 60.96 cm [BK-06 | p.538]
MAYAMATA_ANGULA_CM = 3.0   # 8 yava = 3.0 cm [BK-01 | p.045 Fig 9.01]
MAYAMATA_HASTA_CM = 72.0   # 24 angula = 72.0 cm

CM_PER_UNIT: Mapping[str, float] = {
    "CM": 1.0,
    "METERS": 100.0,
    "INCHES": 2.54,
    "FEET": 30.48,
}

# Manasara linear unit ladder ratios relative to angula [BK-01 | p.045]
ANGULA_PER_VITASTI = 12.0
ANGULA_PER_HASTA = 24.0
ANGULA_PER_PRAAJAAPATYA = 25.0
ANGULA_PER_DHANURMUSHTI = 26.0
ANGULA_PER_DHANDA = 104.0   # 4 * 26 angula
ANGULA_PER_RAJU = 832.0     # 8 * 4 * 26 angula (= 52 ft at 0.75 in/angula)
YAVA_PER_ANGULA = 8.0


def resolve_hasta_spec(config: Mapping[str, Any] | None = None) -> Dict[str, Any]:
    """Resolve active Hasta / Angula standard from engine_config (ADR-002)."""
    cfg = config or {}
    std = str(cfg.get("hasta_standard", "ACHARYA_18IN")).upper()
    if std == "ACHARYA_18IN":
        hasta_cm = ACHARYA_HASTA_CM
        citation = "[BK-01 | p.045]"
    elif std == "VKP_24IN":
        hasta_cm = VKP_HASTA_CM
        citation = "[BK-06 | p.538]"
    elif std == "MAYAMATA_72CM":
        hasta_cm = MAYAMATA_HASTA_CM
        citation = "[BK-01 | p.045]"
    elif std == "CUSTOM_CM":
        raw = cfg.get("custom_hasta_cm")
        if raw is None or float(raw) <= 0.0:
            raise ValueError("custom_hasta_cm must be a positive number when hasta_standard == 'CUSTOM_CM'")
        hasta_cm = float(raw)
        citation = "ADR-002 (CUSTOM_CM)"
    else:
        raise ValueError(f"Unsupported hasta_standard: {std}")
    return {
        "hasta_standard": std,
        "hasta_cm": round(hasta_cm, 6),
        "angula_cm": round(hasta_cm / ANGULA_PER_HASTA, 6),
        "ratio_to_acharya": round(hasta_cm / ACHARYA_HASTA_CM, 6),
        "citation": citation,
    }


def to_cm(value: float, unit: str, hasta_cm: float) -> float:
    """Convert a length value in metric, imperial, or classical units to centimeters."""
    u = unit.upper().strip()
    if u in CM_PER_UNIT:
        return float(value) * CM_PER_UNIT[u]
    if u in ("HASTA", "KISHKU", "CUBIT"):
        return float(value) * hasta_cm
    if u == "ANGULA":
        return float(value) * (hasta_cm / ANGULA_PER_HASTA)
    if u == "VITASTI":
        return float(value) * (hasta_cm / 2.0)
    if u == "PRAAJAAPATYA":
        return float(value) * (hasta_cm * ANGULA_PER_PRAAJAAPATYA / ANGULA_PER_HASTA)
    if u == "DHANURMUSHTI":
        return float(value) * (hasta_cm * ANGULA_PER_DHANURMUSHTI / ANGULA_PER_HASTA)
    if u == "DHANDA":
        return float(value) * (hasta_cm * ANGULA_PER_DHANDA / ANGULA_PER_HASTA)
    if u == "RAJU":
        return float(value) * (hasta_cm * ANGULA_PER_RAJU / ANGULA_PER_HASTA)
    raise ValueError(f"Unsupported length unit: {unit}")


def to_hasta(value: float, unit: str, hasta_cm: float) -> float:
    """Convert a length value into Hasta under the provided hasta_cm basis."""
    return to_cm(value, unit, hasta_cm) / hasta_cm


def convert_length(value: float, unit: str, hasta_cm: float = ACHARYA_HASTA_CM) -> Dict[str, float]:
    """Return full classical and modern conversion table for a scalar length."""
    cm = to_cm(value, unit, hasta_cm)
    angula_cm = hasta_cm / ANGULA_PER_HASTA
    angula = cm / angula_cm
    return {
        "cm": round(cm, 6),
        "meters": round(cm / 100.0, 6),
        "inches": round(cm / 2.54, 6),
        "feet": round(cm / 30.48, 6),
        "yava": round(angula * YAVA_PER_ANGULA, 6),
        "angula": round(angula, 6),
        "vitasti": round(angula / ANGULA_PER_VITASTI, 6),
        "hasta": round(angula / ANGULA_PER_HASTA, 6),
        "praajaapatya": round(angula / ANGULA_PER_PRAAJAAPATYA, 6),
        "dhanurmushti": round(angula / ANGULA_PER_DHANURMUSHTI, 6),
        "dhanda": round(angula / ANGULA_PER_DHANDA, 6),
        "raju": round(angula / ANGULA_PER_RAJU, 6),
    }


def manasara_sub_angula_ladder() -> Dict[str, int]:
    """Exact Manasara integer hierarchy from paramaanu to raju [BK-01 | p.045]."""
    return {
        "paramaanu_per_ratha_dhooli": 8,
        "ratha_dhooli_per_vaalagna": 8,
        "vaalagna_per_liksha": 8,
        "liksha_per_yooka": 8,
        "yooka_per_yava": 8,
        "yava_per_angula": 8,
        "angula_per_vitasti": 12,
        "vitasti_per_kishku": 2,
        "angula_per_hasta": 24,
        "angula_per_praajaapatya": 25,
        "angula_per_dhanurmushti": 26,
        "dhanurmushti_per_dhanda": 4,
        "dhanda_per_raju": 8,
        "angula_per_raju": 832,
    }
