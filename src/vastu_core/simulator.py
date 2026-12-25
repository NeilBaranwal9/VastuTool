"""Non-mutating deterministic What-If mutation simulator and delta calculator."""

from __future__ import annotations

import copy
from typing import Any, Callable, Dict, List, Mapping, Sequence

from .engine import run_audit
from .geometry.mahadwara import zone_16_to_dir_8

MutatorFn = Callable[[Dict[str, Any], Dict[str, Any], Mapping[str, Any]], None]


def _find_by_id(items: List[Dict[str, Any]], target_id: str, label: str) -> Dict[str, Any]:
    for item in items:
        if str(item.get("id")) == target_id:
            return item
    raise ValueError(f"{label} id not found: {target_id}")


def _mut_set_room_color(prop: Dict[str, Any], _cfg: Dict[str, Any], mut: Mapping[str, Any]) -> None:
    room = _find_by_id(prop.setdefault("rooms", []), str(mut["room_id"]), "room")
    slot = str(mut.get("slot", "wall_colors"))
    val = mut["value"]
    if slot == "wall_colors":
        room["wall_colors"] = list(val) if isinstance(val, list) else [str(val)]
    elif slot in ("ceiling_color", "floor_color", "curtain_color"):
        room[slot] = str(val)
    else:
        raise ValueError(f"Unsupported color slot: {slot}")


def _mut_move_room_zone(prop: Dict[str, Any], _cfg: Dict[str, Any], mut: Mapping[str, Any]) -> None:
    room = _find_by_id(prop.setdefault("rooms", []), str(mut["room_id"]), "room")
    if "zone_16" in mut:
        room["primary_zone_16"] = str(mut["zone_16"])
        room["primary_direction_8"] = zone_16_to_dir_8(str(mut["zone_16"])) or room.get("primary_direction_8", "N")
    if "direction_8" in mut:
        room["primary_direction_8"] = str(mut["direction_8"])
    if "polygon_vertices" in mut:
        room["polygon_vertices"] = copy.deepcopy(mut["polygon_vertices"])
    elif "zone_16" in mut or "direction_8" in mut:
        room.pop("polygon_vertices", None)


def _mut_move_fixture_zone(prop: Dict[str, Any], _cfg: Dict[str, Any], mut: Mapping[str, Any]) -> None:
    fx = _find_by_id(prop.setdefault("fixtures", []), str(mut["fixture_id"]), "fixture")
    if "zone_16" in mut:
        fx["zone_16"] = str(mut["zone_16"])
        fx["direction_8"] = zone_16_to_dir_8(str(mut["zone_16"])) or fx.get("direction_8", "N")
    if "direction_8" in mut:
        fx["direction_8"] = str(mut["direction_8"])
    if "position_xy" in mut:
        fx["position_xy"] = list(mut["position_xy"])
    elif "zone_16" in mut or "direction_8" in mut:
        fx.pop("position_xy", None)


def _mut_set_opening_pada(prop: Dict[str, Any], _cfg: Dict[str, Any], mut: Mapping[str, Any]) -> None:
    op = _find_by_id(prop.setdefault("openings", []), str(mut["opening_id"]), "opening")
    if "midpoint_xy" in mut:
        op["midpoint_xy"] = list(mut["midpoint_xy"])
    if "wall_side" in mut:
        op["wall_side"] = str(mut["wall_side"])


def _mut_set_opening_wall_division(prop: Dict[str, Any], _cfg: Dict[str, Any], mut: Mapping[str, Any]) -> None:
    op = _find_by_id(prop.setdefault("openings", []), str(mut["opening_id"]), "opening")
    op["wall_division_9"] = int(mut["wall_division_9"])
    if "wall_side" in mut:
        op["wall_side"] = str(mut["wall_side"])
    if "mandala_square" in mut:
        op.setdefault("attributes", {})["mandala_square"] = str(mut["mandala_square"])


