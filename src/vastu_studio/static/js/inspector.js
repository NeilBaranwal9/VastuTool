// Right Inspector: 4-chip KPI bar + 5 tabs (Explain, Verdicts, Colors, Zones, Remedies).

import { bindExplainEvents, renderExplainTab } from "./explainer.js";
import { COLOR_SWATCHES, escapeHtml, severityBadgeClass, state, statusBadgeClass } from "./state.js";

function renderKpiStrip() {
  const rep = state.report;
  if (!rep) return "";
  const m = rep.summary_metrics;
  const sc = m.severity_counts;
  const scoreTxt = m.weighted_score !== null && m.weighted_score !== undefined ? `${m.weighted_score}` : m.balance_verdict.replaceAll("_", " ");
  const totalRules = state.health?.rules_count ?? rep.rule_verdicts.length;
  return `
    <div class="kpi-strip">
      <div style="display:flex;justify-content:space-between;align-items:center;gap:6px;">
        <span class="badge badge-accent">${escapeHtml(rep.active_config.preset)}</span>
        <span class="mono" style="font-size:11px;color:var(--text-muted);">${state.elapsedMs.toFixed(1)} ms · RULES: ${totalRules}</span>
      </div>
      <div class="kpi-4">
        <div class="kpi-chip"><div class="kpi-chip-val" style="color:var(--err-text);">${sc.CRITICAL + sc.HIGH}</div><div class="kpi-chip-lbl">Crit/High</div></div>
        <div class="kpi-chip"><div class="kpi-chip-val" style="color:var(--warn-text);">${sc.MEDIUM}</div><div class="kpi-chip-lbl">Medium</div></div>
        <div class="kpi-chip"><div class="kpi-chip-val" style="color:var(--ok-text);">${m.merit_count}</div><div class="kpi-chip-lbl">Ideal</div></div>
        <div class="kpi-chip"><div class="kpi-chip-val" style="color:var(--text-primary);">${m.demerit_count}</div><div class="kpi-chip-lbl">Defects</div></div>
      </div>
      <div class="mono" style="font-size:10px;color:var(--text-muted);display:flex;justify-content:space-between;">
        <span>${escapeHtml(scoreTxt)}</span>
        <span>${escapeHtml(rep.active_config.tradition_profile.split(":")[0])}</span>
      </div>
    </div>`;
}

function renderVerdicts() {
  const f = state.verdictFilter;
  const all = state.report?.rule_verdicts || [];
  const filtered = all.filter((v) => {
    if (f.status !== "ALL" && v.status !== f.status) return false;
    if (f.severity !== "ALL" && v.severity !== f.severity) return false;
    if (f.book !== "ALL" && !v.rule_id.startsWith(`RULE-${f.book}-`)) return false;
    if (f.search) {
      const q = f.search.toLowerCase();
      if (!`${v.rule_id} ${v.effect_summary} ${v.citation} ${v.verbatim_quote}`.toLowerCase().includes(q)) return false;
    }
    return true;
  });

  const cards = filtered.slice(0, 120).map((v) => {
    const exp = state.expandedRules.has(v.rule_id);
    const modeTag = v.evaluation_mode === "ADVISORY_NEEDS_QUANTIFICATION"
      ? `<span class="badge badge-advisory">ADVISORY</span>`
      : v.evaluation_mode === "USER_ASSERTED_QUALITATIVE" ? `<span class="badge badge-accent">ASSERTED</span>` : "";
    const conflicts = (v.conflicts_with || []).map((c) => `<span class="badge badge-warn">${escapeHtml(c)}</span>`).join(" ");
    return `
      <div class="item-card" data-rule="${escapeHtml(v.rule_id)}">
        <div class="item-head" data-toggle-rule="${escapeHtml(v.rule_id)}">
          <div style="min-width:0;">
            <div class="mono" style="font-size:10px;color:var(--text-muted);">${escapeHtml(v.rule_id)} · ${escapeHtml(v.citation)}</div>
            <div class="item-summary">${escapeHtml(v.effect_summary)}</div>
          </div>
          <div style="display:flex;flex-direction:column;align-items:flex-end;gap:3px;flex-shrink:0;">
            <span class="badge ${statusBadgeClass(v.status)}">${escapeHtml(v.status)}</span>
            <span class="badge ${severityBadgeClass(v.severity)}">${escapeHtml(v.severity)}</span>
          </div>
        </div>
        <div style="display:flex;justify-content:space-between;align-items:center;gap:4px;">
          <div style="display:flex;flex-wrap:wrap;gap:4px;">${modeTag}${conflicts}</div>
          <button class="btn btn-sm btn-ghost" style="height:22px;padding:0 6px;color:var(--accent);" data-explain-rule="${escapeHtml(v.rule_id)}" type="button">Explain</button>
        </div>
        ${exp ? `
          <div class="item-detail">
            <div class="quote-box">${escapeHtml(v.verbatim_quote)}</div>
            <pre class="code-pre">${escapeHtml(JSON.stringify(v.computed_evidence, null, 2))}</pre>
          </div>` : ""}
      </div>`;
  }).join("");

  return `
    <div class="row-3">
      <select id="vf-status"><option value="ALL">Status: All</option>${["DEFECT", "IDEAL", "ACCEPTABLE", "CONDITIONAL", "FORMULA", "REMEDY", "NOT_APPLICABLE"].map((s) => `<option value="${s}" ${f.status === s ? "selected" : ""}>${s}</option>`).join("")}</select>
      <select id="vf-sev"><option value="ALL">Sev: All</option>${["CRITICAL", "HIGH", "MEDIUM", "LOW", "INFO"].map((s) => `<option value="${s}" ${f.severity === s ? "selected" : ""}>${s}</option>`).join("")}</select>
      <select id="vf-book"><option value="ALL">Book: All</option>${["BK01", "BK02", "BK03", "BK04", "BK05", "BK06"].map((b) => `<option value="${b}" ${f.book === b ? "selected" : ""}>${b}</option>`).join("")}</select>
    </div>
    <input type="text" id="vf-search" placeholder="Search rules or citations" value="${escapeHtml(f.search)}">
    <div class="mono" style="font-size:10px;color:var(--text-muted);">Showing ${Math.min(filtered.length, 120)} of ${filtered.length} verdicts</div>
    ${cards || `<div class="status-banner">No verdicts match these filters.</div>`}
  `;
}

