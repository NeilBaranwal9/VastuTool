// Left dock (252px): collapsible architectural accordions + contextual Selected Element panel.

import { PAINT_CATALOG, getSwatchHex } from "./color_swatches.js";
import { escapeHtml, replaceHtml } from "./dom.js";
import { FIXTURE_TYPES, ROOM_TYPES, state } from "./state.js";

function renderCompassSvg(deg) {
  const rad = (deg * Math.PI) / 180;
  const nx = 32 + 21 * Math.sin(rad);
  const ny = 32 - 21 * Math.cos(rad);
  return `
    <svg class="compass-dial" id="compass-dial-svg" viewBox="0 0 64 64" role="slider" aria-label="True North dial" aria-valuemin="0" aria-valuemax="359" aria-valuenow="${Math.round(deg)}">
      <circle cx="32" cy="32" r="28" fill="var(--bg-app)" stroke="var(--border-default)" stroke-width="1.25"></circle>
      <circle cx="32" cy="32" r="21" fill="none" stroke="var(--border-subtle)" stroke-width="1"></circle>
      <line x1="32" y1="32" x2="${nx.toFixed(1)}" y2="${ny.toFixed(1)}" stroke="var(--accent-secondary)" stroke-width="1.6"></line>
      <circle cx="${nx.toFixed(1)}" cy="${ny.toFixed(1)}" r="4" fill="var(--accent-secondary)"></circle>
      <circle cx="32" cy="32" r="2.5" fill="var(--text-primary)"></circle>
    </svg>`;
}

function accordion(id, title, bodyHtml) {
  const open = Boolean(state.accordions[id]);
  return `
    <div class="accordion ${open ? "" : "collapsed"}" data-acc="${id}">
      <button class="accordion-head" type="button" data-acc-btn="${id}" aria-expanded="${open}">
        <span>${title}</span><span class="accordion-chevron" aria-hidden="true">▾</span>
      </button>
      <div class="accordion-body">${bodyHtml}</div>
    </div>`;
}

function selectedCardHtml() {
  if (!state.selected || !state.propertyInput) return "";
  const { kind, id } = state.selected;
  const arr = kind === "room" ? state.propertyInput.rooms : kind === "opening" ? state.propertyInput.openings : state.propertyInput.fixtures;
  const item = (arr || []).find((x) => x.id === id);
  if (!item) return "";
  const colorSel = kind === "room"
    ? `<div class="field-group"><label class="field-label" for="sel-color"><span>Wall paint</span><span class="swatch-current-dot" style="background:${getSwatchHex(item.wall_colors?.[0])};"></span></label><select id="sel-color">${Object.keys(PAINT_CATALOG).map((c) => `<option value="${c}" ${(item.wall_colors?.[0] || "") === c ? "selected" : ""}>${escapeHtml(PAINT_CATALOG[c].name)} (${c})</option>`).join("")}</select></div>`
    : "";
  return `
    <div class="selected-panel">
      <div class="field-label">
        <span style="color:var(--accent-primary);font-weight:500;">Selected ${escapeHtml(kind)}</span>
        <button class="btn btn-sm btn-ghost" id="sel-clear" type="button" aria-label="Deselect">Clear</button>
      </div>
      <div style="font-weight:500;font-size:12px;">${escapeHtml(item.name || item.type || item.id)}</div>
      <div class="mono" style="font-size:10px;color:var(--text-secondary);">${escapeHtml(id)}</div>
      ${colorSel}
      <div class="row-2">
        ${kind === "room" ? `<button class="btn btn-sm btn-accent" id="sel-explain" type="button">Explain</button>` : `<span></span>`}
        <button class="btn btn-sm btn-danger" id="sel-delete" type="button">Delete</button>
      </div>
    </div>`;
}

