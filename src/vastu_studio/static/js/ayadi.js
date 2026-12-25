// Classical Ayadi Shadvarga (BK-01) & Navapadartha (BK-06) Calculator (/api/ayadi, ADR-002/003/009/010).

import { escapeHtml, state, statusBadgeClass } from "./state.js";

function renderNavapadarthaCard(nava) {
  if (!nava) return "";
  const tiles = [
    ["Aay", `${nava.aay} (${nava.aay_name})`, `${nava.aay_direction} · ${nava.aay_outcome}`, nava.aay_auspicious ? "IDEAL" : "DEFECT"],
    ["Vaar", nava.vaar, nava.vaar_day, nava.vaar_auspicious ? "IDEAL" : "DEFECT"],
    ["Ansh", nava.ansh, nava.ansh_planet, nava.ansh_auspicious ? "IDEAL" : "CONDITIONAL"],
    ["Dravya", nava.dravya, nava.dravya_name, "FORMULA"],
    ["Rinh", nava.rinh, nava.aay_gt_rinh ? "Aay > Rinh" : "Rinh >= Aay", nava.aay_gt_rinh ? "IDEAL" : "DEFECT"],
    ["Nakshatra", nava.nakshatra, "mod 27", "FORMULA"],
    ["Tithi", nava.tithi, nava.tithi_auspicious ? "Auspicious" : "Inauspicious", nava.tithi_auspicious ? "IDEAL" : "DEFECT"],
    ["Yog", nava.yog, "mod 27", "FORMULA"],
    ["Aayu", `${nava.aayu} yr`, "mod 120", "FORMULA"],
  ].map(([lbl, val, meta, st]) => `
    <div class="kpi-tile">
      <div class="field-label"><span>${escapeHtml(lbl)}</span><span class="badge ${statusBadgeClass(st)}">${escapeHtml(st)}</span></div>
      <div class="kpi-figure">${escapeHtml(val)}</div>
      <div class="kpi-meta">${escapeHtml(meta)}</div>
    </div>`).join("");

  return `
    <div class="card">
      <div class="field-label">
        <h3 class="card-title">9-Parameter Navapadartha (BK-06 Vishwakarma Prakash)</h3>
        <div style="display:flex;gap:6px;flex-wrap:wrap;align-items:center;">
          <span class="badge badge-accent">${escapeHtml(nava.vkp_aay_formula_mode)} ${escapeHtml(nava.aay_citation)}</span>
          <span class="badge ${nava.in_scope_11_to_32_hasta ? "badge-ideal" : "badge-warn"}">${nava.in_scope_11_to_32_hasta ? "11–32 hasta" : "Outside 11–32"}</span>
        </div>
      </div>
      <div class="mono" style="font-size:12px;color:var(--text-secondary);">
        Pind (L×B): <strong style="color:var(--text-primary);">${nava.length_hasta_int} × ${nava.breadth_hasta_int} = ${nava.pind}</strong> sq hasta
        (${escapeHtml(nava.hasta_standard)}, ${nava.hasta_cm} cm) · Core pass:
        <span class="badge ${nava.core_pass ? "badge-ideal" : "badge-defect"}">${nava.core_pass ? "PASS" : "FAIL"}</span>
      </div>
      <div class="ayadi-kpi-grid">${tiles}</div>
    </div>`;
}

