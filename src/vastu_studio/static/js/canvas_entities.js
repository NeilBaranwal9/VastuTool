// SVG entity renderers: rooms, openings (doors/padas), fixtures, vertex handles.

import { renderSvgBlueprintIcon } from "./cad_icons.js";
import { plotBounds, polarToSvg, zoneMidpointAngle } from "./canvas_overlays.js";
import { getSwatchHex } from "./color_swatches.js";
import { svgEl } from "./dom.js";
import { state } from "./state.js";

function roomStroke(isSel, hasDef) {
  if (isSel) return { stroke: "var(--room-stroke-selected)", swFactor: 0.014 };
  if (hasDef) return { stroke: "var(--verdict-critical)", swFactor: 0.01 };
  return { stroke: "var(--room-stroke-neutral)", swFactor: 0.0065 };
}

function roomLabel(room) {
  const rawName = String(room.name || room.type || "Room");
  return rawName.length > 14 ? `${rawName.slice(0, 13)}…` : rawName;
}

function roomStyle(room, colorMap) {
  const isSel = state.selected?.kind === "room" && state.selected?.id === room.id;
  const hasDef = Boolean(colorMap[room.id]?.active_defects?.length);
  return {
    isSel,
    fill: isSel ? "var(--room-fill-selected)" : "var(--room-fill-neutral)",
    ...roomStroke(isSel, hasDef),
    swatchHex: getSwatchHex(room.wall_colors?.[0]),
    label: roomLabel(room),
  };
}

function attachRoomVertices(root, room, rBase, onDragStart) {
  if (state.tool !== "select") return;
  room.polygon_vertices.forEach(([vx, vy], idx) => {
    const h = svgEl("circle", {
      cx: vx, cy: -vy, r: rBase * 0.025, fill: "var(--text-primary)", stroke: "var(--accent-primary)",
      "stroke-width": rBase * 0.009, style: "cursor:move",
      "data-vertex-kind": "room", "data-room-id": room.id, "data-vertex-idx": idx,
    }, root);
    h.addEventListener("pointerdown", (e) => {
      e.stopPropagation();
      onDragStart({ kind: "room", roomId: room.id, idx, snapshotTaken: false });
    });
  });
}

function drawPolygonRoom(root, room, frame, st, hooks) {
  const r = frame.rBase;
  const pts = room.polygon_vertices.map(([x, y]) => `${x},${-y}`).join(" ");
  const poly = svgEl("polygon", {
    points: pts, fill: st.fill, stroke: st.stroke, "stroke-width": r * st.swFactor,
    style: "cursor:pointer", "data-room-id": room.id,
  }, root);
  poly.addEventListener("click", (e) => { e.stopPropagation(); hooks.onSelect?.({ kind: "room", id: room.id }); });
  const b = plotBounds(room.polygon_vertices);
  svgEl("circle", { cx: b.minX + r * 0.04, cy: b.minY + r * 0.04, r: r * 0.018, fill: st.swatchHex, stroke: "var(--bg-canvas)", "stroke-width": r * 0.004, "pointer-events": "none" }, root);
  if (state.overlays.roomLabels) {
    const mx = (b.minX + b.maxX) / 2, my = (b.minY + b.maxY) / 2;
    const pw = Math.max(r * 0.28, st.label.length * frame.fs * 0.42 + r * 0.08);
    svgEl("rect", { x: mx - pw / 2, y: my - r * 0.058, width: pw, height: r * 0.116, rx: r * 0.018, fill: "var(--bg-panel)", stroke: st.isSel ? "var(--accent-primary)" : "var(--border-default)", "stroke-width": r * 0.004, "pointer-events": "none" }, root);
    svgEl("text", { x: mx, y: my, fill: "var(--text-primary)", "font-size": frame.fs * 0.64, "text-anchor": "middle", "dominant-baseline": "middle", "pointer-events": "none", text: st.label }, root);
  }
  if (st.isSel) attachRoomVertices(root, room, r, hooks.onDragStart);
}

function drawPillRoom(root, room, frame, st, maps, hooks) {
  const z = maps.proj[room.id]?.primary_zone_16 || room.primary_zone_16 || room.primary_direction_8 || "N";
  maps.buckets[z] = (maps.buckets[z] || 0) + 1;
  const r = frame.rBase;
  const radius = r * Math.min(0.45 + (maps.buckets[z] - 1) * 0.22, 0.85);
  const [rx, ry] = polarToSvg(frame, radius, zoneMidpointAngle(z));
  const bw = Math.max(r * 0.36, st.label.length * frame.fs * 0.44 + r * 0.12);
  const bh = r * 0.14;
  const g = svgEl("g", { style: "cursor:pointer", "data-room-id": room.id }, root);
  svgEl("rect", { x: rx - bw / 2, y: ry - bh / 2, width: bw, height: bh, rx: r * 0.018, fill: st.isSel ? "var(--bg-active)" : "var(--bg-panel)", stroke: st.stroke, "stroke-width": r * st.swFactor }, g);
  svgEl("circle", { cx: rx - bw / 2 + r * 0.045, cy: ry, r: r * 0.022, fill: st.swatchHex, stroke: "var(--border-strong)", "stroke-width": r * 0.004 }, g);
  if (state.overlays.roomLabels) {
    svgEl("text", { x: rx + r * 0.026, y: ry, fill: "var(--text-primary)", "font-size": frame.fs * 0.64, "text-anchor": "middle", "dominant-baseline": "middle", "pointer-events": "none", text: st.label }, g);
  }
  g.addEventListener("click", (e) => { e.stopPropagation(); hooks.onSelect?.({ kind: "room", id: room.id }); });
}

