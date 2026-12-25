// Inspector tab body builders: Verdicts, Colors (+ What-If), Zones, Remedies.

import { classifyRoomSwatches, getSwatchMeta } from "./color_swatches.js";
import { el } from "./dom.js";
import { severityBadgeClass, state, statusBadgeClass, verdictRailClass } from "./state.js";
import { badgeEl, selectEl, statusBannerEl, swatchGroupEl, swatchTileEl } from "./ui_kit.js";

const STATUS_OPTS = ["ALL", "DEFECT", "IDEAL", "ACCEPTABLE", "CONDITIONAL", "FORMULA", "REMEDY", "NOT_APPLICABLE"];
const SEV_OPTS = ["ALL", "CRITICAL", "HIGH", "MEDIUM", "LOW", "INFO"];
const BOOK_OPTS = ["ALL", "BK01", "BK02", "BK03", "BK04", "BK05", "BK06"];

function verdictMatches(v, f) {
  if (f.status !== "ALL" && v.status !== f.status) return false;
  if (f.severity !== "ALL" && v.severity !== f.severity) return false;
  if (f.book !== "ALL" && !v.rule_id.startsWith(`RULE-${f.book}-`)) return false;
  if (!f.search) return true;
  return `${v.rule_id} ${v.effect_summary} ${v.citation} ${v.verbatim_quote}`.toLowerCase().includes(f.search.toLowerCase());
}

function verdictModeBadge(mode) {
  if (mode === "ADVISORY_NEEDS_QUANTIFICATION") return badgeEl("Advisory", "badge-info");
  return mode === "USER_ASSERTED_QUALITATIVE" ? badgeEl("Asserted", "badge-champagne") : null;
}

function verdictCardEl(v, actions) {
  const exp = state.expandedRules.has(v.rule_id);
  const toggle = () => actions.toggleRuleExpand(v.rule_id);
  const head = el("div", {
    class: "item-head", role: "button", tabindex: 0, "aria-expanded": String(exp), data: { toggleRule: v.rule_id },
    on: { click: toggle, keydown: (e) => { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); toggle(); } } },
  },
    el("div", { style: "min-width:0;" },
      el("div", { class: "mono", style: "font-size:10px;color:var(--text-secondary);", text: `${v.rule_id} | ${v.citation}` }),
      el("div", { class: "item-summary", text: v.effect_summary })),
    el("div", { style: "display:flex;flex-direction:column;align-items:flex-end;gap:4px;flex-shrink:0;" },
      badgeEl(v.status, statusBadgeClass(v.status)), badgeEl(v.severity, severityBadgeClass(v.severity))));
  const detail = exp ? el("div", { class: "item-detail" }, el("div", { class: "quote-box", text: v.verbatim_quote }), el("pre", { class: "code-pre", text: JSON.stringify(v.computed_evidence, null, 2) })) : null;
  const tags = [verdictModeBadge(v.evaluation_mode), ...(v.conflicts_with || []).map((c) => badgeEl(c, "badge-medium"))];
  return el("div", { class: `item-card verdict-card ${verdictRailClass(v.status, v.severity)}`, data: { rule: v.rule_id } },
    head,
    el("div", { style: "display:flex;justify-content:space-between;align-items:center;gap:6px;" },
      el("div", { style: "display:flex;flex-wrap:wrap;gap:4px;" }, tags),
      el("button", { class: "btn btn-sm btn-ghost", style: "height:24px;padding:0 6px;color:var(--accent-primary);", type: "button", data: { explainRule: v.rule_id }, text: "Explain", on: { click: () => actions.explainFocus("rule", v.rule_id) } })),
    detail);
}

