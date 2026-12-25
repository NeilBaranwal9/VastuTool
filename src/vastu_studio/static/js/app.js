// App bootstrap, live debounced audit loop, tool handlers, and keyboard shortcuts.

import { api } from "./api.js";
import { renderAyadi } from "./ayadi.js";
import { renderBuilder } from "./builder.js";
import { fitCanvasToPlot, initCanvas, renderCanvas } from "./canvas.js";
import { renderCompare } from "./compare.js";
import { exportAuditJson, exportInputJson, printConsultantReport } from "./export.js";
import { renderInspector } from "./inspector.js";
import { closeSettingsDrawer, openSettingsDrawer, renderSettings } from "./settings.js";
import { state } from "./state.js";

let auditTimer = null;

function renderAll() {
  renderBuilder(actions);
  renderCanvas();
  renderInspector(actions);
  renderSettings(actions);
  if (state.activeView === "compare") renderCompare(actions);
  if (state.activeView === "ayadi") renderAyadi(actions);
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
    b.classList.toggle("active", b.dataset.view === view);
  });
  document.querySelectorAll(".workspace-view").forEach((el) => {
    el.classList.toggle("active", el.id === `view-${view}`);
  });
  if (view === "studio") {
    fitCanvasToPlot();
    renderCanvas();
  } else if (view === "compare") {
    renderCompare(actions);
  } else if (view === "ayadi") {
    renderAyadi(actions);
  }
}

const actions = {
  async loadFixture(name) {
    const res = await api.loadFixture(name);
    state.activeFixtureName = res.name;
    state.propertyInput = res.property_input;
    state.selected = null;
    state.whatIfPreview = null;
    state.draftVertices = [];
    await runLiveAudit();
    fitCanvasToPlot();
    renderCanvas();
  },
  async importJson(file) {
    if (!file) return;
    try {
      const parsed = JSON.parse(await file.text());
      await api.validate(parsed);
      state.activeFixtureName = file.name.replace(/\.json$/i, "");
      state.propertyInput = parsed;
      state.selected = null;
      await runLiveAudit();
      fitCanvasToPlot();
      renderCanvas();
    } catch (err) {
      state.lastError = `Import failed: ${err.message}`;
      renderInspector(actions);
    }
  },
  uploadBlueprint(file) {
    if (!file) return;
    const reader = new FileReader();
    reader.onload = () => {
      state.blueprint.dataUrl = reader.result;
      renderBuilder(actions);
      renderCanvas();
    };
    reader.readAsDataURL(file);
  },
  setBlueprintOpacity(val) {
    state.blueprint.opacity = val;
    renderCanvas();
  },
  toggleBlueprintLock() {
    state.blueprint.locked = !state.blueprint.locked;
    renderBuilder(actions);
  },
  clearBlueprint() {
    state.blueprint.dataUrl = null;
    renderBuilder(actions);
    renderCanvas();
  },
  setTool(tool) {
    state.tool = tool;
    state.draftVertices = [];
    renderBuilder(actions);
    renderCanvas();
  },
  toggleOverlay(key, checked) {
    state.overlays[key] = checked;
    renderCanvas();
  },
  setNorthAngle(deg) {
    const norm = ((Number(deg) || 0) % 360 + 360) % 360;
    state.propertyInput.orientation.north_angle_deg = Number(norm.toFixed(2));
    renderBuilder(actions);
    scheduleAudit(60);
  },
  setDeclination(deg) {
    state.propertyInput.orientation.magnetic_declination_deg = Number(deg) || 0;
    scheduleAudit(60);
  },
  openSettings() {
    renderSettings(actions);
    openSettingsDrawer();
  },
  async selectPreset(preset) {
    if (preset === "CUSTOM") {
      state.engineConfig = { ...state.engineConfig, preset: "CUSTOM" };
    } else if (state.presets[preset]) {
      state.engineConfig = { ...state.presets[preset] };
    }
    await runLiveAudit();
  },
  async updateConfigField(key, value) {
    state.engineConfig = { ...state.engineConfig, [key]: value };
    if (key === "hasta_standard" && value === "CUSTOM_CM" && !state.engineConfig.custom_hasta_cm) {
      state.engineConfig.custom_hasta_cm = 48.0;
    }
    await runLiveAudit();
  },
  setInspectorTab(tab) {
    state.inspectorTab = tab;
    renderInspector(actions);
  },
  setVerdictFilter(key, value) {
    state.verdictFilter[key] = value;
    renderInspector(actions);
  },
  toggleRuleExpand(ruleId) {
    if (state.expandedRules.has(ruleId)) state.expandedRules.delete(ruleId);
    else state.expandedRules.add(ruleId);
    renderInspector(actions);
  },
  async previewColorWhatIf(roomId, color) {
    const muts = [{ op: "set_room_color", room_id: roomId, slot: "wall_colors", value: [color] }];
    const delta = await api.whatIf(state.propertyInput, muts, state.engineConfig);
    state.whatIfPreview = { roomId, slot: "wall_colors", value: color, delta };
    renderInspector(actions);
  },
  async applyWhatIfPreview() {
    if (!state.whatIfPreview) return;
    const { roomId, value } = state.whatIfPreview;
    const room = (state.propertyInput.rooms || []).find((r) => r.id === roomId);
    if (room) room.wall_colors = [value];
    state.whatIfPreview = null;
    await runLiveAudit();
  },
  revertWhatIfPreview() {
    state.whatIfPreview = null;
    renderInspector(actions);
  },
  async runCompare() {
    if (state.comparePresets.length < 2) return;
    state.compareResult = await api.compare(state.propertyInput, state.comparePresets);
    renderCompare(actions);
  },
  syncAyadiFromPlot() {
    const pl = state.propertyInput?.plot;
    if (!pl) return;
    state.ayadiForm.length = pl.length || 10;
    state.ayadiForm.width = pl.width || 10;
    state.ayadiForm.unit = pl.unit || "FEET";
    state.ayadiForm.height = pl.height || "";
    state.ayadiForm.thickness = pl.thickness || "";
    renderAyadi(actions);
  },
  async runAyadi() {
    const f = state.ayadiForm;
    const payload = {
      length: Number(f.length),
      width: Number(f.width),
      unit: f.unit,
      hasta_standard: f.hasta_standard,
      custom_hasta_cm: f.hasta_standard === "CUSTOM_CM" ? Number(f.custom_hasta_cm) : null,
      ayadi_c_parameter: f.ayadi_c_parameter,
      ayadi_variant: f.ayadi_variant,
      height: f.height === "" ? null : Number(f.height),
      thickness: f.thickness === "" ? null : Number(f.thickness),
    };
    state.ayadiResult = await api.ayadi(payload);
    renderAyadi(actions);
  },
};

