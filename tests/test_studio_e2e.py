"""Stage 15 Headless Playwright E2E: overlays, charts, 32-entrance compass, PDF upload, branded report."""

from __future__ import annotations

import pathlib
import socket
import threading
import time
from typing import Iterator

import pymupdf
import pytest
import uvicorn
from playwright.sync_api import Page, sync_playwright

REPO_ROOT = pathlib.Path(__file__).resolve().parents[1]
SHOT_DIR = REPO_ROOT / "workspace" / "stage15_screenshots"
SHOT16_DIR = REPO_ROOT / "workspace" / "stage16_screenshots"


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


def _make_sample_pdf(path: pathlib.Path) -> pathlib.Path:
    with pymupdf.open() as doc:
        p1 = doc.new_page(width=300, height=220)
        p1.draw_rect(pymupdf.Rect(20, 20, 280, 200), color=(0.2, 0.5, 0.5), width=2)
        p1.insert_text((30, 45), "Sample Plan P1")
        p2 = doc.new_page(width=300, height=220)
        p2.insert_text((30, 45), "Sample Plan P2")
        doc.save(str(path))
    return path


def _assert_no_overflow(page: Page, label: str) -> None:
    overflow = page.evaluate("() => document.documentElement.scrollWidth - window.innerWidth")
    assert overflow <= 0, f"Horizontal overflow on {label}: {overflow}px"


def _verify_overlays_and_pdf(page: Page, pdf_path: pathlib.Path) -> None:
    assert page.locator("#workflow-strip .wf-step").count() == 4
    with page.expect_response(lambda r: r.url.endswith("/api/blueprint/render-pdf") and r.status == 200):
        page.locator("#blueprint-input").set_input_files(str(pdf_path))
    page.wait_for_selector("#bp-pdf-page")
    assert page.locator("#cad-svg image").count() == 1
    page.locator("[data-acc-btn='overlays']").click()
    for key in ("grid64", "padvinyaas81", "marmsthan", "vpm"):
        page.locator(f"input[data-overlay='{key}']").check()
    for layer in ("grid-64", "grid-81", "marmsthan", "vpm"):
        assert page.locator(f"#cad-svg g[data-layer='{layer}']").count() == 1
    page.screenshot(path=str(SHOT_DIR / "studio_overlays_marma_81pada_1440.png"), full_page=False)
    for key in ("grid64", "padvinyaas81", "marmsthan", "vpm"):
        page.locator(f"input[data-overlay='{key}']").uncheck()
    page.locator("#bp-clear").click()


def _verify_space_charts(page: Page) -> None:
    page.locator("button[data-itab='zones']").click()
    for tab in ("8", "16", "32"):
        page.locator(f"button[data-chart-tab='{tab}']").click()
        assert page.locator(".bar-row").count() >= 8
    page.locator("button[data-chart-tab='5e']").click()
    page.wait_for_selector("#chart-5-element svg.donut-svg")
    page.screenshot(path=str(SHOT_DIR / "space_5element_donut_1440.png"), full_page=False)
    page.locator("button[data-chart-tab='45d']").click()
    page.wait_for_selector("#chart-45-devta table.data-table")
    assert page.locator("#chart-45-devta tbody tr").count() == 45
    page.screenshot(path=str(SHOT_DIR / "devtas_45_chart_1440.png"), full_page=False)


def _verify_entrance_compass(page: Page) -> None:
    page.locator("button[data-itab='entrances']").click()
    page.wait_for_selector("#entrance-compass-svg")
    assert page.locator("#entrance-compass-svg .pada-wedge").count() == 32
    page.locator("#entrance-compass-svg [data-pada-wedge='N4']").click()
    assert "N4" in (page.locator("#pada-detail-card").text_content() or "")
    page.locator("#entrance-compass-svg [data-pada-wedge='E3']").click()
    assert "RULE-BK" in (page.locator("#pada-detail-card").text_content() or "")
    page.screenshot(path=str(SHOT_DIR / "entrance_32_compass_1440.png"), full_page=False)


