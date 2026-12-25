"""FastAPI TestClient suite covering all local Studio API endpoints and error paths."""

from __future__ import annotations

import hashlib
import json

from fastapi.testclient import TestClient

from vastu_core.validation import validate_audit_report
from vastu_studio.api import app

client = TestClient(app)


def test_health_and_presets() -> None:
    r_h = client.get("/api/health")
    assert r_h.status_code == 200
    assert r_h.headers.get("cache-control") == "no-store"
    h = r_h.json()
    assert h["status"] == "ok"
    assert h["rules_count"] == 264
    assert h["rules_registry_sha256"] == "fe7ed992b2a02173cd3b02d5585f779bc4fc1376acd5f681ab162b72a5be6ea1"

    r_p = client.get("/api/presets")
    assert r_p.status_code == 200
    p = r_p.json()
    assert "MODERN_16ZONE_DEFAULT" in p["presets"]
    assert "CLASSICAL_NIRANJAN_BABU" in p["presets"]
    assert "gridding_method" in p["schema_metadata"]
    assert "COMPARE_BOTH" in p["schema_metadata"]["gridding_method"]["enum"]


def test_fixtures_listing_loading_and_traversal_block() -> None:
    r_list = client.get("/api/fixtures")
    assert r_list.status_code == 200
    names = [f["name"] for f in r_list.json()["fixtures"]]
    assert "square_10x10_north0" in names
    assert "classical_house_bk01" in names

    r_sq = client.get("/api/fixtures/square_10x10_north0")
    assert r_sq.status_code == 200
    assert r_sq.json()["property_input"]["schema_version"] == "1.0.0"

    r_bad = client.get("/api/fixtures/..%2F..%2Fpyproject")
    assert r_bad.status_code in (400, 404)

    r_missing = client.get("/api/fixtures/does_not_exist_xyz")
    assert r_missing.status_code == 404


def test_validate_audit_determinism_and_schema_compliance() -> None:
    prop = client.get("/api/fixtures/square_10x10_north0").json()["property_input"]
    assert client.post("/api/validate", json={"property_input": prop}).status_code == 200

    r_inv = client.post("/api/validate", json={"property_input": {"schema_version": "1.0.0"}})
    assert r_inv.status_code == 422
    assert len(r_inv.json()["details"]) > 0

    r1 = client.post("/api/audit", json={"property_input": prop, "preset": "MODERN_16ZONE_DEFAULT"})
    r2 = client.post("/api/audit", json={"property_input": prop, "preset": "MODERN_16ZONE_DEFAULT"})
    assert r1.status_code == 200 and r2.status_code == 200
    b1 = r1.json()
    b2 = r2.json()
    validate_audit_report(b1["report"])
    assert isinstance(b1["elapsed_ms"], (int, float))
    assert len(b1["overlay_geometry"]["zone_wedges"]) == 16
    assert len(b1["overlay_geometry"]["pada_wedges"]) == 32

    s1 = hashlib.sha256(json.dumps(b1["report"], sort_keys=True).encode("utf-8")).hexdigest()
    s2 = hashlib.sha256(json.dumps(b2["report"], sort_keys=True).encode("utf-8")).hexdigest()
    assert s1 == s2


def test_compare_what_if_ayadi_and_rule_detail() -> None:
    prop = client.get("/api/fixtures/square_10x10_north0").json()["property_input"]

    r_cmp = client.post(
        "/api/compare",
        json={"property_input": prop, "presets": ["MODERN_16ZONE_DEFAULT", "CLASSICAL_NIRANJAN_BABU"]},
    )
    assert r_cmp.status_code == 200
    assert len(r_cmp.json()["divergent_verdicts"]) > 0

    r_wi = client.post(
        "/api/what-if",
        json={
            "property_input": prop,
            "mutations": [{"op": "set_room_color", "room_id": "r_kitchen", "slot": "wall_colors", "value": ["CREAM"]}],
            "preset": "MODERN_16ZONE_DEFAULT",
        },
    )
    assert r_wi.status_code == 200
    assert len(r_wi.json()["resolved_defects"]) > 0
    assert r_wi.json()["introduced_defects"] == []

    r_ay = client.post("/api/ayadi", json={"length": 40, "width": 30, "unit": "FEET"})
    assert r_ay.status_code == 200
    ay = r_ay.json()
    assert ay["comparison"]["ACHARYA_18IN"]["length_hasta"] != ay["comparison"]["MAYAMATA_72CM"]["length_hasta"]

    r_rule = client.get("/api/rules/RULE-BK01-0001")
    assert r_rule.status_code == 200
    assert r_rule.json()["citation"] == "[BK-01 | p.015]"
    assert client.get("/api/rules/RULE-BK99-9999").status_code == 404


def test_index_html_served_offline() -> None:
    r = client.get("/")
    assert r.status_code == 200
    assert "VastuTool Studio" in r.text
    sanitized = r.text.replace("http://www.w3.org/2000/svg", "")
    assert "https://" not in sanitized and "http://" not in sanitized
