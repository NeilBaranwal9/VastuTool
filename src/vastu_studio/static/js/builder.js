// Left dock: Fixtures, JSON import, Blueprint underlay, Drawing tools, True North dial, Overlays.

import { COLOR_SWATCHES, FIXTURE_TYPES, ROOM_TYPES, escapeHtml, state } from "./state.js";

const ICONS = {
  select: `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M5 3l14 8-6 2-2 6-6-16z"/></svg>`,
  plot: `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><polygon points="4 6 19 4 20 18 6 20"/></svg>`,
  room: `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><rect x="4" y="5" width="16" height="14" rx="1.5"/></svg>`,
  opening: `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M5 20V5h10v15M15 12h4"/><circle cx="11" cy="12" r="1"/></svg>`,
  fixture: `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><circle cx="12" cy="12" r="7"/><path d="M12 8v8M8 12h8"/></svg>`,
};

function renderCompassDialSvg(deg) {
  const rad = (deg * Math.PI) / 180;
  const nx = 34 + 24 * Math.sin(rad);
  const ny = 34 - 24 * Math.cos(rad);
  return `
    <svg class="compass-dial" id="compass-dial-svg" viewBox="0 0 68 68" role="slider" aria-label="True North rotation" aria-valuemin="0" aria-valuemax="359" aria-valuenow="${Math.round(deg)}">
      <circle cx="34" cy="34" r="30" fill="#090c10" stroke="#2d3b4f" stroke-width="1.5"></circle>
      <circle cx="34" cy="34" r="24" fill="none" stroke="#1f2937" stroke-width="1"></circle>
      <line x1="34" y1="34" x2="${nx.toFixed(1)}" y2="${ny.toFixed(1)}" stroke="#38bdf8" stroke-width="2"></line>
      <circle cx="${nx.toFixed(1)}" cy="${ny.toFixed(1)}" r="4.5" fill="#38bdf8"></circle>
      <circle cx="34" cy="34" r="3" fill="#e6edf3"></circle>
    </svg>
  `;
}

