// Shared reactive state store for VastuTool Studio (offline architectural workbench).

export { escapeHtml } from "./dom.js";
export { PAINT_CATALOG, getSwatchHex, getSwatchMeta } from "./color_swatches.js";

export const ROOM_TYPES = [
  "KITCHEN", "MASTER_BEDROOM", "BEDROOM", "KIDS_BEDROOM", "LIVING_ROOM",
  "DINING", "POOJA", "TOILET", "BATH", "STUDY_ROOM", "GUEST_ROOM",
  "TREASURY", "GRANARY", "GARAGE", "VERANDAH", "PORTICO", "STORE_ASSETS",
];

export const FIXTURE_TYPES = [
  "STOVE", "TOILET", "WELL", "SUMP", "SINK", "BED", "SAFE", "STAIRCASE",
  "SEPTIC_TANK", "WASHING_MACHINE", "BALCONY", "MIRROR", "WARDROBE", "PORTICO",
];

const LLM_STORAGE_KEY = "vastu_llm_config";
const DEFAULT_LLM = { base_url: "", model: "llama3.2", api_key: "", temperature: 0.1 };

export function loadLlmConfig() {
  try {
    const raw = localStorage.getItem(LLM_STORAGE_KEY);
    if (!raw) return { ...DEFAULT_LLM };
    const parsed = JSON.parse(raw);
    return { ...DEFAULT_LLM, ...parsed };
  } catch {
    return { ...DEFAULT_LLM };
  }
}

export function saveLlmConfig(cfg) {
  try {
    localStorage.setItem(LLM_STORAGE_KEY, JSON.stringify(cfg));
  } catch {
    /* ignore storage quota failures */
  }
}

export function clearStoredLlmConfig() {
  try {
    localStorage.removeItem(LLM_STORAGE_KEY);
  } catch {
    /* ignore storage failures */
  }
  return { ...DEFAULT_LLM };
}

export const state = {
  health: null,
  presets: {},
  schemaMeta: {},
  fixtures: [],
  activeFixtureName: "square_10x10_north0",
  activeView: "studio",
  inspectorTab: "explain",
  leftCollapsed: false,
  projectName: "VastuTool Project",
  floors: [],
  activeFloorIdx: 0,
  propertyInput: null,
  engineConfig: null,
  report: null,
  overlay: null,
  elapsedMs: 0,
  lastError: null,
  tool: "select",
  snapEnabled: true,
  snapStep: 0.5,
  orthoEnabled: false,
  shiftHeld: false,
  drawRoomType: "BEDROOM",
  drawRoomColor: "CREAM",
  drawFixtureType: "STOVE",
  draftVertices: [],
  cursorPlanPt: [0, 0],
  selected: null,
  overlays: {
    shaktiChakra: true,
    padas32: true,
    padvinyaas81: false,
    brahmasthan: true,
    devtas45: false,
    roomLabels: true,
  },
  accordions: {
    plan: true,
    compass: false,
    overlays: true,
  },
  blueprint: { dataUrl: null, opacity: 0.4, scalePxPerUnit: 1.0 },
  verdictFilter: { status: "ALL", severity: "ALL", book: "ALL", search: "" },
  expandedRules: new Set(),
  whatIfPreview: null,
  explanation: null,
  explainFocus: null,
  explainerMode: "deterministic",
  explainStatus: null,
  chatLog: [],
  llmConfig: loadLlmConfig(),
  llmTestResult: null,
  llmTesting: false,
  llmShowKey: false,
  glossary: [],
  glossaryQuery: "",
  comparePresets: ["MODERN_16ZONE_DEFAULT", "CLASSICAL_NIRANJAN_BABU"],
  compareResult: null,
  ayadiForm: {
    length: 40, width: 30, height: "", thickness: "", unit: "FEET",
    hasta_standard: "ACHARYA_18IN", custom_hasta_cm: 48,
    ayadi_c_parameter: "CIRCUMFERENCE", ayadi_variant: "MANASARA",
    vkp_aay_formula_mode: "PIND_TIMES_9_MOD_8",
  },
  ayadiResult: null,
};

export function syncActiveFloorPointer() {
  if (!state.floors.length) return;
  if (state.activeFloorIdx < 0 || state.activeFloorIdx >= state.floors.length) {
    state.activeFloorIdx = 0;
  }
  state.propertyInput = state.floors[state.activeFloorIdx].property_input;
}

export function statusBadgeClass(status) {
  if (status === "IDEAL" || status === "ACCEPTABLE") return "badge-ideal";
  if (status === "DEFECT") return "badge-critical";
  if (status === "CONDITIONAL" || status === "REMEDY") return "badge-medium";
  if (status === "FORMULA") return "badge-info";
  return "badge-neutral";
}

export function severityBadgeClass(sev) {
  if (sev === "CRITICAL") return "badge-critical";
  if (sev === "HIGH") return "badge-high";
  if (sev === "MEDIUM") return "badge-medium";
  if (sev === "LOW") return "badge-neutral";
  return "badge-info";
}

export function verdictRailClass(status, sev) {
  if (status === "IDEAL" || status === "ACCEPTABLE") return "rail-ideal";
  if (status === "DEFECT") {
    if (sev === "CRITICAL") return "rail-critical";
    if (sev === "HIGH") return "rail-high";
    return "rail-medium";
  }
  if (status === "CONDITIONAL" || status === "REMEDY") return "rail-medium";
  return "rail-info";
}
