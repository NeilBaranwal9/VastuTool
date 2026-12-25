// Beginner Guide & searchable source-grounded Glossary (/api/glossary).

import { escapeHtml, replaceHtml } from "./dom.js";
import { state } from "./state.js";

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

export function renderGuide(actions) {
  const root = document.getElementById("guide-root");
  if (!root) return;
  const q = (state.glossaryQuery || "").trim().toLowerCase();
  const filtered = (state.glossary || []).filter((item) => !q || `${item.term} ${item.definition} ${item.citation}`.toLowerCase().includes(q));
  const stepCards = STEPS.map(([num, title, desc]) => `
    <div class="card"><div class="step-num">Step ${num}</div><h3 class="card-title">${escapeHtml(title)}</h3><div style="font-size:12px;color:var(--text-secondary);">${escapeHtml(desc)}</div></div>`).join("");
  const kbdRows = SHORTCUTS.map(([k, d]) => `<tr><td style="width:136px;"><span class="kbd">${escapeHtml(k)}</span></td><td>${escapeHtml(d)}</td></tr>`).join("");
  const glossRows = filtered.slice(0, 60).map((g) => `
    <tr><td class="mono" style="white-space:nowrap;color:var(--text-primary);">${escapeHtml(g.term)}</td><td style="color:var(--text-secondary);">${escapeHtml(g.definition)}</td><td class="mono" style="white-space:nowrap;color:var(--accent-secondary);font-size:11px;">${escapeHtml(g.citation)}</td></tr>`).join("");

  replaceHtml(root, `
    <div class="page-header">
      <div><h1 class="page-title">Beginner Guide &amp; Glossary</h1><p class="page-desc">Every verdict is deterministic and cited from BK-01 through BK-06 with zero external dependencies.</p></div>
      <button class="btn btn-primary" id="btn-guide-launch" type="button">Launch Studio</button>
    </div>
    <div class="guide-steps">${stepCards}</div>
    <div class="two-col-split" style="grid-template-columns:minmax(0,1fr) minmax(0,1.5fr);">
      <div class="card">
        <h3 class="card-title">CAD Keyboard Shortcuts</h3>
        <div class="table-wrap"><table class="data-table"><tbody>${kbdRows}</tbody></table></div>
        <div class="status-banner">Full manual located at repo root in <span class="mono">USER_GUIDE.md</span></div>
      </div>
      <div class="card">
        <div class="field-label"><h3 class="card-title">Source-Grounded Glossary</h3><span class="badge badge-champagne">${filtered.length} terms</span></div>
        <input type="text" id="glossary-search" aria-label="Search glossary terms" placeholder="Search Brahmasthan, Ayadi, Shailya, Hasta" value="${escapeHtml(state.glossaryQuery)}">
        <div class="table-wrap" style="max-height:360px;overflow-y:auto;">
          <table class="data-table"><thead><tr><th>Term</th><th>Definition</th><th>Source</th></tr></thead><tbody>${glossRows || `<tr><td colspan="3">No glossary terms matched.</td></tr>`}</tbody></table>
        </div>
      </div>
    </div>`);

  root.querySelector("#btn-guide-launch").onclick = () => actions.launchSampleFromGuide();
  root.querySelector("#glossary-search").addEventListener("input", (e) => {
    state.glossaryQuery = e.target.value;
    renderGuide(actions);
    const nextInp = document.getElementById("glossary-search");
    if (nextInp) { nextInp.focus(); nextInp.setSelectionRange(state.glossaryQuery.length, state.glossaryQuery.length); }
  });
}
