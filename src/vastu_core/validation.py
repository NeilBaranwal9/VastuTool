"""Draft 2020-12 JSON Schema validators for input, config, and audit report."""

from __future__ import annotations

import json
import pathlib
from functools import lru_cache
from typing import Any, Dict

from jsonschema import Draft202012Validator
from referencing import Registry, Resource

REPO_ROOT = pathlib.Path(__file__).resolve().parents[2]
SCHEMAS_DIR = REPO_ROOT / "schemas"


class SchemaValidationError(ValueError):
    """Raised when a payload fails Draft 2020-12 schema validation."""

    def __init__(self, schema_name: str, errors: list[str]) -> None:
        self.schema_name = schema_name
        self.errors = errors
        super().__init__(f"{schema_name} validation failed: " + "; ".join(errors))


def _load_json(filename: str) -> Dict[str, Any]:
    path = SCHEMAS_DIR / filename
    return json.loads(path.read_text(encoding="utf-8"))


@lru_cache(maxsize=1)
def _build_registry() -> Registry:
    registry = Registry()
    for fname in (
        "property_input.schema.json",
        "engine_config.schema.json",
        "audit_report.schema.json",
    ):
        schema = _load_json(fname)
        resource = Resource.from_contents(schema)
        registry = registry.with_resource(schema["$id"], resource)
        registry = registry.with_resource(fname, resource)
    return registry


@lru_cache(maxsize=4)
def _get_validator(filename: str) -> Draft202012Validator:
    schema = _load_json(filename)
    return Draft202012Validator(schema, registry=_build_registry())


def _format_errors(validator: Draft202012Validator, payload: Dict[str, Any]) -> list[str]:
    errs = sorted(validator.iter_errors(payload), key=lambda e: list(e.absolute_path))
    formatted: list[str] = []
    for err in errs:
        path = ".".join(str(p) for p in err.absolute_path) or "$"
        formatted.append(f"{path}: {err.message}")
    return formatted


def validate_property_input(payload: Dict[str, Any]) -> None:
    validator = _get_validator("property_input.schema.json")
    errs = _format_errors(validator, payload)
    if errs:
        raise SchemaValidationError("property_input.schema.json", errs)


def validate_engine_config(payload: Dict[str, Any]) -> None:
    validator = _get_validator("engine_config.schema.json")
    errs = _format_errors(validator, payload)
    if errs:
        raise SchemaValidationError("engine_config.schema.json", errs)
    if payload.get("hasta_standard") == "CUSTOM_CM":
        custom = payload.get("custom_hasta_cm")
        if custom is None or custom <= 0:
            raise SchemaValidationError(
                "engine_config.schema.json",
                ["custom_hasta_cm: must be > 0 when hasta_standard is CUSTOM_CM"],
            )


def validate_audit_report(payload: Dict[str, Any]) -> None:
    validator = _get_validator("audit_report.schema.json")
    errs = _format_errors(validator, payload)
    if errs:
        raise SchemaValidationError("audit_report.schema.json", errs)
