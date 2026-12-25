// Right Inspector: 4-chip KPI ribbon + 5 tabs (Explain, Verdicts, Colors, Zones, Remedies).

import { classifyRoomSwatches, getSwatchMeta } from "./color_swatches.js";
import { escapeHtml, replaceHtml } from "./dom.js";
import { bindExplainEvents, renderExplainTab } from "./explainer.js";
import { severityBadgeClass, state, statusBadgeClass, verdictRailClass } from "./state.js";

function renderKpiStrip() {
  const rep = state.report;
  if (!rep) return "";
  const m = rep.summary_metrics;
  const sc = m.severity_counts;
  const totalRules = state.health?.rules_count ?? rep.rule_verdicts.length;
  const scoreTxt = m.weighted_score !== null && m.weighted_score !== undefined ? `${m.weighted_score}` : m.balance_verdict.replaceAll("_", " ");
  return `
    <div class="kpi-strip">
      <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;">
        <span class="badge badge-champagne">${escapeHtml(rep.active_config.preset)}</span>
        <span class="mono" style="font-size:11px;color:var(--text-secondary);">${state.elapsedMs.toFixed(1)} ms | ${totalRules} rules</span>
      </div>
      <div class="kpi-4">
        <div class="kpi-chip"><div class="kpi-chip-val" style="color:var(--verdict-critical);">${sc.CRITICAL + sc.HIGH}</div><div class="kpi-chip-lbl">Crit/High</div></div>
        <div class="kpi-chip"><div class="kpi-chip-val" style="color:var(--verdict-medium);">${sc.MEDIUM}</div><div class="kpi-chip-lbl">Medium</div></div>
        <div class="kpi-chip"><div class="kpi-chip-val" style="color:var(--verdict-ideal);">${m.merit_count}</div><div class="kpi-chip-lbl">Ideal</div></div>
        <div class="kpi-chip"><div class="kpi-chip-val" style="color:var(--text-primary);">${m.demerit_count}</div><div class="kpi-chip-lbl">Defects</div></div>
      </div>
      <div class="mono" style="font-size:10px;color:var(--text-secondary);display:flex;justify-content:space-between;">
        <span>${escapeHtml(scoreTxt)}</span>
        <span>${escapeHtml(rep.active_config.tradition_profile.split(":")[0])}</span>
      </div>
    </div>`;
}

function renderVerdictCard(v) {
  const exp = state.expandedRules.has(v.rule_id);
  const rail = verdictRailClass(v.status, v.severity);
  const modeTag = v.evaluation_mode === "ADVISORY_NEEDS_QUANTIFICATION"
    ? `<span class="badge badge-info">Advisory</span>`
    : v.evaluation_mode === "USER_ASSERTED_QUALITATIVE" ? `<span class="badge badge-champagne">Asserted</span>` : "";
  const conflicts = (v.conflicts_with || []).map((c) => `<span class="badge badge-medium">${escapeHtml(c)}</span>`).join(" ");
  return `
    <div class="item-card verdict-card ${rail}" data-rule="${escapeHtml(v.rule_id)}">
      <div class="item-head" data-toggle-rule="${escapeHtml(v.rule_id)}" role="button" tabindex="0" aria-expanded="${exp}">
        <div style="min-width:0;">
          <div class="mono" style="font-size:10px;color:var(--text-secondary);">${escapeHtml(v.rule_id)} | ${escapeHtml(v.citation)}</div>
          <div class="item-summary">${escapeHtml(v.effect_summary)}</div>
        </div>
        <div style="display:flex;flex-direction:column;align-items:flex-end;gap:4px;flex-shrink:0;">
          <span class="badge ${statusBadgeClass(v.status)}">${escapeHtml(v.status)}</span>
          <span class="badge ${severityBadgeClass(v.severity)}">${escapeHtml(v.severity)}</span>
        </div>
      </div>
      <div style="display:flex;justify-content:space-between;align-items:center;gap:6px;">
        <div style="display:flex;flex-wrap:wrap;gap:4px;">${modeTag}${conflicts}</div>
        <button class="btn btn-sm btn-ghost" style="height:24px;padding:0 6px;color:var(--accent-primary);" data-explain-rule="${escapeHtml(v.rule_id)}" type="button">Explain</button>
      </div>
      ${exp ? `<div class="item-detail"><div class="quote-box">${escapeHtml(v.verbatim_quote)}</div><pre class="code-pre">${escapeHtml(JSON.stringify(v.computed_evidence, null, 2))}</pre></div>` : ""}
    </div>`;
}

