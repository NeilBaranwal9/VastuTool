// Multi-Tradition Compare Workbench (/api/compare, CONFLICT-001..031).

import { el, mount } from "./dom.js";
import { state } from "./state.js";
import { badgeEl, dataTableEl, statusBannerEl } from "./ui_kit.js";

function fmtMap(m) {
  return Object.entries(m || {}).map(([k, v]) => `${k}: ${v}`).join("\n");
}

function severitySummaryCard(res, presets) {
  const rows = presets.map((p) => {
    const s = res.per_preset_summary[p];
    const sc = s.summary_metrics.severity_counts;
    return el("tr", {},
      el("td", { class: "mono", text: p }),
      el("td", { class: "mono", style: "font-size:11px;color:var(--text-secondary);", text: s.tradition_profile }),
      el("td", { class: "mono", text: String(s.verdict_count) }),
      el("td", { class: "mono", style: "color:var(--verdict-critical);", text: String(sc.CRITICAL) }),
      el("td", { class: "mono", style: "color:var(--verdict-high);", text: String(sc.HIGH) }),
      el("td", { class: "mono", style: "color:var(--verdict-medium);", text: String(sc.MEDIUM) }),
      el("td", { class: "mono", style: "color:var(--verdict-ideal);", text: String(s.summary_metrics.merit_count) }),
      el("td", { class: "mono", text: String(s.summary_metrics.demerit_count) }));
  });
  return el("div", { class: "card" },
    el("div", { class: "field-label" }, el("h3", { class: "card-title", text: "Preset Severity Matrix" }), el("span", { class: "mono", style: "color:var(--accent-secondary);", text: `${res.elapsed_ms ?? 0} ms` })),
    dataTableEl(["Preset", "Profile", "Rules", "Crit", "High", "Med", "Merit", "Demerit"], rows));
}

function divergentRow(d) {
  const isCross = d.kind === "CROSS_BOOK_CONFLICT";
  const idTag = d.conflict_id || (d.conflicts_with || []).join(", ") || d.rule_id;
  const summary = isCross ? d.description : `${d.rule_id} (${d.citation})`;
  const states = isCross ? `A: ${fmtMap(d.statuses_a)}\nB: ${fmtMap(d.statuses_b)}` : fmtMap(d.statuses_by_preset);
  return el("tr", {},
    el("td", {}, badgeEl(idTag, isCross ? "badge-champagne" : "badge-neutral")),
    el("td", { text: d.domain }),
    el("td", { text: summary }),
    el("td", { class: "mono", style: "font-size:11px;white-space:pre-line;", text: states }));
}

function divergentCard(res) {
  const items = res.divergent_verdicts || [];
  const rows = items.length ? items.slice(0, 60).map(divergentRow) : [el("tr", {}, el("td", { colspan: 4, text: "All evaluated rules agreed across selected presets." }))];
  return el("div", { class: "card" },
    el("div", { class: "field-label" }, el("h3", { class: "card-title", text: "Divergent Verdicts & Cross-Book Conflicts" }), badgeEl(`${items.length} items`, "badge-champagne")),
    dataTableEl(["Conflict / ID", "Domain", "Description", "Statuses"], rows));
}

function colorCellEl(entry) {
  if (!entry) return el("td", { class: "mono", style: "color:var(--text-secondary);", text: "n/a" });
  return el("td", { class: "mono", style: "font-size:11px;" },
    `+${(entry.allowed_colors || []).join(", ")}`, el("br"),
    el("span", { style: "color:var(--verdict-critical);", text: `-${(entry.forbidden_colors || []).join(", ")}` }));
}

function bottomSplitCards(res, presets) {
  const colorRows = (res.room_color_comparison || []).map((rc) => el("tr", {},
    el("td", { class: "mono", text: rc.room_id }),
    el("td", {}, badgeEl(rc.differs_across_presets ? "Differs" : "Agrees", rc.differs_across_presets ? "badge-medium" : "badge-ideal")),
    presets.map((p) => colorCellEl(rc.by_preset[p]))));
  const colorHeaders = ["Room", "Status", ...presets.map((p) => el("th", { class: "mono", style: "font-size:10px;", text: p }))];
  const remRows = presets.map((p) => {
    const r = res.remedy_comparison?.by_preset?.[p] || {};
    return el("tr", {},
      el("td", { class: "mono", text: p }), el("td", { class: "mono", text: r.remedy_mode || "" }),
      el("td", { class: "mono", text: String(r.zero_demolition_count ?? 0) }),
      el("td", { class: "mono", text: String(r.structural_count ?? 0) }),
      el("td", { class: "mono", text: String(r.total ?? 0) }));
  });
  return el("div", { class: "two-col-split" },
    el("div", { class: "card" }, el("h3", { class: "card-title", text: "Room Colour Matrix" }), dataTableEl(colorHeaders, colorRows)),
    el("div", { class: "card" }, el("h3", { class: "card-title", text: "Remedy Strategy Diff" }), dataTableEl(["Preset", "Mode", "ZD", "Struct", "Total"], remRows)));
}

function toggleComparePreset(preset, input) {
  if (input.checked && !state.comparePresets.includes(preset) && state.comparePresets.length < 5) {
    state.comparePresets.push(preset);
  } else if (!input.checked) {
    state.comparePresets = state.comparePresets.filter((x) => x !== preset);
  } else {
    input.checked = false;
  }
}

export function renderCompare(actions) {
  const root = document.getElementById("compare-root");
  if (!root) return;
  const checks = Object.keys(state.presets).sort().map((p) => el("label", { class: "preset-check" },
    el("input", { type: "checkbox", checked: state.comparePresets.includes(p), data: { cmpPreset: p }, on: { change: (e) => toggleComparePreset(p, e.target) } }),
    el("span", { text: p })));
  const res = state.compareResult;
  const presets = res?.presets_compared || [];
  const floorLbl = state.floors[state.activeFloorIdx]?.label || "Ground";
  mount(root,
    el("div", { class: "page-header" },
      el("div", {}, el("h1", { class: "page-title", text: "Multi-Tradition Compare" }), el("p", { class: "page-desc", text: `Compare active floor (${floorLbl}) across schools to inspect CONFLICT-001..031 divergences.` })),
      el("button", { class: "btn btn-primary", id: "btn-run-compare", type: "button", text: "Run comparison", on: { click: () => actions.runCompare() } })),
    el("div", { class: "card" }, el("div", { class: "field-label", text: "Select presets (2 to 5)" }), el("div", { style: "display:flex;flex-wrap:wrap;gap:8px;" }, checks)),
    res ? [severitySummaryCard(res, presets), divergentCard(res), bottomSplitCards(res, presets)] : statusBannerEl("Select 2 to 5 presets and run comparison to evaluate the active floor across traditions."));
}
