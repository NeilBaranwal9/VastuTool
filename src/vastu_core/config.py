"""Preset expansion and EngineConfig resolution matching engine_config.schema.json."""

from __future__ import annotations

import copy
import json
import pathlib
from functools import lru_cache
from typing import Any, Dict

from .validation import validate_engine_config

REPO_ROOT = pathlib.Path(__file__).resolve().parents[2]
CONFIG_SCHEMA_PATH = REPO_ROOT / "schemas" / "engine_config.schema.json"


@lru_cache(maxsize=1)
def _load_schema() -> Dict[str, Any]:
    return json.loads(CONFIG_SCHEMA_PATH.read_text(encoding="utf-8"))


@lru_cache(maxsize=1)
def get_schema_defaults() -> Dict[str, Any]:
    schema = _load_schema()
    defaults: Dict[str, Any] = {}
    for key, spec in schema.get("properties", {}).items():
        if "default" in spec:
            defaults[key] = copy.deepcopy(spec["default"])
    return defaults


@lru_cache(maxsize=1)
def list_presets() -> Dict[str, Dict[str, Any]]:
    schema = _load_schema()
    raw_presets = schema["$defs"]["presets"]["const"]
    base = get_schema_defaults()
    resolved: Dict[str, Dict[str, Any]] = {}
    for name, body in sorted(raw_presets.items()):
        cfg = copy.deepcopy(base)
        cfg["preset"] = name
        cfg.update(copy.deepcopy(body))
        resolved[name] = cfg
    return resolved


def resolve_config(
    raw_config: Dict[str, Any] | None = None,
    preset_override: str | None = None,
) -> Dict[str, Any]:
    """Expand preset defaults, overlay explicit config fields, and validate."""
    presets = list_presets()
    defaults = get_schema_defaults()
    cfg_in = copy.deepcopy(raw_config) if raw_config is not None else {}

    preset_name = preset_override or cfg_in.get("preset") or defaults["preset"]
    if preset_name == "CUSTOM":
        resolved = copy.deepcopy(defaults)
        resolved["preset"] = "CUSTOM"
        resolved.update(cfg_in)
    elif preset_name in presets:
        resolved = copy.deepcopy(presets[preset_name])
        resolved.update(cfg_in)
        resolved["preset"] = preset_name
    else:
        resolved = copy.deepcopy(defaults)
        resolved.update(cfg_in)
        resolved["preset"] = preset_name

    validate_engine_config(resolved)
    return resolved
