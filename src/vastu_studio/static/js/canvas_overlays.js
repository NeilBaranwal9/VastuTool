// SVG polar math, plot bounds, Shakti Chakra, 81-Pada, 32-Pada, Devtas, North needle.

import { svgEl } from "./dom.js";
import { state } from "./state.js";

const ZONE_ELEMENT_FILL = {
  N: "var(--zone-water-fill)", NNE: "var(--zone-water-fill)", NE: "var(--zone-water-fill)", NNW: "var(--zone-water-fill)",
  ENE: "var(--zone-air-fill)", E: "var(--zone-air-fill)", ESE: "var(--zone-air-fill)",
  SE: "var(--zone-fire-fill)", SSE: "var(--zone-fire-fill)", S: "var(--zone-fire-fill)",
  SSW: "var(--zone-earth-fill)", SW: "var(--zone-earth-fill)",
  WSW: "var(--zone-space-fill)", W: "var(--zone-space-fill)", WNW: "var(--zone-space-fill)", NW: "var(--zone-space-fill)",
};
const CARDINALS = new Set(["N", "E", "S", "W"]);

export function polarToSvg(frame, r, vastuDeg) {
  const rad = ((vastuDeg + frame.effNorth) * Math.PI) / 180.0;
  return [frame.cx + r * Math.sin(rad), frame.cy - r * Math.cos(rad)];
}

export function wedgePath(frame, radii, angles) {
  const [rIn, rOut] = radii;
  const [startDeg, spanDeg] = angles;
  const [x1, y1] = polarToSvg(frame, rOut, startDeg);
  const [x2, y2] = polarToSvg(frame, rOut, startDeg + spanDeg);
  const large = spanDeg > 180 ? 1 : 0;
  if (rIn <= 0) return `M ${frame.cx} ${frame.cy} L ${x1} ${y1} A ${rOut} ${rOut} 0 ${large} 1 ${x2} ${y2} Z`;
  const [x3, y3] = polarToSvg(frame, rIn, startDeg + spanDeg);
  const [x4, y4] = polarToSvg(frame, rIn, startDeg);
  return `M ${x1} ${y1} A ${rOut} ${rOut} 0 ${large} 1 ${x2} ${y2} L ${x3} ${y3} A ${rIn} ${rIn} 0 ${large} 0 ${x4} ${y4} Z`;
}

export function plotBounds(verts) {
  const xs = verts.map((v) => v[0]);
  const ys = verts.map((v) => -v[1]);
  const minX = Math.min(...xs), maxX = Math.max(...xs);
  const minY = Math.min(...ys), maxY = Math.max(...ys);
  return { minX, maxX, minY, maxY, w: Math.max(maxX - minX, 1), h: Math.max(maxY - minY, 1) };
}

export function zoneMidpointAngle(zoneCode) {
  const z = state.overlay?.zone_wedges?.find((w) => w.zone_code === zoneCode);
  return z ? z.start_deg + z.span_deg / 2 : 0;
}

export function renderZoneOverlays(root, frame) {
  const wedges = state.overlays.shaktiChakra ? state.overlay?.zone_wedges : null;
  if (!wedges) return;
  const g = svgEl("g", { class: "overlay-shakti", "data-layer": "shakti-16" }, root);
  for (const w of wedges) drawZoneWedge(g, frame, w);
}

function drawZoneWedge(g, frame, w) {
  const isCard = CARDINALS.has(w.zone_code);
  const r = frame.rBase;
  svgEl("path", {
    d: wedgePath(frame, [0, r * 1.14], [w.start_deg, w.span_deg]),
    fill: ZONE_ELEMENT_FILL[w.zone_code] || "var(--zone-space-fill)",
    stroke: isCard ? "var(--spoke-cardinal)" : "var(--spoke-minor)",
    "stroke-width": r * (isCard ? 0.0055 : 0.0032),
    "data-zone": w.zone_code,
  }, g);
  const [lx, ly] = polarToSvg(frame, r * 1.07, w.start_deg + w.span_deg / 2);
  svgEl("text", {
    x: lx, y: ly, fill: isCard ? "var(--accent-secondary)" : "var(--text-secondary)",
    "font-size": frame.fs, "text-anchor": "middle", "dominant-baseline": "middle",
    "font-family": "var(--font-mono)", "font-weight": isCard ? 500 : 400,
    "paint-order": "stroke", stroke: "var(--bg-canvas)", "stroke-width": r * 0.028,
    "stroke-linejoin": "round", text: w.zone_code,
  }, g);
}

