// App bootstrap: multi-floor projects, CAD tools, Explain tab, collapsible left dock.

import { api } from "./api.js";
import { renderAyadi } from "./ayadi.js";
import { renderBuilder } from "./builder.js";
import { renderCadToolbar } from "./cad_tools.js";
import { fitCanvasToPlot, initCanvas, renderCanvas } from "./canvas.js";
import { renderCompare } from "./compare.js";
import { exportAuditJson, exportInputJson, printConsultantReport, saveProjectJson } from "./export.js";
import { addFloorFromCurrent, initProjectFromSingleFloor, loadProjectEnvelope, renderFloorSwitcher, switchToFloor } from "./floors.js";
import { renderGuide } from "./guide.js";
import { pushSnapshot, redoSnapshot, undoSnapshot } from "./history.js";
import { renderInspector } from "./inspector.js";
import { closeSettingsDrawer, openSettingsDrawer, renderSettings } from "./settings.js";
import { state } from "./state.js";

let auditTimer = null;

function renderAll() {
  renderFloorSwitcher(actions);
  renderCadToolbar(actions);
  renderBuilder(actions);
  renderCanvas();
  renderInspector(actions);
  renderSettings(actions);
  if (state.activeView === "compare") renderCompare(actions);
  if (state.activeView === "ayadi") renderAyadi(actions);
  if (state.activeView === "guide") renderGuide(actions);
}

async function refreshExplanation() {
  if (!state.report) return;
  try {
    const f = state.explainFocus;
    state.explanation = await api.explainAudit(state.report, f?.type || null, f?.id || null);
  } catch {
    state.explanation = null;
  }
}

