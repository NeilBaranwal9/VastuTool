// 50-step deep-clone Undo/Redo history stack for active floor edits.

const MAX_DEPTH = 50;
const undoStack = [];
const redoStack = [];

function clone(obj) {
  return JSON.parse(JSON.stringify(obj));
}

export function clearHistory() {
  undoStack.length = 0;
  redoStack.length = 0;
}

export function pushSnapshot(propertyInput) {
  if (!propertyInput) return;
  undoStack.push(clone(propertyInput));
  if (undoStack.length > MAX_DEPTH) undoStack.shift();
  redoStack.length = 0;
}

export function canUndo() {
  return undoStack.length > 0;
}

export function canRedo() {
  return redoStack.length > 0;
}

export function undoSnapshot(currentPropertyInput) {
  if (!undoStack.length) return null;
  redoStack.push(clone(currentPropertyInput));
  return undoStack.pop();
}

export function redoSnapshot(currentPropertyInput) {
  if (!redoStack.length) return null;
  undoStack.push(clone(currentPropertyInput));
  return redoStack.pop();
}
