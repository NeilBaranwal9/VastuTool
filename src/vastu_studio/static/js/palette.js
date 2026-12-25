// Left-dock CAD palette: Draw Tools, Wall Thickness, PNG Export, Heatmap Bar, 45-object RES/COM grids.

import { catalogIconEl, toolIconEl } from "./cad_icons.js";
import { WALL_THICKNESS } from "./cad_walls.js";
import { el } from "./dom.js";
import { canRedo, canUndo } from "./history.js";
import { state } from "./state.js";

const DRAW_TOOLS = [
  ["wall", "Wall", "wall"],
  ["select", "Select", "select"],
  ["label", "Label", "label"],
  ["opening", "Door", "door"],
  ["window", "Window", "window"],
];

function drawToolsSection(actions) {
  const btns = DRAW_TOOLS.map(([id, lbl, icon]) => el("button", {
    class: state.tool === id ? "tool-tile active" : "tool-tile",
    type: "button",
    "aria-pressed": String(state.tool === id),
    data: { drawTool: id },
    title: `${lbl} tool`,
    on: { click: () => actions.setTool(id) },
  }, toolIconEl(icon, 15), el("span", { text: lbl })));
  return el("div", { class: "cad-section" },
    el("div", { class: "cad-section-title", text: "Draw Tools" }),
    el("div", { class: "draw-tool-grid" }, btns));
}

function thicknessSection(actions) {
  const segs = Object.entries(WALL_THICKNESS).map(([key, spec]) => el("button", {
    class: state.wallThickness === key ? "seg-btn active" : "seg-btn",
    type: "button",
    "aria-pressed": String(state.wallThickness === key),
    data: { wallThick: key },
    title: `${spec.label} (${spec.m} m / ${spec.px}px)`,
    on: { click: () => actions.setWallThickness(key) },
    text: spec.label,
  }));
  return el("div", { class: "cad-section" },
    el("div", { class: "cad-section-title" },
      el("span", { text: "Wall Thickness" }),
      el("span", { class: "mono", style: "color:var(--text-muted);text-transform:none;", text: `${WALL_THICKNESS[state.wallThickness]?.m || 0.15} m` })),
    el("div", { class: "seg-4" }, segs));
}

function ioSection(actions) {
  return el("div", { class: "cad-section" },
    el("div", { class: "cad-section-title", text: "Import & Export" }),
    el("div", { class: "row-2" },
      el("label", { class: "btn btn-sm", style: "cursor:pointer;", title: "Import PNG, JPG, WebP, or PDF blueprint" },
        "Image / PDF",
        el("input", { type: "file", id: "blueprint-input", accept: ".png,.jpg,.jpeg,.webp,.pdf,image/png,image/jpeg,image/webp,application/pdf", hidden: true, on: { change: (e) => actions.uploadBlueprint(e.target.files?.[0]) } })),
      el("button", { class: "btn btn-sm btn-accent", id: "btn-export-png", type: "button", title: "Export 2.5x HiDPI PNG offline", on: { click: () => actions.exportPng() } },
        toolIconEl("png", 13), el("span", { text: "Export PNG" }))));
}

function placementBarEl(actions) {
  const code = state.selectedCatalogCode;
  const rec = state.placementRecommendation;
  const best = rec?.recommended_placement;
  const header = code && best
    ? el("div", { class: "placement-meta" },
      el("span", { class: "mono", style: "color:var(--accent-secondary);", text: `${code} · Best ${best.zone_16}` }),
      el("span", { class: "badge badge-ideal", text: best.tier }))
    : el("div", { class: "placement-hint", text: "Pick an object for live zone heatmap, then click plan or auto-place." });
  const hint = code && best
    ? el("div", { class: "placement-hint", text: `${(best.citations || []).join(" ")} · ${rec.item?.grounding_tier === "DIRECT_CORPUS_RULE" ? "Direct rule" : "Element-derived"}` })
    : null;
  const autoBtn = el("button", {
    class: "btn btn-sm btn-primary", id: "btn-auto-place-best", type: "button",
    disabled: !code, title: "Place selected object at best deterministic spot (A)",
    on: { click: () => actions.autoPlaceSelected() },
  }, toolIconEl("spark", 12), el("span", { text: "Auto-Place Best Spot" }));
  const packBtn = el("button", {
    class: "btn btn-sm", id: "btn-open-pack", type: "button",
    title: "Deterministically auto-place an object pack",
    on: { click: () => actions.openPackModal() },
  }, toolIconEl("pack", 12), el("span", { text: "Auto-Layout Pack" }));
  const clrBtn = code ? el("button", { class: "btn btn-sm btn-ghost", id: "btn-clear-placement", type: "button", text: "Clear Heatmap", on: { click: () => actions.clearCatalogMode() } }) : null;
  return el("div", { class: "placement-bar", id: "placement-bar" }, header, hint, el("div", { class: "placement-actions-stack" }, autoBtn, packBtn), clrBtn);
}

