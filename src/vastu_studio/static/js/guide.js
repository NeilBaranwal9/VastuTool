// Interactive in-app Beginner Guide view + Glossary search powered by /api/glossary.

import { escapeHtml, state } from "./state.js";

const STEPS = [
  ["STEP 01", "Load or Trace Your Floor Plan", "Pick a sample fixture from the left Plan accordion, import a JSON/image blueprint, or use the floating toolbar to trace your outer plot and rooms."],
  ["STEP 02", "Set True North", "Open the North & Compass accordion and drag the cyan reticle or type degrees so North matches your site compass reading and magnetic declination."],
  ["STEP 03", "Read Zones, Colors & Verdicts", "Open Explain for a plain-English summary, Verdicts for exact book quotes, Colors for allowed swatches, and Zones for CUT / EXTENDED area balance."],
  ["STEP 04", "Preview Fixes & Compare Schools", "Click any color swatch to preview a zero-demolition What-If fix, switch to Compare to contrast traditions, or export a printable PDF report."],
];

const SHORTCUTS = [
  ["Ctrl + Z", "Undo last geometry or color edit"],
  ["Ctrl + Y", "Redo undone edit"],
  ["Shift (hold)", "Lock wall tracing to 90° horizontal / vertical"],
  ["G", "Toggle Snap-to-Grid (0.5 unit increments)"],
  ["F", "Fit floor plan cleanly to viewport"],
  ["Esc", "Close drawer or cancel active polygon draft"],
];

export function renderGuide(actions) {
  const root = document.getElementById("guide-root");
  if (!root) return;
  const q = (state.glossaryQuery || "").trim().toLowerCase();
  const filtered = (state.glossary || []).filter((item) => {
    if (!q) return true;
    return `${item.term} ${item.definition} ${item.citation}`.toLowerCase().includes(q);
  });

  const stepCards = STEPS.map(([num, title, desc]) => `
    <div class="card">
      <div class="step-num">${num}</div>
      <h3 class="card-title">${title}</h3>
      <div style="font-size:12px;color:var(--text-secondary);">${desc}</div>
    </div>`).join("");

  const kbdRows = SHORTCUTS.map(([k, d]) => `
    <tr><td style="width:140px;"><span class="kbd">${k}</span></td><td>${d}</td></tr>`).join("");

  const glossRows = filtered.slice(0, 60).map((g) => `
    <tr>
      <td class="mono" style="white-space:nowrap;color:var(--text-primary);">${escapeHtml(g.term)}</td>
      <td style="color:var(--text-secondary);">${escapeHtml(g.definition)}</td>
      <td class="mono" style="white-space:nowrap;color:var(--text-muted);font-size:11px;">${escapeHtml(g.citation)}</td>
    </tr>`).join("");

  root.innerHTML = `
    <div class="page-header">
      <div>
        <h1 class="page-title">Beginner Guide &amp; Glossary</h1>
        <p class="page-desc">Everything computed here is deterministic and cited from BK-01 through BK-05 — zero black-box guesses.</p>
      </div>
      <button class="btn btn-primary" id="btn-guide-launch" type="button">Launch Studio with Sample Plan</button>
    </div>

    <div class="guide-steps">${stepCards}</div>

    <div class="row-2" style="grid-template-columns: minmax(0, 1fr) minmax(0, 1.5fr);">
      <div class="card">
        <h3 class="card-title">CAD Keyboard Shortcuts</h3>
        <div class="table-wrap"><table class="data-table"><tbody>${kbdRows}</tbody></table></div>
        <div class="status-banner" style="margin-top:4px;">
          Full manual available at repo root in <span class="mono">USER_GUIDE.md</span>.
        </div>
      </div>

      <div class="card">
        <div class="field-label">
          <h3 class="card-title">Source-Grounded Glossary</h3>
          <span class="badge badge-neutral">${filtered.length} terms</span>
        </div>
        <input type="text" id="glossary-search" placeholder="Search Brahmasthan, Ayadi, Mahadwara, Hasta…" value="${escapeHtml(state.glossaryQuery)}">
        <div class="table-wrap" style="max-height:360px;overflow-y:auto;">
          <table class="data-table">
            <thead><tr><th>Term</th><th>Definition</th><th>Source</th></tr></thead>
            <tbody>${glossRows || `<tr><td colspan="3">No glossary terms matched.</td></tr>`}</tbody>
          </table>
        </div>
      </div>
    </div>
  `;

  root.querySelector("#btn-guide-launch").onclick = () => actions.launchSampleFromGuide();
  root.querySelector("#glossary-search").addEventListener("input", (e) => {
    state.glossaryQuery = e.target.value;
    renderGuide(actions);
    const nextInp = document.getElementById("glossary-search");
    if (nextInp) { nextInp.focus(); nextInp.setSelectionRange(state.glossaryQuery.length, state.glossaryQuery.length); }
  });
}
