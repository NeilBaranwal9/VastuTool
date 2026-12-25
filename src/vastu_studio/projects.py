"""Multi-floor .vastu.json project envelope validation and single-floor upgrade helpers."""

from __future__ import annotations

import copy
from typing import Any, Dict, List

from vastu_core.config import resolve_config
from vastu_core.validation import SchemaValidationError, validate_property_input


def normalize_to_project(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Accept either a multi-floor project envelope or a legacy single-floor property_input."""
    if isinstance(payload.get("floors"), list) and "project_version" in payload:
        return copy.deepcopy(payload)
    if "schema_version" in payload and "plot" in payload:
        validate_property_input(payload)
        return {
            "project_version": "1.0",
            "name": "Imported Floor Plan",
            "active_floor_index": 0,
            "engine_config": resolve_config(),
            "floors": [{"id": "floor_ground", "label": "Ground Floor", "floor_number": 0, "property_input": copy.deepcopy(payload)}],
        }
    raise ValueError("Payload is neither a valid .vastu.json project nor a property_input.json")


def _check_floor_id(fid: str, idx: int, seen_ids: set[str], errors: List[str]) -> None:
    if not fid:
        errors.append(f"floors[{idx}].id: required non-empty string")
    elif fid in seen_ids:
        errors.append(f"floors[{idx}].id: duplicate floor id '{fid}'")
    seen_ids.add(fid)


def _validate_one_floor(floor: object, idx: int, seen_ids: set[str], errors: List[str]) -> None:
    if not isinstance(floor, dict):
        errors.append(f"floors[{idx}]: must be an object")
        return
    _check_floor_id(str(floor.get("id") or ""), idx, seen_ids, errors)
    if not floor.get("label"):
        errors.append(f"floors[{idx}].label: required non-empty string")
    prop = floor.get("property_input")
    if not isinstance(prop, dict):
        errors.append(f"floors[{idx}].property_input: required object")
        return
    try:
        validate_property_input(prop)
    except SchemaValidationError as exc:
        errors.extend(f"floors[{idx}].property_input.{e}" for e in exc.errors)


def _resolve_project_config(raw_cfg: object, errors: List[str]) -> Dict[str, Any] | None:
    if raw_cfg is None:
        return resolve_config()
    try:
        return resolve_config(raw_cfg)  # type: ignore[arg-type]
    except SchemaValidationError as exc:
        errors.extend(f"engine_config.{e}" for e in exc.errors)
        return None


def validate_project_envelope(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate every floor's property_input and the shared engine_config."""
    upgraded = "project_version" not in payload
    proj = normalize_to_project(payload)
    errors: List[str] = []
    floors = proj.get("floors") or []
    if not floors:
        errors.append("floors: must contain at least 1 floor")
    seen_ids: set[str] = set()
    for idx, floor in enumerate(floors):
        _validate_one_floor(floor, idx, seen_ids, errors)
    resolved_cfg = _resolve_project_config(proj.get("engine_config"), errors)
    if errors:
        raise SchemaValidationError("project_envelope", errors)
    active_idx = int(proj.get("active_floor_index", 0))
    proj["active_floor_index"] = active_idx if 0 <= active_idx < len(floors) else 0
    proj["engine_config"] = resolved_cfg
    return {"valid": True, "upgraded_from_single_floor": upgraded, "floor_count": len(floors), "project": proj}
