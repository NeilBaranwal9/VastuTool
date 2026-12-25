"""BK-06 ROOM_PLACEMENT (4), COLOR (1), WATER_FIRE (2), TREES (4), AYADI (5), REMEDY (2) (18 rules)."""

from __future__ import annotations

from typing import Any, Dict, List

from ...ayadi.navapadartha import evaluate_vkp_bed_proportions
from ...ayadi.units import resolve_hasta_spec, to_hasta
from ..context import EvaluationContext, RuleHandler, make_verdict, room_type_alias
from .tables_bk06 import (
    EKSHAAL_16_TABLE, FLAG_COLORS_BY_DIR, GRIHAVINYAS_IDEAL_ZONES, NATURAL_BARRIERS,
    RESERVOIR_MEDIUM_SHAPES, RESERVOIR_SUPREME_SHAPES, SHAILYA_ITEMS, SHUBHA_VRIKSHA,
    SLOPE_DEFECT_DIRS, SLOPE_IDEAL_DIRS, TIMBER_BAD_SOURCES, VRIKSHA_BAD_PAIRS, VRIKSHA_GOOD_SIDE,
)


def _timber_is_bad(bad_src: list[str], count: Any) -> bool:
    return bool(bad_src) or (count is not None and int(count) > 3)


def _r0015(ctx: EvaluationContext, rule: Dict[str, Any]) -> Dict[str, Any]:
    tp = ctx.property_input["plot"].get("timber_profile") or {}
    count = tp.get("wood_species_count")
    bad_src = sorted({str(s).upper() for s in (tp.get("wood_sources") or [])} & TIMBER_BAD_SOURCES)
    if _timber_is_bad(bad_src, count):
        return make_verdict(rule, status="DEFECT", severity="MEDIUM", computed_evidence={"wood_species_count": count, "bad_sources": bad_src})
    if count is None:
        return make_verdict(rule, status="MISSING_OPTIONAL_INPUT", computed_evidence={"bad_sources": bad_src})
    st = "IDEAL" if int(count) == 1 else "CONDITIONAL"
    return make_verdict(rule, status=st, severity="INFO" if st == "IDEAL" else "LOW", computed_evidence={"wood_species_count": int(count)})


def _r0016(ctx: EvaluationContext, rule: Dict[str, Any]) -> Dict[str, Any]:
    tl = (ctx.property_input.get("surroundings") or {}).get("trees_and_landscaping") or {}
    fdir = str(tl.get("tree_fall_direction") or "").upper()
    if not fdir:
        return make_verdict(rule, status="MISSING_OPTIONAL_INPUT", computed_evidence={})
    if fdir in SLOPE_IDEAL_DIRS:
        return make_verdict(rule, status="IDEAL", severity="INFO", computed_evidence={"tree_fall_direction": fdir})
    return make_verdict(rule, status="DEFECT" if fdir in SLOPE_DEFECT_DIRS else "CONDITIONAL", computed_evidence={"tree_fall_direction": fdir})


def _classify_tree(item: Dict[str, Any]) -> tuple[str, Dict[str, str]] | None:
    sp = str(item.get("species") or "").upper()
    dr = str(item.get("direction") or "").upper()
    if (dr, sp) in VRIKSHA_BAD_PAIRS:
        return ("bad", {"species": sp, "direction": dr})
    if VRIKSHA_GOOD_SIDE.get(sp) == dr:
        return ("good", {"species": sp, "direction": dr})
    return None


def _partition_trees(trees: List[Dict[str, Any]]) -> tuple[List[Dict[str, str]], List[Dict[str, str]]]:
    bad: List[Dict[str, str]] = []
    good: List[Dict[str, str]] = []
    for item in trees:
        tag = _classify_tree(item)
        if tag is not None:
            (bad if tag[0] == "bad" else good).append(tag[1])
    return bad, good


def _r0022(ctx: EvaluationContext, rule: Dict[str, Any]) -> Dict[str, Any]:
    trees = ((ctx.property_input.get("surroundings") or {}).get("trees_and_landscaping") or {}).get("trees") or []
    if not trees:
        return make_verdict(rule, status="MISSING_OPTIONAL_INPUT", computed_evidence={"trees": []})
    bad, good = _partition_trees(trees)
    st = "DEFECT" if bad else ("IDEAL" if good else "ACCEPTABLE")
    return make_verdict(rule, status=st, severity="MEDIUM" if bad else "INFO", computed_evidence={"vedh_trees": bad, "auspicious_trees": good})


