// Architectural SVG drafting canvas — Midnight Graphite + Champagne + Muted Teal.

import { applySnapAndOrtho, segmentLength } from "./cad_tools.js";
import { getSwatchHex } from "./color_swatches.js";
import { clearEl, svgEl } from "./dom.js";
import { state } from "./state.js";

const ZONE_ELEMENT_FILL = {
  N: "var(--zone-water-fill)", NNE: "var(--zone-water-fill)", NE: "var(--zone-water-fill)", NNW: "var(--zone-water-fill)",
  ENE: "var(--zone-air-fill)", E: "var(--zone-air-fill)", ESE: "var(--zone-air-fill)",
  SE: "var(--zone-fire-fill)", SSE: "var(--zone-fire-fill)", S: "var(--zone-fire-fill)",
  SSW: "var(--zone-earth-fill)", SW: "var(--zone-earth-fill)",
  WSW: "var(--zone-space-fill)", W: "var(--zone-space-fill)", WNW: "var(--zone-space-fill)", NW: "var(--zone-space-fill)",
};
const CARDINALS = new Set(["N", "E", "S", "W"]);

let viewBox = { x: -4, y: -14, w: 18, h: 18 };
let isPanning = false;
let panOrigin = null;
let dragVertex = null;
let callbacks = {};

function polarToSvg(cx, cy, r, vastuDeg, effNorthDeg) {
  const rad = ((vastuDeg + effNorthDeg) * Math.PI) / 180.0;
  return [cx + r * Math.sin(rad), cy - r * Math.cos(rad)];
}

function wedgePath(cx, cy, rInner, rOuter, startDeg, spanDeg, effNorthDeg) {
  const [x1, y1] = polarToSvg(cx, cy, rOuter, startDeg, effNorthDeg);
  const [x2, y2] = polarToSvg(cx, cy, rOuter, startDeg + spanDeg, effNorthDeg);
  const large = spanDeg > 180 ? 1 : 0;
  if (rInner <= 0) return `M ${cx} ${cy} L ${x1} ${y1} A ${rOuter} ${rOuter} 0 ${large} 1 ${x2} ${y2} Z`;
  const [x3, y3] = polarToSvg(cx, cy, rInner, startDeg + spanDeg, effNorthDeg);
  const [x4, y4] = polarToSvg(cx, cy, rInner, startDeg, effNorthDeg);
  return `M ${x1} ${y1} A ${rOuter} ${rOuter} 0 ${large} 1 ${x2} ${y2} L ${x3} ${y3} A ${rInner} ${rInner} 0 ${large} 0 ${x4} ${y4} Z`;
}

function plotBounds(verts) {
  const xs = verts.map((v) => v[0]);
  const ys = verts.map((v) => -v[1]);
  const minX = Math.min(...xs), maxX = Math.max(...xs);
  const minY = Math.min(...ys), maxY = Math.max(...ys);
  return { minX, maxX, minY, maxY, w: Math.max(maxX - minX, 1), h: Math.max(maxY - minY, 1) };
}

export function fitCanvasToPlot() {
  const verts = state.propertyInput?.plot?.polygon_vertices;
  if (!verts?.length) return;
  const b = plotBounds(verts);
  const pad = Math.max(b.w, b.h) * 0.48;
  viewBox = { x: b.minX - pad, y: b.minY - pad * 1.18, w: b.w + pad * 2, h: b.h + pad * 2.15 };
  document.getElementById("cad-svg")?.setAttribute("viewBox", `${viewBox.x} ${viewBox.y} ${viewBox.w} ${viewBox.h}`);
}

function screenToPlan(svg, clientX, clientY) {
  const pt = svg.createSVGPoint();
  pt.x = clientX;
  pt.y = clientY;
  const ctm = svg.getScreenCTM();
  if (!ctm) return [0, 0];
  const loc = pt.matrixTransform(ctm.inverse());
  return [Number(loc.x.toFixed(2)), Number((-loc.y).toFixed(2))];
}

function zoneMidpointAngle(zoneCode) {
  const z = state.overlay?.zone_wedges?.find((w) => w.zone_code === zoneCode);
  return z ? z.start_deg + z.span_deg / 2 : 0;
}

