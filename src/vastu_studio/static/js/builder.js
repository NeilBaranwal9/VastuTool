// Left dock (252px): collapsible architectural accordions + contextual Selected Element panel.

import { PAINT_CATALOG, getSwatchHex } from "./color_swatches.js";
import { el, mount, svgEl } from "./dom.js";
import { renderCatalogPaletteNodes, renderPaletteFooter } from "./palette.js";
import { FIXTURE_TYPES, ROOM_TYPES, state } from "./state.js";
import { fieldGroupEl, selectEl } from "./ui_kit.js";

const OVERLAY_ITEMS = [
  ["shaktiChakra", "16-Zone Shakti Chakra"], ["padas32", "32 Entrance Padas"],
  ["grid3x3", "3×3 Grid"], ["grid64", "64-Pada Manduka Grid"],
  ["padvinyaas81", "81-Pada Paramasayika Grid"], ["marmsthan", "Marmsthan & Vansh Lines"],
  ["vpm", "Vastu Purusha Mandala"], ["dualCenter", "Dual Center Offset"],
  ["brahmasthan", "Brahmasthan Centroid"], ["devtas45", "45 Devtas Ring"], ["roomLabels", "Room Labels"],
];

function paintOptions(includeCode = false) {
  return Object.keys(PAINT_CATALOG).map((c) => ({
    value: c,
    label: includeCode ? `${PAINT_CATALOG[c].name} (${c})` : PAINT_CATALOG[c].name,
  }));
}

function compassSvgEl(deg, actions) {
  const rad = (deg * Math.PI) / 180;
  const nx = (32 + 21 * Math.sin(rad)).toFixed(1);
  const ny = (32 - 21 * Math.cos(rad)).toFixed(1);
  const svg = svgEl("svg", {
    class: "compass-dial", id: "compass-dial-svg", viewBox: "0 0 64 64",
    role: "slider", "aria-label": "True North dial", "aria-valuemin": 0, "aria-valuemax": 359, "aria-valuenow": Math.round(deg),
  });
  svgEl("circle", { cx: 32, cy: 32, r: 28, fill: "var(--bg-app)", stroke: "var(--border-default)", "stroke-width": 1.25 }, svg);
  svgEl("circle", { cx: 32, cy: 32, r: 21, fill: "none", stroke: "var(--border-subtle)", "stroke-width": 1 }, svg);
  svgEl("line", { x1: 32, y1: 32, x2: nx, y2: ny, stroke: "var(--accent-secondary)", "stroke-width": 1.6 }, svg);
  svgEl("circle", { cx: nx, cy: ny, r: 4, fill: "var(--accent-secondary)" }, svg);
  svgEl("circle", { cx: 32, cy: 32, r: 2.5, fill: "var(--text-primary)" }, svg);
  svg.addEventListener("pointerdown", (e) => {
    const r = e.currentTarget.getBoundingClientRect();
    const angle = ((Math.atan2(e.clientX - (r.left + r.width / 2), -(e.clientY - (r.top + r.height / 2))) * 180) / Math.PI + 360) % 360;
    actions.setNorthAngle(Math.round(angle * 2) / 2);
  });
  return svg;
}

function accordionEl(id, title, bodyChildren, actions) {
  const open = Boolean(state.accordions[id]);
  const head = el("button", {
    class: "accordion-head", type: "button", "aria-expanded": String(open), data: { accBtn: id },
    on: { click: () => { state.accordions[id] = !state.accordions[id]; renderBuilder(actions); } },
  }, el("span", { text: title }), el("span", { class: "accordion-chevron", "aria-hidden": "true", text: "▾" }));
  return el("div", { class: open ? "accordion" : "accordion collapsed", data: { acc: id } }, head, el("div", { class: "accordion-body" }, bodyChildren));
}

function findSelectedItem() {
  if (!state.selected || !state.propertyInput) return null;
  const { kind, id } = state.selected;
  if (kind === "wall") return (state.cadAnnotations.walls || []).find((x) => x.id === id) || null;
  if (kind === "label") return (state.cadAnnotations.labels || []).find((x) => x.id === id) || null;
  const key = kind === "room" ? "rooms" : kind === "opening" ? "openings" : "fixtures";
  return (state.propertyInput[key] || []).find((x) => x.id === id) || null;
}

function selectedCardEl(actions) {
  const item = findSelectedItem();
  if (!item) return null;
  const { kind, id } = state.selected;
  const dot = el("span", { class: "swatch-current-dot", style: `background:${getSwatchHex(item.wall_colors?.[0])};` });
  const colorControl = kind === "room" ? fieldGroupEl({
    label: "Wall paint", forId: "sel-color", rightNode: dot,
    control: selectEl({ id: "sel-color", value: item.wall_colors?.[0] || "", options: paintOptions(true), onChange: (e) => actions.editRoomColor(id, e.target.value) }),
  }) : null;
  const explainBtn = kind === "room"
    ? el("button", { class: "btn btn-sm btn-accent", id: "sel-explain", type: "button", text: "Explain", on: { click: () => actions.explainFocus("room", id) } })
    : el("span");
  return el("div", { class: "selected-panel" },
    el("div", { class: "field-label" },
      el("span", { style: "color:var(--accent-primary);font-weight:500;", text: `Selected ${kind}` }),
      el("button", { class: "btn btn-sm btn-ghost", id: "sel-clear", type: "button", "aria-label": "Deselect", text: "Clear", on: { click: () => actions.selectEntity(null) } })),
    el("div", { style: "font-weight:500;font-size:12px;", text: item.name || item.type || id }),
    el("div", { class: "mono", style: "font-size:10px;color:var(--text-secondary);", text: id }),
    colorControl,
    el("div", { class: "row-2" }, explainBtn, el("button", { class: "btn btn-sm btn-danger", id: "sel-delete", type: "button", text: "Delete", on: { click: () => actions.deleteSelected() } })),
  );
}

