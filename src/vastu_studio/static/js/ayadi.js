// Classical Ayadi Shadvarga Calculator (/api/ayadi, ADR-002 & ADR-003).

import { escapeHtml, state, statusBadgeClass } from "./state.js";

export function renderAyadi(actions) {
  const root = document.getElementById("ayadi-root");
  if (!root) return;
  const f = state.ayadiForm;
  const res = state.ayadiResult;

  let outputHtml = `<div class="status-banner">Enter building dimensions and click Calculate Ayadi to evaluate exact Manasara / Brihat Samhita formulas.</div>`;
  if (res?.primary) {
    const p = res.primary;
    const ach = res.comparison?.ACHARYA_18IN;
    const may = res.comparison?.MAYAMATA_72CM;
    const tiles = [
      ["Aya", p.aya, p.aya_meaning, p.aya_status],
      ["Vyaya", p.vyaya, p.vyaya_meaning, p.vyaya_status],
      ["Aya / Vyaya", `${p.aya} / ${p.vyaya}`, p.aya_vs_vyaya_status, p.aya_vs_vyaya_status],
      ["Rksa", p.rksa, p.rksa % 2 === 1 ? "Odd (auspicious)" : "Even", p.rksa_status],
      ["Yoni", `${p.yoni} (${p.yoni_name})`, `Facing ${p.yoni_direction}`, p.yoni_status],
      ["Vara", p.vara ?? "n/a", p.vara_day || "Needs height/thickness", p.vara_status],
      ["Tithi", p.tithi ?? "n/a", p.tithi_name || "Needs height/thickness", p.tithi_status],
      ["Vayas", `${p.vayas} yr`, "Age remainder", "FORMULA"],
    ].map(([lbl, val, meta, st]) => `
      <div class="kpi-tile">
        <div class="field-label"><span>${escapeHtml(lbl)}</span><span class="badge ${statusBadgeClass(st)}">${escapeHtml(st)}</span></div>
        <div class="kpi-figure">${escapeHtml(val)}</div>
        <div class="kpi-meta">${escapeHtml(meta)}</div>
      </div>`).join("");

    outputHtml = `
      <div class="card">
        <div class="field-label">
          <h3 class="card-title">Shadvarga Remainders &amp; Verdicts</h3>
          <div style="display:flex;gap:6px;flex-wrap:wrap;align-items:center;">
            <span class="badge badge-accent">${escapeHtml(p.hasta_standard)} (${p.hasta_cm} cm)</span>
            <span class="badge badge-neutral">c = ${escapeHtml(p.c_parameter_used)} ${escapeHtml(p.c_citation)}</span>
            <button class="btn btn-sm btn-accent" id="btn-explain-ayadi" type="button">Explain Ayadi</button>
          </div>
        </div>
        <div class="mono" style="font-size:12px;color:var(--text-secondary);">
          Converted footprint: <strong style="color:var(--text-primary);">${p.length_hasta} hasta</strong> (int ${p.length_hasta_int}) ×
          <strong style="color:var(--text-primary);">${p.breadth_hasta} hasta</strong> (int ${p.breadth_hasta_int}) · Core four:
          <span class="badge ${p.core_pass ? "badge-ideal" : "badge-defect"}">${p.core_pass ? "PASS" : "FAIL"}</span>
        </div>
        <div class="ayadi-kpi-grid">${tiles}</div>
      </div>
      <div class="card">
        <div class="field-label"><h3 class="card-title">ADR-002 Unit Standard Comparison (OQ-013)</h3><span class="badge badge-neutral">1.57× scale ratio</span></div>
        <div class="table-wrap"><table class="data-table">
          <thead><tr><th>Standard</th><th>Hasta (cm)</th><th>Angula (cm)</th><th>Length (hasta)</th><th>Breadth (hasta)</th><th>Aya</th><th>Vyaya</th><th>Yoni</th><th>Vara</th><th>Tithi</th></tr></thead>
          <tbody>
            <tr><td class="mono">ACHARYA_18IN</td><td class="mono">${ach.hasta_cm}</td><td class="mono">${ach.angula_cm}</td><td class="mono">${ach.length_hasta}</td><td class="mono">${ach.breadth_hasta}</td><td class="mono">${ach.aya}</td><td class="mono">${ach.vyaya}</td><td class="mono">${ach.yoni} (${ach.yoni_name})</td><td class="mono">${ach.vara ?? "n/a"}</td><td class="mono">${ach.tithi ?? "n/a"}</td></tr>
            <tr><td class="mono">MAYAMATA_72CM</td><td class="mono">${may.hasta_cm}</td><td class="mono">${may.angula_cm}</td><td class="mono">${may.length_hasta}</td><td class="mono">${may.breadth_hasta}</td><td class="mono">${may.aya}</td><td class="mono">${may.vyaya}</td><td class="mono">${may.yoni} (${may.yoni_name})</td><td class="mono">${may.vara ?? "n/a"}</td><td class="mono">${may.tithi ?? "n/a"}</td></tr>
          </tbody>
        </table></div>
      </div>`;
  }

  root.innerHTML = `
    <div class="page-header">
      <div>
        <h1 class="page-title">Ayadi Shadvarga Calculator</h1>
        <p class="page-desc">Exact Manasara &amp; Brihat Samhita modular arithmetic with explicit ADR-002 and ADR-003 toggles.</p>
      </div>
      <div style="display:flex;gap:8px;">
        <button class="btn" id="btn-ayadi-sync" type="button">Sync From Floor Plan</button>
        <button class="btn btn-primary" id="btn-ayadi-calc" type="button">Calculate Ayadi</button>
      </div>
    </div>
    <div class="card">
      <div class="row-3" style="grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 10px;">
        <div class="field-group"><label class="field-label">Length</label><input type="number" step="0.1" min="0.1" id="ay-length" class="mono" value="${f.length}"></div>
        <div class="field-group"><label class="field-label">Width</label><input type="number" step="0.1" min="0.1" id="ay-width" class="mono" value="${f.width}"></div>
        <div class="field-group"><label class="field-label">Unit</label><select id="ay-unit">${["FEET", "METERS", "INCHES", "CM", "HASTA", "ANGULA"].map((u) => `<option value="${u}" ${f.unit === u ? "selected" : ""}>${u}</option>`).join("")}</select></div>
        <div class="field-group"><label class="field-label">Height (optional)</label><input type="number" step="0.1" min="0.1" id="ay-height" class="mono" value="${f.height}" placeholder="For c=HEIGHT"></div>
        <div class="field-group"><label class="field-label">Thickness (optional)</label><input type="number" step="0.1" min="0.1" id="ay-thick" class="mono" value="${f.thickness}" placeholder="For c=THICKNESS"></div>
        <div class="field-group"><label class="field-label">Hasta std (ADR-002)</label><select id="ay-hasta">${["ACHARYA_18IN", "MAYAMATA_72CM", "CUSTOM_CM"].map((u) => `<option value="${u}" ${f.hasta_standard === u ? "selected" : ""}>${u}</option>`).join("")}</select></div>
        <div class="field-group"><label class="field-label">c param (ADR-003)</label><select id="ay-cparam">${["CIRCUMFERENCE", "THICKNESS", "HEIGHT"].map((u) => `<option value="${u}" ${f.ayadi_c_parameter === u ? "selected" : ""}>${u}</option>`).join("")}</select></div>
        <div class="field-group"><label class="field-label">Custom Hasta (cm)</label><input type="number" step="0.1" min="1" id="ay-custom" class="mono" value="${f.custom_hasta_cm}" ${f.hasta_standard === "CUSTOM_CM" ? "" : "disabled"}></div>
      </div>
    </div>
    ${outputHtml}
  `;

  const bind = (sel, key, cast = (v) => v) => {
    const el = root.querySelector(sel);
    if (!el) return;
    el.onchange = (e) => { state.ayadiForm[key] = cast(e.target.value); if (key === "hasta_standard") renderAyadi(actions); };
  };
  bind("#ay-length", "length", Number);
  bind("#ay-width", "width", Number);
  bind("#ay-unit", "unit");
  bind("#ay-height", "height");
  bind("#ay-thick", "thickness");
  bind("#ay-hasta", "hasta_standard");
  bind("#ay-cparam", "ayadi_c_parameter");
  bind("#ay-custom", "custom_hasta_cm", Number);
  root.querySelector("#btn-ayadi-sync").onclick = () => actions.syncAyadiFromPlot();
  root.querySelector("#btn-ayadi-calc").onclick = () => actions.runAyadi();
  root.querySelector("#btn-explain-ayadi")?.addEventListener("click", () => { actions.explainFocus("ayadi", "summary"); });
}
