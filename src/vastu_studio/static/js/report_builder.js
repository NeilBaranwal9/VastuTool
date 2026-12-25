// White-Label Branded Consultant Report Modal + Print PDF / Standalone Offline HTML export.

import { buildElementDonutSvg } from "./charts_svg.js";
import { getSwatchMeta } from "./color_swatches.js";
import { el, mount } from "./dom.js";
import { saveBrandConfig, state } from "./state.js";
import { fieldGroupEl } from "./ui_kit.js";

const REPORT_MODULE_DEFS = [
  ["cover", "Cover & Executive Summary"],
  ["blueprint", "Blueprint Snapshot (Active Overlays)"],
  ["center_marma", "Dual Center & Marmsthan Analysis"],
  ["charts", "Space Charts (8/16-Zone + 5-Element Donut)"],
  ["entrances", "32-Entrance Analysis Report"],
  ["devtas", "45-Devta Energy Table"],
  ["colors", "Room Colour Swatches & HEX Codes"],
  ["remedies", "Prioritized Remedies & Safety Notes"],
  ["ayadi", "Ayadi Shadvarga & Navapadartha"],
  ["verdicts", "Cited Verdicts Appendix"],
];

function tbl(headers, rows) {
  return el("table", { class: "print-table" },
    el("thead", {}, el("tr", {}, headers.map((h) => el("th", { text: h })))),
    el("tbody", {}, rows));
}

function swatchTd(codes) {
  const nodes = [];
  (codes || []).forEach((c, i) => {
    const m = getSwatchMeta(c);
    if (i > 0) nodes.push(", ");
    nodes.push(el("span", { class: "print-swatch", style: `background:${m.hex};` }), `${m.name} (${m.hex})`);
  });
  return el("td", {}, nodes.length ? nodes : "None");
}

function coverSection(rep, brand) {
  const m = rep.summary_metrics, cfg = rep.active_config;
  const logo = brand.logoDataUrl ? el("img", { src: brand.logoDataUrl, alt: "Practice logo", class: "print-logo" }) : null;
  return el("section", { class: "print-sec" },
    el("div", { class: "print-header" },
      el("div", { style: "display:flex;align-items:center;gap:12px;" }, logo,
        el("div", {}, el("h1", { text: brand.companyName || "VastuTool Architectural Audit" }),
          el("div", { text: `${brand.consultantName || "Consultant"} | ${brand.contact || ""}` }))),
      el("div", { class: "mono", style: "text-align:right;" }, el("div", { text: brand.assessmentDate || "" }), el("div", { text: `Preset: ${cfg.preset}` }))),
    el("p", {}, el("strong", { text: `Client: ${brand.clientName || state.projectName}` }), ` | Property: ${brand.propertyAddress || state.activeFixtureName} | Balance: ${m.balance_verdict}`),
    el("p", { class: "mono" }, `Merit: ${m.merit_count} | Demerit: ${m.demerit_count} | Crit: ${m.severity_counts.CRITICAL} | High: ${m.severity_counts.HIGH} | Med: ${m.severity_counts.MEDIUM} | SHA: ${rep.rules_registry_sha256.slice(0, 12)}`));
}

function centerMarmaSection(an) {
  if (!an) return null;
  const c = an.center_analysis, m = an.marmsthan;
  return el("section", { class: "print-sec" }, el("h2", { text: "Dual Center & Marmsthan Analysis" }),
    el("p", { class: "mono" }, `Mass Centroid: (${c.mass_centroid_xy.join(", ")}) | Geo Center: (${c.geometric_center_xy.join(", ")}) | Offset: ${c.center_offset_units} (${c.offset_pct_of_diagonal}% diag)`),
    el("p", { class: "mono" }, `Marma: ${m.marma_size_in} in | Vansh: ${m.vansh_width_in} in | Shira: ${m.shira_width_in} in | Impacts: ${(m.marma_impacts || []).length}`));
}

function chartsSection(an) {
  if (!an) return null;
  const zRows = (an.zones_16 || []).map((z) => el("tr", {}, el("td", { text: z.code }), el("td", { text: `${z.area_share_pct.toFixed(2)}%` }), el("td", { text: z.balance_flag })));
  const eRows = (an.elements_5 || []).map((e) => el("tr", {}, el("td", { text: e.element }), el("td", { text: `${e.area_share_pct.toFixed(2)}%` }), el("td", { text: `${e.ideal_pct}%` }), el("td", { text: e.status })));
  return el("section", { class: "print-sec" }, el("h2", { text: "Space Charts (16-Zone & 5-Element)" }),
    el("div", { style: "display:flex;gap:16px;align-items:center;" }, buildElementDonutSvg(an.elements_5, 132), tbl(["Element", "Actual", "Ideal", "Status"], eRows)),
    tbl(["Zone", "Share", "Flag"], zRows));
}

