// App bootstrap: view routing, global bindings, canvas wiring, live audit scheduling.

import { api } from "./api.js";
import { createStudioActions } from "./app_actions.js";
import { renderAyadi } from "./ayadi.js";
import { renderBuilder } from "./builder.js";
import { renderCadToolbar } from "./cad_tools.js";
import { fitCanvasToPlot, initCanvas, renderCanvas } from "./canvas.js";
import { renderCompare } from "./compare.js";
import { exportAuditJson, exportInputJson, saveProjectJson } from "./export.js";
import { renderFloorSwitcher } from "./floors.js";
import { renderGuide } from "./guide.js";
import { pushSnapshot } from "./history.js";
import { renderInspector } from "./inspector.js";
import { closeSettingsDrawer, renderSettings } from "./settings.js";
import { state } from "./state.js";

let auditTimer = null;

function renderSecondaryView(view) {
  if (view === "compare") renderCompare(actions);
  else if (view === "ayadi") renderAyadi(actions);
  else if (view === "guide") renderGuide(actions);
}

function renderAll() {
  renderFloorSwitcher(actions);
  renderCadToolbar(actions);
  renderBuilder(actions);
  renderCanvas();
  renderInspector(actions);
  renderSettings(actions);
  renderSecondaryView(state.activeView);
}

async function refreshExplanation() {
  if (!state.report) return;
  try {
    const llmCfg = state.explainerMode === "llm" && state.llmConfig.base_url?.trim() ? state.llmConfig : null;
    state.explanation = await api.explainAudit(state.report, {
      focusType: state.explainFocus?.type || null,
      focusId: state.explainFocus?.id || null,
      mode: state.explainerMode,
      llmConfig: llmCfg,
    });
  } catch (err) {
    console.warn("Explain refresh failed:", err);
    state.explanation = null;
  }
}

async function runLiveAudit() {
  if (!state.propertyInput) return;
  try {
    state.lastError = null;
    const [res, anRes] = await Promise.all([
      api.audit(state.propertyInput, state.engineConfig),
      api.analytics(state.propertyInput, state.engineConfig),
    ]);
    Object.assign(state, { report: res.report, analytics: anRes, overlay: res.overlay_geometry, elapsedMs: res.elapsed_ms, engineConfig: res.report.active_config });
    await refreshExplanation();
  } catch (err) {
    state.lastError = err.message || "Audit failed";
  }
  renderAll();
}

function scheduleAudit(delay = 80) {
  clearTimeout(auditTimer);
  auditTimer = setTimeout(runLiveAudit, delay);
}

function switchView(view) {
  state.activeView = view;
  document.querySelectorAll(".nav-tab[data-view]").forEach((b) => {
    const active = b.dataset.view === view;
    b.classList.toggle("active", active);
    b.setAttribute("aria-selected", String(active));
  });
  document.querySelectorAll(".workspace-view").forEach((n) => n.classList.toggle("active", n.id === `view-${view}`));
  if (view === "studio") { fitCanvasToPlot(); renderCanvas(); } else renderSecondaryView(view);
}

function commitMutation() {
  pushSnapshot(state.propertyInput);
  state.floors[state.activeFloorIdx].property_input = state.propertyInput;
}

const actions = createStudioActions({ commitMutation, runLiveAudit, scheduleAudit, refreshExplanation, switchView });

function handleKeydown(e) {
  if (e.key === "Shift") state.shiftHeld = true;
  if (e.key === "Escape") { closeSettingsDrawer(); actions.closeReportBuilder(); state.draftVertices = []; renderCanvas(); return; }
  if (["INPUT", "TEXTAREA", "SELECT"].includes(document.activeElement?.tagName)) return;
  const k = e.key.toLowerCase();
  if ((e.ctrlKey || e.metaKey) && k === "z") { e.preventDefault(); e.shiftKey ? actions.redo() : actions.undo(); }
  else if ((e.ctrlKey || e.metaKey) && k === "y") { e.preventDefault(); actions.redo(); }
  else if (k === "g") actions.toggleSnap();
  else if (k === "f") actions.fitView();
}

