"""Stage 14 Headless Playwright E2E: dual-mode Explainer, local mock LLM, swatches, viewports."""

from __future__ import annotations

import json
import pathlib
import re
import socket
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from typing import Any, Iterator

import pytest
import uvicorn
from playwright.sync_api import Page, sync_playwright

REPO_ROOT = pathlib.Path(__file__).resolve().parents[1]
SHOT_DIR = REPO_ROOT / "workspace" / "stage14_screenshots"

REQUIRED_CSS_TOKENS = {
    "--bg-app": "#0d1117", "--bg-canvas": "#0b0f14", "--bg-panel": "#161d27",
    "--bg-elevated": "#202a36", "--border-default": "#344252", "--border-strong": "#46576b",
    "--text-primary": "#e8edf2", "--text-secondary": "#93a1b2", "--text-muted": "#6c7c8f",
    "--accent-primary": "#79b8ad", "--accent-secondary": "#c5a875", "--verdict-critical": "#d77d7d",
    "--verdict-high": "#d89476", "--verdict-medium": "#d5ad70", "--verdict-ideal": "#83b69a",
    "--verdict-info": "#87afcb",
}


def _free_port() -> int:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind(("127.0.0.1", 0))
        return int(s.getsockname()[1])


def _make_mock_llm_handler() -> type[BaseHTTPRequestHandler]:
    class _Handler(BaseHTTPRequestHandler):
        def log_message(self, _fmt: str, *_args: Any) -> None:
            return None

        def _reply(self, payload: dict[str, Any]) -> None:
            raw = json.dumps(payload).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(raw)))
            self.end_headers()
            self.wfile.write(raw)

        def do_GET(self) -> None:
            self._reply({"data": [{"id": "mock-vastu-llm"}]})

        def do_POST(self) -> None:
            body = json.loads(self.rfile.read(int(self.headers.get("Content-Length", "0"))).decode("utf-8"))
            user_txt = body["messages"][-1]["content"]
            pkt = json.loads(user_txt.split("EvidencePacket:\n", 1)[1].split("\n\nRequest:", 1)[0])
            rid = (pkt["allowed_ids"]["rules"] or ["RULE-BK03-0016"])[0]
            self._reply({"choices": [{"message": {"content": f"Grounded narrative explaining {rid} from EvidencePacket."}}]})

    return _Handler


@pytest.fixture(scope="module")
def live_studio_url() -> Iterator[str]:
    port = _free_port()
    config = uvicorn.Config("vastu_studio.api:app", host="127.0.0.1", port=port, log_level="error", ws="none")
    server = uvicorn.Server(config)
    thread = threading.Thread(target=server.run, daemon=True)
    thread.start()
    deadline = time.time() + 10.0
    while not server.started and time.time() < deadline:
        time.sleep(0.05)
    assert server.started, "Local uvicorn studio server failed to start"
    try:
        yield f"http://127.0.0.1:{port}"
    finally:
        server.should_exit = True
        thread.join(timeout=5.0)


@pytest.fixture(scope="module")
def mock_llm_url() -> Iterator[str]:
    server = ThreadingHTTPServer(("127.0.0.1", 0), _make_mock_llm_handler())
    port = int(server.server_address[1])
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        yield f"http://127.0.0.1:{port}/v1"
    finally:
        server.shutdown()
        server.server_close()
        thread.join(timeout=3.0)


def _assert_no_overflow(page: Page, label: str) -> None:
    overflow = page.evaluate("() => document.documentElement.scrollWidth - window.innerWidth")
    assert overflow <= 0, f"Horizontal overflow on {label}: {overflow}px"


def _verify_tokens_and_svg(page: Page) -> None:
    keys = list(REQUIRED_CSS_TOKENS.keys())
    computed = page.evaluate("(ks) => { const st = getComputedStyle(document.documentElement); return Object.fromEntries(ks.map((k) => [k, st.getPropertyValue(k).trim().toLowerCase()])); }", keys)
    for key, want in REQUIRED_CSS_TOKENS.items():
        assert computed[key] == want, f"Token {key}: got {computed[key]!r}, want {want!r}"
    texts = page.evaluate("""() => [...document.querySelectorAll("#cad-svg text")].map((el) => (el.textContent || "").trim()).filter(Boolean)""")
    assert {"N", "NE", "SE"} <= set(texts) and any("Kitchen" in t for t in texts)


def _verify_colors_and_whatif(page: Page) -> None:
    page.locator("button[data-itab='colors']").click()
    page.wait_for_selector(".swatch-tile[data-swatch-state='recommended']")
    with page.expect_response(lambda r: r.url.endswith("/api/what-if") and r.status == 200):
        page.locator("[data-whatif-room='r_kitchen'][data-whatif-color='CREAM']").first.click()
    page.wait_for_selector("#whatif-delta-banner")
    page.locator("#btn-revert-whatif").click()


def _verify_deterministic_explain(page: Page) -> None:
    page.locator("button[data-itab='explain']").click()
    page.wait_for_selector(".mode-toggle button[data-explain-mode='deterministic'].active")
    assert "Offline Deterministic" in (page.locator("#right-dock").text_content() or "")
    page.wait_for_selector("button.prompt-chip")
    with page.expect_response(lambda r: r.url.endswith("/api/explain/chat") and r.status == 200):
        page.locator("button.prompt-chip").first.click()
    page.wait_for_selector("#explain-chat-log .chat-bubble.assistant")
    assert "RULE-BK" in (page.locator("#explain-chat-log").text_content() or "")
    page.screenshot(path=str(SHOT_DIR / "explain_deterministic_1440.png"), full_page=False)