export function renderAyadi(actions) {
  const root = document.getElementById("ayadi-root");
  if (!root) return;
  const f = state.ayadiForm;
  const res = state.ayadiResult;

  let outputHtml = `<div class="status-banner">Enter building dimensions and click Calculate Ayadi to evaluate Manasara Shadvarga (BK-01) and Vishwakarma Navapadartha (BK-06).</div>`;
  if (res?.primary) {
    const p = res.primary;
    const rows = ["ACHARYA_18IN", "VKP_24IN", "MAYAMATA_72CM"].map((std) => {
      const r = res.comparison?.[std];
      if (!r) return "";
      return `<tr><td class="mono">${std}</td><td class="mono">${r.hasta_cm}</td><td class="mono">${r.angula_cm}</td><td class="mono">${r.length_hasta}</td><td class="mono">${r.breadth_hasta}</td><td class="mono">${r.aya}</td><td class="mono">${r.vyaya}</td><td class="mono">${r.yoni} (${escapeHtml(r.yoni_name)})</td><td class="mono">${r.vara ?? "n/a"}</td><td class="mono">${r.tithi ?? "n/a"}</td></tr>`;
    }).join("");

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
          <h3 class="card-title">Shadvarga Remainders &amp; Verdicts (BK-01)</h3>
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
      ${renderNavapadarthaCard(res.navapadartha_9)}
      <div class="card">
        <div class="field-label"><h3 class="card-title">ADR-002 / ADR-010 Unit Standard Comparison</h3><span class="badge badge-neutral">45.72 / 60.96 / 72.0 cm</span></div>
        <div class="table-wrap"><table class="data-table">
          <thead><tr><th>Standard</th><th>Hasta (cm)</th><th>Angula (cm)</th><th>L (hasta)</th><th>B (hasta)</th><th>Aya</th><th>Vyaya</th><th>Yoni</th><th>Vara</th><th>Tithi</th></tr></thead>
          <tbody>${rows}</tbody>
        </table></div>
      </div>`;
  }

  root.innerHTML = `
    <div class="page-header">
      <div>
        <h1 class="page-title">Ayadi Shadvarga &amp; Navapadartha</h1>
        <p class="page-desc">Manasara 6-parameter Shadvarga (BK-01) and Vishwakarma Prakash 9-parameter Pind Ayadi (BK-06) with ADR-002/003/009/010 toggles.</p>
      </div>
      <div style="display:flex;gap:8px;">
        <button class="btn" id="btn-ayadi-sync" type="button">Sync From Floor Plan</button>
        <button class="btn btn-primary" id="btn-ayadi-calc" type="button">Calculate Ayadi</button>
      </div>
    </div>
    <div class="card">
      <div class="row-3" style="grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 10px;">
        <div class="field-group"><label class="field-label">Length</label><input type="number" step="0.1" min="0.1" id="ay-length" class="mono" value="${f.length}"></div>
        <div class="field-group"><label class="field-label">Width</label><input type="number" step="0.1" min="0.1" id="ay-width" class="mono" value="${f.width}"></div>
        <div class="field-group"><label class="field-label">Unit</label><select id="ay-unit">${["FEET", "METERS", "INCHES", "CM", "HASTA", "ANGULA"].map((u) => `<option value="${u}" ${f.unit === u ? "selected" : ""}>${u}</option>`).join("")}</select></div>
        <div class="field-group"><label class="field-label">Height (optional)</label><input type="number" step="0.1" min="0.1" id="ay-height" class="mono" value="${f.height}" placeholder="For c=HEIGHT"></div>
        <div class="field-group"><label class="field-label">Thickness (optional)</label><input type="number" step="0.1" min="0.1" id="ay-thick" class="mono" value="${f.thickness}" placeholder="For c=THICKNESS"></div>
        <div class="field-group"><label class="field-label">Hasta std (ADR-002/010)</label><select id="ay-hasta">${["ACHARYA_18IN", "VKP_24IN", "MAYAMATA_72CM", "CUSTOM_CM"].map((u) => `<option value="${u}" ${f.hasta_standard === u ? "selected" : ""}>${u}</option>`).join("")}</select></div>
        <div class="field-group"><label class="field-label">c param (ADR-003)</label><select id="ay-cparam">${["CIRCUMFERENCE", "THICKNESS", "HEIGHT"].map((u) => `<option value="${u}" ${f.ayadi_c_parameter === u ? "selected" : ""}>${u}</option>`).join("")}</select></div>
        <div class="field-group"><label class="field-label">BK-06 Aay mode (ADR-009)</label><select id="ay-aaymode">${["PIND_TIMES_9_MOD_8", "PIND_MOD_8"].map((u) => `<option value="${u}" ${f.vkp_aay_formula_mode === u ? "selected" : ""}>${u}</option>`).join("")}</select></div>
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
  bind("#ay-aaymode", "vkp_aay_formula_mode");
  bind("#ay-custom", "custom_hasta_cm", Number);
  root.querySelector("#btn-ayadi-sync").onclick = () => actions.syncAyadiFromPlot();
  root.querySelector("#btn-ayadi-calc").onclick = () => actions.runAyadi();
  root.querySelector("#btn-explain-ayadi")?.addEventListener("click", () => { actions.explainFocus("ayadi", "summary"); });
}
