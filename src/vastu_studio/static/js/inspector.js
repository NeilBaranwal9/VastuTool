// Right dock: Audit summary strip, Verdicts, Colors + What-If preview, 16-Zone Bar Chart, Remedies.

import { COLOR_SWATCHES, escapeHtml, severityBadgeClass, state, statusBadgeClass } from "./state.js";

function renderSummaryStrip() {
  const rep = state.report;
  if (!rep) return "";
  const m = rep.summary_metrics;
  const sc = m.severity_counts;
  const scoreLine = m.weighted_score !== null && m.weighted_score !== undefined
    ? `Score ${m.weighted_score} (ADR-001)`
    : m.balance_verdict;
  return `
    <div class="summary-strip">
      <div class="summary-meta">
        <span class="badge badge-accent">${escapeHtml(rep.active_config.preset)}</span>
        <span class="badge badge-neutral">RULES: ${state.health?.rules_count ?? 264}</span>
        <span class="mono" style="font-size:11px;color:var(--ink-muted);">${state.elapsedMs.toFixed(1)} ms</span>
      </div>
      <div class="severity-grid">
        <div class="sev-cell"><div class="sev-val" style="color:var(--defect);">${sc.CRITICAL}</div><div class="sev-lbl">Crit</div></div>
        <div class="sev-cell"><div class="sev-val" style="color:#f87171;">${sc.HIGH}</div><div class="sev-lbl">High</div></div>
        <div class="sev-cell"><div class="sev-val" style="color:var(--warn);">${sc.MEDIUM}</div><div class="sev-lbl">Med</div></div>
        <div class="sev-cell"><div class="sev-val" style="color:var(--ink-secondary);">${sc.LOW}</div><div class="sev-lbl">Low</div></div>
        <div class="sev-cell"><div class="sev-val" style="color:var(--ideal);">${m.merit_count}</div><div class="sev-lbl">Ideal</div></div>
      </div>
      <div class="summary-meta">
        <span class="mono" style="font-size:11px;color:var(--ink-secondary);">${escapeHtml(scoreLine)}</span>
        <span class="mono" style="font-size:11px;color:var(--ink-muted);">Defects ${m.demerit_count}</span>
      </div>
    </div>
  `;
}

function renderVerdicts(actions) {
  const f = state.verdictFilter;
  const all = state.report?.rule_verdicts || [];
  const filtered = all.filter((v) => {
    if (f.status !== "ALL" && v.status !== f.status) return false;
    if (f.severity !== "ALL" && v.severity !== f.severity) return false;
    if (f.book !== "ALL" && !v.rule_id.startsWith(`RULE-${f.book}-`)) return false;
    if (f.search) {
      const q = f.search.toLowerCase();
      const hay = `${v.rule_id} ${v.effect_summary} ${v.citation} ${v.verbatim_quote}`.toLowerCase();
      if (!hay.includes(q)) return false;
    }
    return true;
  });

  const cards = filtered.slice(0, 120).map((v) => {
    const exp = state.expandedRules.has(v.rule_id);
    const modeTag = v.evaluation_mode === "ADVISORY_NEEDS_QUANTIFICATION"
      ? `<span class="badge badge-advisory">ADVISORY</span>`
      : v.evaluation_mode === "USER_ASSERTED_QUALITATIVE"
        ? `<span class="badge badge-accent">ASSERTED</span>`
        : "";
    const conflicts = (v.conflicts_with || []).map((c) => `<span class="badge badge-warn">${escapeHtml(c)}</span>`).join(" ");
    return `
      <div class="verdict-card" data-rule="${escapeHtml(v.rule_id)}">
        <div class="verdict-head" data-toggle-rule="${escapeHtml(v.rule_id)}">
          <div style="min-width:0;">
            <div class="mono" style="font-size:11px;color:var(--ink-muted);">${escapeHtml(v.rule_id)} · ${escapeHtml(v.citation)}</div>
            <div class="verdict-title">${escapeHtml(v.effect_summary)}</div>
          </div>
          <div style="display:flex;flex-direction:column;align-items:flex-end;gap:3px;flex-shrink:0;">
            <span class="badge ${statusBadgeClass(v.status)}">${escapeHtml(v.status)}</span>
            <span class="badge ${severityBadgeClass(v.severity)}">${escapeHtml(v.severity)}</span>
          </div>
        </div>
        ${exp ? `
          <div class="verdict-detail">
            <div style="display:flex;flex-wrap:wrap;gap:4px;">${modeTag} ${conflicts}</div>
            <div class="quote-box">${escapeHtml(v.verbatim_quote)}</div>
            <pre class="code-pre">${escapeHtml(JSON.stringify(v.computed_evidence, null, 2))}</pre>
          </div>` : ""}
      </div>
    `;
  }).join("");

  return `
    <div class="row-3">
      <select id="vf-status">
        <option value="ALL">Status: All</option>
        ${["DEFECT", "IDEAL", "ACCEPTABLE", "CONDITIONAL", "FORMULA", "REMEDY", "NOT_APPLICABLE"].map((s) => `<option value="${s}" ${f.status === s ? "selected" : ""}>${s}</option>`).join("")}
      </select>
      <select id="vf-sev">
        <option value="ALL">Sev: All</option>
        ${["CRITICAL", "HIGH", "MEDIUM", "LOW", "INFO"].map((s) => `<option value="${s}" ${f.severity === s ? "selected" : ""}>${s}</option>`).join("")}
      </select>
      <select id="vf-book">
        <option value="ALL">Book: All</option>
        ${["BK01", "BK02", "BK03", "BK04", "BK05"].map((b) => `<option value="${b}" ${f.book === b ? "selected" : ""}>${b}</option>`).join("")}
      </select>
    </div>
    <input type="text" id="vf-search" placeholder="Search rules or citations" value="${escapeHtml(f.search)}">
    <div class="mono" style="font-size:11px;color:var(--ink-muted);">Showing ${Math.min(filtered.length, 120)} of ${filtered.length} verdicts</div>
    ${cards || `<div class="status-banner">No verdicts match the active filters.</div>`}
  `;
}

