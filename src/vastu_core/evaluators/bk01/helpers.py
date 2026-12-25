"""Pre-indexed context, canonical accessors, and ADR-007 helpers for BK-01 rules."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Callable, Dict, Iterable, Mapping, Sequence, Tuple

from ...ayadi import build_ayadi_summary
from ...geometry.mahadwara import zone_16_to_dir_8
from ..context import EvaluationContext, is_advisory_enabled, make_verdict, room_type_alias

BK01Handler = Callable[["BK01Context", Dict[str, Any]], Dict[str, Any] | None]


def norm_upper(val: Any) -> str:
    return str(val).upper().strip() if val is not None else ""


def norm_set(val: Any) -> set[str]:
    if val is None:
        return set()
    if isinstance(val, (list, tuple, set, frozenset)):
        return {norm_upper(x) for x in val}
    return {norm_upper(val)}


@dataclass(frozen=True)
class BK01Context:
    """Single-pass indexed view over EvaluationContext for O(1)/O(N) BK-01 evaluation."""

    base: EvaluationContext
    prop: Mapping[str, Any]
    plot: Mapping[str, Any]
    brahma: Mapping[str, Any]
    surr: Mapping[str, Any]
    occ: Mapping[str, Any]
    config: Mapping[str, Any]
    ayadi: Dict[str, Any] | None
    room_proj_map: Mapping[str, Any]
    fix_proj_map: Mapping[str, Any]
    rooms_by_type: Mapping[str, Tuple[Mapping[str, Any], ...]]
    fixtures_by_type: Mapping[str, Tuple[Mapping[str, Any], ...]]
    openings_by_kind: Mapping[str, Tuple[Mapping[str, Any], ...]]
    all_rooms: Tuple[Mapping[str, Any], ...]
    all_fixtures: Tuple[Mapping[str, Any], ...]
    all_openings: Tuple[Mapping[str, Any], ...]
    applied_remedies: Tuple[Mapping[str, Any], ...]

    @property
    def is_advisory(self) -> bool:
        return is_advisory_enabled(self.base)

    def room_dir8(self, room: Mapping[str, Any]) -> str | None:
        d = zone_16_to_dir_8(room.get("primary_direction_8"))
        if d:
            return d
        rp = self.room_proj_map.get(str(room.get("id", "")))
        if rp:
            return zone_16_to_dir_8(rp.primary_zone_16)
        return zone_16_to_dir_8(room.get("primary_zone_16"))

    def fix_dir8(self, fix: Mapping[str, Any]) -> str | None:
        d = zone_16_to_dir_8(fix.get("direction_8"))
        if d:
            return d
        fp = self.fix_proj_map.get(str(fix.get("id", "")))
        if fp:
            return zone_16_to_dir_8(fp.direction_8 or fp.zone_16)
        return zone_16_to_dir_8(fix.get("zone_16"))

    def rooms(self, *types: str) -> list[Mapping[str, Any]]:
        out: list[Mapping[str, Any]] = []
        for t in types:
            out.extend(self.rooms_by_type.get(room_type_alias(t), ()))
        return out

    def fixtures(self, *types: str) -> list[Mapping[str, Any]]:
        out: list[Mapping[str, Any]] = []
        for t in types:
            out.extend(self.fixtures_by_type.get(norm_upper(t), ()))
        return out

    def main_doors(self) -> list[Mapping[str, Any]]:
        return [o for o in self.all_openings if o.get("is_main_entrance") or norm_upper(o.get("kind")) == "MAIN_DOOR"]

    def exit_doors(self) -> list[Mapping[str, Any]]:
        return list(self.openings_by_kind.get("EXIT_DOOR", ()))

    def windows(self) -> list[Mapping[str, Any]]:
        return list(self.openings_by_kind.get("WINDOW", ()))

    def plot_area_native(self) -> float | None:
        l_val = self.plot.get("length")
        w_val = self.plot.get("width")
        if l_val is not None and w_val is not None:
            return float(l_val) * float(w_val)
        return self.base.geometry.plot_area

    def plot_area_sqft(self) -> float | None:
        area = self.plot_area_native()
        if area is None:
            return None
        unit = norm_upper(self.plot.get("unit", "FEET"))
        if unit == "FEET":
            return area
        if unit == "METERS":
            return area * 10.7639104167
        if unit == "INCHES":
            return area / 144.0
        if unit == "CM":
            return area / 929.0304
        return area

    def emit(
        self,
        rule: Mapping[str, Any],
        status: str,
        *,
        severity: str | None = None,
        evidence: Mapping[str, Any] | None = None,
        mode: str | None = None,
        summary: str | None = None,
        open_questions: Iterable[str] = (),
        extra_conflicts: Iterable[str] = (),
    ) -> Dict[str, Any]:
        return make_verdict(
            rule,
            status=status,
            severity=severity,
            computed_evidence=evidence,
            evaluation_mode=mode,
            effect_summary=summary,
            open_questions=open_questions,
            extra_conflicts=extra_conflicts,
        )

    def advisory(
        self,
        rule: Mapping[str, Any],
        has_user_input: bool,
        user_status: str,
        evidence: Mapping[str, Any],
        *,
        severity: str | None = None,
        oq_ids: Iterable[str] = (),
        summary: str | None = None,
    ) -> Dict[str, Any] | None:
        """ADR-007 wrapper for NEEDS_QUANTIFICATION rules."""
        if has_user_input:
            return self.emit(
                rule,
                user_status,
                severity=severity,
                evidence=evidence,
                mode="USER_ASSERTED_QUALITATIVE",
                summary=summary,
                open_questions=oq_ids,
            )
        if not self.is_advisory:
            return None
        return self.emit(
            rule,
            "CONDITIONAL",
            severity="INFO",
            evidence=evidence,
            mode="ADVISORY_NEEDS_QUANTIFICATION",
            summary=summary,
            open_questions=oq_ids,
        )

    def missing_opt(self, rule: Mapping[str, Any], key: str) -> Dict[str, Any]:
        return self.emit(rule, "NOT_APPLICABLE", severity="INFO", evidence={"absent_optional_input": key})


def _group_by_key(items: Sequence[Mapping[str, Any]], field: str, norm_fn: Callable[[str], str]) -> Dict[str, Tuple[Mapping[str, Any], ...]]:
    grouped: Dict[str, list[Mapping[str, Any]]] = {}
    for item in items:
        grouped.setdefault(norm_fn(str(item.get(field, ""))), []).append(item)
    return {k: tuple(v) for k, v in grouped.items()}


def _proj_map(projs: Sequence[Any], key_attr: str) -> Dict[str, Any]:
    return {getattr(p, key_attr): p for p in projs}


def _index_entities(prop: Mapping[str, Any]) -> tuple[Tuple[Mapping[str, Any], ...], Tuple[Mapping[str, Any], ...], Tuple[Mapping[str, Any], ...]]:
    return tuple(prop.get("rooms") or ()), tuple(prop.get("fixtures") or ()), tuple(prop.get("openings") or ())


def build_bk01_context(ctx: EvaluationContext) -> BK01Context:
    """Index property_input once for fast evaluation across all 201 BK-01 rules."""
    prop = ctx.property_input
    rooms, fixtures, openings = _index_entities(prop)
    return BK01Context(
        base=ctx, prop=prop, plot=prop.get("plot") or {}, brahma=prop.get("brahmasthana") or {},
        surr=prop.get("surroundings") or {}, occ=prop.get("occupants") or {}, config=ctx.config,
        ayadi=build_ayadi_summary(prop, ctx.config),
        room_proj_map=_proj_map(ctx.geometry.room_projections, "room_id"),
        fix_proj_map=_proj_map(ctx.geometry.fixture_projections, "fixture_id"),
        rooms_by_type=_group_by_key(rooms, "type", room_type_alias),
        fixtures_by_type=_group_by_key(fixtures, "type", norm_upper),
        openings_by_kind=_group_by_key(openings, "kind", norm_upper),
        all_rooms=rooms, all_fixtures=fixtures, all_openings=openings,
        applied_remedies=tuple(prop.get("applied_remedies") or ()),
    )


def _record_attr(ok: bool, entry: str, passed: list[str], failed: list[str]) -> None:
    (passed if ok else failed).append(entry)


def _check_attr_group(oid: str, attrs: Mapping[str, Any], mapping: Mapping[str, Any], pred: Callable[[Any, Any], bool], passed: list[str], failed: list[str]) -> bool:
    hit = False
    for k, target in mapping.items():
        if k in attrs:
            hit = True
            _record_attr(pred(attrs[k], target), f"{oid}.{k}={attrs[k]}", passed, failed)
    return hit


def _match_in_set(val: Any, allowed: frozenset[str]) -> bool:
    return norm_set(val).issubset(allowed) if isinstance(val, list) else norm_upper(val) in allowed


def _eval_obj_attrs(oid: str, attrs: Mapping[str, Any], eq_map: Mapping[str, Any], in_map: Mapping[str, frozenset[str]], forb_map: Mapping[str, Any], passed: list[str], failed: list[str]) -> bool:
    h1 = _check_attr_group(oid, attrs, eq_map, lambda v, w: v == w, passed, failed)
    h2 = _check_attr_group(oid, attrs, in_map, _match_in_set, passed, failed)
    h3 = _check_attr_group(oid, attrs, forb_map, lambda v, b: v != b, passed, failed)
    return h1 or h2 or h3


def check_sub_attrs(
    objs: Sequence[Mapping[str, Any]],
    expected_eq: Mapping[str, Any] = (),  # type: ignore[assignment]
    expected_in: Mapping[str, frozenset[str]] | None = None,
    forbidden_eq: Mapping[str, Any] | None = None,
) -> Tuple[bool, list[str], list[str]]:
    """Evaluate boolean/enum/subset attributes across a list of rooms or fixtures."""
    passed: list[str] = []
    failed: list[str] = []
    eq_map = dict(expected_eq) if isinstance(expected_eq, Mapping) else {}
    hits = [_eval_obj_attrs(str(o.get("id", "unknown")), o.get("attributes") or {}, eq_map, expected_in or {}, forbidden_eq or {}, passed, failed) for o in objs]
    return any(hits), passed, failed
