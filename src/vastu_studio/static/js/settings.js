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

function testStatusBadgeEl() {
  if (state.llmTesting) return badgeEl("Testing...", "badge-info");
  const r = state.llmTestResult;
  if (!r) return badgeEl("Offline default", "badge-ideal");
  if (r.ok) return badgeEl(`Connected · ${r.latency_ms} ms`, "badge-ideal");
  return badgeEl("Connection failed", "badge-critical");
}

function providerPresetRowEl(actions) {
  const presets = state.explainStatus?.provider_presets || [];
  if (!presets.length) return null;
  const pick = (p) => {
    const patch = p.id === "custom" ? {} : { base_url: p.base_url, model: p.model };
    if (p.id !== "custom") { actions.updateLlmConfig(patch); renderSettings(actions); }
  };
  return el("div", { class: "provider-presets" }, presets.map((p) => el("button", {
    class: "btn btn-sm", type: "button", data: { llmPreset: p.id }, text: p.label,
    on: { click: () => pick(p) },
  })));
}

function aiProviderSectionEl(actions) {
  const llm = state.llmConfig;
  const setField = (key, fallback = "") => (e) => {
    const raw = key === "api_key" ? e.target.value : key === "temperature" ? Number(e.target.value) : (e.target.value.trim() || fallback);
    actions.updateLlmConfig({ [key]: raw });
  };
  const keyInput = el("input", {
    type: state.llmShowKey ? "text" : "password", id: "llm-api-key", class: "mono",
    value: llm.api_key, placeholder: "Optional (browser only)", on: { change: setField("api_key") },
  });
  const keyCtrl = el("div", { class: "key-row" }, keyInput, el("button", {
    class: "btn btn-sm", id: "btn-toggle-key", type: "button",
    text: state.llmShowKey ? "Hide" : "Show", on: { click: () => actions.toggleLlmKeyVisibility() },
  }));
  const errNote = state.llmTestResult?.error ? el("div", { class: "status-banner error", id: "llm-test-error", text: state.llmTestResult.error }) : null;
  return el("div", { class: "settings-section" },
    el("h3", { class: "settings-section-title", text: "AI Explainer Provider" }),
    el("div", { class: "setting-item", style: "border-color:var(--accent-primary-border);" },
      el("div", { class: "field-label" }, el("span", { text: "OpenAI-compatible / Ollama" }), testStatusBadgeEl()),
      el("div", { style: "font-size:11px;color:var(--text-secondary);", text: "Stored only in browser localStorage; never exported into .vastu.json." }),
      providerPresetRowEl(actions),
      fieldGroupEl({ label: "Base URL", forId: "llm-base-url", control: el("input", { type: "text", id: "llm-base-url", class: "mono", value: llm.base_url, placeholder: "Blank for offline mode", on: { change: setField("base_url") } }) }),
      el("div", { class: "row-2" },
        fieldGroupEl({ label: "Model", forId: "llm-model", control: el("input", { type: "text", id: "llm-model", class: "mono", value: llm.model, on: { change: setField("model", "llama3.2") } }) }),
        fieldGroupEl({ label: "Temp (0.0-0.3)", forId: "llm-temp", control: el("input", { type: "number", id: "llm-temp", class: "mono", min: 0, max: 0.3, step: 0.05, value: llm.temperature ?? 0.1, on: { change: setField("temperature", 0.1) } }) })),
      fieldGroupEl({ label: "API key", forId: "llm-api-key", control: keyCtrl }),
      errNote,
      el("div", { class: "row-2" },
        el("button", { class: "btn btn-sm btn-accent", id: "btn-test-llm", type: "button", disabled: state.llmTesting, text: "Test Connection", on: { click: () => actions.testLlmConnection() } }),
        el("button", { class: "btn btn-sm btn-danger", id: "btn-clear-llm", type: "button", text: "Clear Credentials", on: { click: () => actions.clearLlmCredentials() } }))));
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
