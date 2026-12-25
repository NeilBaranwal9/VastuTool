// Pure safe DOM & SVG builders (zero HTML string injection anywhere in VastuTool Studio).

const SVG_NS = "http://www.w3.org/2000/svg";
const BOOL_PROPS = new Set(["checked", "disabled", "selected", "hidden"]);

export function escapeHtml(val) {
  return String(val ?? "")
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;")
    .replaceAll("'", "&#39;");
}

export function clearEl(node) {
  if (node) node.replaceChildren();
}

function appendChildSafe(parent, child) {
  if (child === null || child === undefined || child === false) return;
  if (Array.isArray(child)) {
    for (const item of child) appendChildSafe(parent, item);
    return;
  }
  parent.appendChild(child instanceof Node ? child : document.createTextNode(String(child)));
}

export function mount(parent, ...children) {
  if (!parent) return parent;
  clearEl(parent);
  for (const child of children) appendChildSafe(parent, child);
  return parent;
}

function applySpecialAttr(node, key, val) {
  if (key === "class") node.className = String(val);
  else if (key === "text") node.textContent = String(val);
  else if (key === "value") node.value = String(val);
  else if (key === "data") Object.assign(node.dataset, val);
  else if (key === "on") bindEvents(node, val);
  else if (BOOL_PROPS.has(key)) node[key] = Boolean(val);
  else node.setAttribute(key, val === true ? "" : String(val));
}

function bindEvents(node, handlers) {
  for (const [ev, fn] of Object.entries(handlers || {})) {
    if (fn) node.addEventListener(ev, fn);
  }
}

export function el(tag, attrs = {}, ...children) {
  const node = document.createElement(tag);
  for (const [key, val] of Object.entries(attrs || {})) {
    if (val === undefined || val === null || val === false) continue;
    applySpecialAttr(node, key, val);
  }
  for (const child of children) appendChildSafe(node, child);
  return node;
}

export function svgEl(tag, attrs = {}, parent = null) {
  const node = document.createElementNS(SVG_NS, tag);
  for (const [key, val] of Object.entries(attrs || {})) {
    if (val === undefined || val === null) continue;
    if (key === "text") node.textContent = String(val);
    else node.setAttribute(key, String(val));
  }
  if (parent) parent.appendChild(node);
  return node;
}
