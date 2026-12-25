// Interactive SVG CAD viewport (renders strictly backend-computed overlay_geometry).

import { COLOR_SWATCHES, escapeHtml, state } from "./state.js";

const SVG_NS = "http://www.w3.org/2000/svg";
let viewBox = { x: -4, y: -14, w: 18, h: 18 };
let isPanning = false;
let panOrigin = null;
let callbacks = {};

function el(tag, attrs = {}, parent = null) {
  const node = document.createElementNS(SVG_NS, tag);
  for (const [k, v] of Object.entries(attrs)) {
    node.setAttribute(k, String(v));
  }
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
  if (rInner <= 0) {
    return `M ${cx} ${cy} L ${x1} ${y1} A ${rOuter} ${rOuter} 0 ${large} 1 ${x2} ${y2} Z`;
  }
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
  const prop = state.propertyInput;
  if (!prop?.plot?.polygon_vertices?.length) return;
  const b = plotBounds(prop.plot.polygon_vertices);
  const pad = Math.max(b.w, b.h) * 0.34;
  viewBox = { x: b.minX - pad, y: b.minY - pad, w: b.w + pad * 2, h: b.h + pad * 2 };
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
  const fs = rBase * 0.068;

  if (state.overlays.shaktiChakra && ov.zone_wedges) {
    const g = el("g", { class: "overlay-shakti", "data-layer": "shakti-16" }, root);
    for (const w of ov.zone_wedges) {
      const fill = w.balance_flag === "CUT"
        ? "rgba(239,68,68,0.09)"
        : w.balance_flag === "EXTENSION"
          ? "rgba(245,158,11,0.08)"
          : "rgba(56,189,248,0.035)";
      const d = wedgePath(cx, cy, 0, rBase * 1.16, w.start_deg, w.span_deg, effNorth);
      el("path", { d, fill, stroke: "rgba(56,189,248,0.34)", "stroke-width": rBase * 0.004, "data-zone": w.zone_code }, g);
      const [lx, ly] = polarToSvg(cx, cy, rBase * 1.07, w.start_deg + w.span_deg / 2, effNorth);
      const t = el("text", {
        x: lx, y: ly, fill: "#93c5fd", "font-size": fs, "text-anchor": "middle",
        "dominant-baseline": "middle", "font-family": "var(--font-mono)",
        "paint-order": "stroke", stroke: "#090c10", "stroke-width": rBase * 0.022, "stroke-linejoin": "round",
      }, g);
      t.textContent = w.zone_code;
    }
  }

  if (state.overlays.padvinyaas81 && ov.alt_padvinyaas_wedges) {
    const g = el("g", { class: "overlay-81-alt" }, root);
    for (const w of ov.alt_padvinyaas_wedges) {
      const [ex, ey] = polarToSvg(cx, cy, rBase * 1.24, w.start_deg, effNorth);
      el("line", { x1: cx, y1: cy, x2: ex, y2: ey, stroke: "#f59e0b", "stroke-width": rBase * 0.005, "stroke-dasharray": `${rBase * 0.02} ${rBase * 0.015}` }, g);
    }
  } else if (state.overlays.padvinyaas81 && state.propertyInput?.plot?.polygon_vertices) {
    const b = plotBounds(state.propertyInput.plot.polygon_vertices);
    const g = el("g", { class: "overlay-9x9-grid" }, root);
    for (let i = 1; i < 9; i += 1) {
      const x = b.minX + (b.w * i) / 9;
      const y = b.minY + (b.h * i) / 9;
      el("line", { x1: x, y1: b.minY, x2: x, y2: b.maxY, stroke: "rgba(167,139,250,0.3)", "stroke-width": rBase * 0.003 }, g);
      el("line", { x1: b.minX, y1: y, x2: b.maxX, y2: y, stroke: "rgba(167,139,250,0.3)", "stroke-width": rBase * 0.003 }, g);
    }
  }

  if (state.overlays.padas32 && ov.pada_wedges) {
    const g = el("g", { class: "overlay-padas-32" }, root);
    for (const p of ov.pada_wedges) {
      const d = wedgePath(cx, cy, rBase * 1.16, rBase * 1.27, p.start_deg, p.span_deg, effNorth);
      el("path", { d, fill: "rgba(17,22,31,0.7)", stroke: "rgba(139,148,158,0.3)", "stroke-width": rBase * 0.003 }, g);
      const [px, py] = polarToSvg(cx, cy, rBase * 1.215, p.start_deg + p.span_deg / 2, effNorth);
      const t = el("text", {
        x: px, y: py, fill: "#8b949e", "font-size": fs * 0.62, "text-anchor": "middle",
        "dominant-baseline": "middle", "font-family": "var(--font-mono)",
      }, g);
      t.textContent = p.pada_32;
    }
  }

  if (state.overlays.devtas45 && ov.devta_45_mappings?.length) {
    const g = el("g", { class: "overlay-devtas" }, root);
    const outer = ov.devta_45_mappings.filter((d) => d.ring === "Outer");
    outer.forEach((dev, idx) => {
      const deg = (idx * 360) / outer.length;
      const [dx, dy] = polarToSvg(cx, cy, rBase * 0.92, deg, effNorth);
      const dot = el("circle", { cx: dx, cy: dy, r: rBase * 0.015, fill: dev.needs_care ? "#f59e0b" : "#38bdf8", opacity: 0.72 }, g);
      const title = el("title", {}, dot);
      title.textContent = `${dev.index}. ${dev.name} (${dev.role})`;
    });
  }

  // True North reticle arrow
  const [nx, ny] = polarToSvg(cx, cy, rBase * 1.36, 0, effNorth);
  el("line", { x1: cx, y1: cy, x2: nx, y2: ny, stroke: "#38bdf8", "stroke-width": rBase * 0.009, "stroke-dasharray": `${rBase * 0.03} ${rBase * 0.015}` }, root);
  el("circle", { cx: nx, cy: ny, r: rBase * 0.035, fill: "#090c10", stroke: "#38bdf8", "stroke-width": rBase * 0.008 }, root);
  const nt = el("text", { x: nx, y: ny, fill: "#38bdf8", "font-size": fs * 0.75, "font-weight": 600, "text-anchor": "middle", "dominant-baseline": "middle" }, root);
  nt.textContent = "N";
}

