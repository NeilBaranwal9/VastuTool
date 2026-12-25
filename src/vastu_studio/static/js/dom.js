// Safe DOM helpers & HTML escaping shared across all Studio modules (offline, zero XSS).

export function escapeHtml(val) {
  return String(val ?? "")
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;")
    .replaceAll("'", "&#39;");
}

export function clearEl(node) {
  if (!node) return;
  while (node.firstChild) node.removeChild(node.firstChild);
}

export function replaceHtml(node, markup) {
  if (!node) return;
  const tpl = document.createElement("template");
  tpl.innerHTML = markup;
  node.replaceChildren(tpl.content.cloneNode(true));
}

export function el(tag, attrs = {}, parent = null) {
  const node = document.createElement(tag);
  for (const [key, val] of Object.entries(attrs)) {
    if (val === undefined || val === null || val === false) continue;
    if (key === "text") node.textContent = String(val);
    else if (key === "class") node.className = String(val);
    else node.setAttribute(key, val === true ? "" : String(val));
  }
  if (parent) parent.appendChild(node);
  return node;
}

export function svgEl(tag, attrs = {}, parent = null) {
  const node = document.createElementNS("http://www.w3.org/2000/svg", tag);
  for (const [key, val] of Object.entries(attrs)) {
    if (val === undefined || val === null) continue;
    if (key === "text") node.textContent = String(val);
    else node.setAttribute(key, String(val));
  }
  if (parent) parent.appendChild(node);
  return node;
}