function renderColors() {
  const recs = state.report?.room_color_recommendations || [];
  const banner = state.whatIfPreview ? `
    <div class="whatif-banner" id="whatif-delta-banner">
      <div style="display:flex;justify-content:space-between;align-items:center;">
        <span class="mono" style="font-size:11px;color:var(--accent);">What-If: ${escapeHtml(state.whatIfPreview.roomId)} → ${escapeHtml(state.whatIfPreview.value)}</span>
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
    const allow = (r.allowed_colors || []).map((c) => `
      <button class="swatch-chip" type="button" data-whatif-room="${escapeHtml(r.room_id)}" data-whatif-color="${escapeHtml(c)}">
        <span class="swatch-dot" style="background:${COLOR_SWATCHES[c] || "#64748b"};"></span>${escapeHtml(c)}
      </button>`).join("");
    const forbid = (r.forbidden_colors || []).map((c) => `
      <span class="swatch-chip" style="border-color:rgba(239,68,68,0.3);">
        <span class="swatch-dot" style="background:${COLOR_SWATCHES[c] || "#64748b"};"></span>${escapeHtml(c)}
      </span>`).join("");
    const defs = (r.active_defects || []).map((d) => `<div style="font-size:11px;color:#fca5a5;">${escapeHtml(d)}</div>`).join("");
    return `
      <div class="verdict-card">
        <div style="display:flex;justify-content:space-between;align-items:center;gap:6px;">
          <span style="font-weight:500;">${escapeHtml(room.name || r.room_id)}</span>
          <span class="badge badge-neutral">${escapeHtml(r.zone_16)} · ${escapeHtml(r.element_5)}</span>
        </div>
        <div class="mono" style="font-size:10px;color:var(--ink-muted);">Current: ${escapeHtml((room.wall_colors || []).join(", ") || "unset")}</div>
        ${defs}
        <div class="field-label">Allowed (click to preview What-If)</div>
        <div class="swatch-row">${allow}</div>
        ${forbid ? `<div class="field-label">Forbidden</div><div class="swatch-row">${forbid}</div>` : ""}
      </div>
    `;
  }).join("");

  return `${banner}${cards || `<div class="status-banner">No rooms present on this floor plan.</div>`}`;
}

function renderBarChart() {
  const gs = state.report?.geometry_summary;
  if (!gs) return "";
  const shares = gs.zone_area_shares_pct || {};
  const flags = gs.zone_balance_flags || {};
  const zones = Object.keys(shares);
  const maxVal = Math.max(12.5, ...Object.values(shares));
  const refPct = (6.25 / maxVal) * 100;
  const rows = zones.map((z) => {
    const val = Number(shares[z] || 0);
    const fl = flags[z] || "BALANCED";
    const fillCls = fl === "CUT" ? "cut" : fl === "EXTENSION" ? "ext" : "";
    const badgeCls = fl === "CUT" ? "badge-defect" : fl === "EXTENSION" ? "badge-warn" : "badge-ideal";
    return `
      <div class="bar-row">
        <span class="mono" style="color:var(--ink-primary);">${escapeHtml(z)}</span>
        <div class="bar-track">
          <div class="bar-fill ${fillCls}" style="width:${Math.min(100, (val / maxVal) * 100).toFixed(2)}%;"></div>
          <div class="bar-ref" style="left:${refPct.toFixed(2)}%;" title="6.25% equal-angle reference"></div>
        </div>
        <span class="mono" style="text-align:right;">${val.toFixed(2)}%</span>
        <span class="badge ${badgeCls}" style="justify-content:center;">${fl === "EXTENSION" ? "EXTENDED" : fl}</span>
      </div>`;
  }).join("");

  return `
    <div class="mono" style="font-size:11px;color:var(--ink-muted);">
      Prakriti: ${escapeHtml(gs.building_prakriti || "")} · Ref line: 6.25%
    </div>
    <div class="bar-list">${rows}</div>
  `;
}

function renderRemedies() {
  const plan = state.report?.remedy_plan || [];
  if (!plan.length) {
    return `<div class="status-banner">No remedies active for the current remedy mode and defects.</div>`;
  }
  return plan.map((r) => `
    <div class="verdict-card">
      <div style="display:flex;justify-content:space-between;align-items:center;gap:6px;">
        <span class="mono" style="font-size:11px;color:var(--ink-muted);">P${r.priority} · ${escapeHtml(r.remedy_type)}</span>
        ${r.cross_rule_conflict_flag ? `<span class="badge badge-defect">CONFLICT WARNING</span>` : `<span class="badge badge-neutral">${escapeHtml((r.rule_citations || []).join(" "))}</span>`}
      </div>
      <div style="font-size:12px;">${escapeHtml(r.description)}</div>
      ${r.target_id ? `<div class="mono" style="font-size:10px;color:var(--ink-muted);">Target: ${escapeHtml(r.target_id)}</div>` : ""}
    </div>
  `).join("");
}

export function renderInspector(actions) {
  const dock = document.getElementById("right-dock");
  if (!dock) return;
  const tab = state.inspectorTab;
  let body = "";
  if (tab === "verdicts") body = renderVerdicts(actions);
  else if (tab === "colors") body = renderColors();
  else if (tab === "barchart") body = renderBarChart();
  else body = renderRemedies();

  const errBanner = state.lastError ? `<div class="status-banner error">${escapeHtml(state.lastError)}</div>` : "";
  dock.innerHTML = `
    ${renderSummaryStrip()}
    <div class="sub-tabs" role="tablist">
      <button class="sub-tab ${tab === "verdicts" ? "active" : ""}" data-itab="verdicts" type="button">Verdicts</button>
      <button class="sub-tab ${tab === "colors" ? "active" : ""}" data-itab="colors" type="button">Colors</button>
      <button class="sub-tab ${tab === "barchart" ? "active" : ""}" data-itab="barchart" type="button">Bar Chart</button>
      <button class="sub-tab ${tab === "remedies" ? "active" : ""}" data-itab="remedies" type="button">Remedies</button>
    </div>
    <div class="inspector-body">${errBanner}${body}</div>
  `;

  dock.querySelectorAll("[data-itab]").forEach((b) => { b.onclick = () => actions.setInspectorTab(b.dataset.itab); });
  dock.querySelector("#vf-status")?.addEventListener("change", (e) => actions.setVerdictFilter("status", e.target.value));
  dock.querySelector("#vf-sev")?.addEventListener("change", (e) => actions.setVerdictFilter("severity", e.target.value));
  dock.querySelector("#vf-book")?.addEventListener("change", (e) => actions.setVerdictFilter("book", e.target.value));
  dock.querySelector("#vf-search")?.addEventListener("input", (e) => actions.setVerdictFilter("search", e.target.value));
  dock.querySelectorAll("[data-toggle-rule]").forEach((h) => { h.onclick = () => actions.toggleRuleExpand(h.dataset.toggleRule); });
  dock.querySelectorAll("[data-whatif-color]").forEach((b) => {
    b.onclick = () => actions.previewColorWhatIf(b.dataset.whatifRoom, b.dataset.whatifColor);
  });
  dock.querySelector("#btn-apply-whatif")?.addEventListener("click", () => actions.applyWhatIfPreview());
  dock.querySelector("#btn-revert-whatif")?.addEventListener("click", () => actions.revertWhatIfPreview());
}