function renderColors() {
  const recs = state.report?.room_color_recommendations || [];
  const banner = state.whatIfPreview ? `
    <div class="whatif-banner" id="whatif-delta-banner">
      <div style="display:flex;justify-content:space-between;align-items:center;gap:6px;">
        <span class="mono" style="font-size:11px;color:var(--accent);">${escapeHtml(state.whatIfPreview.roomId)} → ${escapeHtml(state.whatIfPreview.value)}</span>
        <span class="badge ${state.whatIfPreview.delta.introduced_defects.length ? "badge-defect" : "badge-ideal"}">
          Resolved: ${state.whatIfPreview.delta.resolved_defects.length} | Introduced: ${state.whatIfPreview.delta.introduced_defects.length}
        </span>
      </div>
      <div class="row-2">
        <button class="btn btn-sm btn-primary" id="btn-apply-whatif" type="button">Apply</button>
        <button class="btn btn-sm" id="btn-revert-whatif" type="button">Revert</button>
      </div>
    </div>` : "";

  const cards = recs.map((r) => {
    const room = (state.propertyInput?.rooms || []).find((x) => x.id === r.room_id) || {};
    const allow = (r.allowed_colors || []).map((c) => `<button class="swatch-chip" type="button" data-whatif-room="${escapeHtml(r.room_id)}" data-whatif-color="${escapeHtml(c)}"><span class="swatch-dot" style="background:${COLOR_SWATCHES[c] || "#64748b"};"></span>${escapeHtml(c)}</button>`).join("");
    const forbid = (r.forbidden_colors || []).map((c) => `<span class="swatch-chip" style="border-color:var(--err-border);"><span class="swatch-dot" style="background:${COLOR_SWATCHES[c] || "#64748b"};"></span>${escapeHtml(c)}</span>`).join("");
    const defs = (r.active_defects || []).map((d) => `<div style="font-size:11px;color:var(--err-text);">${escapeHtml(d)}</div>`).join("");
    return `
      <div class="item-card">
        <div style="display:flex;justify-content:space-between;align-items:center;gap:6px;">
          <span style="font-weight:500;">${escapeHtml(room.name || r.room_id)}</span>
          <div style="display:flex;gap:4px;align-items:center;">
            <span class="badge badge-neutral">${escapeHtml(r.zone_16)} · ${escapeHtml(r.element_5)}</span>
            <button class="btn btn-sm btn-ghost" style="height:22px;padding:0 5px;color:var(--accent);" data-explain-room="${escapeHtml(r.room_id)}" type="button">Explain</button>
          </div>
        </div>
        <div class="mono" style="font-size:10px;color:var(--text-muted);">Current: ${escapeHtml((room.wall_colors || []).join(", ") || "unset")}</div>
        ${defs}
        <div class="field-label">Allowed (click to preview What-If)</div>
        <div class="swatch-row">${allow}</div>
        ${forbid ? `<div class="field-label">Forbidden</div><div class="swatch-row">${forbid}</div>` : ""}
      </div>`;
  }).join("");
  return `${banner}${cards || `<div class="status-banner">No rooms present on this floor.</div>`}`;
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
    const badgeCls = fl === "CUT" ? "badge-defect" : fl === "EXTENSION" ? "badge-warn" : "badge-ideal";
    return `
      <div class="bar-row" data-explain-zone="${escapeHtml(z)}" title="Click to explain ${escapeHtml(z)}">
        <span class="mono">${escapeHtml(z)}</span>
        <div class="bar-track"><div class="bar-fill ${fillCls}" style="width:${Math.min(100, (val / maxVal) * 100).toFixed(2)}%;"></div><div class="bar-ref" style="left:${refPct.toFixed(2)}%;"></div></div>
        <span class="mono" style="text-align:right;">${val.toFixed(2)}%</span>
        <span class="badge ${badgeCls}" style="justify-content:center;">${fl === "EXTENSION" ? "EXTENDED" : fl}</span>
      </div>`;
  }).join("");
  return `<div class="mono" style="font-size:11px;color:var(--text-muted);">Prakriti: ${escapeHtml(gs.building_prakriti || "")} · Ref: 6.25% (click row to explain)</div><div class="bar-list">${rows}</div>`;
}

