"""Stage 13 Headless Playwright E2E: design tokens, paint swatches, 9 screens, 3 viewports."""

from __future__ import annotations

import pathlib
import re
import socket
import threading
import time
from typing import Iterator

import pytest
import uvicorn
from playwright.sync_api import Page, sync_playwright

REPO_ROOT = pathlib.Path(__file__).resolve().parents[1]
SHOT_DIR = REPO_ROOT / "workspace" / "stage13_screenshots"

REQUIRED_CSS_TOKENS = {
    "--bg-app": "#0d1117",
    "--bg-canvas": "#0b0f14",
    "--bg-panel": "#161d27",
    "--bg-elevated": "#202a36",
    "--border-default": "#344252",
    "--border-strong": "#46576b",
    "--text-primary": "#e8edf2",
    "--text-secondary": "#93a1b2",
    "--text-muted": "#6c7c8f",
    "--accent-primary": "#79b8ad",
    "--accent-secondary": "#c5a875",
    "--verdict-critical": "#d77d7d",
    "--verdict-high": "#d89476",
    "--verdict-medium": "#d5ad70",
    "--verdict-ideal": "#83b69a",
    "--verdict-info": "#87afcb",
}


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


def _assert_no_overflow(page: Page, label: str) -> None:
    overflow = page.evaluate("() => document.documentElement.scrollWidth - window.innerWidth")
    assert overflow <= 0, f"Horizontal overflow on {label}: {overflow}px"


def _verify_tokens_and_svg(page: Page) -> None:
    computed = page.evaluate(
        """(keys) => {
            const st = getComputedStyle(document.documentElement);
            return Object.fromEntries(keys.map((k) => [k, st.getPropertyValue(k).trim().toLowerCase()]));
        }""",
        list(REQUIRED_CSS_TOKENS.keys()),
    )
    for key, want in REQUIRED_CSS_TOKENS.items():
        assert computed[key] == want, f"Token {key}: got {computed[key]!r}, want {want!r}"

    wedge_fills = page.evaluate(
        """() => [...document.querySelectorAll("g[data-layer='shakti-16'] path[data-zone]")]
            .map((el) => getComputedStyle(el).fill)"""
    )
    assert len(wedge_fills) == 16
    for fill in wedge_fills:
        m = re.match(r"rgba\(\s*\d+,\s*\d+,\s*\d+,\s*([0-9.]+)\s*\)", fill)
        assert m is not None, f"Expected translucent rgba wedge fill, got {fill!r}"
        alpha = float(m.group(1))
        assert 0.095 <= alpha <= 0.165, f"Wedge alpha {alpha} outside 0.10..0.16"
    svg_texts = page.evaluate(
        """() => [...document.querySelectorAll("#cad-svg text")].map((el) => (el.textContent || "").trim()).filter(Boolean)"""
    )
    assert "N" in svg_texts and "NE" in svg_texts and "SE" in svg_texts, f"Missing zone labels in SVG: {svg_texts[:10]}"
    assert any("Kitchen" in t for t in svg_texts), f"Missing room label in SVG: {svg_texts}"


def _verify_cad_interactions(page: Page) -> None:
    room = page.locator("[data-room-id='r_kitchen']").first
    room.click()
    assert page.locator("#sel-explain").is_visible()
    sel_stroke = page.evaluate(
        """() => {
            const r = document.querySelector("[data-room-id='r_kitchen']");
            const shape = r.matches("polygon,rect") ? r : r.querySelector("rect,polygon");
            return getComputedStyle(shape).stroke;
        }"""
    )
    assert sel_stroke == "rgb(121, 184, 173)", f"Expected selected stroke #79B8AD, got {sel_stroke}"
    page.locator("#sel-clear").click()

    page.locator("#btn-toggle-snap").click()
    page.locator("#btn-toggle-snap").click()
    page.locator("#btn-toggle-ortho").click()
    assert "active" in (page.locator("#btn-toggle-ortho").get_attribute("class") or "")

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

    page.locator("[data-acc-btn='compass']").click()
    dial = page.locator("#compass-dial-svg").bounding_box()
    assert dial is not None
    with page.expect_response(lambda r: r.url.endswith("/api/audit") and r.status == 200):
        page.mouse.click(dial["x"] + dial["width"] * 0.8, dial["y"] + dial["height"] * 0.5)
    assert "N 0.0°" not in (page.locator("#status-north").text_content() or "")
    with page.expect_response(lambda r: r.url.endswith("/api/audit") and r.status == 200):
        page.locator("#btn-undo").click()
    page.locator("[data-acc-btn='compass']").click()


