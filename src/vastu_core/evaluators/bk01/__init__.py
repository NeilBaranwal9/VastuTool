"""BK-01 Classical 8-Direction & Ayadi rule dispatch package (201/201 rules)."""

from __future__ import annotations

from typing import Any, Dict, List

from ..context import EvaluationContext
from .ayadi_remedy_rules import AYADI_REMEDY_HANDLERS
from .entrance_rules import ENTRANCE_HANDLERS
from .fixture_water_fire import FIXTURE_WATER_FIRE_HANDLERS
from .helpers import BK01Handler, build_bk01_context
from .mandala_rules import MANDALA_HANDLERS
from .plot_rules import PLOT_HANDLERS
from .room_color_rules import ROOM_COLOR_HANDLERS
from .surroundings_rules import SURROUNDINGS_HANDLERS

BK01_HANDLERS: Dict[str, BK01Handler] = {
    **PLOT_HANDLERS,
    **SURROUNDINGS_HANDLERS,
    **MANDALA_HANDLERS,
    **ENTRANCE_HANDLERS,
    **ROOM_COLOR_HANDLERS,
    **FIXTURE_WATER_FIRE_HANDLERS,
    **AYADI_REMEDY_HANDLERS,
}


def evaluate_bk01_rules(ctx: EvaluationContext) -> List[Dict[str, Any]]:
    """Execute all 201 BK-01 handlers using a single pre-indexed BK01Context."""
    bctx = build_bk01_context(ctx)
    verdicts: List[Dict[str, Any]] = []
    for rid in sorted(BK01_HANDLERS.keys()):
        rule = ctx.registry.get(rid)
        verdict = BK01_HANDLERS[rid](bctx, rule)
        if verdict is not None:
            verdicts.append(verdict)
    return verdicts


__all__ = ["BK01_HANDLERS", "evaluate_bk01_rules"]
