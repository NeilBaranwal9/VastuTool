// CAD geometry helpers and floating architectural drafting toolbar.

import { replaceHtml } from "./dom.js";
import { canRedo, canUndo } from "./history.js";
import { state } from "./state.js";

const ICONS = {
  select: `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true"><path d="M5 3l14 8-6 2-2 6-6-16z"/></svg>`,
  plot: `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true"><polygon points="4 6 19 4 20 18 6 20"/></svg>`,
  room: `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true"><rect x="4" y="5" width="16" height="14" rx="1.5"/></svg>`,
  opening: `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true"><path d="M5 20V5h10v15M15 12h4"/><circle cx="11" cy="12" r="1"/></svg>`,
  fixture: `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true"><circle cx="12" cy="12" r="7"/><path d="M12 8v8M8 12h8"/></svg>`,
};

export function snapCoord(val, step) {
  return Math.round(val / step) * step;
}

export function applySnapAndOrtho(rawPt, anchorPt = null) {
  let [x, y] = rawPt;
  if (state.snapEnabled) {
    const step = state.snapStep || 0.5;
    x = snapCoord(x, step);
    y = snapCoord(y, step);
  }
  const useOrtho = (state.orthoEnabled || state.shiftHeld) && anchorPt !== null;
  if (useOrtho) {
    const dx = Math.abs(x - anchorPt[0]);
    const dy = Math.abs(y - anchorPt[1]);
    if (dx >= dy) y = anchorPt[1];
    else x = anchorPt[0];
  }
  return [Number(x.toFixed(2)), Number(y.toFixed(2))];
}

export function segmentLength(p1, p2) {
  return Math.hypot(p2[0] - p1[0], p2[1] - p1[1]);
}

export function renderCadToolbar(actions) {
  const bar = document.getElementById("cad-toolbar");
  if (!bar) return;
  const tools = [
    ["select", "Select"],
    ["plot", "Plot"],
    ["room", "Room"],
    ["opening", "Door"],
    ["fixture", "Fixture"],
  ].map(([id, lbl]) => {
    const active = state.tool === id;
    return `<button class="cad-btn ${active ? "active" : ""}" data-cad-tool="${id}" type="button" aria-pressed="${active}" title="${lbl}">${ICONS[id]}<span>${lbl}</span></button>`;
  }).join("");

  replaceHtml(bar, `
    ${tools}
    <span class="cad-sep" aria-hidden="true"></span>
    <button class="cad-btn ${state.snapEnabled ? "active" : ""}" id="btn-toggle-snap" type="button" aria-pressed="${state.snapEnabled}" title="Snap to 0.5 grid (G)">Snap</button>
    <button class="cad-btn ${state.orthoEnabled ? "active" : ""}" id="btn-toggle-ortho" type="button" aria-pressed="${state.orthoEnabled}" title="90 degree ortho lock (Shift)">90°</button>
    <span class="cad-sep" aria-hidden="true"></span>
    <button class="cad-btn" id="btn-undo" type="button" title="Undo (Ctrl+Z)" ${canUndo() ? "" : "disabled"}>Undo</button>
    <button class="cad-btn" id="btn-redo" type="button" title="Redo (Ctrl+Y)" ${canRedo() ? "" : "disabled"}>Redo</button>
    <span class="cad-sep" aria-hidden="true"></span>
    <button class="cad-btn" id="btn-fit-view" type="button" title="Fit floor plan (F)">Fit</button>
  `);

  bar.querySelectorAll("[data-cad-tool]").forEach((b) => { b.onclick = () => actions.setTool(b.dataset.cadTool); });
  bar.querySelector("#btn-toggle-snap").onclick = () => actions.toggleSnap();
  bar.querySelector("#btn-toggle-ortho").onclick = () => actions.toggleOrtho();
  bar.querySelector("#btn-undo").onclick = () => actions.undo();
  bar.querySelector("#btn-redo").onclick = () => actions.redo();
  bar.querySelector("#btn-fit-view").onclick = () => actions.fitView();
}