function renderPadvinyaas(root, frame, ov) {
  if (!state.overlays.padvinyaas81) return;
  if (ov.alt_padvinyaas_wedges) {
    const g = svgEl("g", { class: "overlay-81-alt" }, root);
    for (const w of ov.alt_padvinyaas_wedges) {
      const [ex, ey] = polarToSvg(frame, frame.rBase * 1.24, w.start_deg);
      svgEl("line", { x1: frame.cx, y1: frame.cy, x2: ex, y2: ey, stroke: "var(--accent-secondary)", "stroke-width": frame.rBase * 0.004, "stroke-dasharray": `${frame.rBase * 0.02} ${frame.rBase * 0.015}` }, g);
    }
    return;
  }
  if (state.analytics?.grids?.grid_81) return;
  const verts = state.propertyInput?.plot?.polygon_vertices;
  if (!verts) return;
  const b = plotBounds(verts);
  const g = svgEl("g", { class: "overlay-9x9-grid" }, root);
  for (let i = 1; i < 9; i += 1) {
    const x = b.minX + (b.w * i) / 9;
    const y = b.minY + (b.h * i) / 9;
    svgEl("line", { x1: x, y1: b.minY, x2: x, y2: b.maxY, stroke: "var(--verdict-info)", opacity: 0.35, "stroke-width": frame.rBase * 0.003 }, g);
    svgEl("line", { x1: b.minX, y1: y, x2: b.maxX, y2: y, stroke: "var(--verdict-info)", opacity: 0.35, "stroke-width": frame.rBase * 0.003 }, g);
  }
}

function renderPadas32(root, frame, ov) {
  if (!state.overlays.padas32 || !ov.pada_wedges) return;
  const g = svgEl("g", { class: "overlay-padas-32" }, root);
  for (const p of ov.pada_wedges) {
    svgEl("path", {
      d: wedgePath(frame, [frame.rBase * 1.14, frame.rBase * 1.24], [p.start_deg, p.span_deg]),
      fill: "var(--pada-band-fill)", stroke: "var(--spoke-minor)", "stroke-width": frame.rBase * 0.0026,
    }, g);
    const [px, py] = polarToSvg(frame, frame.rBase * 1.19, p.start_deg + p.span_deg / 2);
    svgEl("text", { x: px, y: py, fill: "var(--text-muted)", "font-size": frame.fs * 0.58, "text-anchor": "middle", "dominant-baseline": "middle", "font-family": "var(--font-mono)", text: p.pada_32 }, g);
  }
}

function renderDevtas45(root, frame, ov) {
  if (!state.overlays.devtas45 || !ov.devta_45_mappings?.length) return;
  const g = svgEl("g", { class: "overlay-devtas" }, root);
  const outer = ov.devta_45_mappings.filter((d) => d.ring === "Outer");
  outer.forEach((dev, idx) => {
    const [dx, dy] = polarToSvg(frame, frame.rBase * 0.94, (idx * 360) / outer.length);
    const dot = svgEl("circle", { cx: dx, cy: dy, r: frame.rBase * 0.015, fill: dev.needs_care ? "var(--verdict-medium)" : "var(--accent-primary)", opacity: 0.85 }, g);
    svgEl("title", { text: `${dev.index}. ${dev.name} (${dev.role})` }, dot);
  });
}

function renderNorthNeedle(root, frame) {
  const [nx, ny] = polarToSvg(frame, frame.rBase * 1.32, 0);
  svgEl("line", { x1: frame.cx, y1: frame.cy, x2: nx, y2: ny, stroke: "var(--accent-secondary)", "stroke-width": frame.rBase * 0.006, "stroke-dasharray": `${frame.rBase * 0.024} ${frame.rBase * 0.016}` }, root);
  svgEl("circle", { cx: nx, cy: ny, r: frame.rBase * 0.036, fill: "var(--bg-canvas)", stroke: "var(--accent-secondary)", "stroke-width": frame.rBase * 0.007 }, root);
  svgEl("text", { x: nx, y: ny, fill: "var(--accent-secondary)", "font-size": frame.fs * 0.72, "font-weight": 500, "text-anchor": "middle", "dominant-baseline": "middle", "font-family": "var(--font-mono)", text: "N" }, root);
}

export function renderSecondaryOverlays(root, frame) {
  if (!state.overlay) return;
  renderPadvinyaas(root, frame, state.overlay);
  renderPadas32(root, frame, state.overlay);
  renderDevtas45(root, frame, state.overlay);
  renderNorthNeedle(root, frame);
}

export function renderBrahmasthan(root, frame) {
  if (!state.overlays.brahmasthan) return;
  const col = state.overlay?.centroid_inside_polygon === false ? "var(--verdict-critical)" : "var(--accent-secondary)";
  const arm = frame.rBase * 0.052;
  svgEl("circle", { cx: frame.cx, cy: frame.cy, r: frame.rBase * 0.024, fill: "var(--bg-canvas)", stroke: col, "stroke-width": frame.rBase * 0.008 }, root);
  svgEl("line", { x1: frame.cx - arm, y1: frame.cy, x2: frame.cx + arm, y2: frame.cy, stroke: col, "stroke-width": frame.rBase * 0.006 }, root);
  svgEl("line", { x1: frame.cx, y1: frame.cy - arm, x2: frame.cx, y2: frame.cy + arm, stroke: col, "stroke-width": frame.rBase * 0.006 }, root);
}
