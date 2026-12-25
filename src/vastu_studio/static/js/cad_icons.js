// Inline SVG architectural icon factory (zero emojis, pure DOM nodes).

import { CATALOG_ICON_PATHS, TOOL_ICON_PATHS } from "./cad_icons_data.js";
import { svgEl } from "./dom.js";

function buildIcon(paths, size = 18, strokeWidth = 1.45) {
  const svg = svgEl("svg", {
    width: size,
    height: size,
    viewBox: "0 0 18 18",
    fill: "none",
    stroke: "currentColor",
    "stroke-width": strokeWidth,
    "stroke-linecap": "round",
    "stroke-linejoin": "round",
    "aria-hidden": "true",
    class: "cad-icon-svg",
  });
  for (const [tag, attrs] of paths || TOOL_ICON_PATHS.pack) {
    svgEl(tag, attrs, svg);
  }
  return svg;
}

export function toolIconEl(name, size = 16) {
  return buildIcon(TOOL_ICON_PATHS[name] || TOOL_ICON_PATHS.select, size, 1.45);
}

export function catalogIconEl(code, size = 18) {
  const key = String(code || "").toUpperCase();
  return buildIcon(CATALOG_ICON_PATHS[key] || TOOL_ICON_PATHS.pack, size, 1.4);
}

export function renderSvgBlueprintIcon(parent, code, cx, cy, halfSize, stroke) {
  const key = String(code || "").toUpperCase();
  const paths = CATALOG_ICON_PATHS[key];
  if (!paths) return;
  const scale = (halfSize * 1.45) / 9;
  const tx = cx - halfSize * 1.45;
  const ty = cy - halfSize * 1.45;
  const g = svgEl("g", {
    transform: `translate(${tx.toFixed(3)} ${ty.toFixed(3)}) scale(${scale.toFixed(4)})`,
    fill: "none",
    stroke,
    "stroke-width": 1.45,
    "stroke-linecap": "round",
    "stroke-linejoin": "round",
    "pointer-events": "none",
  }, parent);
  for (const [tag, attrs] of paths) svgEl(tag, attrs, g);
}