def _r0023(ctx: EvaluationContext, rule: Dict[str, Any]) -> Dict[str, Any]:
    tl = (ctx.property_input.get("surroundings") or {}).get("trees_and_landscaping") or {}
    trees = tl.get("trees") or []
    pre = bool(tl.get("planted_before_construction", False))
    hits = sorted({str(t.get("species") or "").upper() for t in trees} & SHUBHA_VRIKSHA)
    if not hits:
        return make_verdict(rule, status="CONDITIONAL", severity="INFO", computed_evidence={"shubha_trees": [], "planted_before": pre})
    return make_verdict(rule, status="IDEAL" if pre else "ACCEPTABLE", severity="INFO", computed_evidence={"shubha_trees": hits, "planted_before": pre})


def _r0041(ctx: EvaluationContext, rule: Dict[str, Any]) -> Dict[str, Any]:
    matches, mismatches = [], []
    for rp in ctx.geometry.room_projections:
        canon = room_type_alias(rp.room_type)
        ideal = GRIHAVINYAS_IDEAL_ZONES.get(canon)
        if not ideal:
            continue
        if rp.primary_zone_16 in ideal:
            matches.append({"room_id": rp.room_id, "type": canon, "zone_16": rp.primary_zone_16})
        else:
            mismatches.append({"room_id": rp.room_id, "type": canon, "zone_16": rp.primary_zone_16, "ideal": sorted(ideal)})
    st = "DEFECT" if mismatches else ("IDEAL" if matches else "CONDITIONAL")
    return make_verdict(rule, status=st, severity="HIGH" if mismatches else "INFO", computed_evidence={"matches": matches, "mismatches": mismatches})


def _r0042(ctx: EvaluationContext, rule: Dict[str, Any]) -> Dict[str, Any]:
    env = ctx.property_input["plot"].get("building_envelope") or {}
    al = env.get("alind_sides")
    if not isinstance(al, dict):
        return make_verdict(rule, status="MISSING_OPTIONAL_INPUT", computed_evidence={"alind_sides": None})
    key = (bool(al.get("E")), bool(al.get("S")), bool(al.get("W")), bool(al.get("N")))
    name, good = EKSHAAL_16_TABLE[key]
    return make_verdict(rule, status="IDEAL" if good else "DEFECT", severity="INFO" if good else "MEDIUM", computed_evidence={"ekshaal_type": name, "alind_ESWN": list(key)})


def _room_dirs_missing_sw(dirs: set[str]) -> bool:
    return (bool(dirs) and "S" not in dirs) or (len(dirs) >= 3 and "W" not in dirs)


def _room_build_order(ctx: EvaluationContext) -> list[str]:
    return [str(x).upper() for x in ((ctx.property_input["plot"].get("building_envelope") or {}).get("room_build_order") or [])]


def _r0043(ctx: EvaluationContext, rule: Dict[str, Any]) -> Dict[str, Any]:
    order = _room_build_order(ctx)
    if order:
        ok = order[:4] == ["S", "W", "N", "E"][:len(order)]
        return make_verdict(rule, status="IDEAL" if ok else "DEFECT", severity="INFO" if ok else "MEDIUM", computed_evidence={"room_build_order": order})
    dirs = {str(r.get("primary_direction_8") or "").upper() for r in ctx.property_input.get("rooms", [])}
    bad = _room_dirs_missing_sw(dirs)
    return make_verdict(rule, status="DEFECT" if bad else "ACCEPTABLE", severity="MEDIUM" if bad else "INFO", computed_evidence={"room_directions": sorted(dirs)})


def _r0045(ctx: EvaluationContext, rule: Dict[str, Any]) -> Dict[str, Any]:
    mat = str((ctx.property_input["plot"].get("building_envelope") or {}).get("wall_material") or "").upper()
    if not mat:
        return make_verdict(rule, status="MISSING_OPTIONAL_INPUT", computed_evidence={})
    st = "IDEAL" if mat in ("STRONG_BRICK", "STONE") else ("CONDITIONAL" if mat == "FEEBLE_BRICK" else "ACCEPTABLE")
    return make_verdict(rule, status=st, severity="INFO", computed_evidence={"wall_material": mat})


_WATER_TYPES = frozenset({"WELL", "SUMP", "POND", "RESERVOIR", "WATER_TANK", "UNDERGROUND_TANK"})
_BAD_WELL_DIRS = frozenset({"CENTER", "SE", "S", "SW", "NW"})


def _classify_reservoir_shapes(shapes: list[tuple[Any, str]]) -> str:
    non_empty = [s for _, s in shapes if s]
    valid = RESERVOIR_SUPREME_SHAPES | RESERVOIR_MEDIUM_SHAPES
    if any(s not in valid for s in non_empty):
        return "DEFECT"
    return "IDEAL" if all(s in RESERVOIR_SUPREME_SHAPES for s in non_empty) else "ACCEPTABLE"