function renderRemedies() {
  const plan = state.report?.remedy_plan || [];
  if (!plan.length) return `<div class="status-banner">No remedies active for the current remedy mode and defects.</div>`;
  return plan.map((r) => `
    <div class="item-card">
      <div style="display:flex;justify-content:space-between;align-items:center;gap:6px;">
        <span class="mono" style="font-size:11px;color:var(--text-muted);">P${r.priority} · ${escapeHtml(r.remedy_type)}</span>
        ${r.cross_rule_conflict_flag ? `<span class="badge badge-defect">CONFLICT</span>` : `<span class="badge badge-neutral">${escapeHtml((r.rule_citations || []).join(" "))}</span>`}
      </div>
      <div style="font-size:12px;">${escapeHtml(r.description)}</div>
      ${r.target_id ? `<div class="mono" style="font-size:10px;color:var(--text-muted);">Target: ${escapeHtml(r.target_id)}</div>` : ""}
    </div>`).join("");
}

export function renderInspector(actions) {
  const dock = document.getElementById("right-dock");
  if (!dock) return;
  const tab = state.inspectorTab;
  let body = "";
  if (tab === "explain") body = renderExplainTab(actions);
  else if (tab === "verdicts") body = renderVerdicts();
  else if (tab === "colors") body = renderColors();
  else if (tab === "zones") body = renderZones();
  else body = renderRemedies();

  const err = state.lastError ? `<div class="status-banner error">${escapeHtml(state.lastError)}</div>` : "";
  dock.innerHTML = `
    ${renderKpiStrip()}
    <div class="sub-tabs" role="tablist">
      <button class="sub-tab ${tab === "explain" ? "active" : ""}" data-itab="explain" type="button">Explain</button>
      <button class="sub-tab ${tab === "verdicts" ? "active" : ""}" data-itab="verdicts" type="button">Verdicts</button>
      <button class="sub-tab ${tab === "colors" ? "active" : ""}" data-itab="colors" type="button">Colors</button>
      <button class="sub-tab ${tab === "zones" ? "active" : ""}" data-itab="zones" type="button">Zones</button>
      <button class="sub-tab ${tab === "remedies" ? "active" : ""}" data-itab="remedies" type="button">Remedies</button>
    </div>
    <div class="inspector-body">${err}${body}</div>`;

  dock.querySelectorAll("[data-itab]").forEach((b) => { b.onclick = () => actions.setInspectorTab(b.dataset.itab); });
  if (tab === "explain") bindExplainEvents(dock, actions);
  dock.querySelector("#vf-status")?.addEventListener("change", (e) => actions.setVerdictFilter("status", e.target.value));
  dock.querySelector("#vf-sev")?.addEventListener("change", (e) => actions.setVerdictFilter("severity", e.target.value));
  dock.querySelector("#vf-book")?.addEventListener("change", (e) => actions.setVerdictFilter("book", e.target.value));
  dock.querySelector("#vf-search")?.addEventListener("input", (e) => actions.setVerdictFilter("search", e.target.value));
  dock.querySelectorAll("[data-toggle-rule]").forEach((h) => { h.onclick = () => actions.toggleRuleExpand(h.dataset.toggleRule); });
  dock.querySelectorAll("[data-explain-rule]").forEach((b) => { b.onclick = () => actions.explainFocus("rule", b.dataset.explainRule); });
  dock.querySelectorAll("[data-explain-room]").forEach((b) => { b.onclick = () => actions.explainFocus("room", b.dataset.explainRoom); });
  dock.querySelectorAll("[data-explain-zone]").forEach((r) => { r.onclick = () => actions.explainFocus("zone", r.dataset.explainZone); });
  dock.querySelectorAll("[data-whatif-color]").forEach((b) => { b.onclick = () => actions.previewColorWhatIf(b.dataset.whatifRoom, b.dataset.whatifColor); });
  dock.querySelector("#btn-apply-whatif")?.addEventListener("click", () => actions.applyWhatIfPreview());
  dock.querySelector("#btn-revert-whatif")?.addEventListener("click", () => actions.revertWhatIfPreview());
}
