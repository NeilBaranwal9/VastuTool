// Grouped Settings Drawer: Tradition Preset, Geometry, Canon/Ayadi, Colors/Remedies, BYOK AI.

import { el, mount } from "./dom.js";
import { state } from "./state.js";
import { badgeEl, fieldGroupEl, selectEl } from "./ui_kit.js";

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

function controlInputEl(def, cfg, actions) {
  const val = cfg[def.key];
  if (def.type === "bool") {
    return el("label", { class: "toggle-item" },
      el("span", { text: val ? "Enabled" : "Disabled" }),
      el("input", { type: "checkbox", checked: Boolean(val), data: { cfgBool: def.key }, on: { change: (e) => actions.updateConfigField(def.key, e.target.checked) } }));
  }
  if (def.type === "number") {
    return el("input", {
      type: "number", step: 0.1, min: 1, class: "mono", id: "cfg-custom-hasta",
      value: val ?? "", placeholder: "e.g. 48.0", disabled: cfg.hasta_standard !== "CUSTOM_CM",
      on: { change: (e) => actions.updateConfigField("custom_hasta_cm", e.target.value === "" ? null : Number(e.target.value)) },
    });
  }
  return selectEl({
    id: `cfg-${def.key}`, value: val, options: state.schemaMeta[def.key]?.enum || [],
    data: { cfgKey: def.key }, onChange: (e) => actions.updateConfigField(def.key, e.target.value),
  });
}

function settingItemEl(def, cfg, actions) {
  return el("div", { class: "setting-item" },
    el("div", { class: "field-label" }, el("span", { text: def.label }), badgeEl(def.tag, "badge-champagne")),
    controlInputEl(def, cfg, actions));
}

function aiProviderSectionEl(actions) {
  const llm = state.llmConfig;
  const setField = (key, fallback = "") => (e) => {
    llm[key] = key === "api_key" ? e.target.value : (e.target.value.trim() || fallback);
    if (key !== "api_key") actions.refreshExplainUi();
  };
  return el("div", { class: "settings-section" },
    el("h3", { class: "settings-section-title", text: "AI Explainer Provider" }),
    el("div", { class: "setting-item", style: "border-color:var(--accent-primary-border);" },
      el("div", { class: "field-label" }, el("span", { text: "Optional BYOK / local Ollama" }), badgeEl("Offline default", "badge-ideal")),
      el("div", { style: "font-size:11px;color:var(--text-secondary);", text: "Leave Base URL blank for 100% offline grounded explanations. Supports Ollama or any OpenAI-compatible API." }),
      fieldGroupEl({ label: "Base URL", forId: "llm-base-url", control: el("input", { type: "text", id: "llm-base-url", class: "mono", value: llm.base_url, placeholder: "Blank for offline mode", on: { change: setField("base_url") } }) }),
      el("div", { class: "row-2" },
        fieldGroupEl({ label: "Model", forId: "llm-model", control: el("input", { type: "text", id: "llm-model", class: "mono", value: llm.model, on: { change: setField("model", "llama3.2") } }) }),
        fieldGroupEl({ label: "API key", forId: "llm-api-key", control: el("input", { type: "password", id: "llm-api-key", class: "mono", value: llm.api_key, placeholder: "Optional", on: { change: setField("api_key") } }) }))));
}

export function renderSettings(actions) {
  const body = document.getElementById("settings-body");
  if (!body || !state.engineConfig) return;
  const cfg = state.engineConfig;
  const presetOpts = [...Object.keys(state.presets).sort(), "CUSTOM"];
  const presetSection = el("div", { class: "settings-section" },
    el("h3", { class: "settings-section-title", text: "Tradition Preset" }),
    el("div", { class: "setting-item" },
      el("div", { class: "field-label" }, el("span", { text: "Active preset" }), badgeEl("ADR-008", "badge-teal")),
      selectEl({ id: "cfg-preset", value: cfg.preset, options: presetOpts, ariaLabel: "Active preset", onChange: (e) => actions.selectPreset(e.target.value) })));
  const groups = SECTIONS.map(([title, defs]) => el("div", { class: "settings-section" },
    el("h3", { class: "settings-section-title", text: title }),
    defs.map((d) => settingItemEl(d, cfg, actions))));
  mount(body, presetSection, groups, aiProviderSectionEl(actions));
}

export function openSettingsDrawer() {
  document.getElementById("settings-drawer")?.classList.add("open");
}

export function closeSettingsDrawer() {
  document.getElementById("settings-drawer")?.classList.remove("open");
}
