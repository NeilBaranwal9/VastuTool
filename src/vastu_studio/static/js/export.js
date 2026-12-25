// Export actions: .vastu.json project, active floor JSON, audit JSON, and white-paper Print/PDF.

import { getSwatchMeta } from "./color_swatches.js";
import { el, mount } from "./dom.js";
import { buildProjectEnvelope } from "./floors.js";
import { state } from "./state.js";

function downloadJson(filename, obj) {
  const blob = new Blob([JSON.stringify(obj, null, 2) + "\n"], { type: "application/json" });
  const url = URL.createObjectURL(blob);
  const a = el("a", { href: url, download: filename });
  document.body.appendChild(a);
  a.click();
  a.remove();
  URL.revokeObjectURL(url);
}

function swatchCellEl(list) {
  const items = list || [];
  if (!items.length) return el("td", { text: "None" });
  const nodes = [];
  items.forEach((c, idx) => {
    const m = getSwatchMeta(c);
    if (idx > 0) nodes.push(", ");
    nodes.push(el("span", { class: "print-swatch", style: `background:${m.hex};` }), `${m.name} (${m.hex})`);
  });
  return el("td", {}, nodes);
}

function printTableEl(headers, rows) {
  return el("table", { class: "print-table" },
    el("thead", {}, el("tr", {}, headers.map((h) => el("th", { text: h })))),
    el("tbody", {}, rows));
}

export function saveProjectJson() {
  if (state.floors.length) downloadJson(`${state.activeFixtureName || "vastutool"}.vastu.json`, buildProjectEnvelope());
}

export function exportInputJson() {
  if (state.propertyInput) downloadJson(`${state.activeFixtureName || "floor"}_input.json`, state.propertyInput);
}

export function exportAuditJson() {
  if (state.report) downloadJson(`${state.activeFixtureName || "floor"}_audit_report.json`, state.report);
}

function printSummaryNodes(rep) {
  const m = rep.summary_metrics;
  const cfg = rep.active_config;
  const flLabel = state.floors[state.activeFloorIdx]?.label || "Ground Floor";
  return [
    el("div", { class: "print-header" },
      el("div", {}, el("h1", { text: "VastuTool Deterministic Audit Report" }), el("div", { text: `Project: ${state.projectName} | Floor: ${flLabel} (${state.floors.length} total) | Preset: ${cfg.preset}` })),
      el("div", { class: "mono", text: `SHA: ${rep.rules_registry_sha256.slice(0, 12)}` })),
    el("p", {}, "Balance: ", el("strong", { text: m.balance_verdict }), ` | Merit: ${m.merit_count} | Demerit: ${m.demerit_count} | Crit: ${m.severity_counts.CRITICAL} | High: ${m.severity_counts.HIGH} | Med: ${m.severity_counts.MEDIUM}`),
    el("p", { class: "mono", text: `Gridding: ${cfg.gridding_method} | Anchor: ${cfg.north_anchor_mode} | Colors: ${cfg.color_precedence_mode} | Well: ${cfg.well_authority} | Hasta: ${cfg.hasta_standard}` }),
  ];
}

function printColorRows(rep) {
  return (rep.room_color_recommendations || []).map((r) => el("tr", {},
    el("td", { text: r.room_id }), el("td", { text: `${r.zone_16} (${r.element_5})` }),
    swatchCellEl(r.allowed_colors), swatchCellEl(r.forbidden_colors),
    el("td", { text: (r.active_defects || []).join("; ") || "None" })));
}

function printRemedyRows(rep) {
  const items = rep.remedy_plan || [];
  if (!items.length) return [el("tr", {}, el("td", { colspan: 5, text: "No active remedies." }))];
  return items.map((r) => el("tr", {},
    el("td", { text: `P${r.priority}` }), el("td", { text: r.remedy_type }), el("td", { text: r.description }),
    el("td", { text: r.cross_rule_conflict_flag ? "YES" : "No" }), el("td", { text: (r.rule_citations || []).join(" ") })));
}

function printVerdictRows(rep) {
  return (rep.rule_verdicts || []).filter((v) => v.status !== "NOT_APPLICABLE").slice(0, 80).map((v) => el("tr", {},
    el("td", { text: v.rule_id }), el("td", { text: v.status }), el("td", { text: v.severity }), el("td", { text: v.effect_summary }), el("td", { text: v.citation })));
}

function printSectionRows(rep) {
  return { colorRows: printColorRows(rep), remRows: printRemedyRows(rep), verdictRows: printVerdictRows(rep) };
}

export function printConsultantReport() {
  const rep = state.report;
  if (!rep) return;
  const host = document.getElementById("print-report");
  const svgClone = document.getElementById("cad-svg")?.cloneNode(true);
  if (svgClone) svgClone.removeAttribute("id");
  const { colorRows, remRows, verdictRows } = printSectionRows(rep);
  mount(host, printSummaryNodes(rep), el("div", { class: "print-svg-wrap" }, svgClone),
    el("h2", { text: "Room Colour Recommendations" }), printTableEl(["Room", "Zone", "Allowed", "Incompatible", "Defects"], colorRows),
    el("h2", { text: "Prioritized Remedies" }), printTableEl(["Priority", "Type", "Description", "Conflict", "Citation"], remRows),
    el("h2", { text: "Cited Rule Verdicts" }), printTableEl(["Rule", "Status", "Severity", "Summary", "Citation"], verdictRows));
  window.print();
}