function renderVerdicts() {
  const f = state.verdictFilter;
  const filtered = (state.report?.rule_verdicts || []).filter((v) => {
    if (f.status !== "ALL" && v.status !== f.status) return false;
    if (f.severity !== "ALL" && v.severity !== f.severity) return false;
    if (f.book !== "ALL" && !v.rule_id.startsWith(`RULE-${f.book}-`)) return false;
    if (f.search && !`${v.rule_id} ${v.effect_summary} ${v.citation} ${v.verbatim_quote}`.toLowerCase().includes(f.search.toLowerCase())) return false;
    return true;
  });
  const cards = filtered.slice(0, 120).map(renderVerdictCard).join("");
  return `
    <div class="row-3">
      <select id="vf-status" aria-label="Filter by status"><option value="ALL">Status: All</option>${["DEFECT", "IDEAL", "ACCEPTABLE", "CONDITIONAL", "FORMULA", "REMEDY", "NOT_APPLICABLE"].map((s) => `<option value="${s}" ${f.status === s ? "selected" : ""}>${s}</option>`).join("")}</select>
      <select id="vf-sev" aria-label="Filter by severity"><option value="ALL">Sev: All</option>${["CRITICAL", "HIGH", "MEDIUM", "LOW", "INFO"].map((s) => `<option value="${s}" ${f.severity === s ? "selected" : ""}>${s}</option>`).join("")}</select>
      <select id="vf-book" aria-label="Filter by book"><option value="ALL">Book: All</option>${["BK01", "BK02", "BK03", "BK04", "BK05", "BK06"].map((b) => `<option value="${b}" ${f.book === b ? "selected" : ""}>${b}</option>`).join("")}</select>
    </div>
    <input type="text" id="vf-search" aria-label="Search verdicts" placeholder="Search rules or citations" value="${escapeHtml(f.search)}">
    <div class="mono" style="font-size:10px;color:var(--text-secondary);">Showing ${Math.min(filtered.length, 120)} of ${filtered.length} verdicts</div>
    ${cards || `<div class="status-banner">No verdicts match these filters.</div>`}`;
}

function renderSwatchTile(roomId, sw, stateKey, clickable, currentSet) {
  const isCurrent = currentSet.has(sw.code);
  const metaHtml = `<span class="swatch-box" style="background:${sw.hex};" aria-hidden="true"></span><span class="swatch-meta"><span class="swatch-name">${escapeHtml(sw.name)}${isCurrent ? " *" : ""}</span><span class="swatch-hex">${escapeHtml(sw.hex)}</span></span>`;
  if (!clickable) {
    return `<div class="swatch-tile state-${stateKey}" data-swatch-state="${stateKey}" data-swatch-hex="${escapeHtml(sw.hex)}" title="${escapeHtml(sw.code)} — Incompatible">${metaHtml}</div>`;
  }
  return `<button class="swatch-tile state-${stateKey}" type="button" data-swatch-state="${stateKey}" data-swatch-hex="${escapeHtml(sw.hex)}" data-whatif-room="${escapeHtml(roomId)}" data-whatif-color="${escapeHtml(sw.code)}" title="Preview ${escapeHtml(sw.name)} (${escapeHtml(sw.hex)})">${metaHtml}</button>`;
}