export function renderBuilder(actions) {
  const dock = document.getElementById("left-dock");
  if (!dock || !state.propertyInput) return;
  const northDeg = Number(state.propertyInput.orientation?.north_angle_deg ?? 0);
  const declDeg = Number(state.propertyInput.orientation?.magnetic_declination_deg ?? 0);
  const fixtureOpts = state.fixtures
    .map((f) => `<option value="${escapeHtml(f.name)}" ${state.activeFixtureName === f.name ? "selected" : ""}>${escapeHtml(f.label)}${f.category === "BENCHMARK" ? " [Bench]" : ""}</option>`)
    .join("");
  const drawOpts = state.tool === "room"
    ? `<div class="row-2"><select id="draw-room-type" aria-label="Room type">${ROOM_TYPES.map((t) => `<option value="${t}" ${state.drawRoomType === t ? "selected" : ""}>${t}</option>`).join("")}</select><select id="draw-room-color" aria-label="Initial wall colour">${Object.keys(PAINT_CATALOG).map((c) => `<option value="${c}" ${state.drawRoomColor === c ? "selected" : ""}>${escapeHtml(PAINT_CATALOG[c].name)}</option>`).join("")}</select></div>`
    : state.tool === "fixture"
      ? `<select id="draw-fixture-type" aria-label="Fixture type">${FIXTURE_TYPES.map((t) => `<option value="${t}" ${state.drawFixtureType === t ? "selected" : ""}>${t}</option>`).join("")}</select>`
      : "";
  const planBody = `
    <div class="field-group"><label class="field-label" for="fixture-select">Sample fixture</label><select id="fixture-select">${fixtureOpts}</select></div>
    <div class="row-2">
      <label class="btn btn-sm" style="cursor:pointer;">Import JSON<input type="file" id="import-json-input" accept=".json,application/json" hidden></label>
      <label class="btn btn-sm" style="cursor:pointer;">Blueprint<input type="file" id="blueprint-input" accept="image/png,image/jpeg,image/webp" hidden></label>
    </div>
    ${drawOpts}
    ${state.blueprint.dataUrl ? `<div class="field-group"><span class="field-label"><span>Underlay opacity</span><span class="mono">${Math.round(state.blueprint.opacity * 100)}%</span></span><input type="range" id="bp-opacity" min="0.05" max="1" step="0.05" value="${state.blueprint.opacity}" aria-label="Blueprint opacity"><button class="btn btn-sm btn-danger" id="bp-clear" type="button">Clear blueprint</button></div>` : ""}`;
  const compassBody = `
    <div class="compass-row">${renderCompassSvg(northDeg)}
      <div class="compass-inputs">
        <label class="field-label" for="north-angle-input">North (deg)</label>
        <input type="number" id="north-angle-input" class="mono" min="0" max="359.9" step="0.5" value="${northDeg}">
        <label class="field-label" for="decl-angle-input">Declination</label>
        <input type="number" id="decl-angle-input" class="mono" min="-180" max="180" step="0.5" value="${declDeg}">
      </div>
    </div>`;
  const overlayBody = [
    ["shaktiChakra", "16-Zone Shakti Chakra"], ["padas32", "32 Entrance Padas"], ["padvinyaas81", "81-Padvinyaas Overlay"],
    ["brahmasthan", "Brahmasthan Centroid"], ["devtas45", "45 Devtas Ring"], ["roomLabels", "Room Labels"],
  ].map(([k, lbl]) => `<label class="toggle-item"><span>${lbl}</span><input type="checkbox" data-overlay="${k}" ${state.overlays[k] ? "checked" : ""}></label>`).join("");

  replaceHtml(dock, `${accordion("plan", "Plan & Blueprint", planBody)}${accordion("compass", "North & Compass", compassBody)}${accordion("overlays", "Overlays", overlayBody)}${selectedCardHtml()}`);

  dock.querySelectorAll("[data-acc-btn]").forEach((b) => { b.onclick = () => { state.accordions[b.dataset.accBtn] = !state.accordions[b.dataset.accBtn]; renderBuilder(actions); }; });
  dock.querySelector("#fixture-select").onchange = (e) => actions.loadFixture(e.target.value);
  dock.querySelector("#import-json-input").onchange = (e) => actions.importJson(e.target.files?.[0]);
  dock.querySelector("#blueprint-input").onchange = (e) => actions.uploadBlueprint(e.target.files?.[0]);
  dock.querySelector("#bp-opacity")?.addEventListener("input", (e) => actions.setBlueprintOpacity(Number(e.target.value)));
  dock.querySelector("#bp-clear")?.addEventListener("click", () => actions.clearBlueprint());
  dock.querySelector("#draw-room-type")?.addEventListener("change", (e) => { state.drawRoomType = e.target.value; });
  dock.querySelector("#draw-room-color")?.addEventListener("change", (e) => { state.drawRoomColor = e.target.value; });
  dock.querySelector("#draw-fixture-type")?.addEventListener("change", (e) => { state.drawFixtureType = e.target.value; });
  dock.querySelector("#north-angle-input")?.addEventListener("change", (e) => actions.setNorthAngle(Number(e.target.value)));
  dock.querySelector("#decl-angle-input")?.addEventListener("change", (e) => actions.setDeclination(Number(e.target.value)));
  dock.querySelectorAll("[data-overlay]").forEach((inp) => { inp.onchange = (e) => actions.toggleOverlay(inp.dataset.overlay, e.target.checked); });
  dock.querySelector("#compass-dial-svg")?.addEventListener("pointerdown", (e) => {
    const r = e.currentTarget.getBoundingClientRect();
    const deg = ((Math.atan2(e.clientX - (r.left + r.width / 2), -(e.clientY - (r.top + r.height / 2))) * 180) / Math.PI + 360) % 360;
    actions.setNorthAngle(Math.round(deg * 2) / 2);
  });
  dock.querySelector("#sel-clear")?.addEventListener("click", () => actions.selectEntity(null));
  dock.querySelector("#sel-delete")?.addEventListener("click", () => actions.deleteSelected());
  dock.querySelector("#sel-color")?.addEventListener("change", (e) => actions.editRoomColor(state.selected.id, e.target.value));
  dock.querySelector("#sel-explain")?.addEventListener("click", () => actions.explainFocus("room", state.selected.id));
}
