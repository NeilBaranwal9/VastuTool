"""FastAPI TestClient suite covering Stage 9 + Stage 10 API contracts and auto-port fallback."""

from __future__ import annotations

import hashlib
import json
import socket

from fastapi.testclient import TestClient

from vastu_core.validation import validate_audit_report
from vastu_studio.__main__ import find_available_port
from vastu_studio.api import app

client = TestClient(app)


def test_health_and_presets() -> None:
    r_h = client.get("/api/health")
    assert r_h.status_code == 200
    assert r_h.headers.get("cache-control") == "no-store"
    h = r_h.json()
    assert h["status"] == "ok" and h["rules_count"] == 319
    assert h["rules_registry_sha256"] == "e721bef74c4b6bb8d7bbca7e845d98d02cdd8c518addd9f802e43d618b87e67f"
    assert h["per_book_counts"]["BK06"] == 55

    r_p = client.get("/api/presets")
    assert r_p.status_code == 200
    p = r_p.json()
    assert "MODERN_16ZONE_DEFAULT" in p["presets"]
    assert "CLASSICAL_NORTH_VISHWAKARMA" in p["presets"]
    assert "VKP_24IN" in p["schema_metadata"]["hasta_standard"]["enum"]
    assert "COMPARE_BOTH" in p["schema_metadata"]["gridding_method"]["enum"]


def test_fixtures_listing_loading_and_traversal_block() -> None:
    r_list = client.get("/api/fixtures")
    assert r_list.status_code == 200
    names = [f["name"] for f in r_list.json()["fixtures"]]
    assert "square_10x10_north0" in names and "classical_house_bk01" in names
    assert client.get("/api/fixtures/square_10x10_north0").status_code == 200
    assert client.get("/api/fixtures/..%2F..%2Fpyproject").status_code in (400, 404)
    assert client.get("/api/fixtures/does_not_exist_xyz").status_code == 404


def test_validate_audit_determinism_and_schema_compliance() -> None:
    prop = client.get("/api/fixtures/square_10x10_north0").json()["property_input"]
    assert client.post("/api/validate", json={"property_input": prop}).status_code == 200
    r_inv = client.post("/api/validate", json={"property_input": {"schema_version": "1.0.0"}})
    assert r_inv.status_code == 422 and len(r_inv.json()["details"]) > 0

    r1 = client.post("/api/audit", json={"property_input": prop, "preset": "MODERN_16ZONE_DEFAULT"})
    r2 = client.post("/api/audit", json={"property_input": prop, "preset": "MODERN_16ZONE_DEFAULT"})
    assert r1.status_code == 200 and r2.status_code == 200
    b1, b2 = r1.json(), r2.json()
    validate_audit_report(b1["report"])
    assert len(b1["overlay_geometry"]["zone_wedges"]) == 16
    assert len(b1["overlay_geometry"]["pada_wedges"]) == 32
    s1 = hashlib.sha256(json.dumps(b1["report"], sort_keys=True).encode("utf-8")).hexdigest()
    s2 = hashlib.sha256(json.dumps(b2["report"], sort_keys=True).encode("utf-8")).hexdigest()
    assert s1 == s2


def test_compare_what_if_ayadi_and_rule_detail() -> None:
    prop = client.get("/api/fixtures/square_10x10_north0").json()["property_input"]
    r_cmp = client.post("/api/compare", json={"property_input": prop, "presets": ["MODERN_16ZONE_DEFAULT", "CLASSICAL_NIRANJAN_BABU"]})
    assert r_cmp.status_code == 200 and len(r_cmp.json()["divergent_verdicts"]) > 0

    r_wi = client.post(
        "/api/what-if",
        json={"property_input": prop, "mutations": [{"op": "set_room_color", "room_id": "r_kitchen", "slot": "wall_colors", "value": ["CREAM"]}], "preset": "MODERN_16ZONE_DEFAULT"},
    )
    assert r_wi.status_code == 200 and len(r_wi.json()["resolved_defects"]) > 0 and r_wi.json()["introduced_defects"] == []

    r_ay = client.post("/api/ayadi", json={"length": 31, "width": 21, "unit": "HASTA", "hasta_standard": "VKP_24IN"})
    assert r_ay.status_code == 200
    ay_json = r_ay.json()
    assert ay_json["comparison"]["ACHARYA_18IN"]["hasta_cm"] == 45.72
    assert ay_json["comparison"]["VKP_24IN"]["hasta_cm"] == 60.96
    assert ay_json["comparison"]["MAYAMATA_72CM"]["hasta_cm"] == 72.0
    assert ay_json["navapadartha_9"]["pind"] == 651
    assert ay_json["navapadartha_9"]["aay"] == 3

    r_rule = client.get("/api/rules/RULE-BK01-0001")
    assert r_rule.status_code == 200 and r_rule.json()["citation"] == "[BK-01 | p.015]"
    assert client.get("/api/rules/RULE-BK99-9999").status_code == 404


