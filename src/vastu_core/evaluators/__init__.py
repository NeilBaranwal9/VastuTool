"""Modern rule dispatch registry (63/63 rules across BK-02..BK-05)."""

from __future__ import annotations

from typing import Any, Dict, List

from .bk02_rules import BK02_HANDLERS
from .bk03_rules import BK03_HANDLERS
from .bk04_rules import BK04_HANDLERS
from .bk05_rules import BK05_HANDLERS
from .context import EvaluationContext, RuleHandler

MODERN_RULE_HANDLERS: Dict[str, RuleHandler] = {
    **BK02_HANDLERS,
    **BK03_HANDLERS,
    **BK04_HANDLERS,
    **BK05_HANDLERS,
}


def evaluate_modern_rules(ctx: EvaluationContext) -> List[Dict[str, Any]]:
    """Execute all active modern rule handlers deterministically sorted by rule_id."""
    active_profs = ctx.active_profiles()
    verdicts: List[Dict[str, Any]] = []
    for rid in sorted(MODERN_RULE_HANDLERS.keys()):
        rule = ctx.registry.get(rid)
        if rule["tradition_profile"] not in active_profs:
            continue
        verdict = MODERN_RULE_HANDLERS[rid](ctx, rule)
        if verdict is not None:
            verdicts.append(verdict)
    return verdicts


__all__ = ["EvaluationContext", "MODERN_RULE_HANDLERS", "evaluate_modern_rules"]