export function renderVerdictsNodes(actions) {
  const f = state.verdictFilter;
  const filtered = (state.report?.rule_verdicts || []).filter((v) => verdictMatches(v, f));
  const opts = (arr, prefix) => arr.map((s) => ({ value: s, label: s === "ALL" ? `${prefix}: All` : s }));
  const filters = el("div", { class: "row-3" },
    selectEl({ id: "vf-status", value: f.status, options: opts(STATUS_OPTS, "Status"), ariaLabel: "Filter by status", onChange: (e) => actions.setVerdictFilter("status", e.target.value) }),
    selectEl({ id: "vf-sev", value: f.severity, options: opts(SEV_OPTS, "Sev"), ariaLabel: "Filter by severity", onChange: (e) => actions.setVerdictFilter("severity", e.target.value) }),
    selectEl({ id: "vf-book", value: f.book, options: opts(BOOK_OPTS, "Book"), ariaLabel: "Filter by book", onChange: (e) => actions.setVerdictFilter("book", e.target.value) }));
  const search = el("input", { type: "text", id: "vf-search", "aria-label": "Search verdicts", placeholder: "Search rules or citations", value: f.search, on: { input: (e) => actions.setVerdictFilter("search", e.target.value) } });
  const cards = filtered.slice(0, 120).map((v) => verdictCardEl(v, actions));
  return [
    filters, search,
    el("div", { class: "mono", style: "font-size:10px;color:var(--text-secondary);", text: `Showing ${Math.min(filtered.length, 120)} of ${filtered.length} verdicts` }),
    cards.length ? cards : statusBannerEl("No verdicts match these filters."),
  ];
}

function currentPaintSummaryEl(codes) {
  if (!codes.length) return el("div", { style: "font-size:11px;color:var(--text-secondary);", text: "Current: Unset" });
  const parts = ["Current: "];
  codes.forEach((c, idx) => {
    const m = getSwatchMeta(c);
    if (idx > 0) parts.push(", ");
    parts.push(el("span", { class: "swatch-current-dot", style: `background:${m.hex};` }), ` ${m.name} `, el("span", { class: "mono", text: m.hex }));
  });
  return el("div", { style: "font-size:11px;color:var(--text-secondary);" }, parts);
}

function colorCardEl(rec, actions) {
  const room = (state.propertyInput?.rooms || []).find((x) => x.id === rec.room_id) || {};
  const currentCodes = (room.wall_colors || []).map((c) => String(c).toUpperCase());
  const currentSet = new Set(currentCodes);
  const groups = classifyRoomSwatches(rec);
  const pick = (rid, code) => actions.previewColorWhatIf(rid, code);
  const toTiles = (list, key, clickable) => list.map((swatch) => swatchTileEl({ swatch, stateKey: key, roomId: rec.room_id, isCurrent: currentSet.has(swatch.code), onPick: clickable ? pick : null }));
  return el("div", { class: "item-card", data: { colorRoom: rec.room_id } },
    el("div", { style: "display:flex;justify-content:space-between;align-items:center;gap:8px;" },
      el("span", { style: "font-weight:500;", text: room.name || rec.room_id }),
      el("div", { style: "display:flex;gap:4px;align-items:center;" },
        badgeEl(`${rec.zone_16} | ${rec.element_5}`, "badge-champagne"),
        el("button", { class: "btn btn-sm btn-ghost", style: "height:24px;padding:0 6px;color:var(--accent-primary);", type: "button", data: { explainRoom: rec.room_id }, text: "Explain", on: { click: () => actions.explainFocus("room", rec.room_id) } }))),
    currentPaintSummaryEl(currentCodes),
    (rec.active_defects || []).map((d) => el("div", { style: "font-size:11px;color:var(--verdict-critical);", text: d })),
    swatchGroupEl("Recommended", "Ideal", "badge-ideal", toTiles(groups.recommended, "recommended", true)),
    groups.alternative.length ? swatchGroupEl("Alternative", "Neutral / Secondary", "badge-champagne", toTiles(groups.alternative, "alternative", true)) : null,
    groups.incompatible.length ? swatchGroupEl("Incompatible", "Clash", "badge-critical", toTiles(groups.incompatible, "incompatible", false)) : null);
}