function renderZoneOverlays(root, cx, cy, rBase, effNorth, fs) {
  const ov = state.overlay;
  if (!ov || !state.overlays.shaktiChakra || !ov.zone_wedges) return;
  const g = svgEl("g", { class: "overlay-shakti", "data-layer": "shakti-16" }, root);
  for (const w of ov.zone_wedges) {
    const isCard = CARDINALS.has(w.zone_code);
    svgEl("path", {
      d: wedgePath(cx, cy, 0, rBase * 1.14, w.start_deg, w.span_deg, effNorth),
      fill: ZONE_ELEMENT_FILL[w.zone_code] || "var(--zone-space-fill)",
      stroke: isCard ? "var(--spoke-cardinal)" : "var(--spoke-minor)",
      "stroke-width": rBase * (isCard ? 0.0055 : 0.0032),
      "data-zone": w.zone_code,
    }, g);
    const [lx, ly] = polarToSvg(cx, cy, rBase * 1.07, w.start_deg + w.span_deg / 2, effNorth);
    svgEl("text", {
      x: lx, y: ly, fill: isCard ? "var(--accent-secondary)" : "var(--text-secondary)",
      "font-size": fs, "text-anchor": "middle", "dominant-baseline": "middle",
      "font-family": "var(--font-mono)", "font-weight": isCard ? 500 : 400,
      "paint-order": "stroke", stroke: "var(--bg-canvas)", "stroke-width": rBase * 0.028,
      "stroke-linejoin": "round", text: w.zone_code,
    }, g);
  }
}

function renderSecondaryOverlays(root, cx, cy, rBase, effNorth, fs) {
  const ov = state.overlay;
  if (!ov) return;
  if (state.overlays.padvinyaas81 && ov.alt_padvinyaas_wedges) {
    const g = svgEl("g", { class: "overlay-81-alt" }, root);
    for (const w of ov.alt_padvinyaas_wedges) {
      const [ex, ey] = polarToSvg(cx, cy, rBase * 1.24, w.start_deg, effNorth);
      svgEl("line", { x1: cx, y1: cy, x2: ex, y2: ey, stroke: "var(--accent-secondary)", "stroke-width": rBase * 0.004, "stroke-dasharray": `${rBase * 0.02} ${rBase * 0.015}` }, g);
    }
  } else if (state.overlays.padvinyaas81 && state.propertyInput?.plot?.polygon_vertices) {
    const b = plotBounds(state.propertyInput.plot.polygon_vertices);
    const g = svgEl("g", { class: "overlay-9x9-grid" }, root);
    for (let i = 1; i < 9; i += 1) {
      const x = b.minX + (b.w * i) / 9;
      const y = b.minY + (b.h * i) / 9;
      svgEl("line", { x1: x, y1: b.minY, x2: x, y2: b.maxY, stroke: "var(--verdict-info)", opacity: 0.35, "stroke-width": rBase * 0.003 }, g);
      svgEl("line", { x1: b.minX, y1: y, x2: b.maxX, y2: y, stroke: "var(--verdict-info)", opacity: 0.35, "stroke-width": rBase * 0.003 }, g);
    }
  }
  if (state.overlays.padas32 && ov.pada_wedges) {
    const g = svgEl("g", { class: "overlay-padas-32" }, root);
    for (const p of ov.pada_wedges) {
      svgEl("path", {
        d: wedgePath(cx, cy, rBase * 1.14, rBase * 1.24, p.start_deg, p.span_deg, effNorth),
        fill: "var(--pada-band-fill)", stroke: "var(--spoke-minor)", "stroke-width": rBase * 0.0026,
      }, g);
      const [px, py] = polarToSvg(cx, cy, rBase * 1.19, p.start_deg + p.span_deg / 2, effNorth);
      svgEl("text", { x: px, y: py, fill: "var(--text-muted)", "font-size": fs * 0.58, "text-anchor": "middle", "dominant-baseline": "middle", "font-family": "var(--font-mono)", text: p.pada_32 }, g);
    }
  }
  if (state.overlays.devtas45 && ov.devta_45_mappings?.length) {
    const g = svgEl("g", { class: "overlay-devtas" }, root);
    const outer = ov.devta_45_mappings.filter((d) => d.ring === "Outer");
    outer.forEach((dev, idx) => {
      const [dx, dy] = polarToSvg(cx, cy, rBase * 0.94, (idx * 360) / outer.length, effNorth);
      const dot = svgEl("circle", { cx: dx, cy: dy, r: rBase * 0.015, fill: dev.needs_care ? "var(--verdict-medium)" : "var(--accent-primary)", opacity: 0.85 }, g);
      svgEl("title", { text: `${dev.index}. ${dev.name} (${dev.role})` }, dot);
    });
  }
  const [nx, ny] = polarToSvg(cx, cy, rBase * 1.32, 0, effNorth);
  svgEl("line", { x1: cx, y1: cy, x2: nx, y2: ny, stroke: "var(--accent-secondary)", "stroke-width": rBase * 0.006, "stroke-dasharray": `${rBase * 0.024} ${rBase * 0.016}` }, root);
  svgEl("circle", { cx: nx, cy: ny, r: rBase * 0.036, fill: "var(--bg-canvas)", stroke: "var(--accent-secondary)", "stroke-width": rBase * 0.007 }, root);
  svgEl("text", { x: nx, y: ny, fill: "var(--accent-secondary)", "font-size": fs * 0.72, "font-weight": 500, "text-anchor": "middle", "dominant-baseline": "middle", "font-family": "var(--font-mono)", text: "N" }, root);
}

