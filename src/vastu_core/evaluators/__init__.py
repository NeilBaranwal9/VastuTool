"""Unified rule dispatch registry covering all 319/319 rules (BK-01..BK-06)."""

from __future__ import annotations

from typing import Any, Dict, List

from .bk01 import BK01_HANDLERS, evaluate_bk01_rules
from .bk02_rules import BK02_HANDLERS
from .bk03_rules import BK03_HANDLERS
from .bk04_rules import BK04_HANDLERS
from .bk05_rules import BK05_HANDLERS
from .bk06 import BK06_HANDLERS, evaluate_bk06_rules
from .context import EvaluationContext, RuleHandler

MODERN_RULE_HANDLERS: Dict[str, RuleHandler] = {
    **BK02_HANDLERS,
    **BK03_HANDLERS,
    **BK04_HANDLERS,
    **BK05_HANDLERS,
}

ALL_RULE_HANDLERS: Dict[str, Any] = {
    **BK01_HANDLERS,
    **MODERN_RULE_HANDLERS,
    **BK06_HANDLERS,
}


def evaluate_modern_rules(ctx: EvaluationContext) -> List[Dict[str, Any]]:
    """Execute active modern rule handlers (BK-02..BK-05) sorted by rule_id."""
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


def evaluate_all_rules(ctx: EvaluationContext) -> List[Dict[str, Any]]:
    """Execute all active rules across BK-01..BK-06 sorted deterministically by rule_id."""
    active_profs = ctx.active_profiles()
    verdicts: List[Dict[str, Any]] = []
    if "BK-01:Classical_8Dir_NiranjanBabu" in active_profs:
        verdicts.extend(evaluate_bk01_rules(ctx))
    verdicts.extend(evaluate_modern_rules(ctx))
    if "BK-06:Classical_North_VishwakarmaPrakash" in active_profs:
        verdicts.extend(evaluate_bk06_rules(ctx))
    verdicts.sort(key=lambda v: str(v["rule_id"]))
    return verdicts


__all__ = [
    "ALL_RULE_HANDLERS",
    "BK01_HANDLERS",
    "BK06_HANDLERS",
    "EvaluationContext",
    "MODERN_RULE_HANDLERS",
    "evaluate_all_rules",
    "evaluate_bk01_rules",
    "evaluate_bk06_rules",
    "evaluate_modern_rules",
]
