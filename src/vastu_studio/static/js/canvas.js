// Upgraded SVG CAD viewport: draggable vertices, live ghost ortho/snap line, Obsidian Graphite styling.

import { applySnapAndOrtho, segmentLength } from "./cad_tools.js";
import { COLOR_SWATCHES, state } from "./state.js";

const SVG_NS = "http://www.w3.org/2000/svg";
let viewBox = { x: -4, y: -14, w: 18, h: 18 };
let isPanning = false;
let panOrigin = null;
let dragVertex = null; // { kind: "plot" | "room", roomId?, idx, snapshotTaken }
let callbacks = {};

function el(tag, attrs = {}, parent = null) {
  const node = document.createElementNS(SVG_NS, tag);
  for (const [k, v] of Object.entries(attrs)) node.setAttribute(k, String(v));
  if (parent) parent.appendChild(node);
  return node;
}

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
  const minX = Math.min(...xs);
  const maxX = Math.max(...xs);
  const minY = Math.min(...ys);
  const maxY = Math.max(...ys);
  return { minX, maxX, minY, maxY, w: Math.max(maxX - minX, 1), h: Math.max(maxY - minY, 1) };
}

export function fitCanvasToPlot() {
  const verts = state.propertyInput?.plot?.polygon_vertices;
  if (!verts?.length) return;
  const b = plotBounds(verts);
  const pad = Math.max(b.w, b.h) * 0.45;
  viewBox = { x: b.minX - pad, y: b.minY - pad * 1.12, w: b.w + pad * 2, h: b.h + pad * 2.08 };
  const svg = document.getElementById("cad-svg");
  if (svg) svg.setAttribute("viewBox", `${viewBox.x} ${viewBox.y} ${viewBox.w} ${viewBox.h}`);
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

function renderOverlays(root, cx, cy, rBase, effNorth) {
  const ov = state.overlay;
  if (!ov) return;
  const fs = rBase * 0.062;
  const cardinals = new Set(["N", "E", "S", "W"]);

  if (state.overlays.shaktiChakra && ov.zone_wedges) {
    const g = el("g", { class: "overlay-shakti", "data-layer": "shakti-16" }, root);
    for (const w of ov.zone_wedges) {
      const fill = w.balance_flag === "CUT"
        ? "rgba(248,113,113,0.065)"
        : w.balance_flag === "EXTENSION"
          ? "rgba(251,191,36,0.055)"
          : "rgba(96,165,250,0.015)";
      const isCard = cardinals.has(w.zone_code);
      el("path", {
        d: wedgePath(cx, cy, 0, rBase * 1.15, w.start_deg, w.span_deg, effNorth),
        fill, stroke: isCard ? "rgba(96,165,250,0.42)" : "rgba(96,165,250,0.20)",
        "stroke-width": rBase * (isCard ? 0.0055 : 0.0035), "data-zone": w.zone_code,
      }, g);
      const [lx, ly] = polarToSvg(cx, cy, rBase * 1.07, w.start_deg + w.span_deg / 2, effNorth);
      const lbl = el("text", {
        x: lx, y: ly, fill: isCard ? "#F1F5F9" : "#94A3B8", "font-size": fs,
        "text-anchor": "middle", "dominant-baseline": "middle", "font-family": "var(--font-mono)",
        "paint-order": "stroke", stroke: "#0D1014", "stroke-width": rBase * 0.025, "stroke-linejoin": "round",
      }, g);
      lbl.textContent = w.zone_code;
    }
  }

  if (state.overlays.padvinyaas81 && ov.alt_padvinyaas_wedges) {
    const g = el("g", { class: "overlay-81-alt" }, root);
    for (const w of ov.alt_padvinyaas_wedges) {
      const [ex, ey] = polarToSvg(cx, cy, rBase * 1.24, w.start_deg, effNorth);
      el("line", { x1: cx, y1: cy, x2: ex, y2: ey, stroke: "#FBBF24", "stroke-width": rBase * 0.0045, "stroke-dasharray": `${rBase * 0.02} ${rBase * 0.015}` }, g);
    }
  } else if (state.overlays.padvinyaas81 && state.propertyInput?.plot?.polygon_vertices) {
    const b = plotBounds(state.propertyInput.plot.polygon_vertices);
    const g = el("g", { class: "overlay-9x9-grid" }, root);
    for (let i = 1; i < 9; i += 1) {
      const x = b.minX + (b.w * i) / 9;
      const y = b.minY + (b.h * i) / 9;
      el("line", { x1: x, y1: b.minY, x2: x, y2: b.maxY, stroke: "rgba(192,132,252,0.28)", "stroke-width": rBase * 0.003 }, g);
      el("line", { x1: b.minX, y1: y, x2: b.maxX, y2: y, stroke: "rgba(192,132,252,0.28)", "stroke-width": rBase * 0.003 }, g);
    }
  }

  if (state.overlays.padas32 && ov.pada_wedges) {
    const g = el("g", { class: "overlay-padas-32" }, root);
    for (const p of ov.pada_wedges) {
      el("path", {
        d: wedgePath(cx, cy, rBase * 1.15, rBase * 1.25, p.start_deg, p.span_deg, effNorth),
        fill: "rgba(18,21,27,0.72)", stroke: "rgba(148,163,184,0.22)", "stroke-width": rBase * 0.0028,
      }, g);
      const [px, py] = polarToSvg(cx, cy, rBase * 1.20, p.start_deg + p.span_deg / 2, effNorth);
      const t = el("text", {
        x: px, y: py, fill: "#64748B", "font-size": fs * 0.62, "text-anchor": "middle",
        "dominant-baseline": "middle", "font-family": "var(--font-mono)",
      }, g);
      t.textContent = p.pada_32;
    }
  }

  if (state.overlays.devtas45 && ov.devta_45_mappings?.length) {
    const g = el("g", { class: "overlay-devtas" }, root);
    const outer = ov.devta_45_mappings.filter((d) => d.ring === "Outer");
    outer.forEach((dev, idx) => {
      const [dx, dy] = polarToSvg(cx, cy, rBase * 0.94, (idx * 360) / outer.length, effNorth);
      const dot = el("circle", { cx: dx, cy: dy, r: rBase * 0.015, fill: dev.needs_care ? "#FBBF24" : "#60A5FA", opacity: 0.78 }, g);
      const title = el("title", {}, dot);
      title.textContent = `${dev.index}. ${dev.name} (${dev.role})`;
    });
  }

  const [nx, ny] = polarToSvg(cx, cy, rBase * 1.34, 0, effNorth);
  el("line", { x1: cx, y1: cy, x2: nx, y2: ny, stroke: "#60A5FA", "stroke-width": rBase * 0.008, "stroke-dasharray": `${rBase * 0.028} ${rBase * 0.016}` }, root);
  el("circle", { cx: nx, cy: ny, r: rBase * 0.036, fill: "#0D1014", stroke: "#60A5FA", "stroke-width": rBase * 0.008 }, root);
  const nt = el("text", { x: nx, y: ny, fill: "#60A5FA", "font-size": fs * 0.78, "font-weight": 600, "text-anchor": "middle", "dominant-baseline": "middle" }, root);
  nt.textContent = "N";
}

function renderEntities(root, cx, cy, rBase, effNorth) {
  const prop = state.propertyInput;
  const fs = rBase * 0.06;
  const projMap = Object.fromEntries((state.report?.geometry_summary?.room_projections || []).map((p) => [p.room_id, p]));
  const colorMap = Object.fromEntries((state.report?.room_color_recommendations || []).map((r) => [r.room_id, r]));
  const zoneBuckets = {};

  for (const room of prop.rooms || []) {
    const isSel = state.selected?.kind === "room" && state.selected?.id === room.id;
    const hasDef = (colorMap[room.id]?.active_defects?.length || 0) > 0;
    const swatch = COLOR_SWATCHES[room.wall_colors?.[0]] || "#334155";
    const stroke = isSel ? "#60A5FA" : hasDef ? "#F87171" : "#64748B";
    const strokeW = rBase * (isSel ? 0.015 : hasDef ? 0.012 : 0.007);
    const rawName = String(room.name || room.type || "Room");
    const label = rawName.length > 14 ? `${rawName.slice(0, 13)}…` : rawName;

    if (room.polygon_vertices?.length >= 3) {
      const pts = room.polygon_vertices.map(([x, y]) => `${x},${-y}`).join(" ");
      const poly = el("polygon", { points: pts, fill: swatch, "fill-opacity": 0.16, stroke, "stroke-width": strokeW, style: "cursor:pointer" }, root);
      poly.addEventListener("click", (e) => { e.stopPropagation(); callbacks.onSelect?.({ kind: "room", id: room.id }); });
      if (state.overlays.roomLabels) {
        const b = plotBounds(room.polygon_vertices);
        const mx = (b.minX + b.maxX) / 2;
        const my = (b.minY + b.maxY) / 2;
        const pw = Math.max(rBase * 0.28, label.length * fs * 0.42 + rBase * 0.08);
        el("rect", { x: mx - pw / 2, y: my - rBase * 0.06, width: pw, height: rBase * 0.12, rx: rBase * 0.02, fill: "#12151B", stroke: "#2D3545", "stroke-width": rBase * 0.005, "pointer-events": "none" }, root);
        const t = el("text", { x: mx, y: my, fill: "#F1F5F9", "font-size": fs * 0.66, "text-anchor": "middle", "dominant-baseline": "middle", "pointer-events": "none" }, root);
        t.textContent = label;
      }
      if (state.tool === "select" && isSel) {
        room.polygon_vertices.forEach(([vx, vy], idx) => {
          const h = el("circle", { cx: vx, cy: -vy, r: rBase * 0.024, fill: "#F1F5F9", stroke: "#60A5FA", "stroke-width": rBase * 0.008, style: "cursor:move", "data-vertex-kind": "room", "data-room-id": room.id, "data-vertex-idx": idx }, root);
          h.addEventListener("pointerdown", (e) => { e.stopPropagation(); dragVertex = { kind: "room", roomId: room.id, idx, snapshotTaken: false }; });
        });
      }
    } else {
      const z = projMap[room.id]?.primary_zone_16 || room.primary_zone_16 || room.primary_direction_8 || "N";
      zoneBuckets[z] = (zoneBuckets[z] || 0) + 1;
      const [rx, ry] = polarToSvg(cx, cy, rBase * Math.min(0.45 + (zoneBuckets[z] - 1) * 0.22, 0.85), zoneMidpointAngle(z), effNorth);
      const bw = Math.max(rBase * 0.34, label.length * fs * 0.44 + rBase * 0.11);
      const bh = rBase * 0.145;
      const g = el("g", { style: "cursor:pointer" }, root);
      el("rect", { x: rx - bw / 2, y: ry - bh / 2, width: bw, height: bh, rx: rBase * 0.02, fill: "#12151B", stroke, "stroke-width": strokeW }, g);
      el("rect", { x: rx - bw / 2 + rBase * 0.02, y: ry - bh / 2 + rBase * 0.028, width: rBase * 0.032, height: bh - rBase * 0.056, rx: rBase * 0.008, fill: swatch }, g);
      if (state.overlays.roomLabels) {
        const lbl = el("text", { x: rx + rBase * 0.028, y: ry, fill: "#F1F5F9", "font-size": fs * 0.66, "text-anchor": "middle", "dominant-baseline": "middle", "pointer-events": "none" }, g);
        lbl.textContent = label;
      }
      g.addEventListener("click", (e) => { e.stopPropagation(); callbacks.onSelect?.({ kind: "room", id: room.id }); });
    }
  }

  const epMap = Object.fromEntries((state.report?.geometry_summary?.entrance_padas || []).map((e) => [e.opening_id, e]));
  for (const op of prop.openings || []) {
    const ep = epMap[op.id];
    const [ox, oy] = op.midpoint_xy ? [op.midpoint_xy[0], -op.midpoint_xy[1]] : polarToSvg(cx, cy, rBase * 0.96, ep?.azimuth_deg || 0, effNorth);
    const isSel = state.selected?.kind === "opening" && state.selected?.id === op.id;
    const g = el("g", { style: "cursor:pointer" }, root);
    el("circle", { cx: ox, cy: oy, r: rBase * 0.052, fill: op.is_main_entrance ? "#4ADE80" : "#60A5FA", stroke: isSel ? "#FFFFFF" : "#0D1014", "stroke-width": rBase * 0.012 }, g);
    const t = el("text", { x: ox, y: oy, fill: "#0A0C0F", "font-size": fs * 0.66, "font-weight": 600, "text-anchor": "middle", "dominant-baseline": "middle", "font-family": "var(--font-mono)", "pointer-events": "none" }, g);
    t.textContent = ep?.pada_32 || op.wall_side || "D";
    g.addEventListener("click", (e) => { e.stopPropagation(); callbacks.onSelect?.({ kind: "opening", id: op.id }); });
  }

  for (const fx of prop.fixtures || []) {
    const z = fx.zone_16 || fx.direction_8 || "N";
    const [fxX, fxY] = fx.position_xy ? [fx.position_xy[0], -fx.position_xy[1]] : polarToSvg(cx, cy, rBase * 0.72, zoneMidpointAngle(z), effNorth);
    const isSel = state.selected?.kind === "fixture" && state.selected?.id === fx.id;
    const g = el("g", { style: "cursor:pointer" }, root);
    el("rect", { x: fxX - rBase * 0.032, y: fxY - rBase * 0.032, width: rBase * 0.064, height: rBase * 0.064, rx: rBase * 0.012, fill: "#191E26", stroke: isSel ? "#60A5FA" : "#FBBF24", "stroke-width": rBase * 0.008 }, g);
    const t = el("text", { x: fxX, y: fxY, fill: "#F1F5F9", "font-size": fs * 0.5, "text-anchor": "middle", "dominant-baseline": "middle", "font-family": "var(--font-mono)", "pointer-events": "none" }, g);
    t.textContent = (fx.type || "F").slice(0, 2);
    g.addEventListener("click", (e) => { e.stopPropagation(); callbacks.onSelect?.({ kind: "fixture", id: fx.id }); });
  }
}

export function renderCanvas() {
  const svg = document.getElementById("cad-svg");
  if (!svg || !state.propertyInput) return;
  svg.innerHTML = "";
  svg.classList.toggle("tool-draw", state.tool !== "select");
  svg.setAttribute("viewBox", `${viewBox.x} ${viewBox.y} ${viewBox.w} ${viewBox.h}`);

  const verts = state.propertyInput.plot.polygon_vertices;
  const b = plotBounds(verts);
  const ov = state.overlay;
  const cx = ov ? ov.centroid_xy[0] : (b.minX + b.maxX) / 2;
  const cy = ov ? -ov.centroid_xy[1] : (b.minY + b.maxY) / 2;
  const rBase = Math.max(b.w, b.h) * 0.56;
  const effNorth = ov ? ov.effective_north_deg : (state.propertyInput.orientation?.north_angle_deg || 0);

  if (state.blueprint.dataUrl) {
    el("image", { href: state.blueprint.dataUrl, x: b.minX, y: b.minY, width: b.w, height: b.h, opacity: state.blueprint.opacity, preserveAspectRatio: "xMidYMid meet" }, svg);
  }
  el("polygon", { points: verts.map(([x, y]) => `${x},${-y}`).join(" "), fill: "#161B22", "fill-opacity": 0.65, stroke: "#94A3B8", "stroke-width": rBase * 0.011, "stroke-linejoin": "round" }, svg);
  renderOverlays(svg, cx, cy, rBase, effNorth);
  renderEntities(svg, cx, cy, rBase, effNorth);

  if (state.tool === "select") {
    verts.forEach(([vx, vy], idx) => {
      const h = el("circle", { cx: vx, cy: -vy, r: rBase * 0.028, fill: "#F1F5F9", stroke: "#60A5FA", "stroke-width": rBase * 0.009, style: "cursor:move", "data-vertex-kind": "plot", "data-vertex-idx": idx }, svg);
      h.addEventListener("pointerdown", (e) => { e.stopPropagation(); dragVertex = { kind: "plot", idx, snapshotTaken: false }; });
    });
  }

  if (state.overlays.brahmasthan) {
    const col = ov?.centroid_inside_polygon === false ? "#F87171" : "#60A5FA";
    el("circle", { cx, cy, r: rBase * 0.028, fill: "#0D1014", stroke: col, "stroke-width": rBase * 0.009 }, svg);
    el("line", { x1: cx - rBase * 0.055, y1: cy, x2: cx + rBase * 0.055, y2: cy, stroke: col, "stroke-width": rBase * 0.007 }, svg);
    el("line", { x1: cx, y1: cy - rBase * 0.055, x2: cx, y2: cy + rBase * 0.055, stroke: col, "stroke-width": rBase * 0.007 }, svg);
  }

  if (state.draftVertices.length) {
    el("polyline", { points: state.draftVertices.map(([x, y]) => `${x},${-y}`).join(" "), fill: "none", stroke: "#60A5FA", "stroke-width": rBase * 0.01, "stroke-dasharray": `${rBase * 0.025} ${rBase * 0.015}` }, svg);
    const last = state.draftVertices[state.draftVertices.length - 1];
    const ghost = applySnapAndOrtho(state.cursorPlanPt, last);
    el("line", { x1: last[0], y1: -last[1], x2: ghost[0], y2: -ghost[1], stroke: "#93C5FD", "stroke-width": rBase * 0.008, "stroke-dasharray": `${rBase * 0.02} ${rBase * 0.015}` }, svg);
    const dLbl = el("text", { x: (last[0] + ghost[0]) / 2, y: -(last[1] + ghost[1]) / 2 - rBase * 0.04, fill: "#F1F5F9", "font-size": rBase * 0.05, "text-anchor": "middle", "font-family": "var(--font-mono)" }, svg);
    dLbl.textContent = `${segmentLength(last, ghost).toFixed(2)} ${state.propertyInput.plot.unit.toLowerCase()}`;
    state.draftVertices.forEach(([vx, vy]) => el("circle", { cx: vx, cy: -vy, r: rBase * 0.022, fill: "#60A5FA" }, svg));
  }

  document.getElementById("status-north").textContent = `N ${effNorth.toFixed(1)}°`;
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
    viewBox.x = mx - (mx - viewBox.x) * factor;
    viewBox.y = -my - (-my - viewBox.y) * factor;
    viewBox.w *= factor;
    viewBox.h *= factor;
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
    const statusCoords = document.getElementById("status-coords");
    if (statusCoords) statusCoords.textContent = `${raw[0].toFixed(2)}, ${raw[1].toFixed(2)}`;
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