async function runLiveAudit() {
  if (!state.propertyInput) return;
  try {
    state.lastError = null;
    const res = await api.audit(state.propertyInput, state.engineConfig);
    state.report = res.report;
    state.overlay = res.overlay_geometry;
    state.elapsedMs = res.elapsed_ms;
    state.engineConfig = res.report.active_config;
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
  document.querySelectorAll(".workspace-view").forEach((node) => node.classList.toggle("active", node.id === `view-${view}`));
  if (view === "studio") { fitCanvasToPlot(); renderCanvas(); }
  else if (view === "compare") renderCompare(actions);
  else if (view === "ayadi") renderAyadi(actions);
  else if (view === "guide") renderGuide(actions);
}

function commitMutation() {
  pushSnapshot(state.propertyInput);
  state.floors[state.activeFloorIdx].property_input = state.propertyInput;
}

const actions = {
  async loadFixture(name) {
    const res = await api.loadFixture(name);
    state.activeFixtureName = res.name;
    initProjectFromSingleFloor(res.name, res.property_input);
    state.selected = null;
    state.whatIfPreview = null;
    state.explainFocus = null;
    state.draftVertices = [];
    await runLiveAudit();
    fitCanvasToPlot();
    renderCanvas();
  },
  async importJson(file) {
    if (!file) return;
    try {
      const res = await api.validateProject(JSON.parse(await file.text()));
      state.activeFixtureName = file.name.replace(/(\.vastu)?\.json$/i, "");
      loadProjectEnvelope(res.project);
      state.selected = null;
      await runLiveAudit();
      fitCanvasToPlot();
      renderCanvas();
    } catch (err) {
      state.lastError = `Import failed: ${err.message}`;
      renderInspector(actions);
    }
  },
  async switchFloor(idx) { if (switchToFloor(idx)) { state.explainFocus = null; await runLiveAudit(); fitCanvasToPlot(); renderCanvas(); } },
  async addFloor() { addFloorFromCurrent(); state.explainFocus = null; await runLiveAudit(); fitCanvasToPlot(); renderCanvas(); },
  uploadBlueprint(file) {
    if (!file) return;
    const reader = new FileReader();
    reader.onload = () => { state.blueprint.dataUrl = reader.result; renderBuilder(actions); renderCanvas(); };
    reader.readAsDataURL(file);
  },
  setBlueprintOpacity(val) { state.blueprint.opacity = val; renderCanvas(); },
  clearBlueprint() { state.blueprint.dataUrl = null; renderBuilder(actions); renderCanvas(); },
  setTool(tool) { state.tool = tool; state.draftVertices = []; renderCadToolbar(actions); renderBuilder(actions); renderCanvas(); },
  toggleSnap() { state.snapEnabled = !state.snapEnabled; renderCadToolbar(actions); },
  toggleOrtho() { state.orthoEnabled = !state.orthoEnabled; renderCadToolbar(actions); },
  fitView() { fitCanvasToPlot(); renderCanvas(); },
  async undo() {
    const prev = undoSnapshot(state.propertyInput);
    if (!prev) return;
    state.floors[state.activeFloorIdx].property_input = prev;
    state.propertyInput = prev;
    await runLiveAudit();
  },
  async redo() {
    const next = redoSnapshot(state.propertyInput);
    if (!next) return;
    state.floors[state.activeFloorIdx].property_input = next;
    state.propertyInput = next;
    await runLiveAudit();
  },
  toggleOverlay(key, checked) { state.overlays[key] = checked; renderCanvas(); },
  setNorthAngle(deg) { commitMutation(); state.propertyInput.orientation.north_angle_deg = Number((((Number(deg) || 0) % 360) + 360) % 360); renderBuilder(actions); scheduleAudit(60); },
  setDeclination(deg) { commitMutation(); state.propertyInput.orientation.magnetic_declination_deg = Number(deg) || 0; scheduleAudit(60); },
  selectEntity(sel) { state.selected = sel; renderBuilder(actions); renderCanvas(); },
  async deleteSelected() {
    if (!state.selected) return;
    commitMutation();
    const key = state.selected.kind === "room" ? "rooms" : state.selected.kind === "opening" ? "openings" : "fixtures";
    state.propertyInput[key] = (state.propertyInput[key] || []).filter((x) => x.id !== state.selected.id);
    state.selected = null;
    await runLiveAudit();
  },
  async editRoomColor(roomId, color) {
    commitMutation();
    const room = (state.propertyInput.rooms || []).find((r) => r.id === roomId);
    if (room) room.wall_colors = [color];
    await runLiveAudit();
  },
  async selectPreset(preset) { state.engineConfig = preset === "CUSTOM" ? { ...state.engineConfig, preset: "CUSTOM" } : { ...state.presets[preset] }; await runLiveAudit(); },
  async updateConfigField(key, value) {
    state.engineConfig = { ...state.engineConfig, [key]: value };
    if (key === "hasta_standard" && value === "CUSTOM_CM" && !state.engineConfig.custom_hasta_cm) state.engineConfig.custom_hasta_cm = 48.0;
    await runLiveAudit();
  },
  setInspectorTab(tab) { state.inspectorTab = tab; renderInspector(actions); },
  setVerdictFilter(key, value) { state.verdictFilter[key] = value; renderInspector(actions); },
  toggleRuleExpand(id) { if (state.expandedRules.has(id)) state.expandedRules.delete(id); else state.expandedRules.add(id); renderInspector(actions); },
  async explainFocus(type, id) { switchView("studio"); state.inspectorTab = "explain"; state.explainFocus = type ? { type, id } : null; await refreshExplanation(); renderInspector(actions); },
  refreshExplainUi() { renderInspector(actions); },
  async askExplainer(question) {
    if (!state.report) return;
    state.chatLog.push({ role: "user", text: question });
    renderInspector(actions);
    const llmCfg = state.llmConfig.base_url?.trim() ? state.llmConfig : null;
    const res = await api.explainChat(question, state.report, llmCfg);
    state.chatLog.push({ role: "assistant", text: res.answer, mode: res.mode, cited_rule_ids: res.cited_rule_ids || [], notice: res.notice });
    renderInspector(actions);
    const body = document.querySelector("#right-dock .inspector-body");
    if (body) body.scrollTop = body.scrollHeight;
  },
  async previewColorWhatIf(roomId, color) {
    const delta = await api.whatIf(state.propertyInput, [{ op: "set_room_color", room_id: roomId, slot: "wall_colors", value: [color] }], state.engineConfig);
    state.whatIfPreview = { roomId, value: color, delta };
    renderInspector(actions);
  },
  async applyWhatIfPreview() {
    if (!state.whatIfPreview) return;
    commitMutation();
    const room = (state.propertyInput.rooms || []).find((r) => r.id === state.whatIfPreview.roomId);
    if (room) room.wall_colors = [state.whatIfPreview.value];
    state.whatIfPreview = null;
    await runLiveAudit();
  },
  revertWhatIfPreview() { state.whatIfPreview = null; renderInspector(actions); },
  async runCompare() { if (state.comparePresets.length >= 2) { state.compareResult = await api.compare(state.propertyInput, state.comparePresets); renderCompare(actions); } },
  syncAyadiFromPlot() {
    const pl = state.propertyInput?.plot;
    if (!pl) return;
    Object.assign(state.ayadiForm, { length: pl.length || 10, width: pl.width || 10, unit: pl.unit || "FEET", height: pl.height || "", thickness: pl.thickness || "" });
    renderAyadi(actions);
  },
  async runAyadi() {
    const f = state.ayadiForm;
    state.ayadiResult = await api.ayadi({
      length: Number(f.length), width: Number(f.width), unit: f.unit,
      hasta_standard: f.hasta_standard, custom_hasta_cm: f.hasta_standard === "CUSTOM_CM" ? Number(f.custom_hasta_cm) : null,
      ayadi_c_parameter: f.ayadi_c_parameter, ayadi_variant: f.ayadi_variant, vkp_aay_formula_mode: f.vkp_aay_formula_mode,
      height: f.height === "" ? null : Number(f.height), thickness: f.thickness === "" ? null : Number(f.thickness),
    });
    renderAyadi(actions);
  },
  launchSampleFromGuide() { switchView("studio"); actions.loadFixture("square_10x10_north0"); },
};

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
  document.getElementById("btn-open-settings").onclick = () => { renderSettings(actions); openSettingsDrawer(); };
  document.getElementById("btn-close-settings").onclick = closeSettingsDrawer;
  document.getElementById("settings-drawer").addEventListener("click", (e) => { if (e.target.id === "settings-drawer") closeSettingsDrawer(); });
  document.getElementById("btn-ai-explain").onclick = () => actions.explainFocus(null, null);

  const expBtn = document.getElementById("btn-export-menu");
  const expMenu = document.getElementById("export-dropdown");
  expBtn.onclick = (e) => {
    e.stopPropagation();
    const open = expMenu.classList.toggle("open");
    expBtn.setAttribute("aria-expanded", String(open));
  };
  window.addEventListener("click", () => { expMenu.classList.remove("open"); expBtn.setAttribute("aria-expanded", "false"); });
  document.getElementById("btn-save-project").onclick = saveProjectJson;
  document.getElementById("btn-export-input").onclick = exportInputJson;
  document.getElementById("btn-export-audit").onclick = exportAuditJson;
  document.getElementById("btn-print-report").onclick = printConsultantReport;
  document.getElementById("btn-finish-poly").onclick = () => { if (state.draftVertices.length >= 3) document.getElementById("cad-svg").dispatchEvent(new MouseEvent("dblclick")); };
  document.getElementById("btn-cancel-poly").onclick = () => { state.draftVertices = []; renderCanvas(); };

  const banner = document.getElementById("first-time-banner");
  if (!localStorage.getItem("vastu_hint_dismissed")) banner.classList.remove("hidden");
  document.getElementById("btn-banner-guide").onclick = () => switchView("guide");
  document.getElementById("btn-banner-dismiss").onclick = () => { localStorage.setItem("vastu_hint_dismissed", "1"); banner.classList.add("hidden"); };

  window.addEventListener("keydown", (e) => {
    const inInput = ["INPUT", "TEXTAREA", "SELECT"].includes(document.activeElement?.tagName);
    if (e.key === "Shift") state.shiftHeld = true;
    if (e.key === "Escape") { closeSettingsDrawer(); state.draftVertices = []; renderCanvas(); }
    if (!inInput && (e.ctrlKey || e.metaKey) && e.key.toLowerCase() === "z") { e.preventDefault(); e.shiftKey ? actions.redo() : actions.undo(); }
    else if (!inInput && (e.ctrlKey || e.metaKey) && e.key.toLowerCase() === "y") { e.preventDefault(); actions.redo(); }
    else if (!inInput && e.key.toLowerCase() === "g") actions.toggleSnap();
    else if (!inInput && e.key.toLowerCase() === "f") actions.fitView();
  });
  window.addEventListener("keyup", (e) => { if (e.key === "Shift") state.shiftHeld = false; });
}

