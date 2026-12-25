// CAD geometry helpers and floating architectural drafting toolbar.

import { el, mount } from "./dom.js";
import { canRedo, canUndo } from "./history.js";
import { state } from "./state.js";
import { iconSvgEl } from "./ui_kit.js";

const TOOL_SPECS = [
  ["select", "Select", [["path", { d: "M5 3l14 8-6 2-2 6-6-16z" }]]],
  ["plot", "Plot", [["polygon", { points: "4 6 19 4 20 18 6 20" }]]],
  ["room", "Room", [["rect", { x: 4, y: 5, width: 16, height: 14, rx: 1.5 }]]],
  ["opening", "Door", [["path", { d: "M5 20V5h10v15M15 12h4" }], ["circle", { cx: 11, cy: 12, r: 1 }]]],
  ["fixture", "Fixture", [["circle", { cx: 12, cy: 12, r: 7 }], ["path", { d: "M12 8v8M8 12h8" }]]],
];

export function snapCoord(val, step) {
  return Math.round(val / step) * step;
}

function snapOrtho(x, y, anchorPt) {
  if (!((state.orthoEnabled || state.shiftHeld) && anchorPt !== null)) return [x, y];
  return Math.abs(x - anchorPt[0]) >= Math.abs(y - anchorPt[1]) ? [x, anchorPt[1]] : [anchorPt[0], y];
}

export function applySnapAndOrtho(rawPt, anchorPt = null) {
  const step = state.snapStep || 0.5;
  const sx = state.snapEnabled ? snapCoord(rawPt[0], step) : rawPt[0];
  const sy = state.snapEnabled ? snapCoord(rawPt[1], step) : rawPt[1];
  const [x, y] = snapOrtho(sx, sy, anchorPt);
  return [Number(x.toFixed(2)), Number(y.toFixed(2))];
}

export function segmentLength(p1, p2) {
  return Math.hypot(p2[0] - p1[0], p2[1] - p1[1]);
}

function cadBtn({ id, label, title, active, disabled, onClick, iconPaths }) {
  const cls = active ? "cad-btn active" : "cad-btn";
  const attrs = { id, class: cls, type: "button", title, disabled: Boolean(disabled), on: { click: onClick } };
  if (active !== undefined) attrs["aria-pressed"] = String(active);
  return iconPaths ? el("button", attrs, iconSvgEl(iconPaths), el("span", { text: label })) : el("button", { ...attrs, text: label });
}

export function renderCadToolbar(actions) {
  const bar = document.getElementById("cad-toolbar");
  if (!bar) return;
  const sep = () => el("span", { class: "cad-sep", "aria-hidden": "true" });
  const tools = TOOL_SPECS.map(([id, label, iconPaths]) => {
    const btn = cadBtn({ label, title: label, active: state.tool === id, onClick: () => actions.setTool(id), iconPaths });
    btn.dataset.cadTool = id;
    return btn;
  });
  mount(
    bar, tools, sep(),
    cadBtn({ id: "btn-toggle-snap", label: "Snap", title: "Snap to 0.5 grid (G)", active: state.snapEnabled, onClick: () => actions.toggleSnap() }),
    cadBtn({ id: "btn-toggle-ortho", label: "90°", title: "90 degree ortho lock (Shift)", active: state.orthoEnabled, onClick: () => actions.toggleOrtho() }),
    sep(),
    cadBtn({ id: "btn-undo", label: "Undo", title: "Undo (Ctrl+Z)", disabled: !canUndo(), onClick: () => actions.undo() }),
    cadBtn({ id: "btn-redo", label: "Redo", title: "Redo (Ctrl+Y)", disabled: !canRedo(), onClick: () => actions.redo() }),
    cadBtn({ id: "btn-delete-sel", label: "Del", title: "Delete selected (Delete)", disabled: !state.selected, onClick: () => actions.deleteSelected() }),
    sep(),
    cadBtn({ id: "btn-fit-view", label: "Fit", title: "Fit floor plan (F)", onClick: () => actions.fitView() }),
  );
}