function wireCanvasCallbacks() {
  initCanvas({
    onSelect(sel) {
      state.selected = sel;
      renderCanvas();
    },
    async onDeleteSelected() {
      if (!state.selected) return;
      const { kind, id } = state.selected;
      const key = kind === "room" ? "rooms" : kind === "opening" ? "openings" : "fixtures";
      state.propertyInput[key] = (state.propertyInput[key] || []).filter((x) => x.id !== id);
      state.selected = null;
      await runLiveAudit();
    },
    async onEditRoomColor(roomId, color) {
      const room = (state.propertyInput.rooms || []).find((r) => r.id === roomId);
      if (room) room.wall_colors = [color];
      await runLiveAudit();
    },
    async onCanvasClick(pt) {
      if (state.tool === "plot" || state.tool === "room") {
        state.draftVertices.push(pt);
        renderCanvas();
      } else if (state.tool === "opening") {
        const id = `op_${Date.now().toString(36)}`;
        state.propertyInput.openings = state.propertyInput.openings || [];
        state.propertyInput.openings.push({ id, kind: "DOOR", is_main_entrance: false, midpoint_xy: pt });
        await runLiveAudit();
      } else if (state.tool === "fixture") {
        const id = `fx_${Date.now().toString(36)}`;
        state.propertyInput.fixtures = state.propertyInput.fixtures || [];
        state.propertyInput.fixtures.push({ id, type: state.drawFixtureType, position_xy: pt });
        await runLiveAudit();
      }
    },
    async onFinishPolygon() {
      if (state.draftVertices.length < 3) return;
      if (state.tool === "plot") {
        state.propertyInput.plot.polygon_vertices = state.draftVertices.slice();
      } else if (state.tool === "room") {
        const id = `r_${Date.now().toString(36)}`;
        state.propertyInput.rooms = state.propertyInput.rooms || [];
        state.propertyInput.rooms.push({
          id, name: state.drawRoomType, type: state.drawRoomType,
          polygon_vertices: state.draftVertices.slice(), wall_colors: [state.drawRoomColor],
        });
      }
      state.draftVertices = [];
      state.tool = "select";
      await runLiveAudit();
    },
  });
}

async function bootstrap() {
  document.querySelectorAll(".nav-tab[data-view]").forEach((b) => {
    b.onclick = () => switchView(b.dataset.view);
  });
  document.getElementById("btn-open-settings").onclick = () => actions.openSettings();
  document.getElementById("btn-close-settings").onclick = () => closeSettingsDrawer();
  document.getElementById("settings-drawer").addEventListener("click", (e) => {
    if (e.target.id === "settings-drawer") closeSettingsDrawer();
  });
  document.getElementById("btn-fit-view").onclick = () => { fitCanvasToPlot(); renderCanvas(); };
  document.getElementById("btn-finish-poly").onclick = () => {
    if (state.draftVertices.length >= 3) {
      document.getElementById("cad-svg").dispatchEvent(new MouseEvent("dblclick"));
    }
  };
  document.getElementById("btn-undo-vertex").onclick = () => { state.draftVertices.pop(); renderCanvas(); };
  document.getElementById("btn-export-input").onclick = exportInputJson;
  document.getElementById("btn-export-audit").onclick = exportAuditJson;
  document.getElementById("btn-print-report").onclick = printConsultantReport;

  window.addEventListener("keydown", (e) => {
    if (e.key === "Escape") {
      closeSettingsDrawer();
      if (state.draftVertices.length) { state.draftVertices = []; renderCanvas(); }
    } else if (e.key === "f" && document.activeElement.tagName !== "INPUT") {
      fitCanvasToPlot();
      renderCanvas();
    }
  });

  wireCanvasCallbacks();

  const [health, presetData, fixData] = await Promise.all([api.health(), api.presets(), api.listFixtures()]);
  state.health = health;
  state.presets = presetData.presets;
  state.schemaMeta = presetData.schema_metadata;
  state.fixtures = fixData.fixtures;
  state.engineConfig = { ...state.presets.MODERN_16ZONE_DEFAULT };
  document.getElementById("health-sha").textContent = `${health.rules_count} rules · sha ${health.rules_registry_sha256.slice(0, 8)}`;
  await actions.loadFixture("square_10x10_north0");
}

bootstrap().catch((err) => {
  state.lastError = `Bootstrap failed: ${err.message}`;
  renderInspector(actions);
});
