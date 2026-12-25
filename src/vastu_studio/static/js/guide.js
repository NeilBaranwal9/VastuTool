// Beginner Guide & searchable source-grounded Glossary (/api/glossary).

import { el, mount } from "./dom.js";
import { state } from "./state.js";
import { badgeEl, dataTableEl } from "./ui_kit.js";

const STEPS = [
  ["01", "Load or trace the floor plan", "Select a sample fixture in Plan & Blueprint, import a JSON/blueprint image, or use the floating drafting toolbar to trace plot and room polygons."],
  ["02", "Align True North", "Open North & Compass and drag the Champagne dial or enter degrees with magnetic declination to rotate the 16-zone overlay and 32 entrance padas."],
  ["03", "Inspect verdicts and paint swatches", "Open Explain for plain-English context, Verdicts for exact source quotes, Colors for named HEX swatches, and Zones for area-share balance."],
  ["04", "Preview fixes and compare schools", "Click any Recommended or Alternative swatch for a What-If delta preview, open Compare to contrast traditions, or export a print-ready report."],
];

const SHORTCUTS = [
  ["Ctrl + Z", "Undo last geometry or colour edit"],
  ["Ctrl + Y", "Redo undone edit"],
  ["Shift (hold)", "Lock wall tracing to 90° horizontal / vertical"],
  ["G", "Toggle snap-to-grid (0.5 unit increments)"],
  ["F", "Fit floor plan cleanly inside viewport"],
  ["Esc", "Close drawer or cancel active polygon draft"],
];

function glossaryRows(query) {
  const q = query.trim().toLowerCase();
  const filtered = (state.glossary || []).filter((item) => !q || `${item.term} ${item.definition} ${item.citation}`.toLowerCase().includes(q));
  const rows = filtered.length
    ? filtered.slice(0, 60).map((g) => el("tr", {},
      el("td", { class: "mono", style: "white-space:nowrap;color:var(--text-primary);", text: g.term }),
      el("td", { style: "color:var(--text-secondary);", text: g.definition }),
      el("td", { class: "mono", style: "white-space:nowrap;color:var(--accent-secondary);font-size:11px;", text: g.citation })))
    : [el("tr", {}, el("td", { colspan: 3, text: "No glossary terms matched." }))];
  return { count: filtered.length, rows };
}

export function renderGuide(actions) {
  const root = document.getElementById("guide-root");
  if (!root) return;
  const { count, rows } = glossaryRows(state.glossaryQuery || "");
  const stepCards = STEPS.map(([num, title, desc]) => el("div", { class: "card" },
    el("div", { class: "step-num", text: `Step ${num}` }),
    el("h3", { class: "card-title", text: title }),
    el("div", { style: "font-size:12px;color:var(--text-secondary);", text: desc })));
  const kbdRows = SHORTCUTS.map(([k, d]) => el("tr", {}, el("td", { style: "width:136px;" }, el("span", { class: "kbd", text: k })), el("td", { text: d })));
  const search = el("input", {
    type: "text", id: "glossary-search", "aria-label": "Search glossary terms",
    placeholder: "Search Brahmasthan, Ayadi, Shailya, Hasta", value: state.glossaryQuery,
    on: {
      input: (e) => {
        state.glossaryQuery = e.target.value;
        renderGuide(actions);
        const nextInp = document.getElementById("glossary-search");
        if (nextInp) { nextInp.focus(); nextInp.setSelectionRange(state.glossaryQuery.length, state.glossaryQuery.length); }
      },
    },
  });
  mount(root,
    el("div", { class: "page-header" },
      el("div", {}, el("h1", { class: "page-title", text: "Beginner Guide & Glossary" }), el("p", { class: "page-desc", text: "Every verdict is deterministic and cited from BK-01 through BK-06 with zero external dependencies." })),
      el("button", { class: "btn btn-primary", id: "btn-guide-launch", type: "button", text: "Launch Studio", on: { click: () => actions.launchSampleFromGuide() } })),
    el("div", { class: "guide-steps" }, stepCards),
    el("div", { class: "two-col-split", style: "grid-template-columns:minmax(0,1fr) minmax(0,1.5fr);" },
      el("div", { class: "card" },
        el("h3", { class: "card-title", text: "CAD Keyboard Shortcuts" }),
        dataTableEl(null, kbdRows),
        el("div", { class: "status-banner" }, "Full manual located at repo root in ", el("span", { class: "mono", text: "USER_GUIDE.md" }))),
      el("div", { class: "card" },
        el("div", { class: "field-label" }, el("h3", { class: "card-title", text: "Source-Grounded Glossary" }), badgeEl(`${count} terms`, "badge-champagne")),
        search, dataTableEl(["Term", "Definition", "Source"], rows, "360px"))));
}