def _verify_colors_and_whatif(page: Page) -> None:
    page.locator("button[data-itab='colors']").click()
    page.wait_for_selector(".swatch-tile[data-swatch-state='recommended']")
    for state_name in ("recommended", "alternative", "incompatible"):
        assert page.locator(f".swatch-tile[data-swatch-state='{state_name}']").count() > 0, f"Missing swatch state {state_name}"
    sample_hex = page.locator(".swatch-tile .swatch-hex").first.text_content() or ""
    assert re.fullmatch(r"#[0-9A-Fa-f]{6}", sample_hex.strip()) is not None

    with page.expect_response(lambda r: r.url.endswith("/api/what-if") and r.status == 200):
        page.locator("[data-whatif-room='r_kitchen'][data-whatif-color='CREAM']").first.click()
    page.wait_for_selector("#whatif-delta-banner")
    page.screenshot(path=str(SHOT_DIR / "colors_swatches_1440.png"), full_page=False)

    page.locator("#btn-revert-whatif").click()
    assert page.locator("#whatif-delta-banner").count() == 0
    with page.expect_response(lambda r: r.url.endswith("/api/what-if") and r.status == 200):
        page.locator("[data-whatif-room='r_kitchen'][data-whatif-color='CREAM']").first.click()
    with page.expect_response(lambda r: r.url.endswith("/api/audit") and r.status == 200):
        page.locator("#btn-apply-whatif").click()
    with page.expect_response(lambda r: r.url.endswith("/api/audit") and r.status == 200):
        page.locator("#btn-undo").click()


def _verify_inspector_and_floors(page: Page) -> None:
    page.locator("button[data-itab='explain']").click()
    with page.expect_response(lambda r: r.url.endswith("/api/explain/chat") and r.status == 200):
        page.locator("button[data-quick-prompt='Summarize my biggest issues']").click()
    assert "RULE-BK" in (page.locator("#explain-chat-log").text_content() or "")
    page.evaluate("() => { document.querySelector('#explain-chat-log')?.scrollIntoView({ block: 'start' }); }")
    page.screenshot(path=str(SHOT_DIR / "explain_tab_1440.png"), full_page=False)

    page.locator("button[data-itab='verdicts']").click()
    page.locator("#vf-book").select_option("BK03")
    page.locator("#vf-sev").select_option("HIGH")
    page.locator("[data-toggle-rule]").first.click()
    assert page.locator(".quote-box").first.is_visible()
    with page.expect_response(lambda r: r.url.endswith("/api/explain") and r.status == 200):
        page.locator("button[data-explain-rule]").first.click()
    assert "Focused rule" in (page.locator("#explain-summary-card").text_content() or "")

    page.locator("button[data-itab='zones']").click()
    page.wait_for_selector(".bar-row")
    page.screenshot(path=str(SHOT_DIR / "zones_remedies_1440.png"), full_page=False)
    page.locator("button[data-itab='remedies']").click()
    assert page.locator(".item-card").count() >= 1

    with page.expect_response(lambda r: r.url.endswith("/api/audit") and r.status == 200):
        page.locator("#btn-add-floor").click()
    assert page.locator("#floor-select option").count() == 2
    with page.expect_response(lambda r: r.url.endswith("/api/audit") and r.status == 200):
        page.locator("#floor-select").select_option("0")


