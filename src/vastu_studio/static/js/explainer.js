// Right-dock Explain tab: offline plain-English summary, real swatch preview, and optional BYOK chat.

import { classifyRoomSwatches } from "./color_swatches.js";
import { escapeHtml } from "./dom.js";
import { severityBadgeClass, state } from "./state.js";

const QUICK_PROMPTS = [
  "Summarize my biggest issues",
  "Why are my room colors flagged?",
  "Explain my entrance pada",
  "What should I fix first?",
];

function renderCompactSwatchRow(list, stateKey) {
  return list.slice(0, 4).map((sw) => `
    <div class="swatch-tile state-${stateKey}" style="padding:4px 6px;">
      <span class="swatch-box" style="width:20px;height:20px;background:${sw.hex};" aria-hidden="true"></span>
      <span class="swatch-meta">
        <span class="swatch-name" style="font-size:10px;">${escapeHtml(sw.name)}</span>
        <span class="swatch-hex" style="font-size:9px;">${escapeHtml(sw.hex)}</span>
      </span>
    </div>`).join("");
}

function renderRoomSwatchHint(roomId) {
  const rec = (state.report?.room_color_recommendations || []).find((r) => r.room_id === roomId);
  if (!rec) return "";
  const groups = classifyRoomSwatches(rec);
  return `
    <div style="display:flex;flex-direction:column;gap:6px;margin-top:4px;">
      <div class="swatch-group-label"><span>Recommended</span><span class="badge badge-ideal">Ideal</span></div>
      <div class="swatch-grid">${renderCompactSwatchRow(groups.recommended, "recommended")}</div>
      ${groups.alternative.length ? `<div class="swatch-group-label"><span>Alternative</span><span class="badge badge-champagne">Neutral</span></div><div class="swatch-grid">${renderCompactSwatchRow(groups.alternative, "alternative")}</div>` : ""}
      ${groups.incompatible.length ? `<div class="swatch-group-label"><span>Incompatible</span><span class="badge badge-critical">Clash</span></div><div class="swatch-grid">${renderCompactSwatchRow(groups.incompatible, "incompatible")}</div>` : ""}
    </div>`;
}

function renderFocusedSummary(ex) {
  const cites = (ex.cited_rule_ids || []).map((id) => `<span class="badge badge-neutral">${escapeHtml(id)}</span>`).join(" ");
  const swatches = ex.focus_type === "room" ? renderRoomSwatchHint(ex.focus_id) : "";
  return `
    <div class="item-card" id="explain-summary-card">
      <div class="field-label">
        <span>Focused ${escapeHtml(ex.focus_type)}</span>
        <button class="btn btn-sm btn-ghost" id="btn-explain-reset" type="button">Overview</button>
      </div>
      <div class="explain-headline">${escapeHtml(ex.headline)}</div>
      <div style="font-size:12px;color:var(--text-secondary);"><strong>What this means:</strong> ${escapeHtml(ex.what_this_means || "")}</div>
      <div style="font-size:12px;color:var(--text-secondary);"><strong>Why it triggered:</strong> ${escapeHtml(ex.why_it_triggered || "")}</div>
      <div style="font-size:12px;color:var(--text-primary);"><strong>Next step:</strong> ${escapeHtml(ex.what_to_do_next || "")}</div>
      ${swatches}
      ${ex.verbatim_quote ? `<div class="quote-box">${escapeHtml(ex.verbatim_quote)} <span class="mono">${escapeHtml(ex.citation || "")}</span></div>` : ""}
      <div style="display:flex;flex-wrap:wrap;gap:4px;">${cites}</div>
    </div>`;
}

