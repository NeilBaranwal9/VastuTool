// Shared reusable Studio DOM components (badges, swatches, tables, selects, fields).

import { el, svgEl } from "./dom.js";

export function badgeEl(label, variantClass = "badge-neutral", extraStyle = null) {
  const attrs = { class: `badge ${variantClass}`, text: label };
  if (extraStyle) attrs.style = extraStyle;
  return el("span", attrs);
}

export function statusBannerEl(text, isError = false) {
  return el("div", { class: isError ? "status-banner error" : "status-banner", text });
}

export function sectionLabelEl(leftNode, rightNode = null, style = null) {
  const attrs = { class: "field-label" };
  if (style) attrs.style = style;
  return el("div", attrs, el("span", {}, leftNode), rightNode);
}

export function fieldGroupEl({ label, forId, control, rightNode = null, style = null }) {
  const attrs = { class: "field-group" };
  if (style) attrs.style = style;
  const labelAttrs = { class: "field-label" };
  if (forId) labelAttrs.for = forId;
  const head = rightNode ? el("label", labelAttrs, el("span", { text: label }), rightNode) : el("label", { ...labelAttrs, text: label });
  return el("div", attrs, head, control);
}

export function selectEl({ id, value, options, ariaLabel, className, data, onChange }) {
  const attrs = { id, on: onChange ? { change: onChange } : null };
  if (ariaLabel) attrs["aria-label"] = ariaLabel;
  if (className) attrs.class = className;
  if (data) attrs.data = data;
  const sel = el("select", attrs);
  for (const opt of options) {
    const val = typeof opt === "object" ? opt.value : opt;
    const lbl = typeof opt === "object" ? opt.label : opt;
    sel.appendChild(el("option", { value: val, selected: String(val) === String(value), text: lbl }));
  }
  return sel;
}

export function swatchTileEl({ swatch, stateKey, roomId = null, isCurrent = false, compact = false, onPick = null }) {
  const boxStyle = compact
    ? `width:20px;height:20px;background:${swatch.hex};`
    : `background:${swatch.hex};`;
  const nameText = isCurrent ? `${swatch.name} *` : swatch.name;
  const inner = [
    el("span", { class: "swatch-box", style: boxStyle, "aria-hidden": "true" }),
    el("span", { class: "swatch-meta" },
      el("span", { class: "swatch-name", style: compact ? "font-size:10px;" : null, text: nameText }),
      el("span", { class: "swatch-hex", style: compact ? "font-size:9px;" : null, text: swatch.hex })),
  ];
  const baseAttrs = {
    class: `swatch-tile state-${stateKey}`,
    style: compact ? "padding:4px 6px;" : null,
    data: { swatchState: stateKey, swatchHex: swatch.hex },
  };
  if (!onPick) {
    return el("div", { ...baseAttrs, title: `${swatch.code} — Incompatible` }, inner);
  }
  baseAttrs.type = "button";
  baseAttrs.title = `Preview ${swatch.name} (${swatch.hex})`;
  baseAttrs.data.whatifRoom = roomId;
  baseAttrs.data.whatifColor = swatch.code;
  baseAttrs.on = { click: () => onPick(roomId, swatch.code) };
  return el("button", baseAttrs, inner);
}

export function swatchGroupEl(labelText, badgeLabel, badgeCls, tiles) {
  return [
    el("div", { class: "swatch-group-label" }, el("span", { text: labelText }), badgeEl(badgeLabel, badgeCls)),
    el("div", { class: "swatch-grid" }, tiles.length ? tiles : el("span", { style: "font-size:11px;color:var(--text-secondary);", text: "None listed" })),
  ];
}

export function dataTableEl(headers, rows, maxHeight = null) {
  const thead = headers
    ? el("thead", {}, el("tr", {}, headers.map((h) => (h instanceof Node ? h : el("th", { text: h })))))
    : null;
  const tbody = el("tbody", {}, rows);
  const wrapAttrs = { class: "table-wrap" };
  if (maxHeight) wrapAttrs.style = `max-height:${maxHeight};overflow-y:auto;`;
  return el("div", wrapAttrs, el("table", { class: "data-table" }, thead, tbody));
}

export function iconSvgEl(paths, size = null) {
  const attrs = { viewBox: "0 0 24 24", fill: "none", stroke: "currentColor", "stroke-width": "1.5", "aria-hidden": "true" };
  if (size) { attrs.width = size; attrs.height = size; }
  const svg = svgEl("svg", attrs);
  for (const [tag, shapeAttrs] of paths) svgEl(tag, shapeAttrs, svg);
  return svg;
}