def test_glossary_and_project_validation() -> None:
    r_gl = client.get("/api/glossary")
    assert r_gl.status_code == 200
    gl = r_gl.json()
    assert gl["count"] > 30
    assert any("Brahmasthana" in t["term"] for t in gl["terms"])

    prop = client.get("/api/fixtures/square_10x10_north0").json()["property_input"]
    # Single-floor auto-upgrade
    r_up = client.post("/api/projects/validate", json={"project": prop})
    assert r_up.status_code == 200 and r_up.json()["upgraded_from_single_floor"] is True

    # Valid 2-floor project
    proj_2f = {
        "project_version": "1.0",
        "name": "Duplex",
        "active_floor_index": 0,
        "floors": [
            {"id": "f0", "label": "Ground Floor", "floor_number": 0, "property_input": prop},
            {"id": "f1", "label": "First Floor", "floor_number": 1, "property_input": prop},
        ],
    }
    r_ok = client.post("/api/projects/validate", json={"project": proj_2f})
    assert r_ok.status_code == 200 and r_ok.json()["floor_count"] == 2

    # Invalid floor rejected 422
    proj_bad = {
        "project_version": "1.0", "name": "Bad", "active_floor_index": 0,
        "floors": [{"id": "f0", "label": "Ground", "floor_number": 0, "property_input": {"schema_version": "1.0.0"}}],
    }
    assert client.post("/api/projects/validate", json={"project": proj_bad}).status_code == 422


def _square_report() -> dict:
    prop = client.get("/api/fixtures/square_10x10_north0").json()["property_input"]
    return client.post("/api/audit", json={"property_input": prop, "preset": "MODERN_16ZONE_DEFAULT"}).json()["report"]


def test_explain_and_chat_offline() -> None:
    report = _square_report()
    r_ov = client.post("/api/explain", json={"audit_report": report})
    assert r_ov.status_code == 200
    ov = r_ov.json()
    assert ov["mode"] == "offline_grounded" and len(ov["how_it_worked"]) >= 3 and len(ov["top_priorities"]) > 0

    r_rule = client.post("/api/explain", json={"audit_report": report, "focus_type": "rule", "focus_id": "RULE-BK03-0016"})
    assert r_rule.status_code == 200 and r_rule.json()["citation"] == "[BK-03 | p.007]"

    r_room = client.post("/api/explain", json={"audit_report": report, "focus_type": "room", "focus_id": "r_kitchen"})
    assert r_room.status_code == 200 and "SE" in r_room.json()["headline"]

    r_chat = client.post("/api/explain/chat", json={"question": "Summarize my biggest issues", "audit_report": report})
    assert r_chat.status_code == 200 and r_chat.json()["mode"] == "offline_grounded" and len(r_chat.json()["cited_rule_ids"]) > 0


def _fake_http_client(captured: dict, fail: bool = False):
    class _FakeResp:
        def raise_for_status(self):
            return None

        def json(self):
            return {"choices": [{"message": {"content": "Fix RULE-BK03-0016 in the SE kitchen."}}]}

    class _FakeClient:
        def __init__(self, timeout=20.0):
            pass

        def __enter__(self):
            return self

        def __exit__(self, *args):
            return False

        def post(self, url, headers=None, json=None):
            if fail:
                raise ConnectionError("offline")
            captured.update(url=url, json=json)
            return _FakeResp()

    return _FakeClient