function renderOverviewSummary(ex) {
  const howList = (ex.how_it_worked || []).map((s) => `<li>${escapeHtml(s)}</li>`).join("");
  const prioHtml = (ex.top_priorities || []).map((p) => `
    <div class="explain-priority">
      <div style="display:flex;justify-content:space-between;align-items:center;gap:6px;">
        <button class="btn btn-sm btn-ghost mono" style="height:20px;padding:0 4px;color:var(--accent-primary);" data-exp-rule="${escapeHtml(p.rule_id)}" type="button">${escapeHtml(p.rule_id)}</button>
        <span class="badge ${severityBadgeClass(p.severity)}">${escapeHtml(p.severity)}</span>
      </div>
      <div style="font-size:11px;color:var(--text-primary);">${escapeHtml(p.what_happened)}</div>
      <div style="font-size:11px;color:var(--text-secondary);">Fix: ${escapeHtml(p.easiest_fix)}</div>
    </div>`).join("");
  const workList = (ex.whats_working || []).map((w) => `<li><span class="mono" style="color:var(--verdict-ideal);">${escapeHtml(w.rule_id)}</span> ${escapeHtml(w.summary)}</li>`).join("");
  const firstFlagged = (state.report?.room_color_recommendations || []).find((r) => (r.active_defects || []).length > 0);
  const swatchPreview = firstFlagged ? `<div class="field-label" style="margin-top:4px;">Paint preview (${escapeHtml(firstFlagged.room_id)})</div>${renderRoomSwatchHint(firstFlagged.room_id)}` : "";
  return `
    <div class="item-card" id="explain-summary-card">
      <div class="explain-headline">${escapeHtml(ex.headline)}</div>
      <div class="field-label">What the engine calculated</div>
      <ul class="explain-list">${howList}</ul>
      ${prioHtml ? `<div class="field-label">Top priorities</div>${prioHtml}` : ""}
      ${swatchPreview}
      ${workList ? `<div class="field-label">What is working</div><ul class="explain-list">${workList}</ul>` : ""}
    </div>`;
}

export function renderExplainTab() {
  const ex = state.explanation;
  const hasLlm = Boolean(state.llmConfig.base_url?.trim());
  const modeBadge = hasLlm
    ? `<span class="badge badge-teal">BYOK LLM | ${escapeHtml(state.llmConfig.model || "custom")}</span>`
    : `<span class="badge badge-ideal">Offline grounded</span>`;
  const summaryHtml = !ex
    ? `<div class="status-banner">Generating plain-English summary from the active AuditReport</div>`
    : ex.focus_type && ex.focus_type !== "overview" ? renderFocusedSummary(ex) : renderOverviewSummary(ex);
  const chips = QUICK_PROMPTS.map((q) => `<button class="prompt-chip" type="button" data-quick-prompt="${escapeHtml(q)}">${escapeHtml(q)}</button>`).join("");
  const chatHtml = state.chatLog.map((msg) => `<div class="chat-bubble ${msg.role}">${escapeHtml(msg.text)}${msg.notice ? `<div style="margin-top:4px;font-size:10px;color:var(--verdict-medium);">${escapeHtml(msg.notice)}</div>` : ""}${msg.cited_rule_ids?.length ? `<div style="margin-top:6px;display:flex;flex-wrap:wrap;gap:4px;">${msg.cited_rule_ids.map((id) => `<span class="badge badge-neutral">${escapeHtml(id)}</span>`).join("")}</div>` : ""}</div>`).join("");

  return `
    <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;">
      <span style="font-size:12px;font-weight:500;">Plain-English Explainer</span>
      ${modeBadge}
    </div>
    ${summaryHtml}
    <div class="field-group">
      <label class="field-label" for="explain-input">Ask explainer (grounded in this audit)</label>
      <div class="chip-grid">${chips}</div>
      <div class="chat-log" id="explain-chat-log">${chatHtml}</div>
      <div style="display:flex;gap:8px;margin-top:4px;">
        <input type="text" id="explain-input" placeholder="Ask about a room, color, zone, or rule ID">
        <button class="btn btn-primary" id="btn-explain-send" type="button">Ask</button>
      </div>
    </div>`;
}

export function bindExplainEvents(container, actions) {
  container.querySelector("#btn-explain-reset")?.addEventListener("click", () => actions.explainFocus(null, null));
  container.querySelectorAll("[data-exp-rule]").forEach((b) => { b.onclick = () => actions.explainFocus("rule", b.dataset.expRule); });
  container.querySelectorAll("[data-quick-prompt]").forEach((b) => { b.onclick = () => actions.askExplainer(b.dataset.quickPrompt); });
  const inp = container.querySelector("#explain-input");
  const send = () => {
    const q = inp?.value?.trim();
    if (!q) return;
    inp.value = "";
    actions.askExplainer(q);
  };
  container.querySelector("#btn-explain-send")?.addEventListener("click", send);
  inp?.addEventListener("keydown", (e) => { if (e.key === "Enter") send(); });
}
