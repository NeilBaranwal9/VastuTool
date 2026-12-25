// Pure view builders for dual-mode Explainer chrome, grounding badge, citations, and evidence packet.

import { el } from "./dom.js";
import { state } from "./state.js";
import { badgeEl } from "./ui_kit.js";

function modeBtnEl(id, label, sub, actions) {
  const active = state.explainerMode === id;
  return el("button", {
    class: active ? "mode-btn active" : "mode-btn",
    type: "button",
    role: "radio",
    "aria-checked": String(active),
    data: { explainMode: id },
    on: { click: () => actions.setExplainerMode(id) },
  }, el("span", { text: label }), el("span", { class: "mode-sub", text: sub }));
}

export function modeToggleEl(actions) {
  return el("div", { class: "mode-toggle", role: "radiogroup", "aria-label": "Explainer mode" },
    modeBtnEl("deterministic", "Deterministic", "Offline · Instant", actions),
    modeBtnEl("llm", "LLM Grounded", "Verified Narrative", actions));
}

function hasAnyLlm() {
  return Boolean(state.llmConfig.base_url?.trim() || state.explainStatus?.env_configured);
}

export function explainStatusPillEl(ex, actions) {
  if (ex?.mode_used === "deterministic_fallback") return badgeEl("Fallback -> Deterministic", "badge-medium");
  if (ex?.mode_used === "llm") {
    const ok = ex.grounding_report?.verified !== false;
    const lbl = ok ? `LLM Verified · ${ex.model || "custom"}` : "Unverified Citations Flagged";
    return badgeEl(lbl, ok ? "badge-ideal" : "badge-critical");
  }
  if (state.explainerMode === "llm" && !hasAnyLlm()) {
    return el("button", {
      class: "btn btn-sm btn-accent", id: "btn-configure-llm", type: "button",
      text: "Configure LLM", on: { click: () => actions.openSettings() },
    });
  }
  return badgeEl("Offline Deterministic", "badge-teal");
}

function overflowBadgeEl(count) {
  return count > 0 ? badgeEl(`+${count} in packet`, "badge-neutral") : null;
}

export function citationPillsEl(ruleIds, actions, extraIds = []) {
  const rules = ruleIds || [];
  const shownRules = rules.slice(0, 6).map((id) => el("button", {
    class: "cite-pill", type: "button", data: { openVerdict: id }, text: id,
    on: { click: () => actions.openRuleInVerdicts(id) },
  }));
  const extras = extraIds || [];
  const shownExtras = extras.slice(0, 3).map((id) => badgeEl(id, "badge-champagne"));
  const hidden = Math.max(0, rules.length - 6) + Math.max(0, extras.length - 3);
  const all = [...shownRules, ...shownExtras, overflowBadgeEl(hidden)].filter(Boolean);
  return all.length ? el("div", { class: "cite-row" }, all) : null;
}

function packetRowEl(label, val) {
  return el("div", { class: "packet-kv" },
    el("span", { class: "packet-k", text: label }),
    el("span", { class: "mono packet-v", text: val }));
}

function packetIdsText(list) {
  return (list || []).join(", ") || "none";
}

function packetShaLabel(packet, grounding) {
  const sha = String(packet.packet_sha256 || grounding?.packet_sha256 || "");
  return sha ? `${sha.slice(0, 16)}…` : "n/a";
}

function groundingBadgeEl(verified) {
  return badgeEl(verified ? "Grounding Verified" : "Citations Flagged", verified ? "badge-ideal" : "badge-critical");
}

function packetRowsEl(packet, grounding) {
  const allowed = packet.allowed_ids || {};
  const unv = grounding?.unverified_citations || [];
  return [
    packetRowEl("packet_sha256", packetShaLabel(packet, grounding)),
    packetRowEl("Rules", packetIdsText(allowed.rules)),
    packetRowEl("Conflicts", packetIdsText(allowed.conflicts)),
    packetRowEl("ADRs", packetIdsText(allowed.adrs)),
    unv.length ? packetRowEl("Unverified", unv.join(", ")) : null,
  ];
}

export function evidencePacketDisclosureEl(packet, grounding) {
  if (!packet) return null;
  const verified = grounding?.verified !== false;
  return el("details", { class: "packet-details" },
    el("summary", { class: "packet-summary" },
      el("span", { text: "Inspect Deterministic Evidence Packet" }),
      groundingBadgeEl(verified)),
    el("div", { class: "packet-body" }, packetRowsEl(packet, grounding), el("pre", { class: "code-pre", text: JSON.stringify(packet, null, 2) })));
}

export function llmNarrativeCardEl(ex, actions) {
  if (!ex?.llm_narrative && !ex?.notice) return null;
  const notice = ex.notice ? el("div", { class: "status-banner error", text: ex.notice }) : null;
  const body = ex.llm_narrative
    ? el("div", { style: "font-size:12px;line-height:1.5;white-space:pre-wrap;color:var(--text-primary);", text: ex.llm_narrative })
    : null;
  const verifiedRules = (ex.verified_rule_proofs || []).map((p) => p.rule_id);
  const extras = [...(ex.cited_conflict_ids || []), ...(ex.cited_adr_ids || [])];
  return el("div", { class: "item-card llm-narrative-card", id: "llm-narrative-card" },
    el("div", { class: "field-label" },
      el("span", { text: "LLM Narrative Synthesis" }),
      explainStatusPillEl(ex, actions)),
    notice, body, citationPillsEl(verifiedRules, actions, extras));
}