def test_chat_mocked_byok_and_fallback(monkeypatch) -> None:
    report, captured = _square_report(), {}
    monkeypatch.setattr("vastu_studio.explainer_llm.httpx.Client", _fake_http_client(captured))
    r_byok = client.post(
        "/api/explain/chat",
        json={"question": "What should I fix?", "mode": "llm", "audit_report": report, "llm_config": {"base_url": "http://127.0.0.1:11434/v1", "model": "test-model"}},
    )
    assert r_byok.status_code == 200 and r_byok.json()["mode"] == "byok_llm"
    assert r_byok.json()["mode_used"] == "llm"
    assert "RULE-BK03-0016" in r_byok.json()["cited_rule_ids"]
    assert "strictly grounded" in captured["json"]["messages"][0]["content"].lower()

    monkeypatch.setattr("vastu_studio.explainer_llm.httpx.Client", _fake_http_client({}, fail=True))
    r_fb = client.post(
        "/api/explain/chat",
        json={"question": "Summarize issues", "mode": "llm", "audit_report": report, "llm_config": {"base_url": "http://127.0.0.1:11434/v1", "model": "dead"}},
    )
    assert r_fb.status_code == 200 and r_fb.json()["mode"] == "offline_grounded"
    assert r_fb.json()["mode_used"] == "deterministic_fallback" and "notice" in r_fb.json()


def test_find_available_port_fallback_when_busy() -> None:
    blocker = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    blocker.bind(("127.0.0.1", 0))
    blocker.listen(1)
    busy_port = int(blocker.getsockname()[1])
    try:
        alt = find_available_port("127.0.0.1", busy_port, max_attempts=10)
        assert alt != busy_port and busy_port < alt < busy_port + 10
    finally:
        blocker.close()


def test_index_html_served_offline() -> None:
    r = client.get("/")
    assert r.status_code == 200 and "VastuTool Studio" in r.text
    sanitized = r.text.replace("http://www.w3.org/2000/svg", "")
    assert "https://" not in sanitized and "http://" not in sanitized


def test_analytics_and_pdf_blueprint_endpoints() -> None:
    import base64
    import pymupdf

    prop = client.get("/api/fixtures/square_10x10_north0").json()["property_input"]
    r_ok = client.post("/api/analytics", json={"property_input": prop, "preset": "MODERN_16ZONE_DEFAULT"})
    assert r_ok.status_code == 200
    body = r_ok.json()
    assert len(body["zones_8"]) == 8 and len(body["padas_32"]) == 32 and len(body["devtas_45"]) == 45
    assert client.post("/api/analytics", json={"property_input": {"schema_version": "1.0.0"}}).status_code == 422

    with pymupdf.open() as doc:
        doc.new_page(width=200, height=150).insert_text((20, 40), "Floor Plan Page 1")
        doc.new_page(width=200, height=150).insert_text((20, 40), "Floor Plan Page 2")
        pdf_bytes = doc.tobytes()
    b64 = base64.b64encode(pdf_bytes).decode("ascii")
    r_p1 = client.post("/api/blueprint/render-pdf", json={"pdf_base64": b64, "page": 1})
    r_p2 = client.post("/api/blueprint/render-pdf", json={"pdf_base64": b64, "page": 2})
    assert r_p1.status_code == 200 and r_p1.json()["page_count"] == 2
    assert r_p1.json()["data_url"].startswith("data:image/png;base64,")
    assert r_p2.status_code == 200 and r_p2.json()["page"] == 2
    assert client.post("/api/blueprint/render-pdf", json={"pdf_base64": b64, "page": 5}).status_code == 422
    assert client.post("/api/blueprint/render-pdf", json={"pdf_base64": "bm90LXBkZg==", "page": 1}).status_code == 422


def test_catalog_and_placement_endpoints() -> None:
    r_cat = client.get("/api/catalog")
    assert r_cat.status_code == 200
    cat = r_cat.json()
    assert cat["total"] == 45 and cat["res_count"] == 33 and cat["com_count"] == 12

    prop = client.get("/api/fixtures/square_10x10_north0").json()["property_input"]
    r_rec = client.post("/api/placement/recommend", json={"property_input": prop, "item_code": "STV", "preset": "MODERN_16ZONE_DEFAULT"})
    assert r_rec.status_code == 200
    rec = r_rec.json()
    assert len(rec["zone_rankings"]) == 16 and rec["recommended_placement"]["zone_16"] in ("SE", "SSE")

    r_auto = client.post("/api/placement/auto", json={"property_input": prop, "item_codes": ["GAT", "TMP", "STV"], "preset": "MODERN_16ZONE_DEFAULT"})
    assert r_auto.status_code == 200
    assert len(r_auto.json()["placements"]) == 3

    assert client.post("/api/placement/recommend", json={"property_input": prop, "item_code": "NOPE"}).status_code == 422
    assert client.post("/api/placement/auto", json={"property_input": prop, "item_codes": ["NOPE"]}).status_code == 422
