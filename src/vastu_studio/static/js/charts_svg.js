// Pure SVG Space Analytics charts: 8/16/32-Zone bars, 5-Element donut, 45-Devta table/chart.

import { el, svgEl } from "./dom.js";
import { state } from "./state.js";
import { badgeEl, dataTableEl, statusBannerEl } from "./ui_kit.js";

const CHART_TABS = [["8", "8-Zone"], ["16", "16-Zone"], ["32", "32-Pada"], ["5e", "5-Element"], ["45d", "45-Devta"]];
const ELEMENT_COLORS = {
  WATER: "var(--verdict-info)", AIR: "var(--accent-primary)", FIRE: "var(--verdict-high)",
  EARTH: "var(--accent-secondary)", SPACE: "var(--text-muted)",
};
const FLAG_STYLE = {
  CUT: { fill: "bar-fill cut", badge: "badge-critical", label: "CUT" },
  EXTENSION: { fill: "bar-fill ext", badge: "badge-medium", label: "EXTENDED" },
  BALANCED: { fill: "bar-fill", badge: "badge-ideal", label: "BALANCED" },
  DEFICIENT: { fill: "bar-fill cut", badge: "badge-critical", label: "LOW" },
  EXCESS: { fill: "bar-fill ext", badge: "badge-medium", label: "HIGH" },
};

function barRowEl(code, pct, flag, meta, onClick) {
  const st = FLAG_STYLE[flag] || FLAG_STYLE.BALANCED;
  const wPct = Math.min(100, (Number(pct || 0) / meta.maxVal) * 100).toFixed(2);
  const attrs = { class: "bar-row", role: onClick ? "button" : null, tabindex: onClick ? 0 : null, data: meta.dataKey ? { [meta.dataKey]: code } : null, on: onClick ? { click: onClick } : null };
  return el("div", attrs,
    el("span", { class: "mono", text: code }),
    el("div", { class: "bar-track" }, el("div", { class: st.fill, style: `width:${wPct}%;` }), el("div", { class: "bar-ref", style: `left:${meta.refPct}%;` })),
    el("span", { class: "mono", style: "text-align:right;", text: `${Number(pct || 0).toFixed(2)}%` }),
    badgeEl(st.label, st.badge, "justify-content:center;"));
}

export function buildZoneBarChartEl(rows, idealPct, opts = {}) {
  const maxVal = Math.max(idealPct * 2, ...rows.map((r) => Number(r.area_share_pct || 0)));
  const meta = { maxVal, refPct: ((idealPct / maxVal) * 100).toFixed(2), dataKey: opts.dataKey || null };
  const list = rows.map((r) => {
    const code = r.code || r.pada_32;
    const click = opts.onPick ? () => opts.onPick(code) : null;
    return barRowEl(code, r.area_share_pct, r.balance_flag, meta, click);
  });
  return el("div", { class: "bar-list" }, list);
}

export function buildElementDonutSvg(elements, size = 168) {
  const r = 56, cx = size / 2, cy = size / 2, circ = 2 * Math.PI * r;
  const svg = svgEl("svg", { class: "donut-svg", viewBox: `0 0 ${size} ${size}`, width: size, height: size, role: "img", "aria-label": "5-Element area share donut chart" });
  svgEl("circle", { cx, cy, r, fill: "none", stroke: "var(--bg-elevated)", "stroke-width": 20 }, svg);
  let offset = 0;
  for (const item of elements || []) {
    const seg = (Number(item.area_share_pct || 0) / 100.0) * circ;
    svgEl("circle", {
      cx, cy, r, fill: "none", stroke: ELEMENT_COLORS[item.element] || "var(--text-muted)", "stroke-width": 20,
      "stroke-dasharray": `${seg.toFixed(2)} ${(circ - seg).toFixed(2)}`, "stroke-dashoffset": (-offset).toFixed(2),
      transform: `rotate(-90 ${cx} ${cy})`,
    }, svg);
    offset += seg;
  }
  svgEl("text", { x: cx, y: cy - 4, fill: "var(--text-primary)", "font-size": 12, "text-anchor": "middle", "font-weight": 500, "font-family": "var(--font-mono)", text: "100%" }, svg);
  svgEl("text", { x: cx, y: cy + 12, fill: "var(--text-secondary)", "font-size": 9, "text-anchor": "middle", text: "5 Elements" }, svg);
  return svg;
}

