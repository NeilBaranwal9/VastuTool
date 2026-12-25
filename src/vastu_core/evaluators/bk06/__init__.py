"""BK-06 Vishwakarma Prakash Retold rule dispatch (55/55 rules)."""

from __future__ import annotations

from typing import Any, Dict, List

from ..context import EvaluationContext, RuleHandler
from .mandala_entrance import MANDALA_ENTRANCE_HANDLERS
from .plot_soil_rules import PLOT_SOIL_HANDLERS
from .room_water_remedy import ROOM_WATER_REMEDY_HANDLERS

BK06_HANDLERS: Dict[str, RuleHandler] = {
    **PLOT_SOIL_HANDLERS,
    **MANDALA_ENTRANCE_HANDLERS,
    **ROOM_WATER_REMEDY_HANDLERS,
}


def evaluate_bk06_rules(ctx: EvaluationContext) -> List[Dict[str, Any]]:
    """Execute all 55 BK-06 rule handlers sorted deterministically by rule_id."""
    verdicts: List[Dict[str, Any]] = []
    for rid in sorted(BK06_HANDLERS.keys()):
        rule = ctx.registry.get(rid)
        verdict = BK06_HANDLERS[rid](ctx, rule)
        if verdict is not None:
            verdicts.append(verdict)
    return verdicts


__all__ = ["BK06_HANDLERS", "evaluate_bk06_rules"]
