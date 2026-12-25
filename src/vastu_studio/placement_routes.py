"""Catalog, analytics, blueprint PDF, and auto-placement FastAPI route registration."""

from __future__ import annotations

import time
from typing import Any, Dict

from fastapi import FastAPI

from vastu_core.geometry.analytics import compute_space_analytics
from vastu_core.placement import auto_place_objects, evaluate_object_zones, list_catalog_items
from vastu_core.validation import validate_property_input

from .blueprint_pdf import render_pdf_blueprint_base64
from .schemas_api import (
    AnalyticsRequest,
    BlueprintPdfRequest,
    PlacementAutoRequest,
    PlacementRecommendRequest,
)


def _merge_config(engine_config: Dict[str, Any] | None, preset: str | None) -> Dict[str, Any]:
    cfg = dict(engine_config or {})
    if preset and "preset" not in cfg:
        cfg["preset"] = preset
    return cfg


def register_pro_and_placement_routes(app: FastAPI) -> None:
    """Register Stage 15 pro analytics/PDF routes and Stage 16 catalog/placement routes."""

    @app.post("/api/analytics")
    def api_analytics(req: AnalyticsRequest) -> Dict[str, Any]:
        validate_property_input(req.property_input)
        return compute_space_analytics(req.property_input, _merge_config(req.engine_config, req.preset))

    @app.post("/api/blueprint/render-pdf")
    def api_blueprint_render_pdf(req: BlueprintPdfRequest) -> Dict[str, Any]:
        return render_pdf_blueprint_base64(req.pdf_base64, req.page)

    @app.get("/api/catalog")
    def api_catalog() -> Dict[str, Any]:
        return list_catalog_items()

    @app.post("/api/placement/recommend")
    def api_placement_recommend(req: PlacementRecommendRequest) -> Dict[str, Any]:
        t0 = time.perf_counter()
        result = evaluate_object_zones(req.property_input, req.item_code, _merge_config(req.engine_config, req.preset))
        result["elapsed_ms"] = round((time.perf_counter() - t0) * 1000.0, 2)
        return result

    @app.post("/api/placement/auto")
    def api_placement_auto(req: PlacementAutoRequest) -> Dict[str, Any]:
        t0 = time.perf_counter()
        result = auto_place_objects(req.property_input, req.item_codes, _merge_config(req.engine_config, req.preset))
        result["elapsed_ms"] = round((time.perf_counter() - t0) * 1000.0, 2)
        return result