function whatIfBannerEl(actions) {
  const wi = state.whatIfPreview;
  if (!wi) return null;
  const sw = getSwatchMeta(wi.value);
  const badgeCls = wi.delta.introduced_defects.length ? "badge-critical" : "badge-ideal";
  return el("div", { class: "whatif-banner", id: "whatif-delta-banner" },
    el("div", { style: "display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:6px;" },
      el("span", { class: "mono", style: "font-size:11px;color:var(--accent-primary);", text: `${wi.roomId} → ${sw.name} (${sw.hex})` }),
      badgeEl(`Resolved: ${wi.delta.resolved_defects.length} | Introduced: ${wi.delta.introduced_defects.length}`, badgeCls)),
    el("div", { class: "row-2" },
      el("button", { class: "btn btn-sm btn-primary", id: "btn-apply-whatif", type: "button", text: "Apply", on: { click: () => actions.applyWhatIfPreview() } }),
      el("button", { class: "btn btn-sm", id: "btn-revert-whatif", type: "button", text: "Revert", on: { click: () => actions.revertWhatIfPreview() } })));
}

export function renderColorsNodes(actions) {
  const recs = state.report?.room_color_recommendations || [];
  return [whatIfBannerEl(actions), recs.length ? recs.map((r) => colorCardEl(r, actions)) : statusBannerEl("No rooms present on this floor.")];
}

const ZONE_BAR_STYLE = {
  CUT: { fill: "bar-fill cut", badge: "badge-critical", label: "CUT" },
  EXTENSION: { fill: "bar-fill ext", badge: "badge-medium", label: "EXTENDED" },
  BALANCED: { fill: "bar-fill", badge: "badge-ideal", label: "BALANCED" },
};

function zoneRowEl(z, meta, actions) {
  const val = Number(meta.shares[z] || 0);
  const fl = meta.flags[z] || "BALANCED";
  const st = ZONE_BAR_STYLE[fl] || ZONE_BAR_STYLE.BALANCED;
  const pct = Math.min(100, (val / meta.maxVal) * 100).toFixed(2);
  return el("div", { class: "bar-row", role: "button", tabindex: 0, title: `Explain ${z}`, data: { explainZone: z }, on: { click: () => actions.explainFocus("zone", z) } },
    el("span", { class: "mono", text: z }),
    el("div", { class: "bar-track" }, el("div", { class: st.fill, style: `width:${pct}%;` }), el("div", { class: "bar-ref", style: `left:${meta.refPct}%;` })),
    el("span", { class: "mono", style: "text-align:right;", text: `${val.toFixed(2)}%` }),
    badgeEl(st.label, st.badge, "justify-content:center;"));
}

export function renderZonesNodes(actions) {
  const gs = state.report?.geometry_summary;
  if (!gs) return [];
  const shares = gs.zone_area_shares_pct || {};
  const maxVal = Math.max(12.5, ...Object.values(shares));
  const meta = { shares, flags: gs.zone_balance_flags || {}, maxVal, refPct: ((6.25 / maxVal) * 100).toFixed(2) };
  const rows = Object.keys(shares).map((z) => zoneRowEl(z, meta, actions));
  return [el("div", { class: "mono", style: "font-size:11px;color:var(--text-secondary);", text: `Prakriti: ${gs.building_prakriti || ""} | Ref: 6.25%` }), el("div", { class: "bar-list" }, rows)];
}

export function renderRemediesNodes() {
  const plan = state.report?.remedy_plan || [];
  if (!plan.length) return [statusBannerEl("No remedies active for the current remedy mode and defects.")];
  return plan.map((r) => el("div", { class: `item-card verdict-card ${r.cross_rule_conflict_flag ? "rail-critical" : "rail-info"}` },
    el("div", { style: "display:flex;justify-content:space-between;align-items:center;gap:6px;" },
      el("span", { class: "mono", style: "font-size:11px;color:var(--text-secondary);", text: `P${r.priority} | ${r.remedy_type}` }),
      r.cross_rule_conflict_flag ? badgeEl("Conflict", "badge-critical") : badgeEl((r.rule_citations || []).join(" "), "badge-champagne")),
    el("div", { style: "font-size:12px;", text: r.description }),
    r.target_id ? el("div", { class: "mono", style: "font-size:10px;color:var(--text-secondary);", text: `Target: ${r.target_id}` }) : null));
}
