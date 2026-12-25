// Jagannatha Hora Settings drawer + optional BYOK / Ollama AI Explainer Provider section.

import { escapeHtml, state } from "./state.js";

const TOGGLE_DEFS = [
  { key: "tradition_profile", label: "Tradition profile", tag: "CONFLICT-001..031" },
  { key: "zone_model", label: "Zone model", tag: "CONFLICT-010" },
  { key: "gridding_method", label: "Gridding method", tag: "CONFLICT-014 / 016" },
  { key: "north_anchor_mode", label: "North anchor mode", tag: "CONFLICT-015" },
  { key: "color_precedence_mode", label: "Color precedence", tag: "CONFLICT-011..013 / 019" },
  { key: "allow_zero_demolition_remedies", label: "Allow zero-demolition remedies", tag: "CONFLICT-006", type: "bool" },
  { key: "remedy_mode", label: "Remedy mode", tag: "CONFLICT-006" },
  { key: "scoring_mode", label: "Scoring mode", tag: "ADR-001" },
  { key: "hasta_standard", label: "Hasta / Angula standard", tag: "ADR-002 / 010" },
  { key: "custom_hasta_cm", label: "Custom Hasta (cm)", tag: "ADR-002", type: "number" },
  { key: "ayadi_c_parameter", label: "Ayadi c parameter (Vara/Tithi)", tag: "ADR-003" },
  { key: "well_authority", label: "Well placement authority", tag: "ADR-004 / CONFLICT-028" },
  { key: "mahadwara_counting_order", label: "Mahadwara counting order", tag: "ADR-005" },
  { key: "bk01_ch16_precedence", label: "BK-01 Ch.16 vs Sec.V precedence", tag: "ADR-006" },
  { key: "include_advisory_rules", label: "Include advisory rules", tag: "ADR-007", type: "bool" },
  { key: "vkp_aay_formula_mode", label: "BK-06 Navapadartha Aay formula", tag: "ADR-009 / CONFLICT-020" },
  { key: "vkp_bed_proportion_mode", label: "BK-06 bed proportion mode", tag: "ADR-011 / CONFLICT-029" },
];

export function renderSettings(actions) {
  const body = document.getElementById("settings-body");
  if (!body || !state.engineConfig) return;
  const cfg = state.engineConfig;
  const presetNames = [...Object.keys(state.presets).sort(), "CUSTOM"];

  const presetOptions = presetNames
    .map((p) => `<option value="${escapeHtml(p)}" ${cfg.preset === p ? "selected" : ""}>${escapeHtml(p)}</option>`)
    .join("");

  const controls = TOGGLE_DEFS.map((def) => {
    const meta = state.schemaMeta[def.key] || {};
    const val = cfg[def.key];
    let inputHtml = "";
    if (def.type === "bool") {
      inputHtml = `<label class="toggle-item"><span>${val ? "Enabled" : "Disabled"}</span><input type="checkbox" data-cfg-bool="${escapeHtml(def.key)}" ${val ? "checked" : ""}></label>`;
    } else if (def.type === "number") {
      const disabled = cfg.hasta_standard !== "CUSTOM_CM" ? "disabled" : "";
      inputHtml = `<input type="number" step="0.1" min="1" class="mono" id="cfg-custom-hasta" value="${val ?? ""}" placeholder="e.g. 48.0" ${disabled}>`;
    } else {
      const opts = (meta.enum || []).map((opt) => `<option value="${escapeHtml(opt)}" ${val === opt ? "selected" : ""}>${escapeHtml(opt)}</option>`).join("");
      inputHtml = `<select data-cfg-key="${escapeHtml(def.key)}" id="cfg-${escapeHtml(def.key)}">${opts}</select>`;
    }
    return `
      <div class="setting-item">
        <div class="field-label"><span>${escapeHtml(def.label)}</span><span class="badge badge-neutral">${escapeHtml(def.tag)}</span></div>
        ${inputHtml}
      </div>`;
  }).join("");

  const llm = state.llmConfig;
  body.innerHTML = `
    <div class="setting-item">
      <div class="field-label"><span>Active Preset</span><span class="badge badge-accent">ADR-008</span></div>
      <select id="cfg-preset">${presetOptions}</select>
    </div>
    ${controls}
    <div class="setting-item" style="border-color:var(--accent-border);">
      <div class="field-label"><span>AI Explainer Provider (Optional BYOK)</span><span class="badge badge-ideal">Offline default</span></div>
      <div style="font-size:11px;color:var(--text-muted);">Leave Base URL blank for 100% offline grounded explanations. Supports Ollama or any OpenAI-compatible API.</div>
      <div class="field-group"><label class="field-label">Base URL</label><input type="text" id="llm-base-url" class="mono" value="${escapeHtml(llm.base_url)}" placeholder="Leave blank for offline mode"></div>
      <div class="row-2">
        <div class="field-group"><label class="field-label">Model</label><input type="text" id="llm-model" class="mono" value="${escapeHtml(llm.model)}"></div>
        <div class="field-group"><label class="field-label">API Key</label><input type="password" id="llm-api-key" class="mono" value="${escapeHtml(llm.api_key)}" placeholder="optional"></div>
      </div>
    </div>
  `;

  body.querySelector("#cfg-preset").onchange = (e) => actions.selectPreset(e.target.value);
  body.querySelectorAll("[data-cfg-key]").forEach((sel) => { sel.onchange = (e) => actions.updateConfigField(sel.dataset.cfgKey, e.target.value); });
  body.querySelectorAll("[data-cfg-bool]").forEach((chk) => { chk.onchange = (e) => actions.updateConfigField(chk.dataset.cfgBool, e.target.checked); });
  body.querySelector("#cfg-custom-hasta")?.addEventListener("change", (e) => actions.updateConfigField("custom_hasta_cm", e.target.value === "" ? null : Number(e.target.value)));
  body.querySelector("#llm-base-url").onchange = (e) => { state.llmConfig.base_url = e.target.value.trim(); actions.refreshExplainUi(); };
  body.querySelector("#llm-model").onchange = (e) => { state.llmConfig.model = e.target.value.trim() || "llama3.2"; actions.refreshExplainUi(); };
  body.querySelector("#llm-api-key").onchange = (e) => { state.llmConfig.api_key = e.target.value; };
}

export function openSettingsDrawer() {
  document.getElementById("settings-drawer")?.classList.add("open");
}

export function closeSettingsDrawer() {
  document.getElementById("settings-drawer")?.classList.remove("open");
}
