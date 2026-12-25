// Placement, CAD wall/window/label, and HiDPI PNG export actions for Studio.

import { api } from "./api.js";
import { activeZoneAtPoint, snapPointToPerimeterOrWall } from "./cad_walls.js";
import { renderPackModal } from "./pack_modal.js";
import { exportBlueprintPng } from "./png_export.js";
import { state } from "./state.js";

function findCatalogMeta(code) {
  return (state.catalog?.items || []).find((it) => it.code === code) || null;
}

function zoneToDir8(zone) {
  const map = { N: "N", NNE: "NE", NE: "NE", ENE: "E", E: "E", ESE: "SE", SE: "SE", SSE: "S", S: "S", SSW: "SW", SW: "SW", WSW: "W", W: "W", WNW: "W", NW: "NW", NNW: "N" };
  return map[zone] || "N";
}

function makeManualEntity(meta, pt, zone) {
  const id = `cad_${meta.code.toLowerCase()}_${Date.now().toString(36)}`;
  const attrs = { catalog_code: meta.code, category: meta.category, label: meta.name, rotation_deg: 0, footprint_m: meta.footprint_m, grounding_tier: meta.grounding_tier };
  if (meta.canonical_entity === "opening") {
    return { key: "openings", obj: { id, kind: meta.schema_type, is_main_entrance: meta.code === "GAT", midpoint_xy: pt, attributes: attrs } };
  }
  return { key: "fixtures", obj: { id, type: meta.schema_type, position_xy: pt, direction_8: zoneToDir8(zone), zone_16: zone, element_5: meta.element_affinity, attributes: attrs } };
}

function nextId(prefix) {
  return `${prefix}_${Date.now().toString(36)}_${Math.random().toString(36).slice(2, 5)}`;
}