function renderEntities(root, cx, cy, rBase, effNorth) {
  const prop = state.propertyInput;
  const fs = rBase * 0.062;
  const rooms = prop.rooms || [];
  const projMap = Object.fromEntries((state.report?.geometry_summary?.room_projections || []).map((p) => [p.room_id, p]));
  const colorMap = Object.fromEntries((state.report?.room_color_recommendations || []).map((r) => [r.room_id, r]));
  const zoneBuckets = {};

  for (const room of rooms) {
    const isSel = state.selected?.kind === "room" && state.selected?.id === room.id;
    const rec = colorMap[room.id];
    const hasDef = rec?.active_defects?.length > 0;
    const wallCol = room.wall_colors?.[0];
    const swatch = COLOR_SWATCHES[wallCol] || "#1e293b";
    const stroke = isSel ? "#38bdf8" : hasDef ? "#ef4444" : "#94a3b8";
    const strokeW = isSel ? rBase * 0.016 : hasDef ? rBase * 0.012 : rBase * 0.006;

    if (room.polygon_vertices?.length >= 3) {
      const pts = room.polygon_vertices.map(([x, y]) => `${x},${-y}`).join(" ");
      const poly = el("polygon", { points: pts, fill: swatch, "fill-opacity": 0.34, stroke, "stroke-width": strokeW, style: "cursor:pointer" }, root);
      poly.addEventListener("click", (e) => { e.stopPropagation(); callbacks.onSelect?.({ kind: "room", id: room.id }); });
      if (state.overlays.roomLabels) {
        const b = plotBounds(room.polygon_vertices);
        const t = el("text", { x: (b.minX + b.maxX) / 2, y: (b.minY + b.maxY) / 2, fill: "#e6edf3", "font-size": fs, "text-anchor": "middle", "dominant-baseline": "middle", "pointer-events": "none" }, root);
        t.textContent = room.name || room.type;
      }
    } else {
      const z = projMap[room.id]?.primary_zone_16 || room.primary_zone_16 || room.primary_direction_8 || "N";
      zoneBuckets[z] = (zoneBuckets[z] || 0) + 1;
      const radFactor = 0.44 + (zoneBuckets[z] - 1) * 0.22;
      const [rx, ry] = polarToSvg(cx, cy, rBase * Math.min(radFactor, 0.86), zoneMidpointAngle(z), effNorth);
      const rawName = String(room.name || room.type || "Room");
      const label = rawName.length > 14 ? `${rawName.slice(0, 13)}…` : rawName;
      const bw = Math.max(rBase * 0.34, label.length * fs * 0.44 + rBase * 0.11);
      const bh = rBase * 0.145;
      const g = el("g", { style: "cursor:pointer" }, root);
      el("rect", { x: rx - bw / 2, y: ry - bh / 2, width: bw, height: bh, rx: rBase * 0.022, fill: "#11161f", stroke, "stroke-width": strokeW }, g);
      el("rect", { x: rx - bw / 2 + rBase * 0.018, y: ry - bh / 2 + rBase * 0.026, width: rBase * 0.032, height: bh - rBase * 0.052, rx: rBase * 0.008, fill: swatch }, g);
      if (state.overlays.roomLabels) {
        const lbl = el("text", { x: rx + rBase * 0.028, y: ry, fill: "#e6edf3", "font-size": fs * 0.66, "text-anchor": "middle", "dominant-baseline": "middle", "pointer-events": "none" }, g);
        lbl.textContent = label;
      }
      g.addEventListener("click", (e) => { e.stopPropagation(); callbacks.onSelect?.({ kind: "room", id: room.id }); });
    }
  }

  // Openings / Entrances
  const epMap = Object.fromEntries((state.report?.geometry_summary?.entrance_padas || []).map((e) => [e.opening_id, e]));
  for (const op of prop.openings || []) {
    const ep = epMap[op.id];
    const [ox, oy] = op.midpoint_xy ? [op.midpoint_xy[0], -op.midpoint_xy[1]] : polarToSvg(cx, cy, rBase * 0.96, ep?.azimuth_deg || 0, effNorth);
    const isSel = state.selected?.kind === "opening" && state.selected?.id === op.id;
    const g = el("g", { style: "cursor:pointer" }, root);
    el("circle", { cx: ox, cy: oy, r: rBase * 0.055, fill: op.is_main_entrance ? "#10b981" : "#38bdf8", stroke: isSel ? "#ffffff" : "#090c10", "stroke-width": rBase * 0.012 }, g);
    const t = el("text", { x: ox, y: oy, fill: "#090c10", "font-size": fs * 0.65, "font-weight": 600, "text-anchor": "middle", "dominant-baseline": "middle", "font-family": "var(--font-mono)", "pointer-events": "none" }, g);
    t.textContent = ep?.pada_32 || (op.wall_side || "D");
    g.addEventListener("click", (e) => { e.stopPropagation(); callbacks.onSelect?.({ kind: "opening", id: op.id }); });
  }

  // Fixtures
  for (const fx of prop.fixtures || []) {
    const z = fx.zone_16 || fx.direction_8 || "N";
    const [fxX, fxY] = fx.position_xy ? [fx.position_xy[0], -fx.position_xy[1]] : polarToSvg(cx, cy, rBase * 0.72, zoneMidpointAngle(z), effNorth);
    const isSel = state.selected?.kind === "fixture" && state.selected?.id === fx.id;
    const g = el("g", { style: "cursor:pointer" }, root);
    el("rect", { x: fxX - rBase * 0.032, y: fxY - rBase * 0.032, width: rBase * 0.064, height: rBase * 0.064, rx: rBase * 0.01, fill: "#1f2937", stroke: isSel ? "#38bdf8" : "#f59e0b", "stroke-width": rBase * 0.008 }, g);
    const t = el("text", { x: fxX, y: fxY, fill: "#e6edf3", "font-size": fs * 0.48, "text-anchor": "middle", "dominant-baseline": "middle", "font-family": "var(--font-mono)", "pointer-events": "none" }, g);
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
    el("image", {
      href: state.blueprint.dataUrl, x: b.minX, y: b.minY, width: b.w, height: b.h,
      opacity: state.blueprint.opacity, preserveAspectRatio: "xMidYMid meet",
    }, svg);
  }

  renderOverlays(svg, cx, cy, rBase, effNorth);

  const pts = verts.map(([x, y]) => `${x},${-y}`).join(" ");
  el("polygon", { points: pts, fill: "rgba(56,189,248,0.03)", stroke: "#e6edf3", "stroke-width": rBase * 0.014, "stroke-linejoin": "round" }, svg);

  renderEntities(svg, cx, cy, rBase, effNorth);

  if (state.overlays.brahmasthan) {
    const col = ov?.centroid_inside_polygon === false ? "#ef4444" : "#38bdf8";
    el("circle", { cx, cy, r: rBase * 0.032, fill: "#090c10", stroke: col, "stroke-width": rBase * 0.01 }, svg);
    el("line", { x1: cx - rBase * 0.06, y1: cy, x2: cx + rBase * 0.06, y2: cy, stroke: col, "stroke-width": rBase * 0.008 }, svg);
    el("line", { x1: cx, y1: cy - rBase * 0.06, x2: cx, y2: cy + rBase * 0.06, stroke: col, "stroke-width": rBase * 0.008 }, svg);
  }

  if (state.draftVertices.length) {
    const dpts = state.draftVertices.map(([x, y]) => `${x},${-y}`).join(" ");
    el("polyline", { points: dpts, fill: "none", stroke: "#38bdf8", "stroke-width": rBase * 0.012, "stroke-dasharray": `${rBase * 0.03} ${rBase * 0.02}` }, svg);
    for (const [vx, vy] of state.draftVertices) {
      el("circle", { cx: vx, cy: -vy, r: rBase * 0.024, fill: "#38bdf8" }, svg);
    }
  }

  document.getElementById("canvas-north-badge").textContent = `True North ${effNorth.toFixed(1)}°`;
  document.getElementById("canvas-grid-badge").textContent = state.report?.active_config?.gridding_method || "";
  document.getElementById("centroid-warning-badge").classList.toggle("hidden", ov?.centroid_inside_polygon !== false);
  const drawing = state.tool === "plot" || state.tool === "room";
  document.getElementById("btn-finish-poly").classList.toggle("hidden", !(drawing && state.draftVertices.length >= 3));
  document.getElementById("btn-undo-vertex").classList.toggle("hidden", !(drawing && state.draftVertices.length >= 1));
  renderSelectionBar();
}

