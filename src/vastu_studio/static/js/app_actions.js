// Action handlers bound to Studio UI controls (pure orchestration over local API + state).

import { api } from "./api.js";
import { renderAyadi } from "./ayadi.js";
import { renderBuilder } from "./builder.js";
import { renderCadToolbar } from "./cad_tools.js";
import { fitCanvasToPlot, renderCanvas } from "./canvas.js";
import { renderCompare } from "./compare.js";
import { addFloorFromCurrent, initProjectFromSingleFloor, loadProjectEnvelope, switchToFloor } from "./floors.js";
import { redoSnapshot, undoSnapshot } from "./history.js";
import { renderInspector } from "./inspector.js";
import { createPlacementActions } from "./placement_actions.js";
import { renderReportBuilder } from "./report_builder.js";
import { openSettingsDrawer, renderSettings } from "./settings.js";
import { clearStoredLlmConfig, saveBrandConfig, saveLlmConfig, state } from "./state.js";

function optNum(val) {
  return val === "" ? null : Number(val);
}

function entityKeyForKind(kind) {
  if (kind === "room") return "rooms";
  return kind === "opening" ? "openings" : "fixtures";
}

function applyRoomWallColor(roomId, color) {
  const room = (state.propertyInput.rooms || []).find((r) => r.id === roomId);
  if (room) room.wall_colors = [color];
}