function openingPos(op, ep, frame) {
  if (op.midpoint_xy) return [op.midpoint_xy[0], -op.midpoint_xy[1]];
  return polarToSvg(frame, frame.rBase * 0.96, ep?.azimuth_deg || 0);
}

function openingStroke(op) {
  if (state.selected?.kind === "opening" && state.selected?.id === op.id) return "var(--accent-primary)";
  return op.is_main_entrance ? "var(--verdict-ideal)" : "var(--border-strong)";
}

function drawWindowSymbol(g, ox, oy, rBase, stroke) {
  const hw = rBase * 0.068, hh = rBase * 0.022;
  svgEl("rect", { x: ox - hw, y: oy - hh, width: hw * 2, height: hh * 2, rx: rBase * 0.006, fill: "var(--bg-canvas)", stroke, "stroke-width": rBase * 0.007 }, g);
  svgEl("line", { x1: ox - hw, y1: oy, x2: ox + hw, y2: oy, stroke: "var(--accent-primary)", "stroke-width": rBase * 0.005 }, g);
  svgEl("line", { x1: ox, y1: oy - hh, x2: ox, y2: oy + hh, stroke: "var(--accent-primary)", "stroke-width": rBase * 0.005 }, g);
}

function drawOpening(root, op, frame, epMap, onSelect) {
  const ep = epMap[op.id];
  const [ox, oy] = openingPos(op, ep, frame);
  const g = svgEl("g", { style: "cursor:pointer", "data-opening-id": op.id, "data-opening-kind": op.kind }, root);
  if (op.kind === "WINDOW") {
    drawWindowSymbol(g, ox, oy, frame.rBase, openingStroke(op));
  } else {
    const w = frame.rBase * 0.12, h = frame.rBase * 0.082;
    const tag = op.attributes?.catalog_code || ep?.pada_32 || op.wall_side || "D";
    svgEl("rect", { x: ox - w / 2, y: oy - h / 2, width: w, height: h, rx: frame.rBase * 0.022, fill: "var(--bg-elevated)", stroke: openingStroke(op), "stroke-width": frame.rBase * 0.008 }, g);
    svgEl("circle", { cx: ox - w * 0.27, cy: oy, r: frame.rBase * 0.014, fill: op.is_main_entrance ? "var(--verdict-ideal)" : "var(--verdict-info)" }, g);
    svgEl("text", { x: ox + w * 0.12, y: oy, fill: "var(--text-primary)", "font-size": frame.fs * 0.56, "font-weight": 500, "text-anchor": "middle", "dominant-baseline": "middle", "font-family": "var(--font-mono)", "pointer-events": "none", text: tag }, g);
  }
  g.addEventListener("click", (e) => { e.stopPropagation(); onSelect?.({ kind: "opening", id: op.id }); });
}

function drawFixture(root, fx, frame, onSelect) {
  const z = fx.zone_16 || fx.direction_8 || "N";
  const [x, y] = fx.position_xy ? [fx.position_xy[0], -fx.position_xy[1]] : polarToSvg(frame, frame.rBase * 0.72, zoneMidpointAngle(z));
  const isSel = state.selected?.kind === "fixture" && state.selected?.id === fx.id;
  const catCode = fx.attributes?.catalog_code;
  const half = frame.rBase * (catCode ? 0.044 : 0.032);
  const stroke = isSel ? "var(--accent-primary)" : "var(--accent-secondary)";
  const g = svgEl("g", { style: "cursor:pointer", "data-fixture-id": fx.id, "data-catalog-code": catCode || "" }, root);
  svgEl("rect", { x: x - half, y: y - half, width: half * 2, height: half * 2, rx: frame.rBase * 0.012, fill: "var(--bg-elevated)", stroke, "stroke-width": frame.rBase * 0.007 }, g);
  if (catCode) {
    renderSvgBlueprintIcon(g, catCode, x, y, half * 0.62, stroke);
    svgEl("text", { x, y: y + half + frame.fs * 0.36, fill: "var(--text-secondary)", "font-size": frame.fs * 0.42, "text-anchor": "middle", "font-family": "var(--font-mono)", "paint-order": "stroke", stroke: "var(--bg-canvas)", "stroke-width": frame.rBase * 0.018, "pointer-events": "none", text: catCode }, g);
  } else {
    svgEl("text", { x, y, fill: "var(--text-primary)", "font-size": frame.fs * 0.48, "text-anchor": "middle", "dominant-baseline": "middle", "font-family": "var(--font-mono)", "pointer-events": "none", text: (fx.type || "F").slice(0, 2) }, g);
  }
  g.addEventListener("click", (e) => { e.stopPropagation(); onSelect?.({ kind: "fixture", id: fx.id }); });
}

function indexByKey(items, key) {
  return Object.fromEntries((items || []).map((item) => [item[key], item]));
}

export function renderEntities(root, frame, hooks) {
  const prop = state.propertyInput;
  const maps = {
    proj: indexByKey(state.report?.geometry_summary?.room_projections, "room_id"),
    colors: indexByKey(state.report?.room_color_recommendations, "room_id"),
    buckets: {},
  };
  for (const room of prop.rooms || []) {
    const st = roomStyle(room, maps.colors);
    if (room.polygon_vertices?.length >= 3) drawPolygonRoom(root, room, frame, st, hooks);
    else drawPillRoom(root, room, frame, st, maps, hooks);
  }
  const epMap = indexByKey(state.report?.geometry_summary?.entrance_padas, "opening_id");
  for (const op of prop.openings || []) drawOpening(root, op, frame, epMap, hooks.onSelect);
  for (const fx of prop.fixtures || []) drawFixture(root, fx, frame, hooks.onSelect);
}
