// Interactive 32-Pada SVG Entrance Compass & rule-grounded inspector card.

import { el, svgEl } from "./dom.js";
import { state, statusBadgeClass } from "./state.js";
import { badgeEl, statusBannerEl } from "./ui_kit.js";

const VERDICT_FILL = {
  IDEAL: "var(--verdict-ideal-bg)", ACCEPTABLE: "var(--accent-primary-soft)",
  CONDITIONAL: "var(--verdict-medium-bg)", DEFECT: "var(--verdict-critical-bg)",
};
const VERDICT_STROKE = {
  IDEAL: "var(--verdict-ideal)", ACCEPTABLE: "var(--accent-primary)",
  CONDITIONAL: "var(--verdict-medium)", DEFECT: "var(--verdict-critical)",
};

function polarPt(cx, cy, r, deg) {
  const rad = (deg * Math.PI) / 180.0;
  return [cx + r * Math.sin(rad), cy - r * Math.cos(rad)];
}

function ringWedgePath(cx, cy, radii, angles) {
  const [rIn, rOut] = radii;
  const [st, sp] = angles;
  const [x1, y1] = polarPt(cx, cy, rOut, st);
  const [x2, y2] = polarPt(cx, cy, rOut, st + sp);
  const [x3, y3] = polarPt(cx, cy, rIn, st + sp);
  const [x4, y4] = polarPt(cx, cy, rIn, st);
  return `M ${x1} ${y1} A ${rOut} ${rOut} 0 0 1 ${x2} ${y2} L ${x3} ${y3} A ${rIn} ${rIn} 0 0 0 ${x4} ${y4} Z`;
}

function drawPadaWedge(svg, p, placedSet, actions) {
  const cx = 130, cy = 130, isSel = state.selectedPada === p.pada_32;
  const g = svgEl("g", { class: "pada-wedge", style: "cursor:pointer", "data-pada-wedge": p.pada_32 }, svg);
  svgEl("path", {
    d: ringWedgePath(cx, cy, [76, 114], [p.start_deg, p.span_deg]),
    fill: VERDICT_FILL[p.verdict] || "var(--bg-elevated)",
    stroke: isSel ? "var(--text-primary)" : (VERDICT_STROKE[p.verdict] || "var(--border-default)"),
    "stroke-width": isSel ? 2.1 : 0.9,
  }, g);
  const [lx, ly] = polarPt(cx, cy, 95, p.start_deg + p.span_deg / 2);
  svgEl("text", { x: lx, y: ly, fill: "var(--text-primary)", "font-size": 7.4, "text-anchor": "middle", "dominant-baseline": "middle", "font-family": "var(--font-mono)", "pointer-events": "none", text: p.pada_32 }, g);
  if (placedSet.has(p.pada_32)) {
    const [px, py] = polarPt(cx, cy, 121, p.start_deg + p.span_deg / 2);
    svgEl("circle", { cx: px, cy: py, r: 3.6, fill: "var(--accent-secondary)", stroke: "var(--bg-app)", "stroke-width": 1 }, g);
  }
  g.addEventListener("click", () => actions.selectPada(p.pada_32));
}

function compassSvgEl(padas, placed, actions) {
  const placedSet = new Set((placed || []).map((e) => e.pada_32));
  const svg = svgEl("svg", { id: "entrance-compass-svg", class: "entrance-compass", viewBox: "0 0 260 260", role: "img", "aria-label": "32-Pada Entrance Compass" });
  svgEl("circle", { cx: 130, cy: 130, r: 122, fill: "var(--bg-app)", stroke: "var(--border-subtle)", "stroke-width": 1 }, svg);
  for (const p of padas || []) drawPadaWedge(svg, p, placedSet, actions);
  svgEl("circle", { cx: 130, cy: 130, r: 66, fill: "var(--bg-panel)", stroke: "var(--border-default)", "stroke-width": 1 }, svg);
  svgEl("text", { x: 130, y: 122, fill: "var(--accent-secondary)", "font-size": 12, "text-anchor": "middle", "font-family": "var(--font-mono)", "font-weight": 500, text: state.selectedPada || "N4" }, svg);
  svgEl("text", { x: 130, y: 138, fill: "var(--text-secondary)", "font-size": 9, "text-anchor": "middle", text: "32 Padas" }, svg);
  return svg;
}

function padaDetailCardEl(pada, actions) {
  if (!pada) return null;
  return el("div", { class: "item-card", id: "pada-detail-card" },
    el("div", { class: "field-label" },
      el("span", { class: "mono", style: "color:var(--text-primary);font-weight:500;", text: `${pada.pada_32} (${pada.start_deg.toFixed(1)}°–${pada.end_deg.toFixed(1)}°)` }),
      badgeEl(pada.verdict, statusBadgeClass(pada.verdict))),
    el("div", { style: "font-size:12px;color:var(--text-primary);", text: pada.effect_summary }),
    el("div", { class: "mono", style: "font-size:10px;color:var(--text-secondary);", text: `Area share: ${pada.area_share_pct.toFixed(2)}% (ideal 3.13%) | ${pada.citation}` }),
    el("div", { class: "quote-box", text: pada.verbatim_quote }),
    el("button", { class: "btn btn-sm btn-accent", type: "button", data: { openPadaRule: pada.rule_id }, text: `Inspect ${pada.rule_id}`, on: { click: () => actions.openRuleInVerdicts(pada.rule_id) } }));
}

export function renderEntranceCompassNodes(actions) {
  const an = state.analytics;
  if (!an) return [statusBannerEl("Computing 32-Pada entrance compass...")];
  const padas = an.padas_32 || [];
  const active = padas.find((p) => p.pada_32 === state.selectedPada) || padas[0];
  const placedTxt = (an.placed_entrances || []).map((e) => `${e.opening_id}: ${e.pada_32} (${e.azimuth_deg}°)`).join(" | ") || "None placed";
  return [
    el("div", { class: "mono", style: "font-size:10px;color:var(--text-secondary);", text: `Placed: ${placedTxt}` }),
    el("div", { style: "display:flex;justify-content:center;" }, compassSvgEl(padas, an.placed_entrances, actions)),
    el("div", { class: "legend-inline" },
      badgeEl("Ideal", "badge-ideal"), badgeEl("Conditional", "badge-medium"), badgeEl("Defect", "badge-critical"), badgeEl("Gold dot = Placed", "badge-champagne")),
    padaDetailCardEl(active, actions),
  ];
}
