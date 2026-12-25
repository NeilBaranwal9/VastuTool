"""Exact Ayadi Shadvarga & Vayas formulas and lookup tables (BK-01 Ch.10, ADR-003)."""

from __future__ import annotations

from typing import Any, Dict, Mapping, Tuple

from .units import resolve_hasta_spec, to_hasta

# Remainder -> (meaning, status) [BK-01 | p.047-p.048]
AYA_TABLE: Mapping[int, Tuple[str, str]] = {
    0: ("Good for religious merits", "IDEAL"),
    1: ("Becomes poor (negative)", "DEFECT"),
    2: ("Ill health to wife (negative)", "DEFECT"),
    3: ("Attraction of fortunes", "IDEAL"),
    4: ("Victorious", "IDEAL"),
    5: ("Sudden surprises (pleasant)", "IDEAL"),
    6: ("Righteous desires become fruitful", "IDEAL"),
    7: ("Becomes spiritually inclined", "IDEAL"),
    8: ("Enjoys the good things of life", "IDEAL"),
    9: ("Acquires much wealth", "IDEAL"),
    10: ("Abundance of good", "IDEAL"),
    11: ("Name and Fame", "IDEAL"),
}

# Remainder -> (meaning, status) [BK-01 | p.048 Table 10.02]
VYAYA_TABLE: Mapping[int, Tuple[str, str]] = {
    0: ("Conducive to happiness", "IDEAL"),
    1: ("Achieves Success", "IDEAL"),
    2: ("Will be victorious", "IDEAL"),
    3: ("Moderate", "ACCEPTABLE"),
    4: ("Enjoys the good things of life", "IDEAL"),
    5: ("Victorious over enemies", "IDEAL"),
    6: ("Problems of the eye", "DEFECT"),
    7: ("Acquires wealth", "IDEAL"),
    8: ("Is happy (contented) always", "IDEAL"),
    9: ("Has good friends", "IDEAL"),
}

# Remainder -> (name, facing_direction, status) [BK-01 | p.050 Table 10.03]
YONI_TABLE: Mapping[int, Tuple[str, str, str]] = {
    0: ("Kaaka", "NE", "DEFECT"),
    1: ("Dhwaja", "E", "IDEAL"),
    2: ("Dhuma", "SE", "DEFECT"),
    3: ("Simha", "S", "IDEAL"),
    4: ("Shwana", "SW", "DEFECT"),
    5: ("Vrishabha", "W", "IDEAL"),
    6: ("Khara", "NW", "DEFECT"),
    7: ("Gaja", "N", "IDEAL"),
}

# Remainder -> (weekday, status) [BK-01 | p.051 Table 10.04]
VARA_TABLE: Mapping[int, Tuple[str, str]] = {
    0: ("Saturday", "DEFECT"),
    1: ("Sunday", "DEFECT"),
    2: ("Monday", "IDEAL"),
    3: ("Tuesday", "DEFECT"),
    4: ("Wednesday", "IDEAL"),
    5: ("Thursday", "IDEAL"),
    6: ("Friday", "IDEAL"),
}

# Remainder -> (tithi_name, status) [BK-01 | p.052 Table 10.05]
TITHI_TABLE: Mapping[int, Tuple[str, str]] = {
    0: ("Amavasya/Pournima boundary (Pournima exempt)", "CONDITIONAL"),
    1: ("Prathama", "DEFECT"),
    2: ("Dvitiya", "IDEAL"),
    3: ("Tritiya", "IDEAL"),
    4: ("Chaturthi", "DEFECT"),
    5: ("Panchami", "IDEAL"),
    6: ("Sashti", "ACCEPTABLE"),
    7: ("Saptami", "IDEAL"),
    8: ("Ashtami", "DEFECT"),
    9: ("Navami", "DEFECT"),
    10: ("Dasami", "IDEAL"),
    11: ("Ekadasi", "DEFECT"),
    12: ("Dvadasi", "IDEAL"),
    13: ("Trayodasi", "IDEAL"),
    14: ("Chaturdasi", "DEFECT"),
    15: ("Amavasya (Pournima exempt)", "DEFECT"),
}


def _resolve_c_parameter(
    c_param: str,
    l_hasta: float,
    b_hasta: float,
    height_hasta: float | None,
    thickness_hasta: float | None,
) -> Tuple[float | None, str]:
    param = c_param.upper()
    if param == "CIRCUMFERENCE":
        return 2.0 * (l_hasta + b_hasta), "COMPUTED"
    if param == "HEIGHT":
        return (height_hasta, "PROVIDED") if height_hasta is not None else (None, "MISSING_OPTIONAL_INPUT")
    if param == "THICKNESS":
        return (thickness_hasta, "PROVIDED") if thickness_hasta is not None else (None, "MISSING_OPTIONAL_INPUT")
    raise ValueError(f"Unsupported ayadi_c_parameter: {c_param}")


def _eval_tithi(c_int: int, pournima_mode: str) -> Dict[str, Any]:
    raw = (c_int * 9) % 30
    key = raw
    if pournima_mode == "MOD_15_FOLDED":
        if raw == 0:
            key = 15
        elif raw > 15:
            key = raw - 15
    elif raw > 15:
        key = raw - 15
        if raw == 30:
            key = 0
    tithi_name, tithi_status = TITHI_TABLE.get(key, ("Unknown", "CONDITIONAL"))
    if pournima_mode == "MOD_30_TABLE" and raw == 15:
        tithi_name = "Pournima/Amavasya (Manasara exempts Pournima)"
        tithi_status = "CONDITIONAL"
    return {
        "tithi": raw,
        "tithi_folded_key": key,
        "tithi_name": tithi_name,
        "tithi_status": tithi_status,
        "tithi_pournima_mode": pournima_mode,
    }