function bindExportsAndBanner() {
  const expBtn = document.getElementById("btn-export-menu");
  const expMenu = document.getElementById("export-dropdown");
  expBtn.onclick = (e) => { e.stopPropagation(); expBtn.setAttribute("aria-expanded", String(expMenu.classList.toggle("open"))); };
  window.addEventListener("click", () => { expMenu.classList.remove("open"); expBtn.setAttribute("aria-expanded", "false"); });
  document.getElementById("btn-save-project").onclick = saveProjectJson;
  document.getElementById("btn-export-input").onclick = exportInputJson;
  document.getElementById("btn-export-audit").onclick = exportAuditJson;
  document.getElementById("btn-print-report").onclick = () => actions.openReportBuilder();
  document.getElementById("btn-close-report").onclick = () => actions.closeReportBuilder();
  document.getElementById("report-modal").addEventListener("click", (e) => { if (e.target.id === "report-modal") actions.closeReportBuilder(); });
  document.getElementById("wf-step-plan").onclick = () => actions.focusWorkflow("plan");
  document.getElementById("wf-step-north").onclick = () => actions.focusWorkflow("north");
  document.getElementById("wf-step-space").onclick = () => actions.focusWorkflow("space");
  document.getElementById("wf-step-report").onclick = () => actions.openReportBuilder();
  const banner = document.getElementById("first-time-banner");
  if (!localStorage.getItem("vastu_hint_dismissed")) banner.classList.remove("hidden");
  document.getElementById("btn-banner-guide").onclick = () => switchView("guide");
  document.getElementById("btn-banner-dismiss").onclick = () => { localStorage.setItem("vastu_hint_dismissed", "1"); banner.classList.add("hidden"); };
}

function bindGlobalUi() {
  document.querySelectorAll(".nav-tab[data-view]").forEach((b) => { b.onclick = () => switchView(b.dataset.view); });
  document.getElementById("btn-toggle-left").onclick = (e) => {
    state.leftCollapsed = !state.leftCollapsed;
    document.getElementById("studio-grid").classList.toggle("left-collapsed", state.leftCollapsed);
    e.currentTarget.setAttribute("aria-expanded", String(!state.leftCollapsed));
    fitCanvasToPlot();
    renderCanvas();
  };
  document.getElementById("btn-add-floor").onclick = () => actions.addFloor();
  document.getElementById("btn-open-settings").onclick = () => actions.openSettings();
  document.getElementById("btn-close-settings").onclick = closeSettingsDrawer;
  document.getElementById("settings-drawer").addEventListener("click", (e) => { if (e.target.id === "settings-drawer") closeSettingsDrawer(); });
  document.getElementById("btn-ai-explain").onclick = () => actions.explainFocus(null, null);
  document.getElementById("btn-finish-poly").onclick = () => { if (state.draftVertices.length >= 3) document.getElementById("cad-svg").dispatchEvent(new MouseEvent("dblclick")); };
  document.getElementById("btn-cancel-poly").onclick = () => { state.draftVertices = []; renderCanvas(); };
  bindExportsAndBanner();
  window.addEventListener("keydown", handleKeydown);
  window.addEventListener("keyup", (e) => { if (e.key === "Shift") state.shiftHeld = false; });
}

function wireCanvas() {
  initCanvas({
    onSelect: (sel) => actions.selectEntity(sel),
    onBeforeMutate: () => commitMutation(),
    onVertexDragEnd: () => runLiveAudit(),
    async onCanvasClick(pt) {
      if (state.tool === "plot" || state.tool === "room") { state.draftVertices.push(pt); renderCanvas(); return; }
      commitMutation();
      const id = `${state.tool === "opening" ? "op" : "fx"}_${Date.now().toString(36)}`;
      if (state.tool === "opening") state.propertyInput.openings = [...(state.propertyInput.openings || []), { id, kind: "DOOR", is_main_entrance: false, midpoint_xy: pt }];
      else if (state.tool === "fixture") state.propertyInput.fixtures = [...(state.propertyInput.fixtures || []), { id, type: state.drawFixtureType, position_xy: pt }];
      await runLiveAudit();
    },
    async onFinishPolygon() {
      if (state.draftVertices.length < 3) return;
      commitMutation();
      if (state.tool === "plot") state.propertyInput.plot.polygon_vertices = state.draftVertices.slice();
      else state.propertyInput.rooms = [...(state.propertyInput.rooms || []), { id: `r_${Date.now().toString(36)}`, name: state.drawRoomType, type: state.drawRoomType, polygon_vertices: state.draftVertices.slice(), wall_colors: [state.drawRoomColor] }];
      Object.assign(state, { draftVertices: [], tool: "select" });
      await runLiveAudit();
    },
  });
}

async function bootstrap() {
  bindGlobalUi();
  wireCanvas();
  const [health, presetData, fixData, glossData, expStatus] = await Promise.all([api.health(), api.presets(), api.listFixtures(), api.fetchGlossary(), api.explainStatus()]);
  Object.assign(state, { health, presets: presetData.presets, schemaMeta: presetData.schema_metadata, fixtures: fixData.fixtures, glossary: glossData.terms || [], explainStatus: expStatus });
  state.engineConfig = { ...state.presets.MODERN_16ZONE_DEFAULT };
  await actions.loadFixture("square_10x10_north0");
}

bootstrap().catch((err) => { state.lastError = `Bootstrap failed: ${err.message}`; renderInspector(actions); });