def _verify_branded_report_modal(page: Page) -> None:
    page.evaluate("() => { window.__printed = false; window.print = () => { window.__printed = true; }; }")
    page.locator("#wf-step-report").click()
    page.wait_for_selector("#report-modal.open")
    page.locator("#brand-companyName").fill("Baranwal Vastu Studio")
    page.locator("#brand-clientName").fill("Sample Client")
    page.screenshot(path=str(SHOT_DIR / "branded_report_modal_1440.png"), full_page=False)
    page.locator("#btn-generate-branded-pdf").click()
    assert page.evaluate("() => window.__printed === true")
    rep_txt = page.locator("#print-report").text_content() or ""
    assert "Baranwal Vastu Studio" in rep_txt and "Sample Client" in rep_txt
    assert page.locator("#print-report svg").count() >= 2
    with page.expect_download() as dl_info:
        page.locator("#btn-download-html-report").click()
    assert dl_info.value.suggested_filename.endswith("_report.html")
    page.locator("#btn-close-report").click()


def _attach_watchers(page: Page) -> tuple[list[str], list[str], list[str], list[str]]:
    c_errs, p_errs, bad_res, ext_reqs = [], [], [], []
    page.on("console", lambda m: c_errs.append(m.text) if m.type == "error" else None)
    page.on("pageerror", lambda err: p_errs.append(str(err)))
    page.on("response", lambda r: bad_res.append(f"{r.status} {r.url}") if r.status >= 400 else None)
    page.on("request", lambda req: ext_reqs.append(req.url) if not req.url.startswith(("http://127.0.0.1", "http://localhost", "data:", "blob:")) else None)
    return c_errs, p_errs, bad_res, ext_reqs


def test_studio_stage15_consultant_pro_e2e(live_studio_url: str, tmp_path: pathlib.Path) -> None:
    SHOT_DIR.mkdir(parents=True, exist_ok=True)
    pdf_path = _make_sample_pdf(tmp_path / "sample_plan.pdf")
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_context(viewport={"width": 1440, "height": 900}, accept_downloads=True).new_page()
        c_errs, p_errs, bad_res, ext_reqs = _attach_watchers(page)
        page.goto(live_studio_url, wait_until="networkidle")
        page.wait_for_selector("g[data-layer='shakti-16'] path[data-zone]")
        page.wait_for_selector("#explain-summary-card")
        page.locator("#btn-banner-dismiss").click()
        _assert_no_overflow(page, "Studio 1440x900")
        page.screenshot(path=str(SHOT_DIR / "studio_1440.png"), full_page=False)
        _verify_overlays_and_pdf(page, pdf_path)
        _verify_space_charts(page)
        _verify_entrance_compass(page)
        _verify_branded_report_modal(page)
        page.set_viewport_size({"width": 1280, "height": 720})
        _assert_no_overflow(page, "Studio 1280x720")
        page.screenshot(path=str(SHOT_DIR / "studio_1280.png"), full_page=False)
        browser.close()
    assert (c_errs, p_errs, bad_res, ext_reqs) == ([], [], [], [])


def _draw_wall_label_window(page: Page) -> None:
    for tool in ("wall", "select", "label", "opening", "window"):
        assert page.locator(f"button[data-draw-tool='{tool}']").count() == 1
    assert page.locator("button[data-cat-group='RES']").count() == 33
    assert page.locator("button[data-cat-group='COM']").count() == 12
    page.locator("button[data-wall-thick='thick']").click()
    page.locator("button[data-draw-tool='wall']").click()
    box = page.locator("#cad-svg").bounding_box()
    assert box is not None
    cx, cy = box["x"] + box["width"] * 0.5, box["y"] + box["height"] * 0.5
    page.mouse.click(cx - 110, cy - 35)
    page.mouse.click(cx - 10, cy - 35)
    page.wait_for_selector("g[data-layer='cad-walls'] line[data-thickness='thick']", state="attached")
    page.locator("button[data-draw-tool='label']").click()
    page.mouse.click(cx - 110, cy - 105)
    page.locator("#label-popover-input").fill("West Lounge")
    page.locator("#label-popover-save").click()
    page.wait_for_selector("g[data-layer='cad-labels'] text")
    page.locator("button[data-draw-tool='window']").click()
    page.mouse.click(cx - 195, cy)
    page.wait_for_selector("g[data-opening-kind='WINDOW']")
    page.screenshot(path=str(SHOT16_DIR / "wall_label_window_1440.png"), full_page=False)
    with page.expect_response(lambda r: r.url.endswith("/api/audit") and r.status == 200):
        page.locator("#dock-undo").click()
    page.wait_for_selector("g[data-opening-kind='WINDOW']", state="detached")
    with page.expect_response(lambda r: r.url.endswith("/api/audit") and r.status == 200):
        page.locator("#dock-redo").click()
    page.wait_for_selector("g[data-opening-kind='WINDOW']")