function renderRoom(root, room, cx, cy, rBase, effNorth, fs, projMap, colorMap, zoneBuckets) {
  const isSel = state.selected?.kind === "room" && state.selected?.id === room.id;
  const hasDef = (colorMap[room.id]?.active_defects?.length || 0) > 0;
  const swatchHex = getSwatchHex(room.wall_colors?.[0]);
  const fill = isSel ? "var(--room-fill-selected)" : "var(--room-fill-neutral)";
  const stroke = isSel ? "var(--room-stroke-selected)" : hasDef ? "var(--verdict-critical)" : "var(--room-stroke-neutral)";
  const strokeW = rBase * (isSel ? 0.014 : hasDef ? 0.01 : 0.0065);
  const rawName = String(room.name || room.type || "Room");
  const label = rawName.length > 14 ? `${rawName.slice(0, 13)}…` : rawName;

  if (room.polygon_vertices?.length >= 3) {
    const pts = room.polygon_vertices.map(([x, y]) => `${x},${-y}`).join(" ");
    const poly = svgEl("polygon", { points: pts, fill, stroke, "stroke-width": strokeW, style: "cursor:pointer", "data-room-id": room.id }, root);
    poly.addEventListener("click", (e) => { e.stopPropagation(); callbacks.onSelect?.({ kind: "room", id: room.id }); });
    const b = plotBounds(room.polygon_vertices);
    svgEl("circle", { cx: b.minX + rBase * 0.04, cy: b.minY + rBase * 0.04, r: rBase * 0.018, fill: swatchHex, stroke: "var(--bg-canvas)", "stroke-width": rBase * 0.004, "pointer-events": "none" }, root);
    if (state.overlays.roomLabels) {
      const mx = (b.minX + b.maxX) / 2, my = (b.minY + b.maxY) / 2;
      const pw = Math.max(rBase * 0.28, label.length * fs * 0.42 + rBase * 0.08);
      svgEl("rect", { x: mx - pw / 2, y: my - rBase * 0.058, width: pw, height: rBase * 0.116, rx: rBase * 0.018, fill: "var(--bg-panel)", stroke: isSel ? "var(--accent-primary)" : "var(--border-default)", "stroke-width": rBase * 0.004, "pointer-events": "none" }, root);
      svgEl("text", { x: mx, y: my, fill: "var(--text-primary)", "font-size": fs * 0.64, "text-anchor": "middle", "dominant-baseline": "middle", "pointer-events": "none", text: label }, root);
    }
    if (state.tool === "select" && isSel) {
      room.polygon_vertices.forEach(([vx, vy], idx) => {
        const h = svgEl("circle", { cx: vx, cy: -vy, r: rBase * 0.025, fill: "var(--text-primary)", stroke: "var(--accent-primary)", "stroke-width": rBase * 0.009, style: "cursor:move", "data-vertex-kind": "room", "data-room-id": room.id, "data-vertex-idx": idx }, root);
        h.addEventListener("pointerdown", (e) => { e.stopPropagation(); dragVertex = { kind: "room", roomId: room.id, idx, snapshotTaken: false }; });
      });
    }
    return;
  }

  const z = projMap[room.id]?.primary_zone_16 || room.primary_zone_16 || room.primary_direction_8 || "N";
  zoneBuckets[z] = (zoneBuckets[z] || 0) + 1;
  const [rx, ry] = polarToSvg(cx, cy, rBase * Math.min(0.45 + (zoneBuckets[z] - 1) * 0.22, 0.85), zoneMidpointAngle(z), effNorth);
  const bw = Math.max(rBase * 0.36, label.length * fs * 0.44 + rBase * 0.12);
  const bh = rBase * 0.14;
  const g = svgEl("g", { style: "cursor:pointer", "data-room-id": room.id }, root);
  svgEl("rect", { x: rx - bw / 2, y: ry - bh / 2, width: bw, height: bh, rx: rBase * 0.018, fill: isSel ? "var(--bg-active)" : "var(--bg-panel)", stroke, "stroke-width": strokeW }, g);
  svgEl("circle", { cx: rx - bw / 2 + rBase * 0.045, cy: ry, r: rBase * 0.022, fill: swatchHex, stroke: "var(--border-strong)", "stroke-width": rBase * 0.004 }, g);
  if (state.overlays.roomLabels) {
    svgEl("text", { x: rx + rBase * 0.026, y: ry, fill: "var(--text-primary)", "font-size": fs * 0.64, "text-anchor": "middle", "dominant-baseline": "middle", "pointer-events": "none", text: label }, g);
  }
  g.addEventListener("click", (e) => { e.stopPropagation(); callbacks.onSelect?.({ kind: "room", id: room.id }); });
}

