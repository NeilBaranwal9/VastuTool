"""Headless Playwright E2E, offline-only, overflow, and screenshot verification suite."""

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
SHOT_DIR = REPO_ROOT / "workspace" / "stage9_screenshots"


def _free_port() -> int:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind(("127.0.0.1", 0))
        return int(s.getsockname()[1])


@pytest.fixture(scope="module")
def live_studio_url() -> Iterator[str]:
    port = _free_port()
    config = uvicorn.Config("vastu_studio.api:app", host="127.0.0.1", port=port, log_level="error")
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


def test_studio_e2e_offline_interactions_and_screenshots(live_studio_url: str) -> None:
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
        page.on(
            "response",
            lambda resp: bad_responses.append(f"{resp.status} {resp.url}") if resp.status >= 400 else None,
        )
        page.on(
            "request",
            lambda req: external_reqs.append(req.url)
            if not req.url.startswith(("http://127.0.0.1", "http://localhost", "data:", "blob:"))
            else None,
        )

        page.goto(live_studio_url, wait_until="networkidle")
        page.wait_for_selector("g[data-layer='shakti-16'] path[data-zone]")
        assert page.locator("g[data-layer='shakti-16'] path[data-zone]").count() == 16
        assert page.locator(".verdict-card").count() > 0
        _assert_no_overflow(page, "Studio 1440x900")
        page.screenshot(path=str(SHOT_DIR / "studio_1440.png"), full_page=False)

        # Rotate True North to 35.0 and verify live /api/audit updates readout
        with page.expect_response(lambda r: r.url.endswith("/api/audit") and r.status == 200):
            page.locator("#north-angle-input").fill("35")
            page.locator("#north-angle-input").dispatch_event("change")
        page.wait_for_function("() => document.getElementById('canvas-north-badge').textContent.includes('35.0')")

        # Open Settings drawer & toggle gridding_method -> COMPARE_BOTH
        page.locator("#btn-open-settings").click()
        page.wait_for_selector("#settings-drawer.open")
        with page.expect_response(lambda r: r.url.endswith("/api/audit") and r.status == 200):
            page.locator("#cfg-gridding_method").select_option("COMPARE_BOTH")
        assert "COMPARE_BOTH" in (page.locator("#canvas-grid-badge").text_content() or "")
        page.screenshot(path=str(SHOT_DIR / "settings_drawer.png"), full_page=False)
        page.locator("#btn-close-settings").click()

        # Colors tab -> 1-click What-If preview on SE kitchen -> verify delta banner -> Apply
        page.locator("button[data-itab='colors']").click()
        swatch = page.locator("button[data-whatif-room='r_kitchen'][data-whatif-color='CREAM']")
        with page.expect_response(lambda r: r.url.endswith("/api/what-if") and r.status == 200):
            swatch.click()
        banner = page.locator("#whatif-delta-banner")
        banner.wait_for(state="visible")
        assert "Resolved:" in (banner.text_content() or "")
        with page.expect_response(lambda r: r.url.endswith("/api/audit") and r.status == 200):
            page.locator("#btn-apply-whatif").click()

        # Compare view
        page.locator("button[data-view='compare']").click()
        with page.expect_response(lambda r: r.url.endswith("/api/compare") and r.status == 200):
            page.locator("#btn-run-compare").click()
        page.wait_for_selector("#compare-root table.data-table")
        _assert_no_overflow(page, "Compare 1440x900")
        page.screenshot(path=str(SHOT_DIR / "compare_view.png"), full_page=False)

        # Ayadi view (40 x 30 feet)
        page.locator("button[data-view='ayadi']").click()
        page.locator("#ay-length").fill("40")
        page.locator("#ay-length").dispatch_event("change")
        page.locator("#ay-width").fill("30")
        page.locator("#ay-width").dispatch_event("change")
        with page.expect_response(lambda r: r.url.endswith("/api/ayadi") and r.status == 200):
            page.locator("#btn-ayadi-calc").click()
        page.wait_for_selector(".ayadi-kpi-grid")
        ay_text = page.locator("#ayadi-root").text_content() or ""
        assert "ACHARYA_18IN" in ay_text and "MAYAMATA_72CM" in ay_text
        _assert_no_overflow(page, "Ayadi 1440x900")
        page.screenshot(path=str(SHOT_DIR / "ayadi_view.png"), full_page=False)

        # Compact desktop 1280x720 Studio check + screenshot
        page.set_viewport_size({"width": 1280, "height": 720})
        page.locator("button[data-view='studio']").click()
        page.wait_for_selector("g[data-layer='shakti-16'] path[data-zone]")
        _assert_no_overflow(page, "Studio 1280x720")
        page.screenshot(path=str(SHOT_DIR / "studio_1280.png"), full_page=False)

        browser.close()

    assert console_errors == [], f"Console errors: {console_errors}"
    assert page_errors == [], f"Page errors: {page_errors}"
    assert bad_responses == [], f"HTTP >=400 responses: {bad_responses}"
    assert external_reqs == [], f"External requests detected: {external_reqs}"
