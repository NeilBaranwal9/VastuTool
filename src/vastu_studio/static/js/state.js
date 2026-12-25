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

const BRAND_STORAGE_KEY = "vastu_consultant_brand";
const DEFAULT_BRAND = { companyName: "", consultantName: "", contact: "", clientName: "", propertyAddress: "", assessmentDate: new Date().toISOString().slice(0, 10), logoDataUrl: "" };

export function loadBrandConfig() {
  try {
    const raw = localStorage.getItem(BRAND_STORAGE_KEY);
    return raw ? { ...DEFAULT_BRAND, ...JSON.parse(raw) } : { ...DEFAULT_BRAND };
  } catch {
    return { ...DEFAULT_BRAND };
  }
}

export function saveBrandConfig(cfg) {
  try {
    localStorage.setItem(BRAND_STORAGE_KEY, JSON.stringify(cfg));
  } catch {
    /* ignore quota errors */
  }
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
  analytics: null,
  overlay: null,
  spaceChartTab: "16",
  devtaSearch: "",
  selectedPada: "N4",
  blueprintPdf: null,
  brandConfig: loadBrandConfig(),
  reportModules: { cover: true, blueprint: true, center_marma: true, charts: true, entrances: true, devtas: true, colors: true, remedies: true, ayadi: true, verdicts: true },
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
  draftWallStart: null,
  wallThickness: "normal",
  catalog: null,
  catalogQuery: "",
  selectedCatalogCode: null,
  placementRecommendation: null,
  placementToast: null,
  packSelectedCodes: new Set(["GAT", "TMP", "STV", "SNK", "REF", "TLT", "BED", "SAF"]),
  cadAnnotations: { walls: [], labels: [] },
  cursorPlanPt: [0, 0],
  selected: null,
  overlays: {
    shaktiChakra: true,
    padas32: true,
    grid3x3: false,
    grid64: false,
    padvinyaas81: false,
    marmsthan: false,
    vpm: false,
    dualCenter: true,
    brahmasthan: true,
    devtas45: false,
    roomLabels: true,
  },
  accordions: {
    plan: true,
    compass: false,
    overlays: false,
    catRes: true,
    catCom: true,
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
  const active = state.floors[state.activeFloorIdx];
  state.propertyInput = active.property_input;
  if (!active.cad_annotations) active.cad_annotations = { walls: [], labels: [] };
  state.cadAnnotations = active.cad_annotations;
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
