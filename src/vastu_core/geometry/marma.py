"""BK-06 Marma, Vansh, Shira metrics & equal 81-home grid helper (CONFLICT-030)."""

from __future__ import annotations

from typing import Any, Dict, Mapping, Sequence

from ..ayadi.units import resolve_hasta_spec, to_hasta


def compute_marma_metrics(
    length: float,
    width: float,
    unit: str,
    config: Mapping[str, Any] | None = None,
) -> Dict[str, Any]:
    """Compute 9x9 pad, marma (1/8 max pad), vansh, and shira sizes [BK-06 | p.589-p.592]."""
    if length <= 0 or width <= 0:
        raise ValueError("length and width must be positive numbers")
    cfg = dict(config or {})
    cfg.setdefault("hasta_standard", "VKP_24IN")
    hspec = resolve_hasta_spec(cfg)
    hasta_cm = float(hspec["hasta_cm"])
    hasta_in = hasta_cm / 2.54

    l_hasta = to_hasta(length, unit, hasta_cm)
    b_hasta = to_hasta(width, unit, hasta_cm)
    pad_l_hasta = l_hasta / 9.0
    pad_b_hasta = b_hasta / 9.0
    max_pad_hasta = max(pad_l_hasta, pad_b_hasta)
    marma_in = (max_pad_hasta * hasta_in) / 8.0
    vansh_in = max_pad_hasta  # [BK-06 | p.591]: width in inches equals pad width in hasta
    shira_in = 1.5 * vansh_in  # [BK-06 | p.591]: 6 -> 9 worked math (OQ-076)

    return {
        "hasta_standard": hspec["hasta_standard"],
        "pad_length_hasta": round(pad_l_hasta, 6),
        "pad_width_hasta": round(pad_b_hasta, 6),
        "marma_size_in": round(marma_in, 4),
        "marma_size_plot_unit": round(max(length, width) / 9.0 / 8.0, 6),
        "vansh_width_in": round(vansh_in, 4),
        "shira_width_in": round(shira_in, 4),
        "grid_cells": 81,
        "citation": "[BK-06 | p.589]",
    }


def build_equal_81_home_grid(vertices: Sequence[Sequence[float]]) -> Dict[str, Any]:
    """Build equal 9x9 bounding-box home grid metadata for BK-06 (CONFLICT-030)."""
    xs = [float(v[0]) for v in vertices]
    ys = [float(v[1]) for v in vertices]
    min_x, max_x = min(xs), max(xs)
    min_y, max_y = min(ys), max(ys)
    span_x = max_x - min_x
    span_y = max_y - min_y
    return {
        "grid_rows": 9,
        "grid_cols": 9,
        "grid_cells": 81,
        "origin_xy": (round(min_x, 6), round(min_y, 6)),
        "cell_width": round(span_x / 9.0, 6),
        "cell_height": round(span_y / 9.0, 6),
        "brahmasthana_indices": [(r, c) for r in range(3, 6) for c in range(3, 6)],
    }
