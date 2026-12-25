// Grouped Settings Drawer: Tradition Preset, Geometry, Canon/Ayadi, Colors/Remedies, BYOK AI.

import { escapeHtml, replaceHtml } from "./dom.js";
import { state } from "./state.js";

const SECTIONS = [
  ["Geometry & Gridding", [
    { key: "tradition_profile", label: "Tradition profile", tag: "CONFLICT-001..031" },
    { key: "zone_model", label: "Zone model", tag: "CONFLICT-010" },
    { key: "gridding_method", label: "Gridding method", tag: "CONFLICT-014 / 016" },
    { key: "north_anchor_mode", label: "North anchor mode", tag: "CONFLICT-015" },
  ]],
  ["Classical Canon & Ayadi", [
    { key: "hasta_standard", label: "Hasta / Angula standard", tag: "ADR-002 / 010" },
    { key: "custom_hasta_cm", label: "Custom Hasta (cm)", tag: "ADR-002", type: "number" },
    { key: "ayadi_c_parameter", label: "Ayadi c parameter (Vara/Tithi)", tag: "ADR-003" },
    { key: "vkp_aay_formula_mode", label: "BK-06 Navapadartha Aay formula", tag: "ADR-009 / CONFLICT-020" },
    { key: "vkp_bed_proportion_mode", label: "BK-06 bed proportion mode", tag: "ADR-011 / CONFLICT-029" },
    { key: "well_authority", label: "Well placement authority", tag: "ADR-004 / CONFLICT-028" },
    { key: "mahadwara_counting_order", label: "Mahadwara counting order", tag: "ADR-005" },
    { key: "bk01_ch16_precedence", label: "BK-01 Ch.16 vs Sec.V precedence", tag: "ADR-006" },
  ]],
  ["Colors, Remedies & Scoring", [
    { key: "color_precedence_mode", label: "Color precedence", tag: "CONFLICT-011..013 / 019" },
    { key: "allow_zero_demolition_remedies", label: "Allow zero-demolition remedies", tag: "CONFLICT-006", type: "bool" },
    { key: "remedy_mode", label: "Remedy mode", tag: "CONFLICT-006" },
    { key: "scoring_mode", label: "Scoring mode", tag: "ADR-001" },
    { key: "include_advisory_rules", label: "Include advisory rules", tag: "ADR-007", type: "bool" },
  ]],
];

function renderControl(def, cfg) {
  const meta = state.schemaMeta[def.key] || {};
  const val = cfg[def.key];
  let inputHtml = "";
  if (def.type === "bool") {
    inputHtml = `<label class="toggle-item"><span>${val ? "Enabled" : "Disabled"}</span><input type="checkbox" data-cfg-bool="${escapeHtml(def.key)}" ${val ? "checked" : ""}></label>`;
  } else if (def.type === "number") {
    const dis = cfg.hasta_standard !== "CUSTOM_CM" ? "disabled" : "";
    inputHtml = `<input type="number" step="0.1" min="1" class="mono" id="cfg-custom-hasta" value="${val ?? ""}" placeholder="e.g. 48.0" ${dis}>`;
  } else {
    const opts = (meta.enum || []).map((opt) => `<option value="${escapeHtml(opt)}" ${val === opt ? "selected" : ""}>${escapeHtml(opt)}</option>`).join("");
    inputHtml = `<select data-cfg-key="${escapeHtml(def.key)}" id="cfg-${escapeHtml(def.key)}">${opts}</select>`;
  }
  return `<div class="setting-item"><div class="field-label"><span>${escapeHtml(def.label)}</span><span class="badge badge-champagne">${escapeHtml(def.tag)}</span></div>${inputHtml}</div>`;
}

export function renderSettings(actions) {
  const body = document.getElementById("settings-body");
  if (!body || !state.engineConfig) return;
  const cfg = state.engineConfig;
  const presetOpts = [...Object.keys(state.presets).sort(), "CUSTOM"]
    .map((p) => `<option value="${escapeHtml(p)}" ${cfg.preset === p ? "selected" : ""}>${escapeHtml(p)}</option>`).join("");
  const groupsHtml = SECTIONS.map(([title, defs]) => `
    <div class="settings-section">
      <h3 class="settings-section-title">${escapeHtml(title)}</h3>
      ${defs.map((d) => renderControl(d, cfg)).join("")}
    </div>`).join("");
  const llm = state.llmConfig;

  replaceHtml(body, `
    <div class="settings-section">
      <h3 class="settings-section-title">Tradition Preset</h3>
      <div class="setting-item">
        <div class="field-label"><span>Active preset</span><span class="badge badge-teal">ADR-008</span></div>
        <select id="cfg-preset" aria-label="Active preset">${presetOpts}</select>
      </div>
    </div>
    ${groupsHtml}
    <div class="settings-section">
      <h3 class="settings-section-title">AI Explainer Provider</h3>
      <div class="setting-item" style="border-color:var(--accent-primary-border);">
        <div class="field-label"><span>Optional BYOK / local Ollama</span><span class="badge badge-ideal">Offline default</span></div>
        <div style="font-size:11px;color:var(--text-secondary);">Leave Base URL blank for 100% offline grounded explanations. Supports Ollama or any OpenAI-compatible API.</div>
        <div class="field-group"><label class="field-label" for="llm-base-url">Base URL</label><input type="text" id="llm-base-url" class="mono" value="${escapeHtml(llm.base_url)}" placeholder="Blank for offline mode"></div>
        <div class="row-2">
          <div class="field-group"><label class="field-label" for="llm-model">Model</label><input type="text" id="llm-model" class="mono" value="${escapeHtml(llm.model)}"></div>
          <div class="field-group"><label class="field-label" for="llm-api-key">API key</label><input type="password" id="llm-api-key" class="mono" value="${escapeHtml(llm.api_key)}" placeholder="Optional"></div>
        </div>
      </div>
    </div>`);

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
