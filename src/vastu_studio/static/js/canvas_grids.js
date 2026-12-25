// SVG overlay renderers: 3x3, 64-Pada Manduka, 81-Pada, Marmsthan/Vansh/Shira, VPM, Dual Center.

import { svgEl } from "./dom.js";
import { state } from "./state.js";

function polyPts(polygon) {
  return polygon.map(([x, y]) => `${x},${-y}`).join(" ");
}

function renderGridCells(root, frame, cells, opts) {
  const g = svgEl("g", { class: opts.cls, "data-layer": opts.layer }, root);
  for (const cell of cells || []) {
    const isBrahma = cell.ring === "Brahma";
    svgEl("polygon", {
      points: polyPts(cell.polygon),
      fill: isBrahma ? "var(--accent-secondary-soft)" : "none",
      stroke: opts.stroke,
      "stroke-width": frame.rBase * opts.widthFactor,
      opacity: opts.opacity,
      "pointer-events": "none",
    }, g);
    if (opts.showNumbers) {
      svgEl("text", {
        x: cell.center_xy[0], y: -cell.center_xy[1],
        fill: isBrahma ? "var(--accent-secondary)" : "var(--text-muted)",
        "font-size": frame.fs * opts.fontFactor, "text-anchor": "middle", "dominant-baseline": "middle",
        "font-family": "var(--font-mono)", opacity: 0.78, "pointer-events": "none", text: String(cell.index),
      }, g);
    }
  }
}

function drawMarmaLines(g, lines, frame, style) {
  for (const ln of lines || []) {
    svgEl("line", {
      x1: ln.a[0], y1: -ln.a[1], x2: ln.b[0], y2: -ln.b[1],
      stroke: "var(--accent-secondary)", "stroke-width": frame.rBase * style.w,
      "stroke-dasharray": style.dash ? `${frame.rBase * 0.025} ${frame.rBase * 0.015}` : "",
      opacity: style.opacity, "pointer-events": "none",
    }, g);
  }
}

function drawMarmaPoints(g, pts, frame) {
  for (const mp of pts || []) {
    const col = mp.impacted ? "var(--verdict-critical)" : "var(--accent-secondary)";
    const fill = mp.impacted ? "var(--verdict-critical-bg)" : "var(--bg-canvas)";
    const rad = frame.rBase * (mp.impacted ? 0.028 : 0.016);
    svgEl("circle", { cx: mp.xy[0], cy: -mp.xy[1], r: rad, fill, stroke: col, "stroke-width": frame.rBase * 0.006, "pointer-events": "none" }, g);
  }
}

function renderMarmsthanLayer(root, frame, marma) {
  if (!marma) return;
  const g = svgEl("g", { class: "overlay-marmsthan", "data-layer": "marmsthan" }, root);
  drawMarmaLines(g, marma.vansh_lines, frame, { w: 0.0045, dash: true, opacity: 0.6 });
  drawMarmaLines(g, marma.shira_lines, frame, { w: 0.003, dash: false, opacity: 0.35 });
  drawMarmaPoints(g, marma.marma_points, frame);
}

function renderVpmLayer(root, frame, anchors) {
  if (!anchors) return;
  const g = svgEl("g", { class: "overlay-vpm", "data-layer": "vpm", opacity: 0.55 }, root);
  const quad = [anchors.head_ne, anchors.left_hand_nw, anchors.feet_sw, anchors.right_hand_se];
  svgEl("polygon", { points: polyPts(quad), fill: "var(--accent-primary-soft)", stroke: "var(--accent-primary)", "stroke-width": frame.rBase * 0.006, "pointer-events": "none" }, g);
  svgEl("line", { x1: anchors.head_ne[0], y1: -anchors.head_ne[1], x2: anchors.feet_sw[0], y2: -anchors.feet_sw[1], stroke: "var(--accent-primary)", "stroke-width": frame.rBase * 0.005, "stroke-dasharray": `${frame.rBase * 0.02} ${frame.rBase * 0.015}`, "pointer-events": "none" }, g);
  svgEl("line", { x1: anchors.left_hand_nw[0], y1: -anchors.left_hand_nw[1], x2: anchors.right_hand_se[0], y2: -anchors.right_hand_se[1], stroke: "var(--accent-primary)", "stroke-width": frame.rBase * 0.004, "pointer-events": "none" }, g);
  svgEl("text", { x: anchors.head_ne[0], y: -anchors.head_ne[1] - frame.rBase * 0.04, fill: "var(--accent-primary)", "font-size": frame.fs * 0.56, "text-anchor": "middle", "font-family": "var(--font-mono)", "pointer-events": "none", text: "VPM Head" }, g);
  svgEl("text", { x: anchors.feet_sw[0], y: -anchors.feet_sw[1] + frame.rBase * 0.055, fill: "var(--accent-primary)", "font-size": frame.fs * 0.56, "text-anchor": "middle", "font-family": "var(--font-mono)", "pointer-events": "none", text: "Feet" }, g);
}

function renderDualCenterLayer(root, frame, center) {
  if (!center || center.center_offset_units <= 0.05) return;
  const g = svgEl("g", { class: "overlay-dual-center", "data-layer": "dual-center" }, root);
  const [mx, my] = center.mass_centroid_xy;
  const [gx, gy] = center.geometric_center_xy;
  svgEl("line", { x1: mx, y1: -my, x2: gx, y2: -gy, stroke: "var(--accent-secondary)", "stroke-width": frame.rBase * 0.005, "stroke-dasharray": `${frame.rBase * 0.02} ${frame.rBase * 0.012}`, "pointer-events": "none" }, g);
  svgEl("rect", { x: gx - frame.rBase * 0.018, y: -gy - frame.rBase * 0.018, width: frame.rBase * 0.036, height: frame.rBase * 0.036, fill: "var(--bg-canvas)", stroke: "var(--verdict-info)", "stroke-width": frame.rBase * 0.006, "pointer-events": "none" }, g);
}

export function renderAnalyticalOverlays(root, frame) {
  const an = state.analytics;
  if (!an) return;
  if (state.overlays.grid3x3) {
    renderGridCells(root, frame, an.grids?.grid_3x3, { cls: "overlay-grid-3x3", layer: "grid-3x3", stroke: "var(--accent-primary)", widthFactor: 0.004, opacity: 0.55, showNumbers: true, fontFactor: 0.6 });
  }
  if (state.overlays.grid64) {
    renderGridCells(root, frame, an.grids?.grid_64, { cls: "overlay-grid-64", layer: "grid-64", stroke: "var(--verdict-info)", widthFactor: 0.0028, opacity: 0.45, showNumbers: true, fontFactor: 0.36 });
  }
  if (state.overlays.padvinyaas81) {
    renderGridCells(root, frame, an.grids?.grid_81, { cls: "overlay-grid-81", layer: "grid-81", stroke: "var(--verdict-info)", widthFactor: 0.0026, opacity: 0.48, showNumbers: true, fontFactor: 0.32 });
  }
  if (state.overlays.vpm) renderVpmLayer(root, frame, an.vpm_anchors);
  if (state.overlays.marmsthan) renderMarmsthanLayer(root, frame, an.marmsthan);
  if (state.overlays.dualCenter) renderDualCenterLayer(root, frame, an.center_analysis);
}
