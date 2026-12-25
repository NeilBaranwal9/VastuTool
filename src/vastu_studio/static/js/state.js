// Single source of truth state store (supports multi-floor projects, CAD flags, explainer).

export const COLOR_SWATCHES = {
  RED: "#dc2626", ORANGE: "#ea580c", YELLOW: "#eab308", GREEN: "#16a34a",
  BLUE: "#2563eb", INDIGO: "#4f46e5", VIOLET: "#7c3aed", WHITE: "#f8fafc",
  CREAM: "#f5e6c8", OFF_WHITE: "#e5e7eb", BLACK: "#111827", GREY: "#6b7280",
  BROWN: "#92400e", PINK: "#ec4899", METALLIC_GOLD: "#ca8a04",
  METALLIC_SILVER: "#cbd5e1", METALLIC_COPPER: "#b45309", OTHER: "#64748b",
};

export const ROOM_TYPES = [
  "KITCHEN", "MASTER_BEDROOM", "BEDROOM", "KIDS_BEDROOM", "LIVING_ROOM",
  "DINING", "POOJA", "TOILET", "BATH", "STUDY_ROOM", "GUEST_ROOM",
  "TREASURY", "GRANARY", "GARAGE", "VERANDAH", "PORTICO", "STORE_ASSETS",
];

export const FIXTURE_TYPES = [
  "STOVE", "TOILET", "WELL", "SUMP", "SINK", "BED", "SAFE", "STAIRCASE",
  "SEPTIC_TANK", "WASHING_MACHINE", "BALCONY", "MIRROR", "WARDROBE", "PORTICO",
];

export const state = {
  health: null,
  presets: {},
  schemaMeta: {},
  fixtures: [],
  activeFixtureName: "square_10x10_north0",
  activeView: "studio",
  inspectorTab: "explain",
  projectName: "VastuTool Project",
  floors: [], // [{ id, label, floor_number, property_input }]
  activeFloorIdx: 0,
  propertyInput: null, // always points to active floor's property_input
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
  blueprint: { dataUrl: null, opacity: 0.4, locked: false },
  verdictFilter: { status: "ALL", severity: "ALL", book: "ALL", search: "" },
  expandedRules: new Set(),
  whatIfPreview: null,
  explanation: null,
  explainFocus: null, // { type, id }
  chatLog: [], // [{ role, text, mode, cited_rule_ids, notice }]
  llmConfig: { base_url: "", model: "llama3.2", api_key: "" },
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

export function escapeHtml(val) {
  return String(val ?? "")
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;");
}

export function statusBadgeClass(status) {
  if (status === "IDEAL" || status === "ACCEPTABLE") return "badge-ideal";
  if (status === "DEFECT") return "badge-defect";
  if (status === "CONDITIONAL" || status === "REMEDY") return "badge-warn";
  if (status === "FORMULA") return "badge-accent";
  return "badge-neutral";
}

export function severityBadgeClass(sev) {
  if (sev === "CRITICAL" || sev === "HIGH") return "badge-defect";
  if (sev === "MEDIUM") return "badge-warn";
  if (sev === "LOW") return "badge-neutral";
  return "badge-accent";
}
