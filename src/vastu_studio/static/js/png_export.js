// Offline 2.5x HiDPI SVG blueprint to PNG exporter with inlined CSS custom property tokens.

import { el } from "./dom.js";

const COLOR_PROPS = ["fill", "stroke", "color"];
const VAR_RE = /var\(\s*(--[a-z0-9-]+)\s*\)/gi;

function resolveCssVars(value, cs) {
  if (!value || !value.includes("var(")) return value;
  return value.replace(VAR_RE, (_m, name) => cs.getPropertyValue(name).trim() || "transparent");
}

function inlineSvgNodeStyles(clone, cs) {
  const nodes = [clone, ...clone.querySelectorAll("*")];
  for (const node of nodes) {
    for (const attr of COLOR_PROPS) {
      const raw = node.getAttribute(attr);
      if (raw && raw.includes("var(")) node.setAttribute(attr, resolveCssVars(raw, cs));
    }
    const style = node.getAttribute("style");
    if (style && style.includes("var(")) node.setAttribute("style", resolveCssVars(style, cs));
    const ff = node.getAttribute("font-family");
    if (ff && ff.includes("var(")) node.setAttribute("font-family", resolveCssVars(ff, cs));
  }
}

export function serializeSvgForExport(svgEl, scale = 2.5) {
  const rect = svgEl.getBoundingClientRect();
  const w = Math.max(Math.round(rect.width), 800);
  const h = Math.max(Math.round(rect.height), 560);
  const clone = svgEl.cloneNode(true);
  clone.setAttribute("xmlns", "http://www.w3.org/2000/svg");
  clone.setAttribute("width", String(w * scale));
  clone.setAttribute("height", String(h * scale));
  const cs = getComputedStyle(document.documentElement);
  inlineSvgNodeStyles(clone, cs);
  const bg = cs.getPropertyValue("--bg-canvas").trim() || "black";
  return { svgString: new XMLSerializer().serializeToString(clone), width: Math.round(w * scale), height: Math.round(h * scale), bg };
}

function triggerDownload(blob, filename) {
  const url = URL.createObjectURL(blob);
  const a = el("a", { href: url, download: filename });
  document.body.appendChild(a);
  a.click();
  a.remove();
  URL.revokeObjectURL(url);
}

export function renderBlueprintToPngBlob(svgEl, scale = 2.5) {
  const { svgString, width, height, bg } = serializeSvgForExport(svgEl, scale);
  const svgUrl = URL.createObjectURL(new Blob([svgString], { type: "image/svg+xml;charset=utf-8" }));
  return new Promise((resolve, reject) => {
    const img = new Image();
    img.onload = () => {
      const canvas = document.createElement("canvas");
      canvas.width = width;
      canvas.height = height;
      const ctx = canvas.getContext("2d");
      ctx.fillStyle = bg;
      ctx.fillRect(0, 0, width, height);
      ctx.drawImage(img, 0, 0, width, height);
      URL.revokeObjectURL(svgUrl);
      canvas.toBlob((blob) => (blob ? resolve(blob) : reject(new Error("PNG encoding failed"))), "image/png");
    };
    img.onerror = () => {
      URL.revokeObjectURL(svgUrl);
      reject(new Error("Failed to rasterize SVG blueprint"));
    };
    img.src = svgUrl;
  });
}

export async function exportBlueprintPng(svgEl, filename = "vastutool_blueprint.png") {
  if (!svgEl) return null;
  const blob = await renderBlueprintToPngBlob(svgEl, 2.5);
  triggerDownload(blob, filename);
  return blob;
}