function renderSelectionBar() {
  const bar = document.getElementById("selection-bar");
  if (!state.selected || !state.propertyInput) {
    bar.classList.add("hidden");
    return;
  }
  const { kind, id } = state.selected;
  const arr = kind === "room" ? state.propertyInput.rooms : kind === "opening" ? state.propertyInput.openings : state.propertyInput.fixtures;
  const item = (arr || []).find((x) => x.id === id);
  if (!item) { bar.classList.add("hidden"); return; }

  const colorSelect = kind === "room"
    ? `<div class="field-group"><span class="field-label">Wall color</span><select id="sel-color">${Object.keys(COLOR_SWATCHES).map((c) => `<option value="${c}" ${(item.wall_colors?.[0] || "") === c ? "selected" : ""}>${c}</option>`).join("")}</select></div>`
    : "";
  bar.classList.remove("hidden");
  bar.innerHTML = `
    <div class="dock-heading"><span>${escapeHtml(kind.toUpperCase())}: ${escapeHtml(item.name || item.type || item.id)}</span>
      <button class="btn btn-sm" id="sel-close" type="button">×</button></div>
    <div class="mono" style="font-size:10px;color:var(--ink-muted);">${escapeHtml(id)} · ${escapeHtml(item.primary_zone_16 || item.zone_16 || item.wall_side || "")}</div>
    ${colorSelect}
    <button class="btn btn-sm btn-danger" id="sel-delete" type="button">Delete</button>
  `;
  bar.querySelector("#sel-close").onclick = () => callbacks.onSelect?.(null);
  bar.querySelector("#sel-delete").onclick = () => callbacks.onDeleteSelected?.();
  const cEl = bar.querySelector("#sel-color");
  if (cEl) cEl.onchange = (e) => callbacks.onEditRoomColor?.(id, e.target.value);
}