def _is_water_fixture(fx: Dict[str, Any]) -> bool:
    return str(fx.get("type", "")).upper() in _WATER_TYPES


def _fixture_shapes(items: list[Dict[str, Any]]) -> list[tuple[Any, str]]:
    return [(fx["id"], str((fx.get("attributes") or {}).get("shape") or "").upper()) for fx in items]


def _r0046(ctx: EvaluationContext, rule: Dict[str, Any]) -> Dict[str, Any]:
    items = [fx for fx in ctx.property_input.get("fixtures", []) if _is_water_fixture(fx)]
    if not items:
        return make_verdict(rule, status="MISSING_OPTIONAL_INPUT", computed_evidence={})
    shapes = _fixture_shapes(items)
    if not any(s for _, s in shapes):
        return make_verdict(rule, status="MISSING_OPTIONAL_INPUT", computed_evidence={"shapes": shapes})
    st = _classify_reservoir_shapes(shapes)
    return make_verdict(rule, status=st, severity="MEDIUM" if st == "DEFECT" else "INFO", computed_evidence={"shapes": shapes})


def _is_well_dir_bad(direction: str, auth: str) -> bool:
    return direction in _BAD_WELL_DIRS or (auth == "BRIHAT_SAMHITA" and direction in ("E", "W"))


def _partition_wells(fprojs: list[Any], auth: str) -> tuple[list[Dict[str, Any]], list[Dict[str, Any]]]:
    entries = [{"fixture_id": fp.fixture_id, "direction": str(fp.direction_8 or "").upper()} for fp in fprojs]
    return [e for e in entries if _is_well_dir_bad(e["direction"], auth)], [e for e in entries if not _is_well_dir_bad(e["direction"], auth)]


def _r0047(ctx: EvaluationContext, rule: Dict[str, Any]) -> Dict[str, Any]:
    fprojs = [fp for fp in ctx.geometry.fixture_projections if fp.fixture_type in _WATER_TYPES]
    auth = str(ctx.config["well_authority"]).upper()
    if not fprojs:
        return make_verdict(rule, status="MISSING_OPTIONAL_INPUT", computed_evidence={"well_authority": auth})
    bad, ok = _partition_wells(fprojs, auth)
    return make_verdict(rule, status="DEFECT" if bad else "IDEAL", severity="CRITICAL" if bad else "INFO", computed_evidence={"well_authority": auth, "bad": bad, "ok": ok})


def _r0048(ctx: EvaluationContext, rule: Dict[str, Any]) -> Dict[str, Any]:
    flags = [fx for fx in ctx.property_input.get("fixtures", []) if str(fx.get("type", "")).upper() == "FLAG"]
    if not flags:
        return make_verdict(rule, status="MISSING_OPTIONAL_INPUT", computed_evidence={"flag_palette": dict(FLAG_COLORS_BY_DIR)})
    checks = [{"fixture_id": f["id"], "direction": f.get("direction_8"), "color": f.get("color_family"), "expected": FLAG_COLORS_BY_DIR.get(str(f.get("direction_8") or "").upper())} for f in flags]
    return make_verdict(rule, status="ACCEPTABLE", severity="INFO", computed_evidence={"flags": checks})


def _r0049(ctx: EvaluationContext, rule: Dict[str, Any]) -> Dict[str, Any]:
    hspec = resolve_hasta_spec(ctx.config)
    return make_verdict(rule, status="FORMULA", severity="INFO", computed_evidence={"hasta_standard": hspec["hasta_standard"], "hasta_cm": hspec["hasta_cm"], "angula_cm": hspec["angula_cm"]})


def _r0050(ctx: EvaluationContext, rule: Dict[str, Any]) -> Dict[str, Any]:
    np = dict(ctx.navapadartha_9 or {})
    if not np:
        return make_verdict(rule, status="MISSING_OPTIONAL_INPUT", computed_evidence={})
    st = "IDEAL" if np.get("core_pass") else "DEFECT"
    return make_verdict(rule, status=st, severity="INFO" if st == "IDEAL" else "CRITICAL", computed_evidence=np)


def _r0051(ctx: EvaluationContext, rule: Dict[str, Any]) -> Dict[str, Any]:
    plot = ctx.property_input["plot"]
    width = plot.get("width")
    c_status = str(ctx.property_input["property"].get("construction_status") or "").upper()
    if width is None:
        return make_verdict(rule, status="MISSING_OPTIONAL_INPUT", computed_evidence={})
    hcm = float(resolve_hasta_spec(ctx.config)["hasta_cm"])
    b_h = to_hasta(float(width), str(plot.get("unit", "FEET")), hcm)
    in_scope = 11.0 <= b_h <= 32.0 and c_status != "OCCUPIED"
    return make_verdict(rule, status="IDEAL" if in_scope else "CONDITIONAL", severity="INFO", computed_evidence={"breadth_hasta": round(b_h, 4), "construction_status": c_status, "ayadi_applicable": in_scope})