function catalogTileEl(item, actions) {
  const active = state.tool === "catalog" && state.selectedCatalogCode === item.code;
  return el("button", {
    class: active ? "cat-tile active" : "cat-tile",
    type: "button",
    "aria-pressed": String(active),
    data: { catCode: item.code, catGroup: item.category },
    title: `${item.code} — ${item.name} (${item.element_affinity})`,
    on: { click: () => actions.selectCatalogItem(item.code) },
  }, catalogIconEl(item.code, 18), el("span", { class: "cat-code", text: item.code }));
}

function filterItems(items, query) {
  const q = String(query || "").trim().toLowerCase();
  if (!q) return items;
  return items.filter((it) => `${it.code} ${it.name} ${it.element_affinity} ${it.category}`.toLowerCase().includes(q));
}

function catalogGroupAccordion(key, label, items, actions) {
  const open = Boolean(state.accordions[key]);
  const head = el("button", {
    class: "accordion-head cat-acc-head", type: "button", "aria-expanded": String(open), data: { accBtn: key },
    on: { click: () => { state.accordions[key] = !state.accordions[key]; actions.rerenderLeft(); } },
  }, el("span", { text: `${label} (${items.length})` }), el("span", { class: "accordion-chevron", "aria-hidden": "true", text: "▾" }));
  const grid = el("div", { class: "cat-grid", data: { catGrid: key } }, items.map((it) => catalogTileEl(it, actions)));
  return el("div", { class: open ? "accordion" : "accordion collapsed" }, head, el("div", { class: "accordion-body cat-acc-body" }, grid));
}

export function renderCatalogPaletteNodes(actions) {
  const search = el("input", {
    type: "text", id: "catalog-search", placeholder: "Filter objects (stove, safe, solar...)",
    value: state.catalogQuery || "", "aria-label": "Filter CAD object catalog",
    on: { input: (e) => { state.catalogQuery = e.target.value; actions.updateCatalogFilter(); } },
  });
  const resItems = filterItems(state.catalog?.groups?.RES || [], state.catalogQuery);
  const comItems = filterItems(state.catalog?.groups?.COM || [], state.catalogQuery);
  const statusToast = state.placementToast
    ? el("div", { class: "status-banner placement-toast", id: "placement-toast", text: state.placementToast })
    : null;
  return [
    drawToolsSection(actions),
    thicknessSection(actions),
    ioSection(actions),
    el("div", { class: "cad-section" },
      el("div", { class: "cad-section-title", text: "Placement Catalog (45)" }),
      placementBarEl(actions),
      statusToast,
      search),
    el("div", { id: "catalog-groups-wrap" },
      catalogGroupAccordion("catRes", "RES · Residential", resItems, actions),
      catalogGroupAccordion("catCom", "COM · Commercial / Ind.", comItems, actions)),
  ];
}

export function renderPaletteFooter(actions) {
  const hasSel = Boolean(state.selected);
  return el("div", { class: "dock-footer" },
    el("button", { class: "btn btn-sm", id: "dock-undo", type: "button", disabled: !canUndo(), title: "Undo (Ctrl+Z)", on: { click: () => actions.undo() } },
      toolIconEl("undo", 13), el("span", { text: "Undo" })),
    el("button", { class: "btn btn-sm", id: "dock-redo", type: "button", disabled: !canRedo(), title: "Redo (Ctrl+Y)", on: { click: () => actions.redo() } },
      toolIconEl("redo", 13), el("span", { text: "Redo" })),
    el("button", { class: "btn btn-sm btn-danger", id: "dock-delete", type: "button", disabled: !hasSel, title: "Delete selected (Delete)", on: { click: () => actions.deleteSelected() } },
      toolIconEl("del", 13), el("span", { text: "Delete" })));
}
