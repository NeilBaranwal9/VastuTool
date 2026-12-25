// Export actions: .vastu.json project, active floor JSON, audit JSON, and white-paper Print/PDF.

import { getSwatchMeta } from "./color_swatches.js";
import { escapeHtml, replaceHtml } from "./dom.js";
import { buildProjectEnvelope } from "./floors.js";
import { state } from "./state.js";

function downloadJson(filename, obj) {
  const blob = new Blob([JSON.stringify(obj, null, 2) + "\n"], { type: "application/json" });
  const url = URL.createObjectURL(blob);
  const a = document.createElement("a");
  a.href = url;
  a.download = filename;
  document.body.appendChild(a);
  a.click();
  a.remove();
  URL.revokeObjectURL(url);
}

function fmtSwatches(list) {
  return (list || []).map((c) => {
    const m = getSwatchMeta(c);
    return `<span class="print-swatch" style="background:${m.hex};"></span>${escapeHtml(m.name)} (${escapeHtml(m.hex)})`;
  }).join(", ") || "None";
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

export function printConsultantReport() {
  const rep = state.report;
  if (!rep) return;
  const host = document.getElementById("print-report");
  const svgClone = document.getElementById("cad-svg")?.cloneNode(true);
  if (svgClone) svgClone.removeAttribute("id");
  const m = rep.summary_metrics;
  const cfg = rep.active_config;
  const flLabel = state.floors[state.activeFloorIdx]?.label || "Ground Floor";

  const colorRows = (rep.room_color_recommendations || []).map((r) => `
    <tr><td>${escapeHtml(r.room_id)}</td><td>${escapeHtml(r.zone_16)} (${escapeHtml(r.element_5)})</td><td>${fmtSwatches(r.allowed_colors)}</td><td>${fmtSwatches(r.forbidden_colors)}</td><td>${escapeHtml((r.active_defects || []).join("; ") || "None")}</td></tr>`).join("");
  const remRows = (rep.remedy_plan || []).map((r) => `
    <tr><td>P${r.priority}</td><td>${escapeHtml(r.remedy_type)}</td><td>${escapeHtml(r.description)}</td><td>${r.cross_rule_conflict_flag ? "YES" : "No"}</td><td>${escapeHtml((r.rule_citations || []).join(" "))}</td></tr>`).join("");
  const verdictRows = (rep.rule_verdicts || []).filter((v) => v.status !== "NOT_APPLICABLE").slice(0, 80).map((v) => `
    <tr><td>${escapeHtml(v.rule_id)}</td><td>${escapeHtml(v.status)}</td><td>${escapeHtml(v.severity)}</td><td>${escapeHtml(v.effect_summary)}</td><td>${escapeHtml(v.citation)}</td></tr>`).join("");

  replaceHtml(host, `
    <div class="print-header">
      <div><h1>VastuTool Deterministic Audit Report</h1><div>Project: ${escapeHtml(state.projectName)} | Floor: ${escapeHtml(flLabel)} (${state.floors.length} total) | Preset: ${escapeHtml(cfg.preset)}</div></div>
      <div class="mono">SHA: ${escapeHtml(rep.rules_registry_sha256.slice(0, 12))}</div>
    </div>
    <p>Balance: <strong>${escapeHtml(m.balance_verdict)}</strong> | Merit: ${m.merit_count} | Demerit: ${m.demerit_count} | Crit: ${m.severity_counts.CRITICAL} | High: ${m.severity_counts.HIGH} | Med: ${m.severity_counts.MEDIUM}</p>
    <p class="mono">Gridding: ${escapeHtml(cfg.gridding_method)} | Anchor: ${escapeHtml(cfg.north_anchor_mode)} | Colors: ${escapeHtml(cfg.color_precedence_mode)} | Well: ${escapeHtml(cfg.well_authority)} | Hasta: ${escapeHtml(cfg.hasta_standard)}</p>
    <div class="print-svg-wrap" id="print-svg-slot"></div>
    <h2>Room Colour Recommendations</h2>
    <table class="print-table"><thead><tr><th>Room</th><th>Zone</th><th>Allowed</th><th>Incompatible</th><th>Defects</th></tr></thead><tbody>${colorRows}</tbody></table>
    <h2>Prioritized Remedies</h2>
    <table class="print-table"><thead><tr><th>Priority</th><th>Type</th><th>Description</th><th>Conflict</th><th>Citation</th></tr></thead><tbody>${remRows || `<tr><td colspan="5">No active remedies.</td></tr>`}</tbody></table>
    <h2>Cited Rule Verdicts</h2>
    <table class="print-table"><thead><tr><th>Rule</th><th>Status</th><th>Severity</th><th>Summary</th><th>Citation</th></tr></thead><tbody>${verdictRows}</tbody></table>
  `);
  if (svgClone) host.querySelector("#print-svg-slot").appendChild(svgClone);
  window.print();
}
