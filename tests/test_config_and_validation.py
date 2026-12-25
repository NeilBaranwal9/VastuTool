"""Tests for config preset expansion, JSON Schema validation, and registry integrity."""

from __future__ import annotations

import json
import pathlib

import pytest

from vastu_core.config import list_presets, resolve_config
from vastu_core.registry import RegistryIntegrityError, load_registry
from vastu_core.validation import SchemaValidationError, validate_property_input

FIXTURES = pathlib.Path(__file__).resolve().parent / "fixtures"


def test_all_named_presets_resolve_and_validate() -> None:
    presets = list_presets()
    expected = {
        "MODERN_16ZONE_DEFAULT",
        "CLASSICAL_NIRANJAN_BABU",
        "ELEMENTAL_COLOR_STRICT",
        "APPLIEDVASTU_APARTMENT",
        "DUAL_GRID_COMPARE",
        "CLASSICAL_NORTH_VISHWAKARMA",
    }
    assert expected.issubset(presets.keys())
    for name in expected:
        cfg = resolve_config(preset_override=name)
        assert cfg["preset"] == name


def test_custom_hasta_requires_positive_custom_cm() -> None:
    with pytest.raises(SchemaValidationError):
        resolve_config({"preset": "CUSTOM", "tradition_profile": "BK-02:Modern_16Zone_32Entrance", "hasta_standard": "CUSTOM_CM"})
    cfg = resolve_config({"preset": "CUSTOM", "tradition_profile": "BK-02:Modern_16Zone_32Entrance", "hasta_standard": "CUSTOM_CM", "custom_hasta_cm": 48.0})
    assert cfg["custom_hasta_cm"] == 48.0


def test_invalid_property_input_raises_structured_error() -> None:
    bad = {"schema_version": "1.0.0", "property": {"building_type": "HOUSE"}}
    with pytest.raises(SchemaValidationError) as exc:
        validate_property_input(bad)
    assert "orientation" in str(exc.value) or "plot" in str(exc.value)


def test_registry_sha256_integrity_and_tamper_detection(tmp_path: pathlib.Path) -> None:
    reg = load_registry()
    assert reg.total_rules == 319
    assert reg.content_sha256 == "e721bef74c4b6bb8d7bbca7e845d98d02cdd8c518addd9f802e43d618b87e67f"
    assert len(reg.modern_rule_ids()) == 63

    tampered = json.loads((pathlib.Path("rules/rules_registry.json")).read_text(encoding="utf-8"))
    tampered["rules"][0]["title"] = "TAMPERED"
    bad_path = tmp_path / "tampered.json"
    bad_path.write_text(json.dumps(tampered), encoding="utf-8")
    load_registry.cache_clear()
    try:
        with pytest.raises(RegistryIntegrityError):
            load_registry(bad_path)
    finally:
        load_registry.cache_clear()
        load_registry()


def test_fixture_files_all_validate_against_schema() -> None:
    for path in sorted(FIXTURES.glob("*.json")):
        if "mutations" in path.name:
            continue
        payload = json.loads(path.read_text(encoding="utf-8"))
        validate_property_input(payload)
