// Interactive SVG drafting canvas shell (zoom, pan, drag handles, draft preview).

import { applySnapAndOrtho, segmentLength } from "./cad_tools.js";
import { activeZoneAtPoint, formatMetersFeet, renderPlacementHeatmap, renderWallDraft, renderWallsAndLabels } from "./cad_walls.js";
import { renderEntities } from "./canvas_entities.js";
import { renderAnalyticalOverlays } from "./canvas_grids.js";
import { plotBounds, renderBrahmasthan, renderSecondaryOverlays, renderZoneOverlays } from "./canvas_overlays.js";
import { clearEl, svgEl } from "./dom.js";
import { state } from "./state.js";

let viewBox = { x: -4, y: -14, w: 18, h: 18 };
let isPanning = false;
let panOrigin = null;
let dragVertex = null;
let callbacks = {};

function setViewBoxAttr(svg) {
  svg?.setAttribute("viewBox", `${viewBox.x} ${viewBox.y} ${viewBox.w} ${viewBox.h}`);
}

export function fitCanvasToPlot() {
  const verts = state.propertyInput?.plot?.polygon_vertices;
  if (!verts?.length) return;
  const b = plotBounds(verts);
  const pad = Math.max(b.w, b.h) * 0.48;
  viewBox = { x: b.minX - pad, y: b.minY - pad * 1.18, w: b.w + pad * 2, h: b.h + pad * 2.15 };
  setViewBoxAttr(document.getElementById("cad-svg"));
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

function buildFrame(verts) {
  const b = plotBounds(verts);
  const ov = state.overlay;
  const rBase = Math.max(b.w, b.h) * 0.56;
  return {
    b, rBase, fs: rBase * 0.06,
    cx: ov ? ov.centroid_xy[0] : (b.minX + b.maxX) / 2,
    cy: ov ? -ov.centroid_xy[1] : (b.minY + b.maxY) / 2,
    effNorth: ov ? ov.effective_north_deg : (state.propertyInput.orientation?.north_angle_deg || 0),
  };
}

function renderPlotHandles(svg, verts, rBase) {
  if (state.tool !== "select") return;
  verts.forEach(([vx, vy], idx) => {
    const h = svgEl("circle", {
      cx: vx, cy: -vy, r: rBase * 0.026, fill: "var(--text-primary)", stroke: "var(--accent-primary)",
      "stroke-width": rBase * 0.008, style: "cursor:move", "data-vertex-kind": "plot", "data-vertex-idx": idx,
    }, svg);
    h.addEventListener("pointerdown", (e) => { e.stopPropagation(); dragVertex = { kind: "plot", idx, snapshotTaken: false }; });
  });
}

function renderDraftPolygon(svg, rBase) {
  if (!state.draftVertices.length) return;
  const last = state.draftVertices[state.draftVertices.length - 1];
  const ghost = applySnapAndOrtho(state.cursorPlanPt, last);
  const unit = state.propertyInput.plot.unit.toLowerCase();
  svgEl("polyline", { points: state.draftVertices.map(([x, y]) => `${x},${-y}`).join(" "), fill: "none", stroke: "var(--accent-primary)", "stroke-width": rBase * 0.009, "stroke-dasharray": `${rBase * 0.025} ${rBase * 0.015}` }, svg);
  svgEl("line", { x1: last[0], y1: -last[1], x2: ghost[0], y2: -ghost[1], stroke: "var(--accent-primary-hover)", "stroke-width": rBase * 0.007, "stroke-dasharray": `${rBase * 0.02} ${rBase * 0.015}` }, svg);
  svgEl("text", { x: (last[0] + ghost[0]) / 2, y: -(last[1] + ghost[1]) / 2 - rBase * 0.04, fill: "var(--text-primary)", "font-size": rBase * 0.048, "text-anchor": "middle", "font-family": "var(--font-mono)", text: `${segmentLength(last, ghost).toFixed(2)} ${unit}` }, svg);
  state.draftVertices.forEach(([vx, vy]) => svgEl("circle", { cx: vx, cy: -vy, r: rBase * 0.02, fill: "var(--accent-primary)" }, svg));
}

function gridLabel(method) {
  if (method === "COMPARE_BOTH") return "Compare 16/81";
  return method === "PADVINYAAS_81_PROJECTED" ? "81-Pada" : "Equal 16";
}

function modeBadgeText() {
  if (state.tool === "wall") return `WALL · ${state.wallThickness.toUpperCase()}`;
  if (state.tool === "catalog" && state.selectedCatalogCode) return `PLACE · ${state.selectedCatalogCode}`;
  return state.tool.toUpperCase();
}

function updateStatusBar(effNorth) {
  const modeEl = document.getElementById("status-mode");
  if (modeEl) modeEl.textContent = modeBadgeText();
  document.getElementById("status-north").textContent = `N ${effNorth.toFixed(1)}°`;
  const unitShort = state.propertyInput.plot.unit === "FEET" ? "ft" : "m";
  document.getElementById("status-scale").textContent = `1 ${unitShort}`;
  document.getElementById("status-grid").textContent = gridLabel(state.report?.active_config?.gridding_method);
  document.getElementById("centroid-warning-badge").classList.toggle("hidden", state.overlay?.centroid_inside_polygon !== false);
  const drawing = state.tool === "plot" || state.tool === "room";
  document.getElementById("btn-finish-poly").classList.toggle("hidden", !(drawing && state.draftVertices.length >= 3));
  document.getElementById("btn-cancel-poly").classList.toggle("hidden", !(drawing && state.draftVertices.length >= 1));
}

export function renderCanvas() {
  const svg = document.getElementById("cad-svg");
  if (!svg || !state.propertyInput) return;
  clearEl(svg);
  svg.classList.toggle("tool-draw", state.tool !== "select");
  setViewBoxAttr(svg);

  const verts = state.propertyInput.plot.polygon_vertices;
  const frame = buildFrame(verts);
  if (state.blueprint.dataUrl) {
    svgEl("image", { href: state.blueprint.dataUrl, x: frame.b.minX, y: frame.b.minY, width: frame.b.w, height: frame.b.h, opacity: state.blueprint.opacity, preserveAspectRatio: "xMidYMid meet" }, svg);
  }
  svgEl("polygon", { points: verts.map(([x, y]) => `${x},${-y}`).join(" "), fill: "var(--room-fill-neutral)", stroke: "var(--text-secondary)", "stroke-width": frame.rBase * 0.01, "stroke-linejoin": "round" }, svg);
  renderZoneOverlays(svg, frame);
  renderPlacementHeatmap(svg, frame);
  renderSecondaryOverlays(svg, frame);
  renderAnalyticalOverlays(svg, frame);
  renderWallsAndLabels(svg, frame, callbacks.onSelect);
  renderEntities(svg, frame, { onSelect: callbacks.onSelect, onDragStart: (info) => { dragVertex = info; } });
  renderPlotHandles(svg, verts, frame.rBase);
  renderBrahmasthan(svg, frame);
  renderDraftPolygon(svg, frame.rBase);
  renderWallDraft(svg, frame.rBase);
  updateStatusBar(frame.effNorth);
}

function handleDragMove(raw) {
  if (!dragVertex.snapshotTaken) { callbacks.onBeforeMutate?.(); dragVertex.snapshotTaken = true; }
  const snapped = applySnapAndOrtho(raw, null);
  if (dragVertex.kind === "plot") {
    state.propertyInput.plot.polygon_vertices[dragVertex.idx] = snapped;
  } else {
    const rm = (state.propertyInput.rooms || []).find((r) => r.id === dragVertex.roomId);
    if (rm?.polygon_vertices) rm.polygon_vertices[dragVertex.idx] = snapped;
  }
  renderCanvas();
}

function handlePointerMove(svg, e) {
  const raw = screenToPlan(svg, e.clientX, e.clientY);
  state.cursorPlanPt = raw;
  const unit = state.propertyInput?.plot?.unit || "METERS";
  const sc = document.getElementById("status-coords");
  if (sc) sc.textContent = `X: ${formatMetersFeet(raw[0], unit)}  Y: ${formatMetersFeet(raw[1], unit)}`;
  const sz = document.getElementById("status-zone");
  if (sz) sz.textContent = `Zone: ${activeZoneAtPoint(raw)}`;
  if (dragVertex) return handleDragMove(raw);
  if (state.draftVertices.length || state.draftWallStart) renderCanvas();
  if (!isPanning || !panOrigin) return;
  const rect = svg.getBoundingClientRect();
  viewBox.x = panOrigin.vx - ((e.clientX - panOrigin.x) * viewBox.w) / Math.max(rect.width, 1);
  viewBox.y = panOrigin.vy - ((e.clientY - panOrigin.y) * viewBox.h) / Math.max(rect.height, 1);
  setViewBoxAttr(svg);
}

function handleWheel(svg, e) {
  e.preventDefault();
  const factor = e.deltaY > 0 ? 1.12 : 0.89;
  const [mx, my] = screenToPlan(svg, e.clientX, e.clientY);
  viewBox = { x: mx - (mx - viewBox.x) * factor, y: -my - (-my - viewBox.y) * factor, w: viewBox.w * factor, h: viewBox.h * factor };
  setViewBoxAttr(svg);
}

function handlePointerDown(svg, e) {
  if (dragVertex) return;
  if (state.tool !== "select") {
    const anchor = state.tool === "wall" ? state.draftWallStart : (state.draftVertices.length ? state.draftVertices[state.draftVertices.length - 1] : null);
    callbacks.onCanvasClick?.(applySnapAndOrtho(screenToPlan(svg, e.clientX, e.clientY), anchor));
    return;
  }
  if (e.target === svg) callbacks.onSelect?.(null);
  isPanning = true;
  panOrigin = { x: e.clientX, y: e.clientY, vx: viewBox.x, vy: viewBox.y };
  svg.classList.add("panning");
}

export function initCanvas(cbs) {
  callbacks = cbs;
  const svg = document.getElementById("cad-svg");
  svg.addEventListener("wheel", (e) => handleWheel(svg, e), { passive: false });
  svg.addEventListener("pointerdown", (e) => handlePointerDown(svg, e));
  window.addEventListener("pointermove", (e) => handlePointerMove(svg, e));
  window.addEventListener("pointerup", () => {
    const changed = Boolean(dragVertex?.snapshotTaken);
    dragVertex = null;
    if (changed) callbacks.onVertexDragEnd?.();
    isPanning = false;
    panOrigin = null;
    svg.classList.remove("panning");
  });
  svg.addEventListener("dblclick", () => {
    if ((state.tool === "plot" || state.tool === "room") && state.draftVertices.length >= 3) callbacks.onFinishPolygon?.();
  });
}
