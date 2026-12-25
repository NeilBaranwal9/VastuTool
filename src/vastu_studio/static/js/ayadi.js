// Classical Ayadi Shadvarga (BK-01) & Navapadartha (BK-06) Calculator.

import { el, mount } from "./dom.js";
import { state, statusBadgeClass } from "./state.js";
import { badgeEl, dataTableEl, fieldGroupEl, selectEl, statusBannerEl } from "./ui_kit.js";

const UNITS = ["FEET", "METERS", "INCHES", "CM", "HASTA", "ANGULA"];
const HASTAS = ["ACHARYA_18IN", "VKP_24IN", "MAYAMATA_72CM", "CUSTOM_CM"];
const C_PARAMS = ["CIRCUMFERENCE", "THICKNESS", "HEIGHT"];
const AAY_MODES = ["PIND_TIMES_9_MOD_8", "PIND_MOD_8"];

function kpiTilesEl(items) {
  return el("div", { class: "ayadi-kpi-grid" }, items.map(([lbl, val, meta, st]) => el("div", { class: "kpi-tile" },
    el("div", { class: "field-label" }, el("span", { text: lbl }), badgeEl(st, statusBadgeClass(st))),
    el("div", { class: "kpi-figure", text: String(val) }),
    el("div", { class: "kpi-meta", text: meta }))));
}

function navaItems(n) {
  return [
    ["Aay", `${n.aay} (${n.aay_name})`, `${n.aay_direction} | ${n.aay_outcome}`, n.aay_auspicious ? "IDEAL" : "DEFECT"],
    ["Vaar", n.vaar, n.vaar_day, n.vaar_auspicious ? "IDEAL" : "DEFECT"],
    ["Ansh", n.ansh, n.ansh_planet, n.ansh_auspicious ? "IDEAL" : "CONDITIONAL"],
    ["Dravya", n.dravya, n.dravya_name, "FORMULA"],
    ["Rinh", n.rinh, n.aay_gt_rinh ? "Aay > Rinh" : "Rinh >= Aay", n.aay_gt_rinh ? "IDEAL" : "DEFECT"],
    ["Nakshatra", n.nakshatra, "mod 27", "FORMULA"],
    ["Tithi", n.tithi, n.tithi_auspicious ? "Auspicious" : "Inauspicious", n.tithi_auspicious ? "IDEAL" : "DEFECT"],
    ["Yog", n.yog, "mod 27", "FORMULA"],
    ["Aayu", `${n.aayu} yr`, "mod 120", "FORMULA"],
  ];
}

function navapadarthaCardEl(nava) {
  if (!nava) return null;
  const scopeBadge = badgeEl(nava.in_scope_11_to_32_hasta ? "11-32 hasta" : "Outside 11-32", nava.in_scope_11_to_32_hasta ? "badge-ideal" : "badge-medium");
  return el("div", { class: "card" },
    el("div", { class: "field-label" },
      el("h3", { class: "card-title", text: "9-Parameter Navapadartha (BK-06 Vishwakarma Prakash)" }),
      el("div", { style: "display:flex;gap:6px;flex-wrap:wrap;align-items:center;" }, badgeEl(`${nava.vkp_aay_formula_mode} ${nava.aay_citation}`, "badge-champagne"), scopeBadge)),
    el("div", { class: "mono", style: "font-size:12px;color:var(--text-secondary);" },
      "Pind (L×B): ", el("strong", { style: "color:var(--accent-secondary);", text: `${nava.length_hasta_int} × ${nava.breadth_hasta_int} = ${nava.pind}` }),
      ` sq hasta (${nava.hasta_standard}, ${nava.hasta_cm} cm) | Core: `,
      badgeEl(nava.core_pass ? "PASS" : "FAIL", nava.core_pass ? "badge-ideal" : "badge-critical")),
    kpiTilesEl(navaItems(nava)));
}

function shadvargaCardEl(p, actions) {
  const items = [
    ["Aya", p.aya, p.aya_meaning, p.aya_status], ["Vyaya", p.vyaya, p.vyaya_meaning, p.vyaya_status],
    ["Aya / Vyaya", `${p.aya} / ${p.vyaya}`, p.aya_vs_vyaya_status, p.aya_vs_vyaya_status],
    ["Rksa", p.rksa, p.rksa % 2 === 1 ? "Odd (auspicious)" : "Even", p.rksa_status],
    ["Yoni", `${p.yoni} (${p.yoni_name})`, `Facing ${p.yoni_direction}`, p.yoni_status],
    ["Vara", p.vara ?? "n/a", p.vara_day || "Needs height/thickness", p.vara_status],
    ["Tithi", p.tithi ?? "n/a", p.tithi_name || "Needs height/thickness", p.tithi_status],
    ["Vayas", `${p.vayas} yr`, "Age remainder", "FORMULA"],
  ];
  return el("div", { class: "card" },
    el("div", { class: "field-label" },
      el("h3", { class: "card-title", text: "Shadvarga Remainders & Verdicts (BK-01)" }),
      el("div", { style: "display:flex;gap:6px;flex-wrap:wrap;align-items:center;" },
        badgeEl(`${p.hasta_standard} (${p.hasta_cm} cm)`, "badge-champagne"),
        badgeEl(`c = ${p.c_parameter_used} ${p.c_citation}`, "badge-neutral"),
        el("button", { class: "btn btn-sm btn-accent", id: "btn-explain-ayadi", type: "button", text: "Explain Ayadi", on: { click: () => actions.explainFocus("ayadi", "summary") } }))),
    el("div", { class: "mono", style: "font-size:12px;color:var(--text-secondary);" },
      "Footprint: ", el("strong", { style: "color:var(--accent-secondary);", text: `${p.length_hasta} hasta` }),
      ` (int ${p.length_hasta_int}) × `, el("strong", { style: "color:var(--accent-secondary);", text: `${p.breadth_hasta} hasta` }),
      ` (int ${p.breadth_hasta_int}) | Core four: `, badgeEl(p.core_pass ? "PASS" : "FAIL", p.core_pass ? "badge-ideal" : "badge-critical")),
    kpiTilesEl(items));
}