function renderEntities(root, cx, cy, rBase, effNorth, fs) {
  const prop = state.propertyInput;
  const projMap = Object.fromEntries((state.report?.geometry_summary?.room_projections || []).map((p) => [p.room_id, p]));
  const colorMap = Object.fromEntries((state.report?.room_color_recommendations || []).map((r) => [r.room_id, r]));
  const zoneBuckets = {};
  for (const room of prop.rooms || []) renderRoom(root, room, cx, cy, rBase, effNorth, fs, projMap, colorMap, zoneBuckets);

  const epMap = Object.fromEntries((state.report?.geometry_summary?.entrance_padas || []).map((e) => [e.opening_id, e]));
  for (const op of prop.openings || []) {
    const ep = epMap[op.id];
    const [ox, oy] = op.midpoint_xy ? [op.midpoint_xy[0], -op.midpoint_xy[1]] : polarToSvg(cx, cy, rBase * 0.96, ep?.azimuth_deg || 0, effNorth);
    const isSel = state.selected?.kind === "opening" && state.selected?.id === op.id;
    const g = svgEl("g", { style: "cursor:pointer" }, root);
    const w = rBase * 0.12, h = rBase * 0.082;
    svgEl("rect", { x: ox - w / 2, y: oy - h / 2, width: w, height: h, rx: rBase * 0.022, fill: "var(--bg-elevated)", stroke: isSel ? "var(--accent-primary)" : (op.is_main_entrance ? "var(--verdict-ideal)" : "var(--border-strong)"), "stroke-width": rBase * 0.008 }, g);
    svgEl("circle", { cx: ox - w * 0.27, cy: oy, r: rBase * 0.014, fill: op.is_main_entrance ? "var(--verdict-ideal)" : "var(--verdict-info)" }, g);
    svgEl("text", { x: ox + w * 0.12, y: oy, fill: "var(--text-primary)", "font-size": fs * 0.56, "font-weight": 500, "text-anchor": "middle", "dominant-baseline": "middle", "font-family": "var(--font-mono)", "pointer-events": "none", text: ep?.pada_32 || op.wall_side || "D" }, g);
    g.addEventListener("click", (e) => { e.stopPropagation(); callbacks.onSelect?.({ kind: "opening", id: op.id }); });
  }

  for (const fx of prop.fixtures || []) {
    const z = fx.zone_16 || fx.direction_8 || "N";
    const [fxX, fxY] = fx.position_xy ? [fx.position_xy[0], -fx.position_xy[1]] : polarToSvg(cx, cy, rBase * 0.72, zoneMidpointAngle(z), effNorth);
    const isSel = state.selected?.kind === "fixture" && state.selected?.id === fx.id;
    const g = svgEl("g", { style: "cursor:pointer" }, root);
    svgEl("rect", { x: fxX - rBase * 0.032, y: fxY - rBase * 0.032, width: rBase * 0.064, height: rBase * 0.064, rx: rBase * 0.012, fill: "var(--bg-elevated)", stroke: isSel ? "var(--accent-primary)" : "var(--accent-secondary)", "stroke-width": rBase * 0.007 }, g);
    svgEl("text", { x: fxX, y: fxY, fill: "var(--text-primary)", "font-size": fs * 0.48, "text-anchor": "middle", "dominant-baseline": "middle", "font-family": "var(--font-mono)", "pointer-events": "none", text: (fx.type || "F").slice(0, 2) }, g);
    g.addEventListener("click", (e) => { e.stopPropagation(); callbacks.onSelect?.({ kind: "fixture", id: fx.id }); });
  }
}

