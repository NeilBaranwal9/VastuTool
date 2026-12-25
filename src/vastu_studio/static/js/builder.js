// Slim 248px left rail with 3 collapsible accordions + contextual Selected Element card.

import { COLOR_SWATCHES, FIXTURE_TYPES, ROOM_TYPES, escapeHtml, state } from "./state.js";

function renderCompassSvg(deg) {
  const rad = (deg * Math.PI) / 180;
  const nx = 31 + 21 * Math.sin(rad);
  const ny = 31 - 21 * Math.cos(rad);
  return `
    <svg class="compass-dial" id="compass-dial-svg" viewBox="0 0 62 62" role="slider" aria-label="True North dial" aria-valuemin="0" aria-valuemax="359" aria-valuenow="${Math.round(deg)}">
      <circle cx="31" cy="31" r="27" fill="#0A0C0F" stroke="#2D3545" stroke-width="1.25"></circle>
      <circle cx="31" cy="31" r="21" fill="none" stroke="#222834" stroke-width="1"></circle>
      <line x1="31" y1="31" x2="${nx.toFixed(1)}" y2="${ny.toFixed(1)}" stroke="#60A5FA" stroke-width="1.8"></line>
      <circle cx="${nx.toFixed(1)}" cy="${ny.toFixed(1)}" r="4" fill="#60A5FA"></circle>
      <circle cx="31" cy="31" r="2.5" fill="#F1F5F9"></circle>
    </svg>`;
}

function accordion(id, title, bodyHtml) {
  const collapsed = !state.accordions[id];
  return `
    <div class="accordion ${collapsed ? "collapsed" : ""}" data-acc="${id}">
      <button class="accordion-head" type="button" data-acc-btn="${id}">
        <span>${title}</span><span class="accordion-chevron">▾</span>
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
    ? `<div class="field-group"><label class="field-label">Wall color</label><select id="sel-color">${Object.keys(COLOR_SWATCHES).map((c) => `<option value="${c}" ${(item.wall_colors?.[0] || "") === c ? "selected" : ""}>${c}</option>`).join("")}</select></div>`
    : "";
  return `
    <div style="padding:12px 14px;border-bottom:1px solid var(--border-subtle);background:var(--bg-app);">
      <div class="field-label" style="margin-bottom:6px;">
        <span style="color:var(--accent);font-weight:500;">Selected ${escapeHtml(kind)}</span>
        <button class="btn btn-sm btn-ghost" id="sel-clear" type="button">×</button>
      </div>
      <div style="font-weight:500;font-size:12px;margin-bottom:2px;">${escapeHtml(item.name || item.type || item.id)}</div>
      <div class="mono" style="font-size:10px;color:var(--text-muted);margin-bottom:8px;">${escapeHtml(id)}</div>
      ${colorSel}
      <div class="row-2" style="margin-top:8px;">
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

  const drawToolOpts = state.tool === "room"
    ? `<div class="row-2">
         <select id="draw-room-type">${ROOM_TYPES.map((t) => `<option value="${t}" ${state.drawRoomType === t ? "selected" : ""}>${t}</option>`).join("")}</select>
         <select id="draw-room-color">${Object.keys(COLOR_SWATCHES).map((c) => `<option value="${c}" ${state.drawRoomColor === c ? "selected" : ""}>${c}</option>`).join("")}</select>
       </div>`
    : state.tool === "fixture"
      ? `<select id="draw-fixture-type">${FIXTURE_TYPES.map((t) => `<option value="${t}" ${state.drawFixtureType === t ? "selected" : ""}>${t}</option>`).join("")}</select>`
      : "";

  const planBody = `
    <div class="field-group">
      <label class="field-label">Sample fixture</label>
      <select id="fixture-select" aria-label="Load sample fixture">${fixtureOpts}</select>
    </div>
    <div class="row-2">
      <label class="btn btn-sm" style="cursor:pointer;">Import<input type="file" id="import-json-input" accept=".json,application/json" hidden></label>
      <label class="btn btn-sm" style="cursor:pointer;">Blueprint<input type="file" id="blueprint-input" accept="image/png,image/jpeg,image/webp" hidden></label>
    </div>
    ${drawToolOpts}
    ${state.blueprint.dataUrl ? `
      <div class="field-group">
        <span class="field-label"><span>Underlay opacity</span><span class="mono">${Math.round(state.blueprint.opacity * 100)}%</span></span>
        <input type="range" id="bp-opacity" min="0.05" max="1" step="0.05" value="${state.blueprint.opacity}">
        <button class="btn btn-sm btn-danger" id="bp-clear" type="button">Clear Blueprint</button>
      </div>` : ""}
  `;

  const compassBody = `
    <div class="compass-row">
      ${renderCompassSvg(northDeg)}
      <div class="compass-inputs">
        <label class="field-label">North (deg)</label>
        <input type="number" id="north-angle-input" class="mono" min="0" max="359.9" step="0.5" value="${northDeg}">
        <label class="field-label">Declination</label>
        <input type="number" id="decl-angle-input" class="mono" min="-180" max="180" step="0.5" value="${declDeg}">
      </div>
    </div>
  `;

  const overlayBody = [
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
    ${accordion("plan", "Plan & Blueprint", planBody)}
    ${accordion("compass", "North & Compass", compassBody)}
    ${accordion("overlays", "Overlays", overlayBody)}
    ${selectedCardHtml()}
  `;

  dock.querySelectorAll("[data-acc-btn]").forEach((b) => {
    b.onclick = () => { state.accordions[b.dataset.accBtn] = !state.accordions[b.dataset.accBtn]; renderBuilder(actions); };
  });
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