def _eval_vara_tithi(
    c_val: float | None,
    c_status: str,
    c_param: str,
    pournima_mode: str,
) -> Dict[str, Any]:
    if c_val is None:
        return {
            "c_parameter_used": c_param,
            "c_value_used": None,
            "c_status": c_status,
            "c_citation": "[BK-01 | p.051]",
            "vara": None,
            "vara_day": None,
            "vara_status": "MISSING_OPTIONAL_INPUT",
            "tithi": None,
            "tithi_folded_key": None,
            "tithi_name": None,
            "tithi_status": "MISSING_OPTIONAL_INPUT",
            "tithi_pournima_mode": pournima_mode,
        }
    c_int = int(round(c_val))
    vara = (c_int * 9) % 7
    vara_day, vara_status = VARA_TABLE[vara]
    tinfo = _eval_tithi(c_int, pournima_mode)
    return {
        "c_parameter_used": c_param,
        "c_value_used": round(c_val, 6),
        "c_value_int": c_int,
        "c_status": c_status,
        "c_citation": "[BK-01 | p.051]",
        "vara": vara,
        "vara_day": vara_day,
        "vara_status": vara_status,
        **tinfo,
    }


def _core_shadvarga_scores(l_int: int, b_int: int, variant: str) -> Dict[str, Any]:
    aya = (l_int * 8) % 12
    aya_meaning, aya_status = AYA_TABLE[aya]
    vyaya = (b_int * 9) % 10
    vyaya_meaning, vyaya_status = VYAYA_TABLE[vyaya]
    aya_vyaya_status = "IDEAL" if aya > vyaya else ("ACCEPTABLE" if aya == vyaya else "DEFECT")
    rksa = (l_int * 8) % 27
    rksa_status = "IDEAL" if (rksa % 2 == 1) else "DEFECT"
    yoni_manasara = (b_int * 3) % 8
    yoni_brihat = (l_int * b_int) % 8
    yoni = yoni_brihat if variant == "BRIHAT_SAMHITA" else yoni_manasara
    yoni_name, yoni_dir, yoni_status = YONI_TABLE[yoni]
    core_pass = all(s != "DEFECT" for s in (aya_status, vyaya_status, aya_vyaya_status, yoni_status, rksa_status))
    return {
        "aya": aya, "aya_meaning": aya_meaning, "aya_status": aya_status,
        "vyaya": vyaya, "vyaya_meaning": vyaya_meaning, "vyaya_status": vyaya_status,
        "aya_vs_vyaya_status": aya_vyaya_status,
        "rksa": rksa, "rksa_status": rksa_status,
        "yoni": yoni, "yoni_manasara": yoni_manasara, "yoni_brihat_samhita": yoni_brihat,
        "yoni_name": yoni_name, "yoni_direction": yoni_dir, "yoni_status": yoni_status,
        "vayas": ((l_int * b_int) * 27) % 100,
        "core_pass": core_pass,
    }


def compute_ayadi_shadvarga(
    length: float,
    width: float,
    unit: str,
    config: Mapping[str, Any] | None = None,
    *,
    height: float | None = None,
    thickness: float | None = None,
) -> Dict[str, Any]:
    """Compute exact Ayadi Shadvarga + Vayas metrics under ADR-002 and ADR-003."""
    if length <= 0 or width <= 0:
        raise ValueError("length and width must be positive numbers")
    cfg = config or {}
    hspec = resolve_hasta_spec(cfg)
    hasta_cm = float(hspec["hasta_cm"])

    l_hasta = to_hasta(length, unit, hasta_cm)
    b_hasta = to_hasta(width, unit, hasta_cm)
    h_hasta = to_hasta(height, unit, hasta_cm) if height is not None else None
    t_hasta = to_hasta(thickness, unit, hasta_cm) if thickness is not None else None

    l_int = max(1, int(round(l_hasta)))
    b_int = max(1, int(round(b_hasta)))
    variant = str(cfg.get("ayadi_variant", "MANASARA")).upper()
    c_param = str(cfg.get("ayadi_c_parameter", "CIRCUMFERENCE")).upper()
    pournima_mode = str(cfg.get("tithi_pournima_mode", "MOD_30_TABLE")).upper()
    c_val, c_status = _resolve_c_parameter(c_param, l_hasta, b_hasta, h_hasta, t_hasta)

    return {
        "hasta_standard": hspec["hasta_standard"],
        "hasta_cm": hspec["hasta_cm"],
        "angula_cm": hspec["angula_cm"],
        "ayadi_c_parameter": c_param,
        "ayadi_variant": variant,
        "ayadi_target_entity": str(cfg.get("ayadi_target_entity", "BUILDING")).upper(),
        "input_unit": unit.upper(),
        "length_input": float(length),
        "width_input": float(width),
        "length_hasta": round(l_hasta, 6),
        "breadth_hasta": round(b_hasta, 6),
        "length_hasta_int": l_int,
        "breadth_hasta_int": b_int,
        **_core_shadvarga_scores(l_int, b_int, variant),
        **_eval_vara_tithi(c_val, c_status, c_param, pournima_mode),
    }


def build_ayadi_summary(
    property_input: Mapping[str, Any],
    config: Mapping[str, Any],
) -> Dict[str, Any] | None:
    """Build AuditReport.ayadi_summary from plot dimensions if length & width exist."""
    plot = property_input.get("plot") or {}
    length = plot.get("length")
    width = plot.get("width")
    if length is None or width is None:
        return None
    height = plot.get("height")
    thickness = plot.get("thickness")
    return compute_ayadi_shadvarga(
        float(length),
        float(width),
        str(plot.get("unit", "FEET")),
        config,
        height=float(height) if height is not None else None,
        thickness=float(thickness) if thickness is not None else None,
    )