export function renderCanvas() {
  const svg = document.getElementById("cad-svg");
  if (!svg || !state.propertyInput) return;
  clearEl(svg);
  svg.classList.toggle("tool-draw", state.tool !== "select");
  svg.setAttribute("viewBox", `${viewBox.x} ${viewBox.y} ${viewBox.w} ${viewBox.h}`);

  const verts = state.propertyInput.plot.polygon_vertices;
  const b = plotBounds(verts);
  const ov = state.overlay;
  const cx = ov ? ov.centroid_xy[0] : (b.minX + b.maxX) / 2;
  const cy = ov ? -ov.centroid_xy[1] : (b.minY + b.maxY) / 2;
  const rBase = Math.max(b.w, b.h) * 0.56;
  const effNorth = ov ? ov.effective_north_deg : (state.propertyInput.orientation?.north_angle_deg || 0);
  const fs = rBase * 0.06;

  if (state.blueprint.dataUrl) {
    svgEl("image", { href: state.blueprint.dataUrl, x: b.minX, y: b.minY, width: b.w, height: b.h, opacity: state.blueprint.opacity, preserveAspectRatio: "xMidYMid meet" }, svg);
  }
  svgEl("polygon", { points: verts.map(([x, y]) => `${x},${-y}`).join(" "), fill: "var(--room-fill-neutral)", stroke: "var(--text-secondary)", "stroke-width": rBase * 0.01, "stroke-linejoin": "round" }, svg);
  renderZoneOverlays(svg, cx, cy, rBase, effNorth, fs);
  renderSecondaryOverlays(svg, cx, cy, rBase, effNorth, fs);
  renderEntities(svg, cx, cy, rBase, effNorth, fs);

  if (state.tool === "select") {
    verts.forEach(([vx, vy], idx) => {
      const h = svgEl("circle", { cx: vx, cy: -vy, r: rBase * 0.026, fill: "var(--text-primary)", stroke: "var(--accent-primary)", "stroke-width": rBase * 0.008, style: "cursor:move", "data-vertex-kind": "plot", "data-vertex-idx": idx }, svg);
      h.addEventListener("pointerdown", (e) => { e.stopPropagation(); dragVertex = { kind: "plot", idx, snapshotTaken: false }; });
    });
  }
  if (state.overlays.brahmasthan) {
    const col = ov?.centroid_inside_polygon === false ? "var(--verdict-critical)" : "var(--accent-secondary)";
    svgEl("circle", { cx, cy, r: rBase * 0.024, fill: "var(--bg-canvas)", stroke: col, "stroke-width": rBase * 0.008 }, svg);
    svgEl("line", { x1: cx - rBase * 0.052, y1: cy, x2: cx + rBase * 0.052, y2: cy, stroke: col, "stroke-width": rBase * 0.006 }, svg);
    svgEl("line", { x1: cx, y1: cy - rBase * 0.052, x2: cx, y2: cy + rBase * 0.052, stroke: col, "stroke-width": rBase * 0.006 }, svg);
  }
  if (state.draftVertices.length) {
    const last = state.draftVertices[state.draftVertices.length - 1];
    const ghost = applySnapAndOrtho(state.cursorPlanPt, last);
    svgEl("polyline", { points: state.draftVertices.map(([x, y]) => `${x},${-y}`).join(" "), fill: "none", stroke: "var(--accent-primary)", "stroke-width": rBase * 0.009, "stroke-dasharray": `${rBase * 0.025} ${rBase * 0.015}` }, svg);
    svgEl("line", { x1: last[0], y1: -last[1], x2: ghost[0], y2: -ghost[1], stroke: "var(--accent-primary-hover)", "stroke-width": rBase * 0.007, "stroke-dasharray": `${rBase * 0.02} ${rBase * 0.015}` }, svg);
    svgEl("text", { x: (last[0] + ghost[0]) / 2, y: -(last[1] + ghost[1]) / 2 - rBase * 0.04, fill: "var(--text-primary)", "font-size": rBase * 0.048, "text-anchor": "middle", "font-family": "var(--font-mono)", text: `${segmentLength(last, ghost).toFixed(2)} ${state.propertyInput.plot.unit.toLowerCase()}` }, svg);
    state.draftVertices.forEach(([vx, vy]) => svgEl("circle", { cx: vx, cy: -vy, r: rBase * 0.02, fill: "var(--accent-primary)" }, svg));
  }

  document.getElementById("status-north").textContent = `N ${effNorth.toFixed(1)}°`;
  document.getElementById("status-scale").textContent = `1 ${state.propertyInput.plot.unit.toLowerCase()}`;
  document.getElementById("status-grid").textContent = state.report?.active_config?.gridding_method === "COMPARE_BOTH" ? "Compare 16/81" : state.report?.active_config?.gridding_method === "PADVINYAAS_81_PROJECTED" ? "81-Pada" : "Equal 16";
  document.getElementById("centroid-warning-badge").classList.toggle("hidden", ov?.centroid_inside_polygon !== false);
  const drawing = state.tool === "plot" || state.tool === "room";
  document.getElementById("btn-finish-poly").classList.toggle("hidden", !(drawing && state.draftVertices.length >= 3));
  document.getElementById("btn-cancel-poly").classList.toggle("hidden", !(drawing && state.draftVertices.length >= 1));
}

