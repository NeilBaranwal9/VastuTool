// Modal dialog for deterministic multi-object Auto-Layout Packs (/api/placement/auto).

import { el, mount } from "./dom.js";
import { state } from "./state.js";

export function renderPackModal(actions) {
  const body = document.getElementById("pack-modal-body");
  if (!body) return;
  const packs = state.catalog?.packs || { ESSENTIAL_HOME: [], COMMERCIAL_IND: [] };
  const allItems = state.catalog?.items || [];
  const chosen = state.packSelectedCodes;
  const setPreset = (codes) => {
    state.packSelectedCodes = new Set(codes);
    renderPackModal(actions);
  };
  const checks = allItems.map((it) => el("label", { class: "pack-item" },
    el("input", {
      type: "checkbox", checked: chosen.has(it.code), data: { packCode: it.code },
      on: { change: (e) => { if (e.target.checked) chosen.add(it.code); else chosen.delete(it.code); } },
    }),
    el("span", { class: "mono", style: "color:var(--accent-secondary);", text: it.code }),
    el("span", { class: "pack-item-name", text: it.name })));
  mount(body,
    el("div", { class: "row-2" },
      el("button", { class: "btn btn-sm btn-accent", id: "btn-pack-home", type: "button", text: `Essential Home (${packs.ESSENTIAL_HOME.length})`, on: { click: () => setPreset(packs.ESSENTIAL_HOME) } }),
      el("button", { class: "btn btn-sm btn-accent", id: "btn-pack-com", type: "button", text: `Industrial / Office (${packs.COMMERCIAL_IND.length})`, on: { click: () => setPreset(packs.COMMERCIAL_IND) } })),
    el("div", { class: "field-label", text: `Selected objects for active preset (${state.engineConfig?.preset || "MODERN_16ZONE_DEFAULT"})` }),
    el("div", { class: "pack-grid" }, checks),
    el("div", { class: "row-2", style: "margin-top:8px;" },
      el("button", { class: "btn btn-sm", id: "btn-pack-clear", type: "button", text: "Clear Selection", on: { click: () => setPreset([]) } }),
      el("button", { class: "btn btn-primary", id: "btn-pack-apply", type: "button", text: "Auto-Place Selected Pack", on: { click: () => actions.applyPackPlacement() } })));
}