function entrancesSection(an) {
  if (!an) return null;
  const rows = (an.padas_32 || []).map((p) => el("tr", {}, el("td", { text: p.pada_32 }), el("td", { text: p.verdict }), el("td", { text: `${p.area_share_pct.toFixed(2)}%` }), el("td", { text: p.rule_id }), el("td", { text: p.effect_summary })));
  return el("section", { class: "print-sec" }, el("h2", { text: "32-Entrance Analysis" }), tbl(["Pada", "Verdict", "Share", "Rule", "Summary"], rows));
}

function devtasSection(an) {
  if (!an) return null;
  const rows = (an.devtas_45 || []).map((d) => el("tr", {}, el("td", { text: `#${d.index}` }), el("td", { text: d.name }), el("td", { text: d.ring }), el("td", { text: d.pada_32 || d.zones.join("/") }), el("td", { text: `${Number(d.area_share_pct).toFixed(2)}%` })));
  return el("section", { class: "print-sec" }, el("h2", { text: "45-Devta Energy Table" }), tbl(["#", "Devta", "Ring", "Zone", "Area %"], rows));
}

function colorsSection(rep) {
  const rows = (rep.room_color_recommendations || []).map((r) => el("tr", {}, el("td", { text: r.room_id }), el("td", { text: `${r.zone_16} (${r.element_5})` }), swatchTd(r.allowed_colors), swatchTd(r.forbidden_colors)));
  return el("section", { class: "print-sec" }, el("h2", { text: "Room Colour Recommendations" }), tbl(["Room", "Zone", "Allowed", "Incompatible"], rows));
}

function remediesSection(rep) {
  const rows = (rep.remedy_plan || []).map((r) => el("tr", {}, el("td", { text: `P${r.priority}` }), el("td", { text: r.remedy_type }), el("td", { text: r.description }), el("td", { text: r.cross_rule_conflict_flag ? "YES" : "No" })));
  return el("section", { class: "print-sec" }, el("h2", { text: "Prioritized Remedies" }), tbl(["Priority", "Type", "Description", "Conflict"], rows.length ? rows : [el("tr", {}, el("td", { colspan: 4, text: "No active remedies." }))]));
}

function ayadiSection(rep) {
  const ay = rep.ayadi_summary;
  if (!ay) return null;
  return el("section", { class: "print-sec" }, el("h2", { text: "Ayadi Shadvarga Summary" }), el("p", { class: "mono" }, `Hasta: ${ay.hasta_standard} | Aya: ${ay.aya} | Vyaya: ${ay.vyaya} | Yoni: ${ay.yoni} (${ay.yoni_name || ""}) | Vara: ${ay.vara ?? "n/a"} | Tithi: ${ay.tithi ?? "n/a"}`));
}

function verdictsSection(rep) {
  const rows = (rep.rule_verdicts || []).filter((v) => v.status !== "NOT_APPLICABLE").slice(0, 80).map((v) => el("tr", {}, el("td", { text: v.rule_id }), el("td", { text: v.status }), el("td", { text: v.severity }), el("td", { text: v.citation }), el("td", { text: v.verbatim_quote })));
  return el("section", { class: "print-sec" }, el("h2", { text: "Cited Verdicts Appendix" }), tbl(["Rule", "Status", "Severity", "Citation", "Source Quote"], rows));
}

function blueprintSnapshotSection() {
  const svgClone = document.getElementById("cad-svg")?.cloneNode(true);
  if (!svgClone) return null;
  svgClone.removeAttribute("id");
  return el("section", { class: "print-sec" }, el("h2", { text: "Blueprint Snapshot" }), el("div", { class: "print-svg-wrap" }, svgClone));
}

const SECTION_FACTORIES = [
  ["cover", (rep) => coverSection(rep, state.brandConfig)],
  ["blueprint", () => blueprintSnapshotSection()],
  ["center_marma", (_rep, an) => centerMarmaSection(an)],
  ["charts", (_rep, an) => chartsSection(an)],
  ["entrances", (_rep, an) => entrancesSection(an)],
  ["devtas", (_rep, an) => devtasSection(an)],
  ["colors", (rep) => colorsSection(rep)],
  ["remedies", (rep) => remediesSection(rep)],
  ["ayadi", (rep) => ayadiSection(rep)],
  ["verdicts", (rep) => verdictsSection(rep)],
];

