"""Stage 14 tests: zero-hardcoding loaders, EvidencePacket determinism, and real local mock LLM."""

from __future__ import annotations

import json
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from typing import Any, Dict, Iterator

import pytest
from fastapi.testclient import TestClient

from vastu_studio.api import app
from vastu_studio.explainer import answer_question, build_evidence_packet, explain_audit
from vastu_studio.explainer_sources import source_counts

client = TestClient(app)


def _square_report() -> Dict[str, Any]:
    prop = client.get("/api/fixtures/square_10x10_north0").json()["property_input"]
    return client.post("/api/audit", json={"property_input": prop, "preset": "MODERN_16ZONE_DEFAULT"}).json()["report"]


def _make_handler(state: Dict[str, Any]) -> type[BaseHTTPRequestHandler]:
    class _MockOpenAI(BaseHTTPRequestHandler):
        def log_message(self, _fmt: str, *_args: Any) -> None:
            return None

        def _send_json(self, code: int, payload: Dict[str, Any]) -> None:
            raw = json.dumps(payload).encode("utf-8")
            self.send_response(code)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(raw)))
            self.end_headers()
            self.wfile.write(raw)

        def do_GET(self) -> None:
            if state["behavior"] == "fail503":
                return self._send_json(503, {"error": "unavailable"})
            return self._send_json(200, {"data": [{"id": "mock-vastu-llm"}]})

        def do_POST(self) -> None:
            length = int(self.headers.get("Content-Length", "0"))
            body = json.loads(self.rfile.read(length).decode("utf-8"))
            state["last_request"] = body
            if state["behavior"] == "fail503":
                return self._send_json(503, {"error": "unavailable"})
            text = _reply_for_behavior(state["behavior"], body)
            return self._send_json(200, {"choices": [{"message": {"content": text}}]})

    return _MockOpenAI


def _reply_for_behavior(behavior: str, body: Dict[str, Any]) -> str:
    if behavior == "hallucinate":
        return "Fabricated finding referencing RULE-BK01-9999 alongside valid context."
    user_msg = body["messages"][-1]["content"]
    pkt = json.loads(user_msg.split("EvidencePacket:\n", 1)[1].split("\n\nRequest:", 1)[0])
    rules = pkt["allowed_ids"]["rules"]
    rid = rules[0] if rules else "RULE-BK03-0016"
    return f"Grounded summary citing {rid} strictly from the active EvidencePacket."


@pytest.fixture()
def mock_openai_server() -> Iterator[Dict[str, Any]]:
    state: Dict[str, Any] = {"behavior": "normal", "last_request": None}
    server = ThreadingHTTPServer(("127.0.0.1", 0), _make_handler(state))
    port = int(server.server_address[1])
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    state["base_url"] = f"http://127.0.0.1:{port}/v1"
    try:
        yield state
    finally:
        server.shutdown()
        server.server_close()
        thread.join(timeout=3.0)


def test_dynamic_sources_loaded_no_hardcoding() -> None:
    counts = source_counts()
    assert counts["rules"] == 319
    assert counts["conflicts"] == 31
    assert counts["adrs"] == 11
    assert counts["glossary_terms"] >= 90

    resp = client.get("/api/explain/status")
    assert resp.status_code == 200
    data = resp.json()
    assert data["sources"] == counts
    assert len(data["provider_presets"]) == 5
    assert "api_key" not in json.dumps(data).lower()


def test_evidence_packet_and_mode1_determinism() -> None:
    report = _square_report()
    p1 = build_evidence_packet(report, question="Why is r_kitchen color flagged?")
    p2 = build_evidence_packet(report, question="Why is r_kitchen color flagged?")
    assert p1["packet_sha256"] == p2["packet_sha256"]
    assert json.dumps(p1, sort_keys=True) == json.dumps(p2, sort_keys=True)
    assert len(p1["suggested_questions"]) >= 1
    assert len(p1["active_adrs"]) >= 1

    e1 = explain_audit(report)
    e2 = explain_audit(report)
    assert json.dumps(e1, sort_keys=True) == json.dumps(e2, sort_keys=True)
    assert e1["mode_used"] == "deterministic" and e1["grounding_report"]["verified"] is True

    a1 = answer_question("Explain CONFLICT-003", report)
    a2 = answer_question("Explain CONFLICT-003", report)
    assert json.dumps(a1, sort_keys=True) == json.dumps(a2, sort_keys=True)
    assert "CONFLICT-003" in a1["cited_conflict_ids"]


def test_llm_test_connection_and_no_secret_leak(mock_openai_server: Dict[str, Any]) -> None:
    secret = "sk-super-secret-token-xyz"
    cfg = {"base_url": mock_openai_server["base_url"], "model": "mock-vastu-llm", "api_key": secret, "temperature": 0.1}
    r_ok = client.post("/api/explain/test-connection", json={"llm_config": cfg})
    assert r_ok.status_code == 200
    body = r_ok.json()
    assert body["ok"] is True and body["model"] == "mock-vastu-llm"
    assert secret not in json.dumps(body)

    mock_openai_server["behavior"] = "fail503"
    r_err = client.post("/api/explain/test-connection", json={"llm_config": cfg})
    assert r_err.status_code == 200 and r_err.json()["ok"] is False
    assert secret not in json.dumps(r_err.json())


def test_llm_grounded_explain_chat_history_hallucination_and_fallback(mock_openai_server: Dict[str, Any]) -> None:
    report = _square_report()
    cfg = {"base_url": mock_openai_server["base_url"], "model": "mock-vastu-llm", "api_key": "test-key", "temperature": 0.1}

    r_exp = client.post("/api/explain", json={"audit_report": report, "mode": "llm", "llm_config": cfg})
    assert r_exp.status_code == 200
    ex = r_exp.json()
    assert ex["mode_used"] == "llm" and ex["grounding_report"]["verified"] is True
    assert ex["packet_sha256"] == ex["grounding_report"]["packet_sha256"]
    assert "EvidencePacket:" in mock_openai_server["last_request"]["messages"][-1]["content"]

    history = [{"role": "user", "content": "Hello"}, {"role": "assistant", "content": "Prior grounded answer"}]
    r_chat = client.post("/api/explain/chat", json={"question": "Why is kitchen flagged?", "mode": "llm", "history": history, "audit_report": report, "llm_config": cfg})
    assert r_chat.status_code == 200 and r_chat.json()["grounding_report"]["verified"] is True
    sent_msgs = mock_openai_server["last_request"]["messages"]
    assert any(m["content"] == "Prior grounded answer" for m in sent_msgs)

    mock_openai_server["behavior"] = "hallucinate"
    r_hal = client.post("/api/explain/chat", json={"question": "Explain defects", "mode": "llm", "audit_report": report, "llm_config": cfg})
    hal = r_hal.json()
    assert hal["grounding_report"]["verified"] is False
    assert "RULE-BK01-9999" in hal["grounding_report"]["unverified_citations"]
    assert "RULE-BK01-9999" in hal["grounding_report"]["unverified_details"]["fabricated"]
    assert hal["notice"]

    mock_openai_server["behavior"] = "fail503"
    r_fb = client.post("/api/explain/chat", json={"question": "Explain defects", "mode": "llm", "audit_report": report, "llm_config": cfg})
    fb = r_fb.json()
    assert fb["mode_used"] == "deterministic_fallback" and fb["fallback_reason"]
    assert fb["grounding_report"]["verified"] is True