def _mut_set_north_angle(prop: Dict[str, Any], _cfg: Dict[str, Any], mut: Mapping[str, Any]) -> None:
    ori = prop.setdefault("orientation", {})
    if "north_angle_deg" in mut:
        ori["north_angle_deg"] = float(mut["north_angle_deg"])
    if "compass_top_edge_deg" in mut:
        ori["compass_top_edge_deg"] = float(mut["compass_top_edge_deg"])
    if "magnetic_declination_deg" in mut:
        ori["magnetic_declination_deg"] = float(mut["magnetic_declination_deg"])


def _rescale_box(plot: Dict[str, Any], old_l: Any, old_w: Any, new_l: float, new_w: float) -> None:
    verts = plot.get("polygon_vertices") or []
    if len(verts) == 4 and old_l and old_w:
        plot["polygon_vertices"] = [[0.0, 0.0], [new_w, 0.0], [new_w, new_l], [0.0, new_l]]


def _mut_set_plot_dimensions(prop: Dict[str, Any], _cfg: Dict[str, Any], mut: Mapping[str, Any]) -> None:
    plot = prop.setdefault("plot", {})
    old_l, old_w = plot.get("length"), plot.get("width")
    new_l, new_w = float(mut["length"]), float(mut["width"])
    plot.update(length=new_l, width=new_w)
    for key, cast in (("height", float), ("thickness", float), ("unit", str)):
        if key in mut:
            plot[key] = cast(mut[key])
    if mut.get("rescale_polygon", True):
        _rescale_box(plot, old_l, old_w, new_l, new_w)


def _mut_toggle_config(_prop: Dict[str, Any], cfg: Dict[str, Any], mut: Mapping[str, Any]) -> None:
    cfg[str(mut["key"])] = mut["value"]


def _mut_apply_remedy(prop: Dict[str, Any], _cfg: Dict[str, Any], mut: Mapping[str, Any]) -> None:
    item: Dict[str, Any] = {"item_name": str(mut["item_name"])}
    for k in ("zone_16", "color_family", "metal_type", "mount_height_m", "mounting_method"):
        if k in mut:
            item[k] = mut[k]
    prop.setdefault("applied_remedies", []).append(item)


def _mut_remove_fixture(prop: Dict[str, Any], _cfg: Dict[str, Any], mut: Mapping[str, Any]) -> None:
    fid = str(mut["fixture_id"])
    before = prop.get("fixtures") or []
    after = [f for f in before if str(f.get("id")) != fid]
    if len(after) == len(before):
        raise ValueError(f"fixture id not found: {fid}")
    prop["fixtures"] = after


MUTATORS: Mapping[str, MutatorFn] = {
    "set_room_color": _mut_set_room_color,
    "move_room_zone": _mut_move_room_zone,
    "move_fixture_zone": _mut_move_fixture_zone,
    "set_opening_pada": _mut_set_opening_pada,
    "set_opening_wall_division": _mut_set_opening_wall_division,
    "set_north_angle": _mut_set_north_angle,
    "set_plot_dimensions": _mut_set_plot_dimensions,
    "toggle_config": _mut_toggle_config,
    "apply_remedy": _mut_apply_remedy,
    "remove_fixture": _mut_remove_fixture,
}


def _classify_verdict_change(rid: str, bv: Mapping[str, Any] | None, mv: Mapping[str, Any] | None) -> tuple[str, Dict[str, Any]] | None:
    bs = bv["status"] if bv else "ABSENT"
    ms = mv["status"] if mv else "ABSENT"
    if bs == ms:
        return None
    rec = {"rule_id": rid, "from_status": bs, "to_status": ms, "severity": (mv or bv)["severity"]}
    if bs == "DEFECT":
        return ("resolved", rec)
    return ("introduced" if ms == "DEFECT" else "changed", rec)


def _diff_verdicts(bm: Mapping[str, Any], mm: Mapping[str, Any]) -> tuple[list, list, list]:
    resolved, introduced, changed = [], [], []
    buckets = {"resolved": resolved, "introduced": introduced}
    for rid in sorted(set(bm) | set(mm)):
        entry = _classify_verdict_change(rid, bm.get(rid), mm.get(rid))
        if not entry:
            continue
        changed.append(entry[1])
        if entry[0] in buckets:
            buckets[entry[0]].append(entry[1])
    return resolved, introduced, changed


