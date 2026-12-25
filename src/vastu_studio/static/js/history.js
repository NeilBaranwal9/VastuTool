// 50-step deep-clone Undo/Redo history stack for active floor edits + CAD annotations.

const MAX_DEPTH = 50;
const undoStack = [];
const redoStack = [];

function clone(obj) {
  return JSON.parse(JSON.stringify(obj));
}

function packSnapshot(propertyInput, cadAnnotations = null) {
  return clone({
    property_input: propertyInput,
    cad_annotations: cadAnnotations || { walls: [], labels: [] },
  });
}

export function clearHistory() {
  undoStack.length = 0;
  redoStack.length = 0;
}

export function pushSnapshot(propertyInput, cadAnnotations = null) {
  if (!propertyInput) return;
  undoStack.push(packSnapshot(propertyInput, cadAnnotations));
  if (undoStack.length > MAX_DEPTH) undoStack.shift();
  redoStack.length = 0;
}

export function canUndo() {
  return undoStack.length > 0;
}

export function canRedo() {
  return redoStack.length > 0;
}

export function undoSnapshot(currentPropertyInput, currentCadAnnotations = null) {
  if (!undoStack.length) return null;
  redoStack.push(packSnapshot(currentPropertyInput, currentCadAnnotations));
  return undoStack.pop();
}

export function redoSnapshot(currentPropertyInput, currentCadAnnotations = null) {
  if (!redoStack.length) return null;
  undoStack.push(packSnapshot(currentPropertyInput, currentCadAnnotations));
  return redoStack.pop();
}