function renderColorCard(r) {
  const room = (state.propertyInput?.rooms || []).find((x) => x.id === r.room_id) || {};
  const currentCodes = (room.wall_colors || []).map((c) => String(c).toUpperCase());
  const currentSet = new Set(currentCodes);
  const currLabel = currentCodes.map((c) => {
    const m = getSwatchMeta(c);
    return `<span class="swatch-current-dot" style="background:${m.hex};"></span> ${escapeHtml(m.name)} <span class="mono">${escapeHtml(m.hex)}</span>`;
  }).join(", ") || "Unset";
  const groups = classifyRoomSwatches(r);
  const defs = (r.active_defects || []).map((d) => `<div style="font-size:11px;color:var(--verdict-critical);">${escapeHtml(d)}</div>`).join("");
  const recTiles = groups.recommended.map((s) => renderSwatchTile(r.room_id, s, "recommended", true, currentSet)).join("");
  const altTiles = groups.alternative.map((s) => renderSwatchTile(r.room_id, s, "alternative", true, currentSet)).join("");
  const incTiles = groups.incompatible.map((s) => renderSwatchTile(r.room_id, s, "incompatible", false, currentSet)).join("");
  return `
    <div class="item-card" data-color-room="${escapeHtml(r.room_id)}">
      <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;">
        <span style="font-weight:500;">${escapeHtml(room.name || r.room_id)}</span>
        <div style="display:flex;gap:4px;align-items:center;">
          <span class="badge badge-champagne">${escapeHtml(r.zone_16)} | ${escapeHtml(r.element_5)}</span>
          <button class="btn btn-sm btn-ghost" style="height:24px;padding:0 6px;color:var(--accent-primary);" data-explain-room="${escapeHtml(r.room_id)}" type="button">Explain</button>
        </div>
      </div>
      <div style="font-size:11px;color:var(--text-secondary);">Current: ${currLabel}</div>
      ${defs}
      <div class="swatch-group-label"><span>Recommended</span><span class="badge badge-ideal">Ideal</span></div>
      <div class="swatch-grid">${recTiles || `<span style="font-size:11px;color:var(--text-secondary);">None listed</span>`}</div>
      ${altTiles ? `<div class="swatch-group-label"><span>Alternative</span><span class="badge badge-champagne">Neutral / Secondary</span></div><div class="swatch-grid">${altTiles}</div>` : ""}
      ${incTiles ? `<div class="swatch-group-label"><span>Incompatible</span><span class="badge badge-critical">Clash</span></div><div class="swatch-grid">${incTiles}</div>` : ""}
    </div>`;
}

function renderColors() {
  const recs = state.report?.room_color_recommendations || [];
  const banner = state.whatIfPreview ? `
    <div class="whatif-banner" id="whatif-delta-banner">
      <div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:6px;">
        <span class="mono" style="font-size:11px;color:var(--accent-primary);">${escapeHtml(state.whatIfPreview.roomId)} → ${escapeHtml(getSwatchMeta(state.whatIfPreview.value).name)} (${escapeHtml(getSwatchMeta(state.whatIfPreview.value).hex)})</span>
        <span class="badge ${state.whatIfPreview.delta.introduced_defects.length ? "badge-critical" : "badge-ideal"}">Resolved: ${state.whatIfPreview.delta.resolved_defects.length} | Introduced: ${state.whatIfPreview.delta.introduced_defects.length}</span>
      </div>
      <div class="row-2">
        <button class="btn btn-sm btn-primary" id="btn-apply-whatif" type="button">Apply</button>
        <button class="btn btn-sm" id="btn-revert-whatif" type="button">Revert</button>
      </div>
    </div>` : "";
  return `${banner}${recs.map(renderColorCard).join("") || `<div class="status-banner">No rooms present on this floor.</div>`}`;
}

function renderZones() {
  const gs = state.report?.geometry_summary;
  if (!gs) return "";
  const shares = gs.zone_area_shares_pct || {};
  const flags = gs.zone_balance_flags || {};
  const maxVal = Math.max(12.5, ...Object.values(shares));
  const refPct = (6.25 / maxVal) * 100;
  const rows = Object.keys(shares).map((z) => {
    const val = Number(shares[z] || 0);
    const fl = flags[z] || "BALANCED";
    const fillCls = fl === "CUT" ? "cut" : fl === "EXTENSION" ? "ext" : "";
    const badgeCls = fl === "CUT" ? "badge-critical" : fl === "EXTENSION" ? "badge-medium" : "badge-ideal";
    return `<div class="bar-row" data-explain-zone="${escapeHtml(z)}" role="button" tabindex="0" title="Explain ${escapeHtml(z)}"><span class="mono">${escapeHtml(z)}</span><div class="bar-track"><div class="bar-fill ${fillCls}" style="width:${Math.min(100, (val / maxVal) * 100).toFixed(2)}%;"></div><div class="bar-ref" style="left:${refPct.toFixed(2)}%;"></div></div><span class="mono" style="text-align:right;">${val.toFixed(2)}%</span><span class="badge ${badgeCls}" style="justify-content:center;">${fl === "EXTENSION" ? "EXTENDED" : fl}</span></div>`;
  }).join("");
  return `<div class="mono" style="font-size:11px;color:var(--text-secondary);">Prakriti: ${escapeHtml(gs.building_prakriti || "")} | Ref: 6.25%</div><div class="bar-list">${rows}</div>`;
}

