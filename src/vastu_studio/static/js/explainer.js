// Right-dock Explain tab: offline plain-English summary, real swatch preview, optional BYOK chat.

import { classifyRoomSwatches } from "./color_swatches.js";
import { el } from "./dom.js";
import { severityBadgeClass, state } from "./state.js";
import { badgeEl, statusBannerEl, swatchGroupEl, swatchTileEl } from "./ui_kit.js";

const QUICK_PROMPTS = [
  "Summarize my biggest issues",
  "Why are my room colors flagged?",
  "Explain my entrance pada",
  "What should I fix first?",
];

function compactSwatches(list, stateKey) {
  return list.slice(0, 4).map((swatch) => swatchTileEl({ swatch, stateKey, compact: true }));
}

function roomSwatchHintEl(roomId) {
  const rec = (state.report?.room_color_recommendations || []).find((r) => r.room_id === roomId);
  if (!rec) return null;
  const g = classifyRoomSwatches(rec);
  const parts = [...swatchGroupEl("Recommended", "Ideal", "badge-ideal", compactSwatches(g.recommended, "recommended"))];
  if (g.alternative.length) parts.push(...swatchGroupEl("Alternative", "Neutral", "badge-champagne", compactSwatches(g.alternative, "alternative")));
  if (g.incompatible.length) parts.push(...swatchGroupEl("Incompatible", "Clash", "badge-critical", compactSwatches(g.incompatible, "incompatible")));
  return el("div", { style: "display:flex;flex-direction:column;gap:6px;margin-top:4px;" }, parts);
}

function focusedSummaryEl(ex, actions) {
  const cites = (ex.cited_rule_ids || []).map((id) => badgeEl(id, "badge-neutral"));
  const quote = ex.verbatim_quote ? el("div", { class: "quote-box" }, `${ex.verbatim_quote} `, el("span", { class: "mono", text: ex.citation || "" })) : null;
  return el("div", { class: "item-card", id: "explain-summary-card" },
    el("div", { class: "field-label" },
      el("span", { text: `Focused ${ex.focus_type}` }),
      el("button", { class: "btn btn-sm btn-ghost", id: "btn-explain-reset", type: "button", text: "Overview", on: { click: () => actions.explainFocus(null, null) } })),
    el("div", { class: "explain-headline", text: ex.headline }),
    el("div", { style: "font-size:12px;color:var(--text-secondary);" }, el("strong", { text: "What this means: " }), ex.what_this_means || ""),
    el("div", { style: "font-size:12px;color:var(--text-secondary);" }, el("strong", { text: "Why it triggered: " }), ex.why_it_triggered || ""),
    el("div", { style: "font-size:12px;color:var(--text-primary);" }, el("strong", { text: "Next step: " }), ex.what_to_do_next || ""),
    ex.focus_type === "room" ? roomSwatchHintEl(ex.focus_id) : null,
    quote,
    el("div", { style: "display:flex;flex-wrap:wrap;gap:4px;" }, cites));
}

function priorityItemEl(p, actions) {
  return el("div", { class: "explain-priority" },
    el("div", { style: "display:flex;justify-content:space-between;align-items:center;gap:6px;" },
      el("button", { class: "btn btn-sm btn-ghost mono", style: "height:20px;padding:0 4px;color:var(--accent-primary);", type: "button", data: { expRule: p.rule_id }, text: p.rule_id, on: { click: () => actions.explainFocus("rule", p.rule_id) } }),
      badgeEl(p.severity, severityBadgeClass(p.severity))),
    el("div", { style: "font-size:11px;color:var(--text-primary);", text: p.what_happened }),
    el("div", { style: "font-size:11px;color:var(--text-secondary);", text: `Fix: ${p.easiest_fix}` }));
}

function flaggedRoomPreviewEl() {
  const recs = state.report?.room_color_recommendations || [];
  const flagged = recs.find((r) => (r.active_defects || []).length > 0);
  if (!flagged) return null;
  return [el("div", { class: "field-label", style: "margin-top:4px;", text: `Paint preview (${flagged.room_id})` }), roomSwatchHintEl(flagged.room_id)];
}

function optionalListSection(label, content) {
  return content ? [el("div", { class: "field-label", text: label }), content] : null;
}

function overviewSummaryEl(ex, actions) {
  const howItems = (ex.how_it_worked || []).map((s) => el("li", { text: s }));
  const prios = (ex.top_priorities || []).map((p) => priorityItemEl(p, actions));
  const works = (ex.whats_working || []).map((w) => el("li", {}, el("span", { class: "mono", style: "color:var(--verdict-ideal);", text: `${w.rule_id} ` }), w.summary));
  return el("div", { class: "item-card", id: "explain-summary-card" },
    el("div", { class: "explain-headline", text: ex.headline }),
    el("div", { class: "field-label", text: "What the engine calculated" }),
    el("ul", { class: "explain-list" }, howItems),
    optionalListSection("Top priorities", prios.length ? prios : null),
    flaggedRoomPreviewEl(),
    optionalListSection("What is working", works.length ? el("ul", { class: "explain-list" }, works) : null));
}

function chatBubbleEl(msg) {
  const notice = msg.notice ? el("div", { style: "margin-top:4px;font-size:10px;color:var(--verdict-medium);", text: msg.notice }) : null;
  const cites = msg.cited_rule_ids?.length ? el("div", { style: "margin-top:6px;display:flex;flex-wrap:wrap;gap:4px;" }, msg.cited_rule_ids.map((id) => badgeEl(id, "badge-neutral"))) : null;
  return el("div", { class: `chat-bubble ${msg.role}` }, msg.text, notice, cites);
}

function explainSummaryNode(actions) {
  const ex = state.explanation;
  if (!ex) return statusBannerEl("Generating plain-English summary from the active AuditReport");
  return ex.focus_type && ex.focus_type !== "overview" ? focusedSummaryEl(ex, actions) : overviewSummaryEl(ex, actions);
}

export function renderExplainNodes(actions) {
  const hasLlm = Boolean(state.llmConfig.base_url?.trim());
  const modeBadge = hasLlm ? badgeEl(`BYOK LLM | ${state.llmConfig.model || "custom"}`, "badge-teal") : badgeEl("Offline grounded", "badge-ideal");
  const inp = el("input", { type: "text", id: "explain-input", placeholder: "Ask about a room, color, zone, or rule ID" });
  const send = () => {
    const q = inp.value.trim();
    if (!q) return;
    inp.value = "";
    actions.askExplainer(q);
  };
  inp.addEventListener("keydown", (e) => { if (e.key === "Enter") send(); });
  const chips = QUICK_PROMPTS.map((q) => el("button", { class: "prompt-chip", type: "button", data: { quickPrompt: q }, text: q, on: { click: () => actions.askExplainer(q) } }));
  return [
    el("div", { style: "display:flex;justify-content:space-between;align-items:center;gap:8px;" }, el("span", { style: "font-size:12px;font-weight:500;", text: "Plain-English Explainer" }), modeBadge),
    explainSummaryNode(actions),
    el("div", { class: "field-group" },
      el("label", { class: "field-label", for: "explain-input", text: "Ask explainer (grounded in this audit)" }),
      el("div", { class: "chip-grid" }, chips),
      el("div", { class: "chat-log", id: "explain-chat-log" }, state.chatLog.map(chatBubbleEl)),
      el("div", { style: "display:flex;gap:8px;margin-top:4px;" }, inp, el("button", { class: "btn btn-primary", id: "btn-explain-send", type: "button", text: "Ask", on: { click: send } }))),
  ];
}
