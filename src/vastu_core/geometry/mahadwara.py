"""Classical Mahadwara 9-division wall mapping (ADR-005/006) & 64/81-pada grid helpers."""

from __future__ import annotations

from typing import Any, Dict, Mapping, Tuple

from ..models import Point2D

# Exalted Mahadwara divisions strictly from BK-01 Ch.16 [p.074-p.075]
# (unprinted non-exalted divisions are marked EXPLICITLY as non-exalted parts without invented deities)
CH16_EXALTED_PARTS: Mapping[str, Mapping[int, Tuple[str, str]]] = {
    "E": {
        2: ("Parjanya", "Birth of daughters"),
        3: ("Jayanta", "Financial soundness"),
        4: ("Indra", "Royal favour"),
    },
    "S": {
        4: ("Brihatakshata", "Increase of food and children"),
    },
    "W": {
        4: ("Kusumadanta", "Prosperity of sons and increase of wealth"),
        5: ("Varuna", "Increase of wealth"),
    },
    "N": {
        3: ("Mukhya", "Increase of wealth and birth of sons"),
        4: ("Bhallata", "Possession of all virtues"),
        5: ("Soma", "Begetting of children and wealth"),
    },
}

CH16_FOURTH_EXALTED: Mapping[str, str] = {
    "E": "Indra",
    "S": "Brihatakshata",
    "W": "Kusumadanta",
    "N": "Bhallata",
}

ZONE_16_TO_DIR_8: Mapping[str, str] = {
    "N": "N",
    "NNE": "NE",
    "NE": "NE",
    "ENE": "NE",
    "E": "E",
    "ESE": "SE",
    "SE": "SE",
    "SSE": "SE",
    "S": "S",
    "SSW": "SW",
    "SW": "SW",
    "WSW": "SW",
    "W": "W",
    "WNW": "NW",
    "NW": "NW",
    "NNW": "N",
}


def zone_16_to_dir_8(code: str | None) -> str | None:
    """Collapse a 16-zone or 8-dir string into canonical classical DIRECTION_8."""
    if not code:
        return None
    c = str(code).upper().strip()
    if c in ("N", "NE", "E", "SE", "S", "SW", "W", "NW", "CENTER"):
        return c
    if c == "CENTRE":
        return "CENTER"
    return ZONE_16_TO_DIR_8.get(c)