export function populatePrintReport() {
  const rep = state.report, host = document.getElementById("print-report");
  if (!rep || !host) return null;
  const nodes = SECTION_FACTORIES.filter(([key]) => state.reportModules[key]).map(([, fn]) => fn(rep, state.analytics));
  mount(host, nodes);
  return host;
}

export function downloadStandaloneHtmlReport() {
  const host = populatePrintReport();
  if (!host) return;
  const css = "body{font-family:system-ui,sans-serif;color:#161D27;background:#fff;padding:24px;font-size:12px}table{width:100%;border-collapse:collapse;margin:8px 0 16px}th,td{border:1px solid #CBD3DC;padding:5px 6px;text-align:left;vertical-align:top}th{background:#F1F4F7}.print-header{display:flex;justify-content:space-between;border-bottom:2px solid #161D27;padding-bottom:8px;margin-bottom:12px}.print-logo{max-height:48px}.print-swatch{display:inline-block;width:10px;height:10px;border:1px solid #46576B;margin-right:4px}.print-svg-wrap svg{max-width:100%;max-height:380px;background:#0B0F14}";
  const serialized = new XMLSerializer().serializeToString(host);
  const doc = `<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><title>VastuTool Report</title><style>${css}</style></head><body>${serialized}</body></html>`;
  const url = URL.createObjectURL(new Blob([doc], { type: "text/html" }));
  const a = el("a", { href: url, download: `${(state.brandConfig.clientName || state.activeFixtureName || "vastutool").replace(/[^a-z0-9_-]/gi, "_")}_report.html` });
  document.body.appendChild(a);
  a.click();
  a.remove();
  URL.revokeObjectURL(url);
}

function brandInput(key, label, placeholder = "") {
  return fieldGroupEl({
    label, forId: `brand-${key}`,
    control: el("input", {
      type: key === "assessmentDate" ? "date" : "text", id: `brand-${key}`,
      value: state.brandConfig[key] || "", placeholder,
      on: { input: (e) => { state.brandConfig[key] = e.target.value; saveBrandConfig(state.brandConfig); } },
    }),
  });
}

export function renderReportBuilder(actions) {
  const body = document.getElementById("report-modal-body");
  if (!body) return;
  const logoInput = el("label", { class: "btn btn-sm", style: "cursor:pointer;" }, "Upload Logo", el("input", { type: "file", id: "brand-logo-input", accept: "image/png,image/jpeg,image/svg+xml", hidden: true, on: { change: (e) => actions.uploadBrandLogo(e.target.files?.[0]) } }));
  const logoPreview = state.brandConfig.logoDataUrl ? el("img", { src: state.brandConfig.logoDataUrl, alt: "Logo preview", class: "brand-logo-preview" }) : null;
  const modChecks = REPORT_MODULE_DEFS.map(([k, lbl]) => el("label", { class: "toggle-item" }, el("span", { text: lbl }), el("input", { type: "checkbox", checked: Boolean(state.reportModules[k]), data: { reportMod: k }, on: { change: (e) => actions.toggleReportModule(k, e.target.checked) } })));
  mount(body,
    el("div", { class: "row-2" }, brandInput("companyName", "Company / Practice Name", "e.g. Studio Vastu"), brandInput("consultantName", "Consultant Name", "Architect / Advisor")),
    el("div", { class: "row-2" }, brandInput("contact", "Phone / Email / Website"), brandInput("assessmentDate", "Assessment Date")),
    el("div", { class: "row-2" }, brandInput("clientName", "Client Name"), brandInput("propertyAddress", "Property Address")),
    el("div", { style: "display:flex;align-items:center;gap:8px;" }, logoInput, logoPreview, state.brandConfig.logoDataUrl ? el("button", { class: "btn btn-sm btn-danger", type: "button", text: "Clear", on: { click: () => actions.updateBrand({ logoDataUrl: "" }) } }) : null),
    el("div", { class: "field-label", text: "Selectable Report Modules" }),
    el("div", { class: "row-2" }, modChecks),
    el("div", { class: "row-2", style: "margin-top:8px;" },
      el("button", { class: "btn btn-primary", id: "btn-generate-branded-pdf", type: "button", text: "Generate Branded PDF (Print)", on: { click: () => { populatePrintReport(); window.print(); } } }),
      el("button", { class: "btn btn-accent", id: "btn-download-html-report", type: "button", text: "Export Report HTML", on: { click: () => downloadStandaloneHtmlReport() } })));
}