def _r0052(ctx: EvaluationContext, rule: Dict[str, Any]) -> Dict[str, Any]:
    plot = ctx.property_input["plot"]
    ar = ctx.geometry.aspect_ratio
    w = float(plot.get("width") or 0.0)
    wall_t = round(w / 16.0, 4) if w else None
    bad = ar >= 2.0
    return make_verdict(rule, status="DEFECT" if bad else "FORMULA", severity="HIGH" if bad else "INFO", computed_evidence={"aspect_ratio": ar, "recommended_brick_wall_thickness": wall_t, "upper_floor_decay_ratio": "11/12"})


def _checked_beds(fixtures: list[Dict[str, Any]], mode: str) -> list[Dict[str, Any]]:
    out = []
    for b in fixtures:
        a = b.get("attributes") or {}
        if "BED" in str(b.get("type", "")).upper() and a.get("length_in"):
            out.append({"fixture_id": b["id"], **evaluate_vkp_bed_proportions(float(a["length_in"]), a.get("width_in"), a.get("height_in"), mode)})
    return out


def _r0053(ctx: EvaluationContext, rule: Dict[str, Any]) -> Dict[str, Any]:
    mode = str(ctx.config.get("vkp_bed_proportion_mode", "STANDARD_HALF_QUARTER"))
    checked = _checked_beds(ctx.property_input.get("fixtures", []), mode)
    if not checked:
        return make_verdict(rule, status="FORMULA", severity="INFO", computed_evidence={"mode": mode, "default_81in": evaluate_vkp_bed_proportions(81.0, 40.5, 20.25, mode)})
    all_ok = all(c["aligned"] for c in checked)
    return make_verdict(rule, status="IDEAL" if all_ok else "DEFECT", severity="INFO" if all_ok else "LOW", computed_evidence={"mode": mode, "beds": checked})


def _shailya_status(items: list[str], depth: float, done: bool) -> tuple[str, str]:
    if items and depth < 7.0 and not done:
        return ("DEFECT", "HIGH")
    return ("REMEDY" if (done or depth >= 7.0) else "ACCEPTABLE", "INFO")


def _r0054(ctx: EvaluationContext, rule: Dict[str, Any]) -> Dict[str, Any]:
    sp = ctx.property_input["plot"].get("shailya_profile") or {}
    if not sp:
        return make_verdict(rule, status="MISSING_OPTIONAL_INPUT", computed_evidence={})
    items = sorted({str(x).upper() for x in (sp.get("detected_items") or [])} & SHAILYA_ITEMS)
    depth = float(sp.get("excavation_depth_ft") or 0.0)
    done = bool(sp.get("shailyodwar_completed", False))
    st, sev = _shailya_status(items, depth, done)
    ev = {"shailya_items": items, "excavation_depth_ft": depth, "shailyodwar_completed": done}
    return make_verdict(rule, status=st, severity=sev, computed_evidence=ev)


def _r0055(ctx: EvaluationContext, rule: Dict[str, Any]) -> Dict[str, Any]:
    vp = ctx.property_input["plot"].get("vedh_profile") or {}
    barrier = str(vp.get("barrier_between") or "").upper()
    hidden = bool(vp.get("defect_not_visible_across_river", False))
    if not barrier and not hidden:
        return make_verdict(rule, status="CONDITIONAL", severity="INFO", computed_evidence={"barrier_between": None})
    ok = barrier in NATURAL_BARRIERS or hidden
    return make_verdict(rule, status="ACCEPTABLE" if ok else "CONDITIONAL", severity="INFO", computed_evidence={"barrier_between": barrier, "defect_not_visible_across_river": hidden})


ROOM_WATER_REMEDY_HANDLERS: Dict[str, RuleHandler] = {
    "RULE-BK06-0015": _r0015, "RULE-BK06-0016": _r0016, "RULE-BK06-0022": _r0022,
    "RULE-BK06-0023": _r0023, "RULE-BK06-0041": _r0041, "RULE-BK06-0042": _r0042,
    "RULE-BK06-0043": _r0043, "RULE-BK06-0045": _r0045, "RULE-BK06-0046": _r0046,
    "RULE-BK06-0047": _r0047, "RULE-BK06-0048": _r0048, "RULE-BK06-0049": _r0049,
    "RULE-BK06-0050": _r0050, "RULE-BK06-0051": _r0051, "RULE-BK06-0052": _r0052,
    "RULE-BK06-0053": _r0053, "RULE-BK06-0054": _r0054, "RULE-BK06-0055": _r0055,
}