def azimuth_to_dir_8(azimuth_deg: float) -> str:
    """Map clockwise azimuth from True North [0, 360) to classical 8 direction."""
    az = azimuth_deg % 360.0
    dirs = ("N", "NE", "E", "SE", "S", "SW", "W", "NW")
    idx = int(((az + 22.5) % 360.0) // 45.0)
    return dirs[idx]


def apply_counting_order(raw_division_9: int, counting_order: str) -> int:
    """Transform a 1..9 wall division under ADR-005 counting order."""
    if not (1 <= raw_division_9 <= 9):
        raise ValueError(f"wall_division_9 must be in 1..9, got {raw_division_9}")
    order = counting_order.upper()
    if order == "CLOCKWISE_PERIMETER":
        return raw_division_9
    if order == "COUNTERCLOCKWISE_PERIMETER":
        return 10 - raw_division_9
    raise ValueError(f"Unsupported mahadwara_counting_order: {counting_order}")


def normalized_wall_pos_to_div9(
    pos_0_to_1: float,
    wall_side: str,
    counting_order: str = "CLOCKWISE_PERIMETER",
) -> int:
    """Map normalized wall offset in [0.0, 1.0] (along clockwise edge) to 1..9."""
    side = wall_side.upper()
    if side not in CH16_EXALTED_PARTS:
        raise ValueError(f"wall_side must be cardinal N/E/S/W, got {wall_side}")
    clamped = max(0.0, min(0.999999, float(pos_0_to_1)))
    cw_div = int(clamped * 9.0) + 1
    return apply_counting_order(cw_div, counting_order)


def _resolve_kusumadanta(prec: str, div: int, sq_upper: str | None) -> Tuple[str, str, bool, str, str] | None:
    if prec == "SEC_V_SAMPLE_PLANS" and (sq_upper == "KUSUMADANTA" or div == 4):
        return ("Kusumadanta", "Section V sample-plan placement on North wall (conflicts with Ch.16)", True, "CONDITIONAL", "OQ-047")
    if sq_upper == "KUSUMADANTA":
        return ("", "Chapter 16 assigns Kusumadanta to West wall part 4, not North wall", False, "DEFECT", "OQ-047")
    return None


def _resolve_division_verdict(
    side: str, div: int, prec: str, asserted_square: str | None, base_deity: str, base_effect: str, base_exalted: bool,
) -> Tuple[str, bool, str, str, str | None]:
    sq_upper = str(asserted_square).upper().strip() if asserted_square else None
    override = _resolve_kusumadanta(prec, div, sq_upper) if side == "N" else None
    if override:
        ov_deity, effect, exalted, verdict, conflict = override
        return ov_deity or base_deity, exalted, verdict, effect, conflict
    if div == 5 and side not in ("N", "W"):
        return base_deity, base_exalted, "DEFECT", "Exact middle of building wall avoided per [BK-01 | p.074]", None
    return base_deity, base_exalted, "IDEAL" if base_exalted else "CONDITIONAL", base_effect, None


def evaluate_mahadwara_division(
    wall_side: str,
    raw_division_9: int,
    *,
    counting_order: str = "CLOCKWISE_PERIMETER",
    ch16_precedence: str = "CHAPTER_16_CANON",
    asserted_square: str | None = None,
) -> Dict[str, Any]:
    """Evaluate a 9-division wall opening per BK-01 Ch.16, ADR-005, and ADR-006."""
    side = wall_side.upper()
    if side not in CH16_EXALTED_PARTS:
        raise ValueError(f"wall_side must be cardinal N/E/S/W, got {wall_side}")
    div = apply_counting_order(raw_division_9, counting_order)
    prec = ch16_precedence.upper()
    base_deity, base_effect = CH16_EXALTED_PARTS[side].get(div, (f"{side}_PART_{div}", "Non-exalted Mahadwara wall division"))
    deity, exalted, verdict, effect, conflict = _resolve_division_verdict(
        side, div, prec, asserted_square, base_deity, base_effect, div in CH16_EXALTED_PARTS[side]
    )
    return {
        "wall_side": side, "raw_division_9": raw_division_9, "effective_division_9": div,
        "counting_order": counting_order.upper(), "ch16_precedence": prec, "deity": deity,
        "exalted": exalted, "is_middle_division": div == 5, "verdict": verdict,
        "effect": effect, "internal_conflict": conflict,
    }


def classical_grid_cell(
    point_xy: Point2D,
    vertices: list[Point2D] | Tuple[Point2D, ...],
    grid_size: int = 9,
) -> Tuple[int, int]:
    """Return 0-indexed (row, col) inside a 9x9 (81-pada) or 8x8 (64-pada) bbox grid."""
    xs = [p[0] for p in vertices]
    ys = [p[1] for p in vertices]
    min_x, max_x = min(xs), max(xs)
    min_y, max_y = min(ys), max(ys)
    dx = max(max_x - min_x, 1e-9)
    dy = max(max_y - min_y, 1e-9)
    col = int(max(0, min(grid_size - 1, ((point_xy[0] - min_x) / dx) * grid_size)))
    row_from_bottom = int(max(0, min(grid_size - 1, ((point_xy[1] - min_y) / dy) * grid_size)))
    row = (grid_size - 1) - row_from_bottom
    return row, col


def is_in_brahmasthana(row: int, col: int, grid_size: int = 9) -> bool:
    """True when (row, col) falls inside central 9 cells of 9x9 or 4 cells of 8x8 grid."""
    if grid_size == 9:
        return 3 <= row <= 5 and 3 <= col <= 5
    if grid_size == 8:
        return 3 <= row <= 4 and 3 <= col <= 4
    mid = grid_size // 2
    return abs(row - mid) <= 1 and abs(col - mid) <= 1


def brahmasthana_ratio(grid_size: int = 9) -> float:
    """Area fraction of Brahmasthana (9/81 = 1/9 for 9x9, 4/64 = 1/16 for 8x8)."""
    if grid_size == 9:
        return 9.0 / 81.0
    if grid_size == 8:
        return 4.0 / 64.0
    return 1.0 / float(grid_size * grid_size)