def _verify_secondary_views(page: Page) -> None:
    page.locator("#btn-open-settings").click()
    page.wait_for_selector("#settings-drawer.open")
    assert "CLASSICAL_NORTH_VISHWAKARMA" in (page.locator("#cfg-preset").text_content() or "")
    assert page.locator("#cfg-gridding_method").is_visible()
    page.screenshot(path=str(SHOT_DIR / "settings_drawer_1440.png"), full_page=False)
    page.keyboard.press("Escape")
    assert "open" not in (page.locator("#settings-drawer").get_attribute("class") or "")

    page.locator("button[data-view='compare']").click()
    page.locator("input[data-cmp-preset='CLASSICAL_NORTH_VISHWAKARMA']").check()
    with page.expect_response(lambda r: r.url.endswith("/api/compare") and r.status == 200):
        page.locator("#btn-run-compare").click()
    page.wait_for_selector("#compare-root table.data-table")
    assert "CLASSICAL_NORTH_VISHWAKARMA" in (page.locator("#compare-root").text_content() or "")
    _assert_no_overflow(page, "Compare 1440x900")
    page.screenshot(path=str(SHOT_DIR / "compare_view_1440.png"), full_page=False)

    page.locator("button[data-view='ayadi']").click()
    page.locator("#ay-hasta").select_option("VKP_24IN")
    with page.expect_response(lambda r: r.url.endswith("/api/ayadi") and r.status == 200):
        page.locator("#btn-ayadi-calc").click()
    page.wait_for_selector(".ayadi-kpi-grid")
    ay_txt = page.locator("#ayadi-root").text_content() or ""
    assert "9-Parameter Navapadartha" in ay_txt and "MAYAMATA_72CM" in ay_txt and "ACHARYA_18IN" in ay_txt
    _assert_no_overflow(page, "Ayadi 1440x900")
    page.screenshot(path=str(SHOT_DIR / "ayadi_view_1440.png"), full_page=False)

    page.locator("button[data-view='guide']").click()
    page.wait_for_selector(".guide-steps")
    page.locator("#glossary-search").fill("Brahmasthana")
    assert "Brahmasthana" in (page.locator("#guide-root").text_content() or "")
    _assert_no_overflow(page, "Guide 1440x900")
    page.screenshot(path=str(SHOT_DIR / "guide_view_1440.png"), full_page=False)


def _verify_responsive_viewports(page: Page) -> None:
    page.set_viewport_size({"width": 1280, "height": 720})
    for view in ("compare", "ayadi", "guide", "studio"):
        page.locator(f"button[data-view='{view}']").click()
        _assert_no_overflow(page, f"{view} 1280x720")
    page.wait_for_selector("g[data-layer='shakti-16'] path[data-zone]")
    page.screenshot(path=str(SHOT_DIR / "studio_1280.png"), full_page=False)

    page.set_viewport_size({"width": 1024, "height": 768})
    _assert_no_overflow(page, "Studio 1024x768")
    page.locator("#btn-toggle-left").click()
    assert page.locator("#btn-toggle-left").get_attribute("aria-expanded") == "false"
    assert "left-collapsed" in (page.locator("#studio-grid").get_attribute("class") or "")
    _assert_no_overflow(page, "Studio 1024x768 collapsed")
    page.locator("#btn-toggle-left").click()


def test_studio_stage13_e2e_and_screenshots(live_studio_url: str) -> None:
    SHOT_DIR.mkdir(parents=True, exist_ok=True)
    console_errors: list[str] = []
    page_errors: list[str] = []
    bad_responses: list[str] = []
    external_reqs: list[str] = []

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_context(viewport={"width": 1440, "height": 900}).new_page()
        page.on("console", lambda m: console_errors.append(m.text) if m.type == "error" else None)
        page.on("pageerror", lambda err: page_errors.append(str(err)))
        page.on("response", lambda r: bad_responses.append(f"{r.status} {r.url}") if r.status >= 400 else None)
        page.on("request", lambda req: external_reqs.append(req.url) if not req.url.startswith(("http://127.0.0.1", "http://localhost", "data:", "blob:")) else None)

        page.goto(live_studio_url, wait_until="networkidle")
        page.wait_for_selector("g[data-layer='shakti-16'] path[data-zone]")
        page.wait_for_selector("#explain-summary-card")
        assert page.locator("#first-time-banner").is_visible()
        page.locator("#btn-banner-dismiss").click()
        _verify_tokens_and_svg(page)
        _assert_no_overflow(page, "Studio 1440x900")
        page.screenshot(path=str(SHOT_DIR / "studio_1440.png"), full_page=False)

        _verify_cad_interactions(page)
        _verify_colors_and_whatif(page)
        _verify_inspector_and_floors(page)
        _verify_secondary_views(page)
        _verify_responsive_viewports(page)
        browser.close()

    assert console_errors == [], f"Console errors: {console_errors}"
    assert page_errors == [], f"Page errors: {page_errors}"
    assert bad_responses == [], f"HTTP >=400 responses: {bad_responses}"
    assert external_reqs == [], f"External requests detected: {external_reqs}"