function comparisonCardEl(comp) {
  const rows = ["ACHARYA_18IN", "VKP_24IN", "MAYAMATA_72CM"].map((std) => {
    const r = comp?.[std];
    if (!r) return null;
    const vals = [std, r.hasta_cm, r.angula_cm, r.length_hasta, r.breadth_hasta, r.aya, r.vyaya, `${r.yoni} (${r.yoni_name})`, r.vara ?? "n/a", r.tithi ?? "n/a"];
    return el("tr", {}, vals.map((v) => el("td", { class: "mono", text: String(v) })));
  });
  return el("div", { class: "card" },
    el("div", { class: "field-label" }, el("h3", { class: "card-title", text: "ADR-002 / ADR-010 Hasta Standard Comparison" }), badgeEl("45.72 / 60.96 / 72.0 cm", "badge-champagne")),
    dataTableEl(["Standard", "Hasta (cm)", "Angula (cm)", "L (hasta)", "B (hasta)", "Aya", "Vyaya", "Yoni", "Vara", "Tithi"], rows));
}

function numField({ label, id, key, placeholder, step = 0.1 }) {
  const onChange = (e) => { state.ayadiForm[key] = e.target.value === "" && placeholder ? "" : Number(e.target.value); };
  return fieldGroupEl({ label, forId: id, control: el("input", { type: "number", step, min: 0.1, id, class: "mono", value: state.ayadiForm[key], placeholder, on: { change: onChange } }) });
}

function formCardEl(actions) {
  const f = state.ayadiForm;
  const sel = (label, id, key, opts, rerender = false) => fieldGroupEl({
    label, forId: id,
    control: selectEl({ id, value: f[key], options: opts, onChange: (e) => { f[key] = e.target.value; if (rerender) renderAyadi(actions); } }),
  });
  const custom = f.hasta_standard === "CUSTOM_CM" ? el("div", { style: "max-width:240px;" }, numField({ label: "Custom Hasta (cm)", id: "ay-custom", key: "custom_hasta_cm" })) : null;
  return el("div", { class: "card" },
    el("div", { class: "ayadi-form-grid" },
      numField({ label: "Length", id: "ay-length", key: "length" }), numField({ label: "Width", id: "ay-width", key: "width" }),
      sel("Unit", "ay-unit", "unit", UNITS), sel("Hasta standard", "ay-hasta", "hasta_standard", HASTAS, true),
      numField({ label: "Height (optional)", id: "ay-height", key: "height", placeholder: "For c=HEIGHT" }),
      numField({ label: "Thickness (optional)", id: "ay-thick", key: "thickness", placeholder: "For c=THICKNESS" }),
      sel("Parameter c", "ay-cparam", "ayadi_c_parameter", C_PARAMS), sel("BK-06 Aay mode", "ay-aaymode", "vkp_aay_formula_mode", AAY_MODES)),
    custom);
}

export function renderAyadi(actions) {
  const root = document.getElementById("ayadi-root");
  if (!root) return;
  const res = state.ayadiResult;
  const outputs = res?.primary
    ? [shadvargaCardEl(res.primary, actions), navapadarthaCardEl(res.navapadartha_9), comparisonCardEl(res.comparison)]
    : [statusBannerEl("Enter dimensions and run calculation to evaluate Manasara Shadvarga (BK-01) and Vishwakarma Navapadartha (BK-06).")];
  mount(root,
    el("div", { class: "page-header" },
      el("div", {}, el("h1", { class: "page-title", text: "Ayadi Shadvarga & Navapadartha" }), el("p", { class: "page-desc", text: "Manasara 6-parameter Shadvarga (BK-01) and Vishwakarma Prakash 9-parameter Pind Ayadi (BK-06) with ADR-002/003/009/010 controls." })),
      el("div", { style: "display:flex;gap:8px;" },
        el("button", { class: "btn", id: "btn-ayadi-sync", type: "button", text: "Sync floor plan", on: { click: () => actions.syncAyadiFromPlot() } }),
        el("button", { class: "btn btn-primary", id: "btn-ayadi-calc", type: "button", text: "Calculate Ayadi", on: { click: () => actions.runAyadi() } }))),
    formCardEl(actions), outputs);
}
