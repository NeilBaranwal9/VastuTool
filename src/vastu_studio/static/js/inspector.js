// Right Inspector shell: 4-chip KPI ribbon + 5 tabs routing to inspector_tabs / explainer.

import { renderSpaceChartsNodes } from "./charts_svg.js";
import { el, mount } from "./dom.js";
import { renderEntranceCompassNodes } from "./entrance_compass.js";
import { renderExplainNodes } from "./explainer.js";
import { renderColorsNodes, renderRemediesNodes, renderVerdictsNodes } from "./inspector_tabs.js";
import { state } from "./state.js";
import { badgeEl, statusBannerEl } from "./ui_kit.js";

const TABS = [
  ["explain", "Explain"], ["verdicts", "Verdicts"], ["colors", "Colors"],
  ["zones", "Zones"], ["entrances", "Entrances"], ["remedies", "Remedies"],
];

function kpiChip(val, label, colorVar) {
  return el("div", { class: "kpi-chip" },
    el("div", { class: "kpi-chip-val", style: `color:${colorVar};`, text: String(val) }),
    el("div", { class: "kpi-chip-lbl", text: label }));
}

function kpiStripEl() {
  const rep = state.report;
  if (!rep) return null;
  const m = rep.summary_metrics;
  const sc = m.severity_counts;
  const totalRules = state.health?.rules_count ?? rep.rule_verdicts.length;
  const scoreTxt = m.weighted_score !== null && m.weighted_score !== undefined ? `${m.weighted_score}` : m.balance_verdict.replaceAll("_", " ");
  return el("div", { class: "kpi-strip" },
    el("div", { style: "display:flex;justify-content:space-between;align-items:center;gap:8px;" },
      badgeEl(rep.active_config.preset, "badge-champagne"),
      el("span", { class: "mono", style: "font-size:11px;color:var(--text-secondary);", text: `${state.elapsedMs.toFixed(1)} ms | ${totalRules} rules` })),
    el("div", { class: "kpi-4" },
      kpiChip(sc.CRITICAL + sc.HIGH, "Crit/High", "var(--verdict-critical)"),
      kpiChip(sc.MEDIUM, "Medium", "var(--verdict-medium)"),
      kpiChip(m.merit_count, "Ideal", "var(--verdict-ideal)"),
      kpiChip(m.demerit_count, "Defects", "var(--text-primary)")),
    el("div", { class: "mono", style: "font-size:10px;color:var(--text-secondary);display:flex;justify-content:space-between;" },
      el("span", { text: scoreTxt }),
      el("span", { text: rep.active_config.tradition_profile.split(":")[0] })));
}

function activeTabNodes(tab, actions) {
  if (tab === "explain") return renderExplainNodes(actions);
  if (tab === "verdicts") return renderVerdictsNodes(actions);
  if (tab === "colors") return renderColorsNodes(actions);
  if (tab === "zones") return renderSpaceChartsNodes(actions);
  return tab === "entrances" ? renderEntranceCompassNodes(actions) : renderRemediesNodes();
}

export function renderInspector(actions) {
  const dock = document.getElementById("right-dock");
  if (!dock) return;
  const tab = state.inspectorTab;
  const tabBtns = TABS.map(([id, lbl]) => el("button", {
    class: tab === id ? "sub-tab active" : "sub-tab", role: "tab", "aria-selected": String(tab === id),
    type: "button", data: { itab: id }, text: lbl, on: { click: () => actions.setInspectorTab(id) },
  }));
  const body = el("div", { class: "inspector-body" },
    state.lastError ? statusBannerEl(state.lastError, true) : null,
    activeTabNodes(tab, actions));
  mount(dock, kpiStripEl(), el("div", { class: "sub-tabs", role: "tablist", "aria-label": "Inspector sections" }, tabBtns), body);
}
