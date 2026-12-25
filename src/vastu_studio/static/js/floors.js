// Multi-floor project management (.vastu.json envelope + legacy single-floor import).

import { el, mount } from "./dom.js";
import { clearHistory } from "./history.js";
import { state, syncActiveFloorPointer } from "./state.js";

const FLOOR_LABELS = ["Ground Floor", "First Floor", "Second Floor", "Third Floor", "Fourth Floor"];

function deepClone(obj) {
  return JSON.parse(JSON.stringify(obj));
}

export function initProjectFromSingleFloor(name, propInput) {
  state.projectName = name || "VastuTool Project";
  state.floors = [{ id: "floor_ground", label: "Ground Floor", floor_number: 0, property_input: deepClone(propInput), cad_annotations: { walls: [], labels: [] } }];
  state.activeFloorIdx = 0;
  syncActiveFloorPointer();
  clearHistory();
}

export function loadProjectEnvelope(project) {
  state.projectName = project.name || "VastuTool Project";
  state.floors = deepClone(project.floors).map((fl) => ({ ...fl, cad_annotations: fl.cad_annotations || { walls: [], labels: [] } }));
  state.activeFloorIdx = Number(project.active_floor_index || 0);
  if (project.engine_config) state.engineConfig = deepClone(project.engine_config);
  syncActiveFloorPointer();
  clearHistory();
}

export function buildProjectEnvelope() {
  return {
    project_version: "1.0",
    name: state.projectName,
    active_floor_index: state.activeFloorIdx,
    engine_config: deepClone(state.engineConfig),
    floors: deepClone(state.floors),
  };
}

function emptyFloorFrom(baseProp, idx) {
  return {
    schema_version: "1.0.0",
    property: {
      building_type: baseProp.property?.building_type || "HOUSE",
      floor_number: idx,
      floors_total: idx + 1,
      facing_direction: baseProp.property?.facing_direction || "N",
    },
    orientation: deepClone(baseProp.orientation),
    plot: {
      polygon_vertices: deepClone(baseProp.plot.polygon_vertices),
      length: baseProp.plot.length,
      width: baseProp.plot.width,
      unit: baseProp.plot.unit,
      shape: baseProp.plot.shape || "RECTANGLE",
    },
    brahmasthana: { usage: "OPEN_AREA", open_to_sky: false, obstructions: [] },
    rooms: [], openings: [], fixtures: [],
  };
}

export function addFloorFromCurrent() {
  const idx = state.floors.length;
  state.floors.push({
    id: `floor_${Date.now().toString(36)}_${idx}`,
    label: FLOOR_LABELS[idx] || `Floor ${idx}`,
    floor_number: idx,
    property_input: emptyFloorFrom(state.propertyInput, idx),
    cad_annotations: { walls: [], labels: [] },
  });
  state.activeFloorIdx = state.floors.length - 1;
  syncActiveFloorPointer();
  clearHistory();
}

export function switchToFloor(index) {
  const i = Number(index);
  if (i < 0 || i >= state.floors.length) return false;
  state.activeFloorIdx = i;
  syncActiveFloorPointer();
  state.selected = null;
  state.whatIfPreview = null;
  state.draftVertices = [];
  clearHistory();
  return true;
}

export function renderFloorSwitcher(actions) {
  const sel = document.getElementById("floor-select");
  if (!sel) return;
  mount(sel, state.floors.map((fl, i) => el("option", { value: i, selected: i === state.activeFloorIdx, text: fl.label })));
  sel.onchange = (e) => actions.switchFloor(Number(e.target.value));
}
