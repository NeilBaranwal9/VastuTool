// CAD interior walls, windows, freeform labels, placement zone heatmap, and best-spot marker.

import { applySnapAndOrtho, segmentLength } from "./cad_tools.js";
import { wedgePath } from "./canvas_overlays.js";
import { svgEl } from "./dom.js";
import { state } from "./state.js";

export const WALL_THICKNESS = {
  thin: { label: "Thin", px: 1.5, m: 0.10, factor: 0.008 },
  normal: { label: "Normal", px: 2.5, m: 0.15, factor: 0.013 },
  thick: { label: "Thick", px: 4.0, m: 0.23, factor: 0.021 },
  bold: { label: "Bold", px: 6.0, m: 0.35, factor: 0.031 },
};

const TIER_FILL = {
  IDEAL: "var(--heatmap-ideal)",
  ACCEPTABLE: "var(--heatmap-acceptable)",
  AVOID: "var(--heatmap-avoid)",
};

const TIER_STROKE = {
  IDEAL: "var(--verdict-ideal)",
  ACCEPTABLE: "var(--accent-secondary)",
  AVOID: "var(--verdict-critical)",
};

export function formatMetersFeet(val, unit = "METERS") {
  const m = unit === "FEET" ? val * 0.3048 : val;
  const ft = unit === "FEET" ? val : val * 3.28084;
  return `${m.toFixed(2)}m (${ft.toFixed(1)}ft)`;
}

export function activeZoneAtPoint(pt) {
  const ov = state.overlay;
  if (!ov?.centroid_xy || !ov?.zone_wedges?.length) return "—";
  const dx = pt[0] - ov.centroid_xy[0];
  const dy = pt[1] - ov.centroid_xy[1];
  const planAz = (Math.atan2(dx, dy) * 180) / Math.PI;
  const rel = ((planAz - ov.effective_north_deg) % 360 + 360) % 360;
  for (const w of ov.zone_wedges) {
    const off = ((rel - w.start_deg) % 360 + 360) % 360;
    if (off <= w.span_deg + 1e-6) return w.zone_code;
  }
  return ov.zone_wedges[0].zone_code;
}

function projectOntoSegment(pt, a, b) {
  const vx = b[0] - a[0], vy = b[1] - a[1];
  const lenSq = vx * vx + vy * vy;
  if (lenSq < 1e-9) return { pt: a, d: Math.hypot(pt[0] - a[0], pt[1] - a[1]) };
  const t = Math.max(0, Math.min(1, ((pt[0] - a[0]) * vx + (pt[1] - a[1]) * vy) / lenSq));
  const px = a[0] + t * vx, py = a[1] + t * vy;
  return { pt: [Number(px.toFixed(2)), Number(py.toFixed(2))], d: Math.hypot(pt[0] - px, pt[1] - py) };
}

export function snapPointToPerimeterOrWall(pt) {
  const segs = [];
  const verts = state.propertyInput?.plot?.polygon_vertices || [];
  for (let i = 0; i < verts.length; i += 1) segs.push([verts[i], verts[(i + 1) % verts.length]]);
  for (const w of state.cadAnnotations.walls || []) segs.push([w.p1, w.p2]);
  let best = { pt, d: Infinity };
  for (const [a, b] of segs) {
    const cand = projectOntoSegment(pt, a, b);
    if (cand.d < best.d) best = cand;
  }
  return best.d <= 1.2 ? best.pt : pt;
}

export function renderPlacementHeatmap(root, frame) {
  const rec = state.placementRecommendation;
  const wedges = state.overlay?.zone_wedges;
  if (!rec || !wedges?.length) return;
  const tierMap = Object.fromEntries((rec.zone_rankings || []).map((r) => [r.zone_16, r.tier]));
  const g = svgEl("g", { class: "overlay-placement-heatmap", "data-layer": "placement-heatmap" }, root);
  for (const w of wedges) {
    const tier = tierMap[w.zone_code] || "ACCEPTABLE";
    svgEl("path", {
      d: wedgePath(frame, [0, frame.rBase * 1.14], [w.start_deg, w.span_deg]),
      fill: TIER_FILL[tier],
      stroke: TIER_STROKE[tier],
      "stroke-width": frame.rBase * 0.004,
      "data-heatmap-zone": w.zone_code,
      "data-heatmap-tier": tier,
    }, g);
  }
  const best = rec.recommended_placement;
  if (best?.best_xy) renderBestSpotMarker(g, frame, best);
}