def _verify_pack_and_png(page: Page) -> None:
    page.locator("#btn-open-pack").click()
    page.wait_for_selector("#pack-modal.open")
    page.locator("#btn-pack-com").click()
    with page.expect_response(lambda r: r.url.endswith("/api/placement/auto") and r.status == 200):
        page.locator("#btn-pack-apply").click()
    page.wait_for_selector("g[data-catalog-code='DGN']")
    page.screenshot(path=str(SHOT16_DIR / "palette_com_autoplaced_1440.png"), full_page=False)
    with page.expect_download() as dl:
        page.locator("#btn-export-png").click()
    assert dl.value.suggested_filename.endswith(".png")
    dl_path = dl.value.path()
    assert dl_path is not None and pathlib.Path(dl_path).stat().st_size > 2048


def _verify_manual_sol_and_delete(page: Page) -> None:
    with page.expect_response(lambda r: r.url.endswith("/api/placement/recommend") and r.status == 200):
        page.locator("button[data-cat-code='SOL']").click()
    page.wait_for_selector("g[data-layer='best-spot-marker']")
    box = page.locator("#cad-svg").bounding_box()
    assert box is not None
    page.mouse.click(box["x"] + box["width"] * 0.35, box["y"] + box["height"] * 0.65)
    page.wait_for_selector("g[data-catalog-code='SOL']")
    with page.expect_response(lambda r: r.url.endswith("/api/audit") and r.status == 200):
        page.locator("#dock-delete").click()
    page.wait_for_selector("g[data-catalog-code='SOL']", state="detached")


def _verify_heatmap_autoplace_and_png(page: Page) -> None:
    with page.expect_response(lambda r: r.url.endswith("/api/placement/recommend") and r.status == 200):
        page.locator("button[data-cat-code='STV']").click()
    page.wait_for_selector("g[data-layer='placement-heatmap'] path[data-heatmap-zone='SE']")
    page.wait_for_selector("g[data-layer='best-spot-marker']")
    page.screenshot(path=str(SHOT16_DIR / "palette_res_heatmap_1440.png"), full_page=False)
    with page.expect_response(lambda r: r.url.endswith("/api/placement/auto") and r.status == 200):
        page.locator("#btn-auto-place-best").click()
    page.wait_for_selector("g[data-catalog-code='STV']")
    _verify_manual_sol_and_delete(page)
    _verify_pack_and_png(page)


def test_studio_stage16_cad_and_placement_e2e(live_studio_url: str) -> None:
    SHOT16_DIR.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_context(viewport={"width": 1440, "height": 900}, accept_downloads=True).new_page()
        c_errs, p_errs, bad_res, ext_reqs = _attach_watchers(page)
        page.goto(live_studio_url, wait_until="networkidle")
        page.wait_for_selector("button[data-cat-code='STV']")
        page.locator("#btn-banner-dismiss").click()
        _assert_no_overflow(page, "Stage16 1440x900")
        _draw_wall_label_window(page)
        _verify_heatmap_autoplace_and_png(page)
        page.set_viewport_size({"width": 1280, "height": 720})
        _assert_no_overflow(page, "Stage16 1280x720")
        page.screenshot(path=str(SHOT16_DIR / "studio_1280.png"), full_page=False)
        browser.close()
    assert (c_errs, p_errs, bad_res, ext_reqs) == ([], [], [], [])