function elementSectionEl(elements) {
  const rows = (elements || []).map((e) => el("tr", {},
    el("td", {}, el("span", { class: "legend-dot", style: `background:${ELEMENT_COLORS[e.element]};` }), ` ${e.element}`),
    el("td", { class: "mono", text: `${e.area_share_pct.toFixed(2)}%` }),
    el("td", { class: "mono", style: "color:var(--text-secondary);", text: `${e.ideal_pct.toFixed(2)}%` }),
    el("td", {}, badgeEl(e.status, (FLAG_STYLE[e.status] || FLAG_STYLE.BALANCED).badge))));
  return el("div", { class: "chart-stack", id: "chart-5-element" },
    el("div", { class: "donut-wrap" }, buildElementDonutSvg(elements)),
    dataTableEl(["Element", "Actual", "Ideal", "State"], rows));
}

function devtaSectionEl(devtas, actions) {
  const q = (state.devtaSearch || "").trim().toLowerCase();
  const filtered = (devtas || []).filter((d) => !q || `${d.index} ${d.name} ${d.ring} ${d.pada_32}`.toLowerCase().includes(q));
  const search = el("input", { type: "text", id: "devta-search", placeholder: "Search 45 Devtas (name, ring, pada)", value: state.devtaSearch || "", on: { input: (e) => actions.setDevtaSearch(e.target.value) } });
  const rows = filtered.map((d) => el("tr", {},
    el("td", { class: "mono", text: `#${d.index}` }),
    el("td", { text: d.name }),
    el("td", { class: "mono", style: "color:var(--text-secondary);", text: d.ring }),
    el("td", { class: "mono", text: d.pada_32 || d.zones.join("/") }),
    el("td", { class: "mono", text: `${Number(d.area_share_pct).toFixed(2)}%` })));
  return el("div", { class: "chart-stack", id: "chart-45-devta" }, search,
    el("div", { class: "mono", style: "font-size:10px;color:var(--text-secondary);", text: `Scheme: ${devtas?.[0]?.numbering_scheme || "BK-02"} | ${filtered.length} / 45 Devtas` }),
    dataTableEl(["#", "Devta", "Ring", "Zone", "Area %"], rows, "280px"));
}

function centerSummaryCardEl(center) {
  if (!center) return null;
  const off = Number(center.offset_pct_of_diagonal || 0);
  const badge = badgeEl(center.centroid_inside_polygon ? `Offset ${off.toFixed(1)}%` : "Outside plot", center.centroid_inside_polygon ? (off > 3 ? "badge-medium" : "badge-ideal") : "badge-critical");
  return el("div", { class: "item-card" },
    el("div", { class: "field-label" }, el("span", { text: "Dual Center (Brahmasthan)" }), badge),
    el("div", { class: "mono", style: "font-size:10px;color:var(--text-secondary);", text: `Mass: (${center.mass_centroid_xy.join(", ")}) | Geo: (${center.geometric_center_xy.join(", ")})` }));
}

function activeChartBody(tab, an, actions) {
  if (tab === "8") return [el("div", { class: "mono", style: "font-size:10px;color:var(--text-secondary);", text: "Ideal mean: 12.50% (sum = 100%)" }), buildZoneBarChartEl(an.zones_8, 12.5)];
  if (tab === "32") return [el("div", { class: "mono", style: "font-size:10px;color:var(--text-secondary);", text: "Ideal mean: 3.13% (32 padas)" }), buildZoneBarChartEl(an.padas_32, 3.125)];
  if (tab === "5e") return [elementSectionEl(an.elements_5)];
  if (tab === "45d") return [devtaSectionEl(an.devtas_45, actions)];
  return [el("div", { class: "mono", style: "font-size:10px;color:var(--text-secondary);", text: "Ideal mean: 6.25% | Click row to explain" }), buildZoneBarChartEl(an.zones_16, 6.25, { dataKey: "explainZone", onPick: (z) => actions.explainFocus("zone", z) })];
}

export function renderSpaceChartsNodes(actions) {
  const an = state.analytics;
  if (!an) return [statusBannerEl("Computing multi-resolution space analytics...")];
  const tab = state.spaceChartTab || "16";
  const bar = el("div", { class: "chart-tabs", role: "tablist", "aria-label": "Space chart resolution" }, CHART_TABS.map(([id, lbl]) => el("button", {
    class: tab === id ? "chart-tab active" : "chart-tab", type: "button", role: "tab", "aria-selected": String(tab === id),
    data: { chartTab: id }, text: lbl, on: { click: () => actions.setSpaceChartTab(id) },
  })));
  return [centerSummaryCardEl(an.center_analysis), bar, ...activeChartBody(tab, an, actions)];
}