def _configure_and_test_llm(page: Page, mock_url: str) -> None:
    page.locator("#btn-open-settings").click()
    page.wait_for_selector("#settings-drawer.open")
    page.locator("#llm-base-url").fill(mock_url)
    page.locator("#llm-model").fill("mock-vastu-llm")
    page.locator("#llm-api-key").fill("test-key-e2e")
    with page.expect_response(lambda r: r.url.endswith("/api/explain/test-connection") and r.status == 200):
        page.locator("#btn-test-llm").click()
    page.wait_for_function("() => document.querySelector('#settings-body')?.textContent?.includes('Connected')")
    page.locator("#btn-test-llm").scroll_into_view_if_needed()
    page.screenshot(path=str(SHOT_DIR / "settings_llm_provider_1440.png"), full_page=False)
    page.keyboard.press("Escape")


def _verify_settings_and_llm_mode(page: Page, mock_url: str) -> None:
    _configure_and_test_llm(page, mock_url)
    with page.expect_response(lambda r: r.url.endswith("/api/explain") and r.status == 200):
        page.locator("button[data-explain-mode='llm']").click()
    page.wait_for_selector("#llm-narrative-card")
    assert "LLM Verified" in (page.locator("#llm-narrative-card").text_content() or "")
    page.locator("#explain-summary-card details.packet-details summary").click()
    assert "packet_sha256" in (page.locator("#explain-summary-card details.packet-details").text_content() or "")
    page.locator("#explain-input").fill("Explain kitchen color")
    with page.expect_response(lambda r: r.url.endswith("/api/explain/chat") and r.status == 200):
        page.locator("#btn-explain-send").click()
    page.wait_for_function("() => document.querySelector('#explain-chat-log')?.textContent?.includes('Grounded narrative')")
    page.screenshot(path=str(SHOT_DIR / "explain_llm_grounded_1440.png"), full_page=False)
    pill = page.locator("#llm-narrative-card button[data-open-verdict]").first
    rule_id = (pill.text_content() or "").strip()
    pill.click()
    page.wait_for_selector("#vf-search")
    assert page.locator("#vf-search").input_value() == rule_id
    assert re.match(r"RULE-BK0[1-6]-\d{4}", rule_id)


def _verify_secondary_and_responsive(page: Page) -> None:
    page.locator("button[data-view='compare']").click()
    with page.expect_response(lambda r: r.url.endswith("/api/compare") and r.status == 200):
        page.locator("#btn-run-compare").click()
    page.wait_for_selector("#compare-root table.data-table")
    _assert_no_overflow(page, "Compare 1440x900")
    page.locator("button[data-view='ayadi']").click()
    with page.expect_response(lambda r: r.url.endswith("/api/ayadi") and r.status == 200):
        page.locator("#btn-ayadi-calc").click()
    page.wait_for_selector(".ayadi-kpi-grid")
    page.set_viewport_size({"width": 1280, "height": 720})
    for view in ("compare", "ayadi", "guide", "studio"):
        page.locator(f"button[data-view='{view}']").click()
        _assert_no_overflow(page, f"{view} 1280x720")
    page.wait_for_selector("g[data-layer='shakti-16'] path[data-zone]")
    page.screenshot(path=str(SHOT_DIR / "studio_1280.png"), full_page=False)


def _attach_watchers(page: Page) -> tuple[list[str], list[str], list[str], list[str]]:
    c_errs, p_errs, bad_res, ext_reqs = [], [], [], []
    page.on("console", lambda m: c_errs.append(m.text) if m.type == "error" else None)
    page.on("pageerror", lambda err: p_errs.append(str(err)))
    page.on("response", lambda r: bad_res.append(f"{r.status} {r.url}") if r.status >= 400 else None)
    page.on("request", lambda req: ext_reqs.append(req.url) if not req.url.startswith(("http://127.0.0.1", "http://localhost", "data:", "blob:")) else None)
    return c_errs, p_errs, bad_res, ext_reqs


def test_studio_stage14_dual_mode_e2e(live_studio_url: str, mock_llm_url: str) -> None:
    SHOT_DIR.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_context(viewport={"width": 1440, "height": 900}).new_page()
        c_errs, p_errs, bad_res, ext_reqs = _attach_watchers(page)
        page.goto(live_studio_url, wait_until="networkidle")
        page.wait_for_selector("g[data-layer='shakti-16'] path[data-zone]")
        page.wait_for_selector("#explain-summary-card")
        page.locator("#btn-banner-dismiss").click()
        _verify_tokens_and_svg(page)
        _assert_no_overflow(page, "Studio 1440x900")
        page.screenshot(path=str(SHOT_DIR / "studio_1440.png"), full_page=False)
        _verify_colors_and_whatif(page)
        _verify_deterministic_explain(page)
        _verify_settings_and_llm_mode(page, mock_llm_url)
        _verify_secondary_and_responsive(page)
        browser.close()
    assert (c_errs, p_errs, bad_res, ext_reqs) == ([], [], [], [])