def _color_delta_map(report: Dict[str, Any]) -> Dict[str, list]:
    return {r["room_id"]: r["active_defects"] for r in report["room_color_recommendations"]}


def _diff_colors(base: Dict[str, Any], mut: Dict[str, Any], resolved: list, introduced: list) -> list:
    bc, mc = _color_delta_map(base), _color_delta_map(mut)
    color_delta = [{"room_id": rid, "before": bc.get(rid, []), "after": mc.get(rid, [])} for rid in sorted(set(bc) | set(mc)) if bc.get(rid, []) != mc.get(rid, [])]
    seen_res = {x["rule_id"] for x in resolved}
    for cd in color_delta:
        rid_tag = f"COLOR:{cd['room_id']}"
        if len(cd["after"]) < len(cd["before"]) and rid_tag not in seen_res:
            resolved.append({"rule_id": rid_tag, "from_status": "DEFECT", "to_status": "RESOLVED", "severity": "HIGH"})
        elif len(cd["after"]) > len(cd["before"]):
            introduced.append({"rule_id": rid_tag, "from_status": "CLEAR", "to_status": "DEFECT", "severity": "HIGH"})
    return color_delta


def _compute_delta(base: Dict[str, Any], mut: Dict[str, Any]) -> Dict[str, Any]:
    resolved, introduced, changed = _diff_verdicts(
        {v["rule_id"]: v for v in base["rule_verdicts"]},
        {v["rule_id"]: v for v in mut["rule_verdicts"]},
    )
    color_delta = _diff_colors(base, mut, resolved, introduced)
    b_sev, m_sev = base["summary_metrics"]["severity_counts"], mut["summary_metrics"]["severity_counts"]
    sev_delta = {k: m_sev[k] - b_sev[k] for k in ("CRITICAL", "HIGH", "MEDIUM", "LOW", "INFO")}
    net_imp = len(resolved) > len(introduced) or (len(resolved) == len(introduced) and mut["summary_metrics"]["demerit_count"] < base["summary_metrics"]["demerit_count"])
    return {
        "baseline_summary": base["summary_metrics"], "mutated_summary": mut["summary_metrics"],
        "resolved_defects": resolved, "introduced_defects": introduced, "changed_verdicts": changed,
        "severity_tier_delta": sev_delta, "room_color_delta": color_delta,
        "remedy_plan_delta": {"before_count": len(base["remedy_plan"]), "after_count": len(mut["remedy_plan"]), "count_delta": len(mut["remedy_plan"]) - len(base["remedy_plan"])},
        "ayadi_delta": {"before": base["ayadi_summary"], "after": mut["ayadi_summary"]},
        "net_improvement": net_imp,
    }


def run_what_if(
    property_input: Dict[str, Any],
    mutations: Sequence[Mapping[str, Any]],
    engine_config: Dict[str, Any] | None = None,
    *,
    preset: str | None = None,
) -> Dict[str, Any]:
    """Simulate ordered mutations purely without mutating caller dicts."""
    base_prop = copy.deepcopy(property_input)
    base_cfg = copy.deepcopy(engine_config) if engine_config is not None else {}
    if preset:
        base_cfg["preset"] = preset
    mut_prop = copy.deepcopy(base_prop)
    mut_cfg = copy.deepcopy(base_cfg)

    applied: List[Dict[str, Any]] = []
    for raw_mut in mutations:
        op = str(raw_mut.get("op", ""))
        if op not in MUTATORS:
            raise ValueError(f"Unsupported mutation op: {op}")
        MUTATORS[op](mut_prop, mut_cfg, raw_mut)
        applied.append(dict(raw_mut))

    base_report = run_audit(base_prop, base_cfg or None, preset=preset)
    mut_report = run_audit(mut_prop, mut_cfg or None, preset=None if "preset" in mut_cfg else preset)
    delta = _compute_delta(base_report, mut_report)
    delta["mutations_applied"] = applied
    return delta
