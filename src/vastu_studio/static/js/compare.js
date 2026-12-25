// Multi-Tradition Compare Workbench (/api/compare).

import { escapeHtml, state } from "./state.js";

export function renderCompare(actions) {
  const root = document.getElementById("compare-root");
  if (!root) return;
  const presetNames = Object.keys(state.presets).sort();
  const checks = presetNames.map((p) => `
    <label class="preset-check">
      <input type="checkbox" data-cmp-preset="${escapeHtml(p)}" ${state.comparePresets.includes(p) ? "checked" : ""}>
      <span>${escapeHtml(p)}</span>
    </label>
  `).join("");

  const res = state.compareResult;
  let resultsHtml = `<div class="status-banner">Select 2 to 5 presets and click Run Comparison to evaluate the active floor plan across traditions.</div>`;

  if (res) {
    const presets = res.presets_compared || [];
    const summaryRows = presets.map((p) => {
      const s = res.per_preset_summary[p];
      const sc = s.summary_metrics.severity_counts;
      return `
        <tr>
          <td class="mono">${escapeHtml(p)}</td>
          <td class="mono" style="font-size:11px;color:var(--ink-muted);">${escapeHtml(s.tradition_profile)}</td>
          <td class="mono">${s.verdict_count}</td>
          <td class="mono" style="color:var(--defect);">${sc.CRITICAL}</td>
          <td class="mono" style="color:#f87171;">${sc.HIGH}</td>
          <td class="mono" style="color:var(--warn);">${sc.MEDIUM}</td>
          <td class="mono" style="color:var(--ideal);">${s.summary_metrics.merit_count}</td>
          <td class="mono">${s.summary_metrics.demerit_count}</td>
        </tr>`;
    }).join("");

    const fmtMap = (m) => Object.entries(m || {}).map(([k, v]) => `${k}: ${v}`).join("\n");
    const divRows = (res.divergent_verdicts || []).slice(0, 60).map((d) => {
      const idTag = d.conflict_id || (d.conflicts_with || []).join(", ") || d.rule_id;
      const summary = d.kind === "CROSS_BOOK_CONFLICT"
        ? d.description
        : `${d.rule_id} (${d.citation})`;
      const states = d.kind === "CROSS_BOOK_CONFLICT"
        ? `A — ${fmtMap(d.statuses_a)}\nB — ${fmtMap(d.statuses_b)}`
        : fmtMap(d.statuses_by_preset);
      return `
        <tr>
          <td><span class="badge ${d.kind === "CROSS_BOOK_CONFLICT" ? "badge-warn" : "badge-neutral"}">${escapeHtml(idTag)}</span></td>
          <td>${escapeHtml(d.domain)}</td>
          <td>${escapeHtml(summary)}</td>
          <td class="mono" style="font-size:11px;white-space:pre-line;">${escapeHtml(states)}</td>
        </tr>`;
    }).join("");

    const colorRows = (res.room_color_comparison || []).map((rc) => `
      <tr>
        <td class="mono">${escapeHtml(rc.room_id)}</td>
        <td><span class="badge ${rc.differs_across_presets ? "badge-warn" : "badge-ideal"}">${rc.differs_across_presets ? "DIFFERS" : "AGREES"}</span></td>
        ${presets.map((p) => {
          const e = rc.by_preset[p];
          return e
            ? `<td class="mono" style="font-size:11px;">+${escapeHtml((e.allowed_colors || []).join(","))}<br><span style="color:#fca5a5;">-${escapeHtml((e.forbidden_colors || []).join(","))}</span></td>`
            : `<td class="mono" style="color:var(--ink-muted);">n/a</td>`;
        }).join("")}
      </tr>
    `).join("");

    const remRows = presets.map((p) => {
      const r = res.remedy_comparison?.by_preset?.[p];
      return `
        <tr>
          <td class="mono">${escapeHtml(p)}</td>
          <td class="mono">${escapeHtml(r?.remedy_mode || "")}</td>
          <td class="mono">${r?.zero_demolition_count ?? 0}</td>
          <td class="mono">${r?.structural_count ?? 0}</td>
          <td class="mono">${r?.total ?? 0}</td>
        </tr>`;
    }).join("");

    resultsHtml = `
      <div class="card">
        <div class="dock-heading"><h3 class="card-title">Preset Severity Matrix</h3><span class="mono">${res.elapsed_ms ?? 0} ms</span></div>
        <div class="table-wrap"><table class="data-table">
          <thead><tr><th>Preset</th><th>Profile</th><th>Rules</th><th>Crit</th><th>High</th><th>Med</th><th>Merit</th><th>Demerit</th></tr></thead>
          <tbody>${summaryRows}</tbody>
        </table></div>
      </div>

      <div class="card">
        <div class="dock-heading"><h3 class="card-title">Divergent Verdicts &amp; Cross-Book Conflicts</h3><span class="badge badge-neutral">${(res.divergent_verdicts || []).length} items</span></div>
        <div class="table-wrap"><table class="data-table">
          <thead><tr><th>Conflict / ID</th><th>Domain</th><th>Description</th><th>Statuses</th></tr></thead>
          <tbody>${divRows || `<tr><td colspan="4">All evaluated rules agreed across selected presets.</td></tr>`}</tbody>
        </table></div>
      </div>

      <div class="row-2" style="grid-template-columns: minmax(0, 1.5fr) minmax(0, 1fr);">
        <div class="card">
          <h3 class="card-title">Room Color Matrix Across Traditions</h3>
          <div class="table-wrap"><table class="data-table">
            <thead><tr><th>Room</th><th>Status</th>${presets.map((p) => `<th class="mono" style="font-size:10px;">${escapeHtml(p)}</th>`).join("")}</tr></thead>
            <tbody>${colorRows}</tbody>
          </table></div>
        </div>
        <div class="card">
          <h3 class="card-title">Remedy Strategy Diff</h3>
          <div class="table-wrap"><table class="data-table">
            <thead><tr><th>Preset</th><th>Mode</th><th>ZD</th><th>Struct</th><th>Total</th></tr></thead>
            <tbody>${remRows}</tbody>
          </table></div>
        </div>
      </div>
    `;
  }

  root.innerHTML = `
    <div class="page-header">
      <div>
        <h1 class="page-title">Multi-Tradition Compare</h1>
        <p class="page-desc">Run the active floor plan (${escapeHtml(state.activeFixtureName)}) across presets to inspect CONFLICT-001..019 divergences.</p>
      </div>
      <button class="btn btn-primary" id="btn-run-compare" type="button">Run Comparison</button>
    </div>
    <div class="card">
      <div class="field-label">Select presets to compare (2 to 5)</div>
      <div style="display:flex;flex-wrap:wrap;gap:8px;">${checks}</div>
    </div>
    ${resultsHtml}
  `;

  root.querySelectorAll("[data-cmp-preset]").forEach((inp) => {
    inp.onchange = () => {
      const p = inp.dataset.cmpPreset;
      if (inp.checked && !state.comparePresets.includes(p)) {
        if (state.comparePresets.length < 5) state.comparePresets.push(p);
        else inp.checked = false;
      } else if (!inp.checked && state.comparePresets.includes(p)) {
        state.comparePresets = state.comparePresets.filter((x) => x !== p);
      }
    };
  });
  root.querySelector("#btn-run-compare").onclick = () => actions.runCompare();
}
