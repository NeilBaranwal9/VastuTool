"""Stage 10 Headless Playwright E2E: Obsidian UI, CAD drag/undo/snap/floors, Explain, Guide, 7 screenshots."""

from __future__ import annotations

import pathlib
import socket
import threading
import time
from typing import Iterator

import pytest
import uvicorn
from playwright.sync_api import sync_playwright

REPO_ROOT = pathlib.Path(__file__).resolve().parents[1]
SHOT_DIR = REPO_ROOT / "workspace" / "stage10_screenshots"


def _free_port() -> int:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind(("127.0.0.1", 0))
        return int(s.getsockname()[1])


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


def _assert_no_overflow(page, label: str) -> None:
    overflow = page.evaluate("() => document.documentElement.scrollWidth - window.innerWidth")
    assert overflow <= 0, f"Horizontal overflow on {label}: {overflow}px"


def test_studio_stage10_e2e_and_screenshots(live_studio_url: str) -> None:
    SHOT_DIR.mkdir(parents=True, exist_ok=True)
    console_errors: list[str] = []
    page_errors: list[str] = []
    bad_responses: list[str] = []
    external_reqs: list[str] = []

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(viewport={"width": 1440, "height": 900})
        page = context.new_page()

        page.on("console", lambda msg: console_errors.append(msg.text) if msg.type == "error" else None)
        page.on("pageerror", lambda err: page_errors.append(str(err)))
        page.on("response", lambda resp: bad_responses.append(f"{resp.status} {resp.url}") if resp.status >= 400 else None)
        page.on("request", lambda req: external_reqs.append(req.url) if not req.url.startswith(("http://127.0.0.1", "http://localhost", "data:", "blob:")) else None)

        page.goto(live_studio_url, wait_until="networkidle")
        page.wait_for_selector("g[data-layer='shakti-16'] path[data-zone]")
        page.wait_for_selector("#explain-summary-card")
        assert page.locator("g[data-layer='shakti-16'] path[data-zone]").count() == 16
        assert page.locator("#cad-toolbar").is_visible()
        _assert_no_overflow(page, "Studio 1440x900")
        page.screenshot(path=str(SHOT_DIR / "studio_1440.png"), full_page=False)

        # Toggle Snap & 90° ortho lock
        page.locator("#btn-toggle-snap").click()
        page.locator("#btn-toggle-snap").click()
        page.locator("#btn-toggle-ortho").click()
        assert "active" in (page.locator("#btn-toggle-ortho").get_attribute("class") or "")

        # Drag a plot vertex handle -> verify Undo restores -> Redo reapplies
        v2 = page.locator("circle[data-vertex-kind='plot'][data-vertex-idx='2']")
        box = v2.bounding_box()
        assert box is not None
        orig_cx = v2.get_attribute("cx")
        with page.expect_response(lambda r: r.url.endswith("/api/audit") and r.status == 200):
            page.mouse.move(box["x"] + box["width"] / 2, box["y"] + box["height"] / 2)
            page.mouse.down()
            page.mouse.move(box["x"] + box["width"] / 2 + 36, box["y"] + box["height"] / 2 - 20, steps=6)
            page.mouse.up()
        moved_cx = page.locator("circle[data-vertex-kind='plot'][data-vertex-idx='2']").get_attribute("cx")
        assert moved_cx != orig_cx
        with page.expect_response(lambda r: r.url.endswith("/api/audit") and r.status == 200):
            page.locator("#btn-undo").click()
        assert page.locator("circle[data-vertex-kind='plot'][data-vertex-idx='2']").get_attribute("cx") == orig_cx
        with page.expect_response(lambda r: r.url.endswith("/api/audit") and r.status == 200):
            page.locator("#btn-redo").click()
        assert page.locator("circle[data-vertex-kind='plot'][data-vertex-idx='2']").get_attribute("cx") == moved_cx
        with page.expect_response(lambda r: r.url.endswith("/api/audit") and r.status == 200):
            page.locator("#btn-undo").click()

        # Explain tab quick prompt + screenshot
        with page.expect_response(lambda r: r.url.endswith("/api/explain/chat") and r.status == 200):
            page.locator("button[data-quick-prompt='Summarize my biggest issues']").click()
        chat_txt = page.locator("#explain-chat-log").text_content() or ""
        assert "RULE-BK" in chat_txt
        page.locator("#explain-chat-log").scroll_into_view_if_needed()
        page.screenshot(path=str(SHOT_DIR / "explain_tab.png"), full_page=False)

        # Focused Explain on a Verdict card
        page.locator("button[data-itab='verdicts']").click()
        with page.expect_response(lambda r: r.url.endswith("/api/explain") and r.status == 200):
            page.locator("button[data-explain-rule]").first.click()
        assert "Focused rule" in (page.locator("#explain-summary-card").text_content() or "")

        # Multi-floor switcher: add First Floor & switch back to Ground Floor
        with page.expect_response(lambda r: r.url.endswith("/api/audit") and r.status == 200):
            page.locator("#btn-add-floor").click()
        assert page.locator("#floor-select option").count() == 2
        with page.expect_response(lambda r: r.url.endswith("/api/audit") and r.status == 200):
            page.locator("#floor-select").select_option("0")

        # Settings drawer screenshot
        page.locator("#btn-open-settings").click()
        page.wait_for_selector("#settings-drawer.open")
        page.screenshot(path=str(SHOT_DIR / "settings_drawer.png"), full_page=False)
        page.locator("#btn-close-settings").click()

        # Compare view (include CLASSICAL_NORTH_VISHWAKARMA alongside defaults)
        page.locator("button[data-view='compare']").click()
        page.locator("input[data-cmp-preset='CLASSICAL_NORTH_VISHWAKARMA']").check()
        with page.expect_response(lambda r: r.url.endswith("/api/compare") and r.status == 200):
            page.locator("#btn-run-compare").click()
        page.wait_for_selector("#compare-root table.data-table")
        assert "CLASSICAL_NORTH_VISHWAKARMA" in (page.locator("#compare-root").text_content() or "")
        _assert_no_overflow(page, "Compare 1440x900")
        page.screenshot(path=str(SHOT_DIR / "compare_view.png"), full_page=False)

        # Ayadi view (exercise VKP_24IN + 9-parameter Navapadartha card)
        page.locator("button[data-view='ayadi']").click()
        page.locator("#ay-hasta").select_option("VKP_24IN")
        with page.expect_response(lambda r: r.url.endswith("/api/ayadi") and r.status == 200):
            page.locator("#btn-ayadi-calc").click()
        page.wait_for_selector(".ayadi-kpi-grid")
        ay_txt = page.locator("#ayadi-root").text_content() or ""
        assert "9-Parameter Navapadartha" in ay_txt and "VKP_24IN" in ay_txt
        _assert_no_overflow(page, "Ayadi 1440x900")
        page.screenshot(path=str(SHOT_DIR / "ayadi_view.png"), full_page=False)

        # Guide view + live Glossary search filter
        page.locator("button[data-view='guide']").click()
        page.wait_for_selector(".guide-steps")
        page.locator("#glossary-search").fill("Brahmasthana")
        assert "Brahmasthana" in (page.locator("#guide-root").text_content() or "")
        _assert_no_overflow(page, "Guide 1440x900")
        page.screenshot(path=str(SHOT_DIR / "guide_view.png"), full_page=False)

        # Studio 1280x720 check (dismiss hint banner for clean check)
        page.set_viewport_size({"width": 1280, "height": 720})
        page.locator("#btn-banner-dismiss").click()
        page.locator("button[data-view='studio']").click()
        page.wait_for_selector("g[data-layer='shakti-16'] path[data-zone]")
        _assert_no_overflow(page, "Studio 1280x720")
        page.screenshot(path=str(SHOT_DIR / "studio_1280.png"), full_page=False)

        browser.close()

    assert console_errors == [], f"Console errors: {console_errors}"
    assert page_errors == [], f"Page errors: {page_errors}"
    assert bad_responses == [], f"HTTP >=400 responses: {bad_responses}"
    assert external_reqs == [], f"External requests detected: {external_reqs}"