function drawToolControlsEl() {
  if (state.tool === "room") {
    return el("div", { class: "row-2" },
      selectEl({ id: "draw-room-type", value: state.drawRoomType, options: ROOM_TYPES, ariaLabel: "Room type", onChange: (e) => { state.drawRoomType = e.target.value; } }),
      selectEl({ id: "draw-room-color", value: state.drawRoomColor, options: paintOptions(false), ariaLabel: "Initial wall colour", onChange: (e) => { state.drawRoomColor = e.target.value; } }));
  }
  if (state.tool === "fixture") {
    return selectEl({ id: "draw-fixture-type", value: state.drawFixtureType, options: FIXTURE_TYPES, ariaLabel: "Fixture type", onChange: (e) => { state.drawFixtureType = e.target.value; } });
  }
  return null;
}

function planBodyEls(actions) {
  const fixtureOpts = state.fixtures.map((f) => ({ value: f.name, label: `${f.label}${f.category === "BENCHMARK" ? " [Bench]" : ""}` }));
  const bpCtrl = state.blueprint.dataUrl ? el("div", { class: "field-group" },
    el("span", { class: "field-label" }, el("span", { text: "Underlay opacity" }), el("span", { class: "mono", text: `${Math.round(state.blueprint.opacity * 100)}%` })),
    el("input", { type: "range", id: "bp-opacity", min: 0.05, max: 1, step: 0.05, value: state.blueprint.opacity, "aria-label": "Blueprint opacity", on: { input: (e) => actions.setBlueprintOpacity(Number(e.target.value)) } }),
    el("button", { class: "btn btn-sm btn-danger", id: "bp-clear", type: "button", text: "Clear blueprint", on: { click: () => actions.clearBlueprint() } }),
  ) : null;
  const pdfCtrl = state.blueprintPdf && state.blueprintPdf.page_count > 1 ? fieldGroupEl({
    label: `PDF Page (${state.blueprintPdf.page}/${state.blueprintPdf.page_count})`, forId: "bp-pdf-page",
    control: selectEl({
      id: "bp-pdf-page", value: state.blueprintPdf.page,
      options: Array.from({ length: state.blueprintPdf.page_count }, (_, i) => ({ value: i + 1, label: `Page ${i + 1}` })),
      onChange: (e) => actions.setBlueprintPage(Number(e.target.value)),
    }),
  }) : null;
  return [
    fieldGroupEl({ label: "Sample fixture", forId: "fixture-select", control: selectEl({ id: "fixture-select", value: state.activeFixtureName, options: fixtureOpts, onChange: (e) => actions.loadFixture(e.target.value) }) }),
    el("div", { class: "row-2" },
      el("label", { class: "btn btn-sm", style: "cursor:pointer;" }, "Import JSON", el("input", { type: "file", id: "import-json-input", accept: ".json,application/json", hidden: true, on: { change: (e) => actions.importJson(e.target.files?.[0]) } })),
      el("button", { class: "btn btn-sm", type: "button", text: "Fit View", on: { click: () => actions.fitView() } })),
    drawToolControlsEl(), pdfCtrl,
    bpCtrl,
  ];
}

function compassBodyEls(actions) {
  const northDeg = Number(state.propertyInput.orientation?.north_angle_deg ?? 0);
  const declDeg = Number(state.propertyInput.orientation?.magnetic_declination_deg ?? 0);
  return el("div", { class: "compass-row" },
    compassSvgEl(northDeg, actions),
    el("div", { class: "compass-inputs" },
      el("label", { class: "field-label", for: "north-angle-input", text: "North (deg)" }),
      el("input", { type: "number", id: "north-angle-input", class: "mono", min: 0, max: 359.9, step: 0.5, value: northDeg, on: { change: (e) => actions.setNorthAngle(Number(e.target.value)) } }),
      el("label", { class: "field-label", for: "decl-angle-input", text: "Declination" }),
      el("input", { type: "number", id: "decl-angle-input", class: "mono", min: -180, max: 180, step: 0.5, value: declDeg, on: { change: (e) => actions.setDeclination(Number(e.target.value)) } }),
    ));
}

export function renderBuilder(actions) {
  const dock = document.getElementById("left-dock");
  if (!dock || !state.propertyInput) return;
  const overlays = OVERLAY_ITEMS.map(([k, lbl]) => el("label", { class: "toggle-item" },
    el("span", { text: lbl }),
    el("input", { type: "checkbox", checked: Boolean(state.overlays[k]), data: { overlay: k }, on: { change: (e) => actions.toggleOverlay(k, e.target.checked) } })));
  mount(dock,
    el("div", { class: "dock-scroll" },
      ...renderCatalogPaletteNodes(actions),
      accordionEl("plan", "Plan & Blueprint", planBodyEls(actions), actions),
      accordionEl("compass", "North & Compass", compassBodyEls(actions), actions),
      accordionEl("overlays", "Overlays", overlays, actions),
      selectedCardEl(actions)),
    renderPaletteFooter(actions));
}