export function createPlacementActions(ctx) {
  const { commitMutation, runLiveAudit, renderBuilder, renderCanvas, renderInspector } = ctx;
  const rerenderLeft = () => renderBuilder(ctx.getActions());
  return {
    setWallThickness(key) {
      state.wallThickness = key;
      rerenderLeft();
      renderCanvas();
    },
    async selectCatalogItem(code) {
      state.tool = "catalog";
      state.selectedCatalogCode = code;
      state.draftVertices = [];
      state.draftWallStart = null;
      state.placementToast = null;
      try {
        state.placementRecommendation = await api.placementRecommend(state.propertyInput, code, state.engineConfig);
      } catch (err) {
        state.placementToast = `Recommend failed: ${err.message}`;
        state.placementRecommendation = null;
      }
      rerenderLeft();
      renderCanvas();
    },
    clearCatalogMode() {
      state.selectedCatalogCode = null;
      state.placementRecommendation = null;
      state.placementToast = null;
      if (state.tool === "catalog") state.tool = "select";
      rerenderLeft();
      renderCanvas();
    },
    async placeCatalogAtPoint(pt) {
      const meta = findCatalogMeta(state.selectedCatalogCode);
      if (!meta) return;
      commitMutation();
      const targetPt = meta.code === "GAT" ? snapPointToPerimeterOrWall(pt) : pt;
      const zone = activeZoneAtPoint(targetPt);
      const { key, obj } = makeManualEntity(meta, targetPt, zone);
      state.propertyInput[key] = [...(state.propertyInput[key] || []), obj];
      state.selected = { kind: key === "openings" ? "opening" : "fixture", id: obj.id };
      state.placementToast = `Placed ${meta.code} in ${zone} (${targetPt[0].toFixed(2)}, ${targetPt[1].toFixed(2)})`;
      await runLiveAudit();
    },
    async autoPlaceSelected() {
      if (!state.selectedCatalogCode) return;
      try {
        commitMutation();
        const res = await api.placementAuto(state.propertyInput, [state.selectedCatalogCode], state.engineConfig);
        state.floors[state.activeFloorIdx].property_input = res.updated_property_input;
        state.propertyInput = res.updated_property_input;
        const p = res.placements[0];
        state.selected = { kind: p.canonical_entity === "opening" ? "opening" : "fixture", id: p.entity_id };
        state.placementToast = `Auto-placed ${p.code} in ${p.zone_16} (${p.tier}) · ${p.citations.join(" ")}`;
        state.placementRecommendation = await api.placementRecommend(state.propertyInput, p.code, state.engineConfig);
        await runLiveAudit();
      } catch (err) {
        state.placementToast = `Auto-place failed: ${err.message}`;
        rerenderLeft();
      }
    },
    openPackModal() {
      renderPackModal(ctx.getActions());
      document.getElementById("pack-modal")?.classList.add("open");
    },
    closePackModal() {
      document.getElementById("pack-modal")?.classList.remove("open");
    },
    async applyPackPlacement() {
      const codes = [...state.packSelectedCodes];
      if (!codes.length) return;
      try {
        commitMutation();
        const res = await api.placementAuto(state.propertyInput, codes, state.engineConfig);
        state.floors[state.activeFloorIdx].property_input = res.updated_property_input;
        state.propertyInput = res.updated_property_input;
        const diff = res.projected_summary.demerit_count - res.baseline_summary.demerit_count;
        const deltaTxt = diff <= 0 ? `${Math.abs(diff)} fewer defects` : `+${diff} defects`;
        state.placementToast = `Placed ${res.placements.length} objects (${res.active_preset}) · ${deltaTxt}`;
        state.selectedCatalogCode = null;
        state.placementRecommendation = null;
        if (state.tool === "catalog") state.tool = "select";
        document.getElementById("pack-modal")?.classList.remove("open");
        await runLiveAudit();
      } catch (err) {
        state.placementToast = `Pack failed: ${err.message}`;
        renderInspector(ctx.getActions());
      }
    },
    addWallSegment(p1, p2) {
      if (Math.hypot(p2[0] - p1[0], p2[1] - p1[1]) < 0.15) return;
      commitMutation();
      const wall = { id: nextId("wall"), p1, p2, thickness: state.wallThickness };
      state.cadAnnotations.walls = [...(state.cadAnnotations.walls || []), wall];
      state.selected = { kind: "wall", id: wall.id };
      state.placementToast = `Wall added (${state.wallThickness})`;
      rerenderLeft();
      renderCanvas();
    },
    addWindowAt(rawPt) {
      const pt = snapPointToPerimeterOrWall(rawPt);
      commitMutation();
      const id = nextId("win");
      state.propertyInput.openings = [...(state.propertyInput.openings || []), { id, kind: "WINDOW", is_main_entrance: false, midpoint_xy: pt, attributes: { label: "Window" } }];
      state.selected = { kind: "opening", id };
      return runLiveAudit();
    },
    addLabelAt(pt, text) {
      const clean = String(text || "").trim();
      if (!clean) return;
      commitMutation();
      const lb = { id: nextId("lbl"), xy: pt, text: clean.slice(0, 48) };
      state.cadAnnotations.labels = [...(state.cadAnnotations.labels || []), lb];
      state.selected = { kind: "label", id: lb.id };
      rerenderLeft();
      renderCanvas();
    },
    async exportPng() {
      const svg = document.getElementById("cad-svg");
      const name = `${state.activeFixtureName || "vastutool"}_blueprint.png`;
      try {
        await exportBlueprintPng(svg, name);
        state.placementToast = `Exported ${name} (2.5x PNG)`;
      } catch (err) {
        state.placementToast = `PNG export failed: ${err.message}`;
      }
      rerenderLeft();
    },
    updateCatalogFilter() {
      const wrap = document.getElementById("catalog-groups-wrap");
      if (!wrap) return rerenderLeft();
      const q = (state.catalogQuery || "").toLowerCase().trim();
      wrap.querySelectorAll(".cat-tile").forEach((tile) => {
        const hit = !q || tile.title.toLowerCase().includes(q) || tile.dataset.catCode.toLowerCase().includes(q);
        tile.classList.toggle("hidden", !hit);
      });
    },
    rerenderLeft,
  };
}
