// Right-dock Explain tab: dual-mode switcher, dynamic quick prompts, multi-turn grounded chat.

import { classifyRoomSwatches } from "./color_swatches.js";
import { el } from "./dom.js";
import {
  citationPillsEl,
  evidencePacketDisclosureEl,
  explainStatusPillEl,
  llmNarrativeCardEl,
  modeToggleEl,
} from "./explainer_render.js";
import { severityBadgeClass, state } from "./state.js";
import { badgeEl, statusBannerEl, swatchGroupEl, swatchTileEl } from "./ui_kit.js";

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

function quoteBoxEl(ex) {
  if (!ex.verbatim_quote) return null;
  return el("div", { class: "quote-box" }, `${ex.verbatim_quote} `, el("span", { class: "mono", text: ex.citation || "" }));
}

function extraCitations(ex) {
  return [...(ex.cited_conflict_ids || []), ...(ex.cited_adr_ids || [])];
}

function focusFieldLine(label, value, colorVar = "var(--text-secondary)") {
  return el("div", { style: `font-size:12px;color:${colorVar};` }, el("strong", { text: `${label}: ` }), value || "");
}

function focusedSummaryEl(ex, actions) {
  return el("div", { class: "item-card", id: "explain-summary-card" },
    el("div", { class: "field-label" },
      el("span", { text: `Focused ${ex.focus_type}` }),
      el("button", { class: "btn btn-sm btn-ghost", id: "btn-explain-reset", type: "button", text: "Overview", on: { click: () => actions.explainFocus(null, null) } })),
    el("div", { class: "explain-headline", text: ex.headline }),
    focusFieldLine("What this means", ex.what_this_means),
    focusFieldLine("Why it triggered", ex.why_it_triggered),
    focusFieldLine("Next step", ex.what_to_do_next, "var(--text-primary)"),
    ex.focus_type === "room" ? roomSwatchHintEl(ex.focus_id) : null,
    quoteBoxEl(ex), citationPillsEl(ex.cited_rule_ids, actions, extraCitations(ex)),
    evidencePacketDisclosureEl(ex.evidence_packet, ex.grounding_report));
}

function priorityItemEl(p, actions) {
  return el("div", { class: "explain-priority" },
    el("div", { style: "display:flex;justify-content:space-between;align-items:center;gap:6px;" },
      el("button", { class: "cite-pill", type: "button", data: { expRule: p.rule_id }, text: p.rule_id, on: { click: () => actions.openRuleInVerdicts(p.rule_id) } }),
      badgeEl(p.severity, severityBadgeClass(p.severity))),
    el("div", { style: "font-size:11px;color:var(--text-primary);", text: p.what_happened }),
    el("div", { style: "font-size:11px;color:var(--text-secondary);", text: `Ref: ${p.easiest_fix}` }));
}

function flaggedRoomPreviewEl() {
  const flagged = (state.report?.room_color_recommendations || []).find((r) => (r.active_defects || []).length > 0);
  if (!flagged) return null;
  return [el("div", { class: "field-label", style: "margin-top:4px;", text: `Paint preview (${flagged.room_id})` }), roomSwatchHintEl(flagged.room_id)];
}

function optionalSection(label, content) {
  return content ? [el("div", { class: "field-label", text: label }), content] : null;
}

function strengthRowEl(w) {
  return el("li", {}, el("span", { class: "mono", style: "color:var(--verdict-ideal);", text: `${w.rule_id} ` }), w.summary);
}

function overviewSummaryEl(ex, actions) {
  const steps = (ex.calculation_steps || []).map((s) => el("li", { text: s }));
  const prios = (ex.priority_findings || []).map((p) => priorityItemEl(p, actions));
  const works = (ex.strengths || []).map(strengthRowEl);
  return el("div", { class: "item-card", id: "explain-summary-card" },
    el("div", { class: "explain-headline", text: ex.headline }),
    el("div", { class: "field-label", text: "Deterministic trace" }),
    el("ul", { class: "explain-list" }, steps),
    optionalSection("Priority findings", prios.length ? prios : null),
    flaggedRoomPreviewEl(),
    optionalSection("Strengths", works.length ? el("ul", { class: "explain-list" }, works) : null),
    evidencePacketDisclosureEl(ex.evidence_packet, ex.grounding_report));
}

function chatBubbleEl(msg, actions) {
  const notice = msg.notice ? el("div", { style: "margin-top:4px;font-size:10px;color:var(--verdict-medium);", text: msg.notice }) : null;
  const cites = msg.role === "assistant" ? citationPillsEl(msg.cited_rule_ids, actions, [...(msg.cited_conflict_ids || []), ...(msg.cited_adr_ids || [])]) : null;
  const packet = msg.role === "assistant" ? evidencePacketDisclosureEl(msg.evidence_packet, msg.grounding_report) : null;
  return el("div", { class: `chat-bubble ${msg.role}` }, msg.text, notice, cites, packet);
}

function isFocusedExplain(ex) {
  return Boolean(ex.focus_type && ex.focus_type !== "overview" && ex.focus_type !== "overall");
}

function explainSummaryNode(actions) {
  const ex = state.explanation;
  if (!ex) return statusBannerEl("Building deterministic EvidencePacket from the active AuditReport");
  const card = isFocusedExplain(ex) ? focusedSummaryEl(ex, actions) : overviewSummaryEl(ex, actions);
  return [llmNarrativeCardEl(ex, actions), card];
}

function dynamicChipsEl(actions) {
  const prompts = state.explanation?.suggested_questions || [];
  if (!prompts.length) return null;
  return el("div", { class: "chip-grid" }, prompts.map((q) => el("button", {
    class: "prompt-chip", type: "button", data: { quickPrompt: q }, text: q,
    on: { click: () => actions.askExplainer(q) },
  })));
}

export function renderExplainNodes(actions) {
  const inp = el("input", { type: "text", id: "explain-input", placeholder: "Ask about a room, zone, conflict, ADR, or rule ID" });
  const send = () => {
    const q = inp.value.trim();
    if (!q) return;
    inp.value = "";
    actions.askExplainer(q);
  };
  inp.addEventListener("keydown", (e) => { if (e.key === "Enter") send(); });
  const clearBtn = state.chatLog.length
    ? el("button", { class: "btn btn-sm btn-ghost", id: "btn-clear-chat", type: "button", text: "Clear Chat", on: { click: () => actions.clearChat() } })
    : null;
  return [
    el("div", { style: "display:flex;justify-content:space-between;align-items:center;gap:8px;" },
      el("span", { style: "font-size:12px;font-weight:500;", text: "Explainer" }),
      explainStatusPillEl(state.explanation, actions)),
    modeToggleEl(actions),
    explainSummaryNode(actions),
    el("div", { class: "field-group" },
      el("div", { class: "field-label" }, el("label", { for: "explain-input", text: "Ask grounded explainer" }), clearBtn),
      dynamicChipsEl(actions),
      el("div", { class: "chat-log", id: "explain-chat-log" }, state.chatLog.map((m) => chatBubbleEl(m, actions))),
      el("div", { style: "display:flex;gap:8px;margin-top:4px;" }, inp, el("button", { class: "btn btn-primary", id: "btn-explain-send", type: "button", text: "Ask", on: { click: send } }))),
  ];
}