export function renderBuilder(actions) {
  const dock = document.getElementById("left-dock");
  if (!dock || !state.propertyInput) return;
  const northDeg = Number(state.propertyInput.orientation?.north_angle_deg ?? 0);
  const declDeg = Number(state.propertyInput.orientation?.magnetic_declination_deg ?? 0);

  const fixtureOpts = state.fixtures.map((f) => {
    const tag = f.category === "BENCHMARK" ? " [Benchmark]" : "";
    return `<option value="${escapeHtml(f.name)}" ${state.activeFixtureName === f.name ? "selected" : ""}>${escapeHtml(f.label)}${tag}</option>`;
  }).join("");

  const toolButtons = [
    ["select", "Select / Pan"],
    ["plot", "Trace Plot"],
    ["room", "Draw Room"],
    ["opening", "Entrance"],
    ["fixture", "Fixture"],
  ].map(([id, lbl]) => `
    <button class="tool-btn ${state.tool === id ? "active" : ""}" data-tool="${id}" type="button">
      ${ICONS[id]}<span>${lbl}</span>
    </button>
  `).join("");

  const roomToolOpts = state.tool === "room" ? `
    <div class="row-2">
      <select id="draw-room-type">${ROOM_TYPES.map((t) => `<option value="${t}" ${state.drawRoomType === t ? "selected" : ""}>${t}</option>`).join("")}</select>
      <select id="draw-room-color">${Object.keys(COLOR_SWATCHES).map((c) => `<option value="${c}" ${state.drawRoomColor === c ? "selected" : ""}>${c}</option>`).join("")}</select>
    </div>` : "";

  const fixToolOpts = state.tool === "fixture" ? `
    <select id="draw-fixture-type">${FIXTURE_TYPES.map((t) => `<option value="${t}" ${state.drawFixtureType === t ? "selected" : ""}>${t}</option>`).join("")}</select>` : "";

  const overlayToggles = [
    ["shaktiChakra", "16-Zone Shakti Chakra"],
    ["padas32", "32 Entrance Padas"],
    ["padvinyaas81", "81-Padvinyaas Overlay"],
    ["brahmasthan", "Brahmasthan Centroid"],
    ["devtas45", "45 Devtas Ring"],
    ["roomLabels", "Room Labels"],
  ].map(([k, lbl]) => `
    <label class="toggle-item"><span>${lbl}</span>
      <input type="checkbox" data-overlay="${k}" ${state.overlays[k] ? "checked" : ""}></label>
  `).join("");

  dock.innerHTML = `
    <div class="dock-section">
      <div class="dock-heading"><span>Sample Floor Plans</span></div>
      <select id="fixture-select" aria-label="Load sample fixture">${fixtureOpts}</select>
      <div class="row-2">
        <label class="btn btn-sm" style="cursor:pointer;">Import JSON<input type="file" id="import-json-input" accept=".json,application/json" hidden></label>
        <label class="btn btn-sm" style="cursor:pointer;">Blueprint<input type="file" id="blueprint-input" accept="image/png,image/jpeg,image/webp" hidden></label>
      </div>
      ${state.blueprint.dataUrl ? `
        <div class="field-group">
          <span class="field-label"><span>Blueprint opacity</span><span class="mono">${Math.round(state.blueprint.opacity * 100)}%</span></span>
          <input type="range" id="bp-opacity" min="0.05" max="1" step="0.05" value="${state.blueprint.opacity}">
          <div class="row-2">
            <button class="btn btn-sm" id="bp-lock" type="button">${state.blueprint.locked ? "Unlock" : "Lock"}</button>
            <button class="btn btn-sm btn-danger" id="bp-clear" type="button">Clear</button>
          </div>
        </div>` : ""}
    </div>

    <div class="dock-section">
      <div class="dock-heading"><span>Drawing Tools</span></div>
      <div class="tool-grid">${toolButtons}</div>
      ${roomToolOpts}
      ${fixToolOpts}
    </div>

    <div class="dock-section">
      <div class="dock-heading"><span>True North &amp; Compass</span><span class="mono" style="color:var(--accent);">${northDeg.toFixed(1)}°</span></div>
      <div class="compass-row">
        ${renderCompassDialSvg(northDeg)}
        <div class="compass-inputs">
          <label class="field-label">North angle (deg)</label>
          <input type="number" id="north-angle-input" class="mono" min="0" max="359.9" step="0.5" value="${northDeg}">
          <label class="field-label">Declination (deg)</label>
          <input type="number" id="decl-angle-input" class="mono" min="-180" max="180" step="0.5" value="${declDeg}">
        </div>
      </div>
    </div>

    <div class="dock-section">
      <div class="dock-heading"><span>Vector Overlays</span></div>
      ${overlayToggles}
    </div>

    <div class="dock-section">
      <div class="dock-heading"><span>Active Config</span><span class="mono">${escapeHtml(state.report?.active_config?.preset || "")}</span></div>
      <div class="mono" style="font-size:11px;color:var(--ink-secondary);word-break:break-word;">
        ${escapeHtml(state.report?.active_config?.tradition_profile || "")}
      </div>
      <button class="btn btn-sm" id="btn-dock-settings" type="button">Open Tradition &amp; ADR Settings</button>
    </div>
  `;

  dock.querySelector("#fixture-select").onchange = (e) => actions.loadFixture(e.target.value);
  dock.querySelector("#import-json-input").onchange = (e) => actions.importJson(e.target.files?.[0]);
  dock.querySelector("#blueprint-input").onchange = (e) => actions.uploadBlueprint(e.target.files?.[0]);
  dock.querySelector("#bp-opacity")?.addEventListener("input", (e) => actions.setBlueprintOpacity(Number(e.target.value)));
  dock.querySelector("#bp-lock")?.addEventListener("click", () => actions.toggleBlueprintLock());
  dock.querySelector("#bp-clear")?.addEventListener("click", () => actions.clearBlueprint());
  dock.querySelectorAll("[data-tool]").forEach((b) => { b.onclick = () => actions.setTool(b.dataset.tool); });
  dock.querySelector("#draw-room-type")?.addEventListener("change", (e) => { state.drawRoomType = e.target.value; });
  dock.querySelector("#draw-room-color")?.addEventListener("change", (e) => { state.drawRoomColor = e.target.value; });
  dock.querySelector("#draw-fixture-type")?.addEventListener("change", (e) => { state.drawFixtureType = e.target.value; });
  dock.querySelectorAll("[data-overlay]").forEach((inp) => { inp.onchange = (e) => actions.toggleOverlay(inp.dataset.overlay, e.target.checked); });
  dock.querySelector("#north-angle-input").onchange = (e) => actions.setNorthAngle(Number(e.target.value));
  dock.querySelector("#decl-angle-input").onchange = (e) => actions.setDeclination(Number(e.target.value));
  dock.querySelector("#btn-dock-settings").onclick = () => actions.openSettings();

  const dial = dock.querySelector("#compass-dial-svg");
  dial.addEventListener("pointerdown", (e) => {
    const updateFromEvent = (ev) => {
      const r = dial.getBoundingClientRect();
      const dx = ev.clientX - (r.left + r.width / 2);
      const dy = ev.clientY - (r.top + r.height / 2);
      const deg = ((Math.atan2(dx, -dy) * 180) / Math.PI + 360) % 360;
      actions.setNorthAngle(Math.round(deg * 2) / 2);
    };
    updateFromEvent(e);
  });
}