export function createStudioActions(ctx) {
  const { commitMutation, runLiveAudit, scheduleAudit, refreshExplanation, switchView } = ctx;
  const loadAndFit = async () => { await runLiveAudit(); fitCanvasToPlot(); renderCanvas(); };
  const applyHistory = async (fn) => {
    const snap = fn(state.propertyInput, state.cadAnnotations);
    if (!snap) return;
    state.floors[state.activeFloorIdx].property_input = snap.property_input;
    state.floors[state.activeFloorIdx].cad_annotations = snap.cad_annotations;
    state.propertyInput = snap.property_input;
    state.cadAnnotations = snap.cad_annotations;
    state.draftWallStart = null;
    await runLiveAudit();
  };
  let actions = null;
  const placement = createPlacementActions({ commitMutation, runLiveAudit, renderBuilder, renderCanvas, renderInspector, getActions: () => actions });
  actions = { ...placement,
    async loadFixture(name) {
      const res = await api.loadFixture(name);
      state.activeFixtureName = res.name;
      initProjectFromSingleFloor(res.name, res.property_input);
      Object.assign(state, { selected: null, whatIfPreview: null, explainFocus: null, draftVertices: [], chatLog: [] });
      await loadAndFit();
    },
    async importJson(file) {
      if (!file) return;
      try {
        const res = await api.validateProject(JSON.parse(await file.text()));
        state.activeFixtureName = file.name.replace(/(\.vastu)?\.json$/i, "");
        loadProjectEnvelope(res.project);
        Object.assign(state, { selected: null, explainFocus: null, chatLog: [] });
        await loadAndFit();
      } catch (err) {
        state.lastError = `Import failed: ${err.message}`;
        renderInspector(actions);
      }
    },
    async switchFloor(idx) { if (switchToFloor(idx)) { Object.assign(state, { explainFocus: null, chatLog: [] }); await loadAndFit(); } },
    async addFloor() { addFloorFromCurrent(); Object.assign(state, { explainFocus: null, chatLog: [] }); await loadAndFit(); },
    uploadBlueprint(file) {
      if (!file) return;
      const reader = new FileReader();
      reader.onload = async () => {
        if (file.name.toLowerCase().endsWith(".pdf") || file.type === "application/pdf") {
          try {
            const pdfRes = await api.renderBlueprintPdf(reader.result, 1);
            state.blueprintPdf = { base64: reader.result, page: 1, page_count: pdfRes.page_count };
            state.blueprint.dataUrl = pdfRes.data_url;
          } catch (err) {
            state.lastError = `PDF load failed: ${err.message}`;
          }
        } else {
          state.blueprintPdf = null;
          state.blueprint.dataUrl = reader.result;
        }
        renderBuilder(actions); renderCanvas(); renderInspector(actions);
      };
      reader.readAsDataURL(file);
    },
    async setBlueprintPage(pageNum) {
      if (!state.blueprintPdf) return;
      const pdfRes = await api.renderBlueprintPdf(state.blueprintPdf.base64, Number(pageNum));
      Object.assign(state.blueprintPdf, { page: pdfRes.page, page_count: pdfRes.page_count });
      state.blueprint.dataUrl = pdfRes.data_url;
      renderBuilder(actions); renderCanvas();
    },
    setBlueprintOpacity(val) { state.blueprint.opacity = val; renderCanvas(); },
    clearBlueprint() { state.blueprint.dataUrl = null; state.blueprintPdf = null; renderBuilder(actions); renderCanvas(); },
    setTool(tool) {
      state.tool = tool;
      state.draftVertices = [];
      state.draftWallStart = null;
      if (tool !== "catalog") {
        state.selectedCatalogCode = null;
        state.placementRecommendation = null;
      }
      renderCadToolbar(actions); renderBuilder(actions); renderCanvas();
    },
    toggleSnap() { state.snapEnabled = !state.snapEnabled; renderCadToolbar(actions); },
    toggleOrtho() { state.orthoEnabled = !state.orthoEnabled; renderCadToolbar(actions); },
    fitView() { fitCanvasToPlot(); renderCanvas(); },
    undo: () => applyHistory(undoSnapshot),
    redo: () => applyHistory(redoSnapshot),
    toggleOverlay(key, checked) { state.overlays[key] = checked; renderCanvas(); },
    setNorthAngle(deg) { commitMutation(); state.propertyInput.orientation.north_angle_deg = Number((((Number(deg) || 0) % 360) + 360) % 360); renderBuilder(actions); scheduleAudit(60); },
    setDeclination(deg) { commitMutation(); state.propertyInput.orientation.magnetic_declination_deg = Number(deg) || 0; scheduleAudit(60); },
    selectEntity(sel) { state.selected = sel; renderCadToolbar(actions); renderBuilder(actions); renderCanvas(); },
    async deleteSelected() {
      if (!state.selected) return;
      commitMutation();
      const { kind, id } = state.selected;
      if (kind === "wall") state.cadAnnotations.walls = (state.cadAnnotations.walls || []).filter((x) => x.id !== id);
      else if (kind === "label") state.cadAnnotations.labels = (state.cadAnnotations.labels || []).filter((x) => x.id !== id);
      else {
        const key = entityKeyForKind(kind);
        state.propertyInput[key] = (state.propertyInput[key] || []).filter((x) => x.id !== id);
      }
      state.selected = null;
      if (kind === "wall" || kind === "label") { renderCadToolbar(actions); renderBuilder(actions); renderCanvas(); return; }
      await runLiveAudit();
    },
    async editRoomColor(roomId, color) { commitMutation(); applyRoomWallColor(roomId, color); await runLiveAudit(); },
    async selectPreset(preset) {
      state.engineConfig = preset === "CUSTOM" ? { ...state.engineConfig, preset: "CUSTOM" } : { ...state.presets[preset] };
      if (state.selectedCatalogCode) state.placementRecommendation = await api.placementRecommend(state.propertyInput, state.selectedCatalogCode, state.engineConfig);
      await runLiveAudit();
    },
    async updateConfigField(key, value) {
      state.engineConfig = { ...state.engineConfig, [key]: value };
      if (key === "hasta_standard" && value === "CUSTOM_CM" && !state.engineConfig.custom_hasta_cm) state.engineConfig.custom_hasta_cm = 48.0;
      await runLiveAudit();
    },
    setSpaceChartTab(tab) { state.spaceChartTab = tab; renderInspector(actions); },
    setDevtaSearch(q) { state.devtaSearch = q; renderInspector(actions); },
    selectPada(pada) { state.selectedPada = pada; renderInspector(actions); },
    focusWorkflow(step) {
      switchView("studio");
      if (step === "plan") { state.accordions.plan = true; renderBuilder(actions); }
      else if (step === "north") { state.accordions.compass = true; renderBuilder(actions); }
      else if (step === "space") { state.inspectorTab = "zones"; renderInspector(actions); }
    },
    openReportBuilder() { renderReportBuilder(actions); document.getElementById("report-modal")?.classList.add("open"); },
    closeReportBuilder() { document.getElementById("report-modal")?.classList.remove("open"); },
    updateBrand(patch) { Object.assign(state.brandConfig, patch); saveBrandConfig(state.brandConfig); renderReportBuilder(actions); },
    uploadBrandLogo(file) {
      if (!file) return;
      const r = new FileReader();
      r.onload = () => { actions.updateBrand({ logoDataUrl: r.result }); };
      r.readAsDataURL(file);
    },
    toggleReportModule(key, val) { state.reportModules[key] = Boolean(val); },
    setInspectorTab(tab) { state.inspectorTab = tab; renderInspector(actions); },
    setVerdictFilter(key, value) { state.verdictFilter[key] = value; renderInspector(actions); },
    toggleRuleExpand(id) { if (state.expandedRules.has(id)) state.expandedRules.delete(id); else state.expandedRules.add(id); renderInspector(actions); },
    async explainFocus(type, id) { switchView("studio"); state.inspectorTab = "explain"; state.explainFocus = type ? { type, id } : null; await refreshExplanation(); renderInspector(actions); },
    async setExplainerMode(mode) { state.explainerMode = mode === "llm" ? "llm" : "deterministic"; await refreshExplanation(); renderInspector(actions); },
    clearChat() { state.chatLog = []; renderInspector(actions); },
    openSettings() { renderSettings(actions); openSettingsDrawer(); },
    openRuleInVerdicts(ruleId) {
      switchView("studio");
      state.inspectorTab = "verdicts";
      state.verdictFilter = { status: "ALL", severity: "ALL", book: "ALL", search: ruleId };
      state.expandedRules.add(ruleId);
      renderInspector(actions);
    },
    updateLlmConfig(patch) { Object.assign(state.llmConfig, patch); saveLlmConfig(state.llmConfig); renderInspector(actions); },
    toggleLlmKeyVisibility() { state.llmShowKey = !state.llmShowKey; renderSettings(actions); },
    async testLlmConnection() {
      state.llmTesting = true;
      renderSettings(actions);
      try {
        state.llmTestResult = await api.testLlmConnection(state.llmConfig);
      } catch (err) {
        state.llmTestResult = { ok: false, latency_ms: 0, error: err.message || "Request failed" };
      }
      state.llmTesting = false;
      renderSettings(actions);
    },
    clearLlmCredentials() { state.llmConfig = clearStoredLlmConfig(); state.llmTestResult = null; state.llmShowKey = false; renderSettings(actions); renderInspector(actions); },
    refreshExplainUi() { renderInspector(actions); },
    async askExplainer(question) {
      if (!state.report) return;
      const history = state.chatLog.slice(-6).map((m) => ({ role: m.role, content: m.text }));
      state.chatLog.push({ role: "user", text: question });
      renderInspector(actions);
      const useLlm = state.explainerMode === "llm";
      const llm = useLlm && state.llmConfig.base_url?.trim() ? state.llmConfig : null;
      const res = await api.explainChat(question, state.report, { mode: state.explainerMode, llmConfig: llm, history });
      state.chatLog.push({
        role: "assistant", text: res.answer, mode: res.mode, mode_used: res.mode_used,
        cited_rule_ids: res.cited_rule_ids || [], cited_conflict_ids: res.cited_conflict_ids || [],
        cited_adr_ids: res.cited_adr_ids || [], notice: res.notice,
        grounding_report: res.grounding_report, evidence_packet: res.evidence_packet,
      });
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
      applyRoomWallColor(state.whatIfPreview.roomId, state.whatIfPreview.value);
      state.whatIfPreview = null;
      await runLiveAudit();
    },
    revertWhatIfPreview() { state.whatIfPreview = null; renderInspector(actions); },
    async runCompare() { if (state.comparePresets.length >= 2) { state.compareResult = await api.compare(state.propertyInput, state.comparePresets); renderCompare(actions); } },
    syncAyadiFromPlot() {
      const pl = state.propertyInput?.plot;
      if (pl) Object.assign(state.ayadiForm, { length: pl.length || 10, width: pl.width || 10, unit: pl.unit || "FEET", height: pl.height || "", thickness: pl.thickness || "" });
      renderAyadi(actions);
    },
    async runAyadi() {
      const f = state.ayadiForm;
      state.ayadiResult = await api.ayadi({
        length: Number(f.length), width: Number(f.width), unit: f.unit, hasta_standard: f.hasta_standard,
        custom_hasta_cm: f.hasta_standard === "CUSTOM_CM" ? Number(f.custom_hasta_cm) : null,
        ayadi_c_parameter: f.ayadi_c_parameter, ayadi_variant: f.ayadi_variant, vkp_aay_formula_mode: f.vkp_aay_formula_mode,
        height: optNum(f.height), thickness: optNum(f.thickness),
      });
      renderAyadi(actions);
    },
    launchSampleFromGuide() { switchView("studio"); actions.loadFixture("square_10x10_north0"); },
  };
  return actions;
}