function wireCanvas() {
  initCanvas({
    onSelect: (sel) => actions.selectEntity(sel),
    onBeforeMutate: () => commitMutation(),
    onVertexDragEnd: () => runLiveAudit(),
    async onCanvasClick(pt) {
      if (state.tool === "plot" || state.tool === "room") { state.draftVertices.push(pt); renderCanvas(); }
      else if (state.tool === "opening") { commitMutation(); state.propertyInput.openings = [...(state.propertyInput.openings || []), { id: `op_${Date.now().toString(36)}`, kind: "DOOR", is_main_entrance: false, midpoint_xy: pt }]; await runLiveAudit(); }
      else if (state.tool === "fixture") { commitMutation(); state.propertyInput.fixtures = [...(state.propertyInput.fixtures || []), { id: `fx_${Date.now().toString(36)}`, type: state.drawFixtureType, position_xy: pt }]; await runLiveAudit(); }
    },
    async onFinishPolygon() {
      if (state.draftVertices.length < 3) return;
      commitMutation();
      if (state.tool === "plot") state.propertyInput.plot.polygon_vertices = state.draftVertices.slice();
      else {
        state.propertyInput.rooms = state.propertyInput.rooms || [];
        state.propertyInput.rooms.push({ id: `r_${Date.now().toString(36)}`, name: state.drawRoomType, type: state.drawRoomType, polygon_vertices: state.draftVertices.slice(), wall_colors: [state.drawRoomColor] });
      }
      state.draftVertices = [];
      state.tool = "select";
      await runLiveAudit();
    },
  });
}

async function bootstrap() {
  bindGlobalUi();
  wireCanvas();
  const [health, presetData, fixData, glossData] = await Promise.all([api.health(), api.presets(), api.listFixtures(), api.fetchGlossary()]);
  state.health = health; state.presets = presetData.presets; state.schemaMeta = presetData.schema_metadata;
  state.fixtures = fixData.fixtures; state.glossary = glossData.terms || [];
  state.engineConfig = { ...state.presets.MODERN_16ZONE_DEFAULT };
  await actions.loadFixture("square_10x10_north0");
}

bootstrap().catch((err) => { state.lastError = `Bootstrap failed: ${err.message}`; renderInspector(actions); });