export function initCanvas(cbs) {
  callbacks = cbs;
  const svg = document.getElementById("cad-svg");
  svg.addEventListener("wheel", (e) => {
    e.preventDefault();
    const factor = e.deltaY > 0 ? 1.12 : 0.89;
    const [mx, my] = screenToPlan(svg, e.clientX, e.clientY);
    const sy = -my;
    viewBox.x = mx - (mx - viewBox.x) * factor;
    viewBox.y = sy - (sy - viewBox.y) * factor;
    viewBox.w *= factor;
    viewBox.h *= factor;
    svg.setAttribute("viewBox", `${viewBox.x} ${viewBox.y} ${viewBox.w} ${viewBox.h}`);
  }, { passive: false });

  svg.addEventListener("pointerdown", (e) => {
    if (state.tool !== "select") {
      const pt = screenToPlan(svg, e.clientX, e.clientY);
      callbacks.onCanvasClick?.(pt);
      return;
    }
    if (e.target === svg) callbacks.onSelect?.(null);
    isPanning = true;
    panOrigin = { x: e.clientX, y: e.clientY, vx: viewBox.x, vy: viewBox.y };
    svg.classList.add("panning");
  });

  window.addEventListener("pointermove", (e) => {
    if (!isPanning || !panOrigin) return;
    const rect = svg.getBoundingClientRect();
    viewBox.x = panOrigin.vx - ((e.clientX - panOrigin.x) * viewBox.w) / Math.max(rect.width, 1);
    viewBox.y = panOrigin.vy - ((e.clientY - panOrigin.y) * viewBox.h) / Math.max(rect.height, 1);
    svg.setAttribute("viewBox", `${viewBox.x} ${viewBox.y} ${viewBox.w} ${viewBox.h}`);
  });

  window.addEventListener("pointerup", () => {
    isPanning = false;
    panOrigin = null;
    svg.classList.remove("panning");
  });

  svg.addEventListener("dblclick", () => {
    if ((state.tool === "plot" || state.tool === "room") && state.draftVertices.length >= 3) {
      callbacks.onFinishPolygon?.();
    }
  });
}