function renderBestSpotMarker(parent, frame, best) {
  const [bx, by] = [best.best_xy[0], -best.best_xy[1]];
  const arm = frame.rBase * 0.06;
  const g = svgEl("g", { "data-layer": "best-spot-marker", "pointer-events": "none" }, parent);
  svgEl("circle", { cx: bx, cy: by, r: frame.rBase * 0.044, fill: "var(--accent-secondary-soft)", stroke: "var(--accent-secondary)", "stroke-width": frame.rBase * 0.008 }, g);
  svgEl("line", { x1: bx - arm, y1: by, x2: bx + arm, y2: by, stroke: "var(--accent-secondary)", "stroke-width": frame.rBase * 0.007 }, g);
  svgEl("line", { x1: bx, y1: by - arm, x2: bx, y2: by + arm, stroke: "var(--accent-secondary)", "stroke-width": frame.rBase * 0.007 }, g);
  svgEl("text", { x: bx, y: by - frame.rBase * 0.072, fill: "var(--accent-secondary)", "font-size": frame.fs * 0.62, "font-weight": 500, "text-anchor": "middle", "font-family": "var(--font-mono)", "paint-order": "stroke", stroke: "var(--bg-canvas)", "stroke-width": frame.rBase * 0.025, text: `BEST · ${best.zone_16}` }, g);
}

export function renderWallsAndLabels(root, frame, onSelect) {
  const walls = state.cadAnnotations.walls || [];
  if (walls.length) {
    const wg = svgEl("g", { "data-layer": "cad-walls" }, root);
    for (const w of walls) {
      const isSel = state.selected?.kind === "wall" && state.selected?.id === w.id;
      const spec = WALL_THICKNESS[w.thickness] || WALL_THICKNESS.normal;
      const line = svgEl("line", {
        x1: w.p1[0], y1: -w.p1[1], x2: w.p2[0], y2: -w.p2[1],
        stroke: isSel ? "var(--accent-primary)" : "var(--text-primary)",
        "stroke-width": frame.rBase * spec.factor, "stroke-linecap": "square",
        style: "cursor:pointer", "data-wall-id": w.id, "data-thickness": w.thickness,
      }, wg);
      line.addEventListener("click", (e) => { e.stopPropagation(); onSelect?.({ kind: "wall", id: w.id }); });
    }
  }
  const labels = state.cadAnnotations.labels || [];
  if (labels.length) {
    const lg = svgEl("g", { "data-layer": "cad-labels" }, root);
    for (const lb of labels) {
      const isSel = state.selected?.kind === "label" && state.selected?.id === lb.id;
      const txt = svgEl("text", {
        x: lb.xy[0], y: -lb.xy[1], fill: isSel ? "var(--accent-primary)" : "var(--text-primary)",
        "font-size": frame.fs * 0.72, "font-weight": 500, "text-anchor": "middle",
        "paint-order": "stroke", stroke: "var(--bg-canvas)", "stroke-width": frame.rBase * 0.022,
        style: "cursor:pointer", "data-label-id": lb.id, text: lb.text,
      }, lg);
      txt.addEventListener("click", (e) => { e.stopPropagation(); onSelect?.({ kind: "label", id: lb.id }); });
    }
  }
}

export function renderWallDraft(root, rBase) {
  if (state.tool !== "wall" || !state.draftWallStart) return;
  const p1 = state.draftWallStart;
  const p2 = applySnapAndOrtho(state.cursorPlanPt, p1);
  const spec = WALL_THICKNESS[state.wallThickness] || WALL_THICKNESS.normal;
  const unit = state.propertyInput?.plot?.unit || "METERS";
  const len = segmentLength(p1, p2);
  svgEl("line", { x1: p1[0], y1: -p1[1], x2: p2[0], y2: -p2[1], stroke: "var(--accent-primary)", "stroke-width": rBase * spec.factor, "stroke-dasharray": `${rBase * 0.022} ${rBase * 0.014}`, "stroke-linecap": "square", "pointer-events": "none" }, root);
  svgEl("text", { x: (p1[0] + p2[0]) / 2, y: -(p1[1] + p2[1]) / 2 - rBase * 0.045, fill: "var(--accent-primary)", "font-size": rBase * 0.046, "text-anchor": "middle", "font-family": "var(--font-mono)", "pointer-events": "none", text: formatMetersFeet(len, unit) }, root);
}