export function initCanvas(cbs) {
  callbacks = cbs;
  const svg = document.getElementById("cad-svg");
  svg.addEventListener("wheel", (e) => {
    e.preventDefault();
    const factor = e.deltaY > 0 ? 1.12 : 0.89;
    const [mx, my] = screenToPlan(svg, e.clientX, e.clientY);
    viewBox = { x: mx - (mx - viewBox.x) * factor, y: -my - (-my - viewBox.y) * factor, w: viewBox.w * factor, h: viewBox.h * factor };
    svg.setAttribute("viewBox", `${viewBox.x} ${viewBox.y} ${viewBox.w} ${viewBox.h}`);
  }, { passive: false });
  svg.addEventListener("pointerdown", (e) => {
    if (dragVertex) return;
    if (state.tool !== "select") {
      const anchor = state.draftVertices.length ? state.draftVertices[state.draftVertices.length - 1] : null;
      callbacks.onCanvasClick?.(applySnapAndOrtho(screenToPlan(svg, e.clientX, e.clientY), anchor));
      return;
    }
    if (e.target === svg) callbacks.onSelect?.(null);
    isPanning = true;
    panOrigin = { x: e.clientX, y: e.clientY, vx: viewBox.x, vy: viewBox.y };
    svg.classList.add("panning");
  });
  window.addEventListener("pointermove", (e) => {
    const raw = screenToPlan(svg, e.clientX, e.clientY);
    state.cursorPlanPt = raw;
    const sc = document.getElementById("status-coords");
    if (sc) sc.textContent = `${raw[0].toFixed(2)}, ${raw[1].toFixed(2)}`;
    if (dragVertex) {
      if (!dragVertex.snapshotTaken) { callbacks.onBeforeMutate?.(); dragVertex.snapshotTaken = true; }
      const snapped = applySnapAndOrtho(raw, null);
      if (dragVertex.kind === "plot") state.propertyInput.plot.polygon_vertices[dragVertex.idx] = snapped;
      else {
        const rm = (state.propertyInput.rooms || []).find((r) => r.id === dragVertex.roomId);
        if (rm?.polygon_vertices) rm.polygon_vertices[dragVertex.idx] = snapped;
      }
      renderCanvas();
      return;
    }
    if (state.draftVertices.length) renderCanvas();
    if (!isPanning || !panOrigin) return;
    const rect = svg.getBoundingClientRect();
    viewBox.x = panOrigin.vx - ((e.clientX - panOrigin.x) * viewBox.w) / Math.max(rect.width, 1);
    viewBox.y = panOrigin.vy - ((e.clientY - panOrigin.y) * viewBox.h) / Math.max(rect.height, 1);
    svg.setAttribute("viewBox", `${viewBox.x} ${viewBox.y} ${viewBox.w} ${viewBox.h}`);
  });
  window.addEventListener("pointerup", () => {
    if (dragVertex) {
      const changed = dragVertex.snapshotTaken;
      dragVertex = null;
      if (changed) callbacks.onVertexDragEnd?.();
    }
    isPanning = false;
    panOrigin = null;
    svg.classList.remove("panning");
  });
  svg.addEventListener("dblclick", () => {
    if ((state.tool === "plot" || state.tool === "room") && state.draftVertices.length >= 3) callbacks.onFinishPolygon?.();
  });
}