function renderRemedies() {
  const plan = state.report?.remedy_plan || [];
  if (!plan.length) return `<div class="status-banner">No remedies active for the current remedy mode and defects.</div>`;
  return plan.map((r) => `
    <div class="item-card verdict-card ${r.cross_rule_conflict_flag ? "rail-critical" : "rail-info"}">
      <div style="display:flex;justify-content:space-between;align-items:center;gap:6px;">
        <span class="mono" style="font-size:11px;color:var(--text-secondary);">P${r.priority} | ${escapeHtml(r.remedy_type)}</span>
        ${r.cross_rule_conflict_flag ? `<span class="badge badge-critical">Conflict</span>` : `<span class="badge badge-champagne">${escapeHtml((r.rule_citations || []).join(" "))}</span>`}
      </div>
      <div style="font-size:12px;">${escapeHtml(r.description)}</div>
      ${r.target_id ? `<div class="mono" style="font-size:10px;color:var(--text-secondary);">Target: ${escapeHtml(r.target_id)}</div>` : ""}
    </div>`).join("");
}

export function renderInspector(actions) {
  const dock = document.getElementById("right-dock");
  if (!dock) return;
  const tab = state.inspectorTab;
  const body = tab === "explain" ? renderExplainTab() : tab === "verdicts" ? renderVerdicts() : tab === "colors" ? renderColors() : tab === "zones" ? renderZones() : renderRemedies();
  const err = state.lastError ? `<div class="status-banner error">${escapeHtml(state.lastError)}</div>` : "";
  const tabs = [["explain", "Explain"], ["verdicts", "Verdicts"], ["colors", "Colors"], ["zones", "Zones"], ["remedies", "Remedies"]]
    .map(([id, lbl]) => `<button class="sub-tab ${tab === id ? "active" : ""}" role="tab" aria-selected="${tab === id}" data-itab="${id}" type="button">${lbl}</button>`).join("");

  replaceHtml(dock, `${renderKpiStrip()}<div class="sub-tabs" role="tablist" aria-label="Inspector sections">${tabs}</div><div class="inspector-body">${err}${body}</div>`);
  dock.querySelectorAll("[data-itab]").forEach((b) => { b.onclick = () => actions.setInspectorTab(b.dataset.itab); });
  if (tab === "explain") bindExplainEvents(dock, actions);
  dock.querySelector("#vf-status")?.addEventListener("change", (e) => actions.setVerdictFilter("status", e.target.value));
  dock.querySelector("#vf-sev")?.addEventListener("change", (e) => actions.setVerdictFilter("severity", e.target.value));
  dock.querySelector("#vf-book")?.addEventListener("change", (e) => actions.setVerdictFilter("book", e.target.value));
  dock.querySelector("#vf-search")?.addEventListener("input", (e) => actions.setVerdictFilter("search", e.target.value));
  dock.querySelectorAll("[data-toggle-rule]").forEach((h) => { h.onclick = () => actions.toggleRuleExpand(h.dataset.toggleRule); h.onkeydown = (e) => { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); actions.toggleRuleExpand(h.dataset.toggleRule); } }; });
  dock.querySelectorAll("[data-explain-rule]").forEach((b) => { b.onclick = () => actions.explainFocus("rule", b.dataset.explainRule); });
  dock.querySelectorAll("[data-explain-room]").forEach((b) => { b.onclick = () => actions.explainFocus("room", b.dataset.explainRoom); });
  dock.querySelectorAll("[data-explain-zone]").forEach((r) => { r.onclick = () => actions.explainFocus("zone", r.dataset.explainZone); });
  dock.querySelectorAll("[data-whatif-color]").forEach((b) => { b.onclick = () => actions.previewColorWhatIf(b.dataset.whatifRoom, b.dataset.whatifColor); });
  dock.querySelector("#btn-apply-whatif")?.addEventListener("click", () => actions.applyWhatIfPreview());
  dock.querySelector("#btn-revert-whatif")?.addEventListener("click", () => actions.revertWhatIfPreview());
}
