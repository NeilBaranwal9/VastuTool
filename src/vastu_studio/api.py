"""FastAPI application serving the offline Vastu Studio UI and /api/* endpoints."""

from __future__ import annotations

import json
import pathlib
import time
from typing import Any, Dict

from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import FileResponse, JSONResponse
from fastapi.staticfiles import StaticFiles

from vastu_core.ayadi import compute_ayadi_shadvarga, compute_navapadartha
from vastu_core.compare import compare_profiles
from vastu_core.config import CONFIG_SCHEMA_PATH, list_presets, resolve_config
from vastu_core.engine import ENGINE_VERSION, run_audit
from vastu_core.geometry.analytics import compute_space_analytics
from vastu_core.geometry.polygon import compute_effective_north_deg
from vastu_core.geometry.zones import build_pada_boundaries, build_zone_boundaries
from vastu_core.registry import load_registry
from vastu_core.simulator import run_what_if
from vastu_core.validation import SchemaValidationError, validate_property_input

from .blueprint_pdf import render_pdf_blueprint_base64
from .explainer import (
    FocusSpec,
    answer_question,
    explain_audit,
    get_explainer_status,
    load_glossary,
    test_llm_connection,
)
from .fixtures_loader import list_fixtures, load_fixture
from .projects import validate_project_envelope
from .schemas_api import (
    AnalyticsRequest,
    AuditRequest,
    AyadiRequest,
    BlueprintPdfRequest,
    CompareRequest,
    ExplainChatRequest,
    ExplainRequest,
    ProjectValidateRequest,
    TestConnectionRequest,
    ValidateRequest,
    WhatIfRequest,
)

STATIC_DIR = pathlib.Path(__file__).resolve().parent / "static"


def _wedge_entry(z: str, st: float, en: float, sp: float, shares: dict, flags: dict) -> Dict[str, Any]:
    return {"zone_code": z, "start_deg": round(st, 4), "end_deg": round(en, 4), "span_deg": round(sp, 4), "area_share_pct": shares.get(z, 0.0), "balance_flag": flags.get(z, "BALANCED")}


def _build_overlay_geometry(prop: Dict[str, Any], active_config: Dict[str, Any], report: Dict[str, Any]) -> Dict[str, Any]:
    method, anchor = str(active_config["gridding_method"]), str(active_config["north_anchor_mode"])
    primary = "SHAKTI_CHAKRA_EQUAL_ANGLE" if method == "COMPARE_BOTH" else method
    gs = report["geometry_summary"]
    shares, flags = gs["zone_area_shares_pct"], gs.get("zone_balance_flags", {})
    alt_zones = [{"zone_code": z, "start_deg": round(st, 4), "end_deg": round(en, 4), "span_deg": round(sp, 4)} for z, st, en, sp in build_zone_boundaries("PADVINYAAS_81_PROJECTED", anchor)] if method == "COMPARE_BOTH" else None
    return {
        "effective_north_deg": round(compute_effective_north_deg(prop["orientation"]), 4),
        "centroid_xy": gs["centroid_xy"], "centroid_inside_polygon": gs.get("centroid_inside_polygon", True),
        "gridding_method": method, "north_anchor_mode": anchor,
        "zone_wedges": [_wedge_entry(z, st, en, sp, shares, flags) for z, st, en, sp in build_zone_boundaries(primary, anchor)],
        "alt_padvinyaas_wedges": alt_zones,
        "pada_wedges": [{"pada_32": p, "start_deg": round(st, 4), "end_deg": round(en, 4), "span_deg": round(sp, 4)} for p, st, en, sp in build_pada_boundaries(anchor)],
        "devta_45_mappings": gs.get("devta_45_mappings", []),
    }


def _config_enum_metadata() -> Dict[str, Any]:
    raw_schema = json.loads(CONFIG_SCHEMA_PATH.read_text(encoding="utf-8"))
    meta: Dict[str, Any] = {}
    for key, spec in raw_schema.get("properties", {}).items():
        meta[key] = {
            "type": spec.get("type"),
            "enum": spec.get("enum"),
            "default": spec.get("default"),
            "description": spec.get("description", ""),
        }
    return meta


def _error_response(status_code: int, message: str, details: list[str] | None = None) -> JSONResponse:
    return JSONResponse(status_code=status_code, content={"error": message, "details": details or []})


def _register_fixture_and_rule_routes(app: FastAPI) -> None:
    @app.get("/api/fixtures/{name}")
    def api_fixture_detail(name: str) -> Dict[str, Any]:
        try:
            payload = load_fixture(name)
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc)) from exc
        except FileNotFoundError as exc:
            raise HTTPException(status_code=404, detail=str(exc)) from exc
        return {"name": name[:-5] if name.endswith(".json") else name, "property_input": payload}

    @app.get("/api/rules/{rule_id}")
    def api_rule_detail(rule_id: str) -> Dict[str, Any]:
        reg = load_registry()
        if rule_id not in reg.rules_by_id:
            raise HTTPException(status_code=404, detail=f"Rule not found: {rule_id}")
        return dict(reg.get(rule_id))

    @app.get("/api/glossary")
    def api_glossary() -> Dict[str, Any]:
        terms = load_glossary()
        return {"count": len(terms), "terms": terms}


def _register_meta_routes(app: FastAPI) -> None:
    @app.get("/")
    def serve_index() -> FileResponse:
        return FileResponse(STATIC_DIR / "index.html")

    @app.get("/api/health")
    def api_health() -> Dict[str, Any]:
        reg = load_registry()
        return {"status": "ok", "engine_version": ENGINE_VERSION, "rules_count": reg.total_rules, "per_book_counts": dict(reg.per_book_counts), "rules_registry_sha256": reg.content_sha256}

    @app.get("/api/presets")
    def api_presets() -> Dict[str, Any]:
        return {"presets": list_presets(), "schema_metadata": _config_enum_metadata()}

    @app.get("/api/fixtures")
    def api_fixtures() -> Dict[str, Any]:
        return {"fixtures": list_fixtures()}

    _register_fixture_and_rule_routes(app)


def _register_explain_and_project_routes(app: FastAPI) -> None:
    @app.get("/api/explain/status")
    def api_explain_status() -> Dict[str, Any]:
        return get_explainer_status()

    @app.post("/api/explain/test-connection")
    def api_explain_test_connection(req: TestConnectionRequest) -> Dict[str, Any]:
        llm_dict = req.llm_config.model_dump() if req.llm_config is not None else None
        return test_llm_connection(llm_dict)

    @app.post("/api/explain")
    def api_explain(req: ExplainRequest) -> Dict[str, Any]:
        llm_dict = req.llm_config.model_dump() if req.llm_config is not None else None
        focus = FocusSpec(focus_type=req.focus_type or "overall", focus_id=req.focus_id)
        return explain_audit(req.audit_report, focus=focus, mode=req.mode, llm_config=llm_dict)

    @app.post("/api/explain/chat")
    def api_explain_chat(req: ExplainChatRequest) -> Dict[str, Any]:
        llm_dict = req.llm_config.model_dump() if req.llm_config is not None else None
        return answer_question(req.question, req.audit_report, mode=req.mode, llm_config=llm_dict, history=req.history)

    @app.post("/api/projects/validate")
    def api_projects_validate(req: ProjectValidateRequest) -> Dict[str, Any]:
        return validate_project_envelope(req.project)


def _compute_ayadi_payload(req: AyadiRequest) -> Dict[str, Any]:
    cfg = {
        "hasta_standard": req.hasta_standard,
        "custom_hasta_cm": req.custom_hasta_cm,
        "ayadi_c_parameter": req.ayadi_c_parameter,
        "ayadi_variant": req.ayadi_variant,
        "tithi_pournima_mode": req.tithi_pournima_mode,
        "vkp_aay_formula_mode": req.vkp_aay_formula_mode,
    }
    primary = compute_ayadi_shadvarga(
        req.length, req.width, req.unit, cfg, height=req.height, thickness=req.thickness
    )
    navapadartha_9 = compute_navapadartha(req.length, req.width, req.unit, cfg)
    comparison = {
        std: compute_ayadi_shadvarga(
            req.length, req.width, req.unit, {**cfg, "hasta_standard": std},
            height=req.height, thickness=req.thickness,
        )
        for std in ("ACHARYA_18IN", "VKP_24IN", "MAYAMATA_72CM")
    }
    return {"primary": primary, "navapadartha_9": navapadartha_9, "comparison": comparison}


def _register_compute_routes(app: FastAPI) -> None:
    @app.post("/api/validate")
    def api_validate(req: ValidateRequest) -> Dict[str, Any]:
        validate_property_input(req.property_input)
        resolved = resolve_config(req.engine_config) if req.engine_config is not None else None
        return {"valid": True, "resolved_config": resolved}

    @app.post("/api/audit")
    def api_audit(req: AuditRequest) -> Dict[str, Any]:
        t0 = time.perf_counter()
        report = run_audit(req.property_input, req.engine_config, preset=req.preset)
        dt_ms = (time.perf_counter() - t0) * 1000.0
        overlay = _build_overlay_geometry(req.property_input, report["active_config"], report)
        return {"report": report, "elapsed_ms": round(dt_ms, 2), "overlay_geometry": overlay}

    @app.post("/api/compare")
    def api_compare(req: CompareRequest) -> Dict[str, Any]:
        t0 = time.perf_counter()
        result = compare_profiles(req.property_input, req.presets, req.overrides)
        result["elapsed_ms"] = round((time.perf_counter() - t0) * 1000.0, 2)
        return result

    @app.post("/api/what-if")
    def api_what_if(req: WhatIfRequest) -> Dict[str, Any]:
        t0 = time.perf_counter()
        result = run_what_if(req.property_input, req.mutations, req.engine_config, preset=req.preset)
        result["elapsed_ms"] = round((time.perf_counter() - t0) * 1000.0, 2)
        return result

    @app.post("/api/ayadi")
    def api_ayadi(req: AyadiRequest) -> Dict[str, Any]:
        return _compute_ayadi_payload(req)


def _register_pro_routes(app: FastAPI) -> None:
    @app.post("/api/analytics")
    def api_analytics(req: AnalyticsRequest) -> Dict[str, Any]:
        validate_property_input(req.property_input)
        cfg = dict(req.engine_config or {})
        if req.preset and "preset" not in cfg:
            cfg["preset"] = req.preset
        return compute_space_analytics(req.property_input, cfg)

    @app.post("/api/blueprint/render-pdf")
    def api_blueprint_render_pdf(req: BlueprintPdfRequest) -> Dict[str, Any]:
        return render_pdf_blueprint_base64(req.pdf_base64, req.page)


def create_app() -> FastAPI:
    app = FastAPI(
        title="VastuTool Deterministic Studio",
        version=ENGINE_VERSION,
        description="Local offline deterministic Vastu Shastra API & interactive floor-plan studio.",
    )

    @app.middleware("http")
    async def no_store_api_headers(request: Request, call_next):
        response = await call_next(request)
        if request.url.path.startswith("/api/"):
            response.headers["Cache-Control"] = "no-store"
        return response

    @app.exception_handler(SchemaValidationError)
    async def handle_schema_error(_req: Request, exc: SchemaValidationError) -> JSONResponse:
        return _error_response(422, str(exc), exc.errors)

    @app.exception_handler(ValueError)
    async def handle_value_error(_req: Request, exc: ValueError) -> JSONResponse:
        return _error_response(422, str(exc), [str(exc)])

    app.mount("/static", StaticFiles(directory=str(STATIC_DIR)), name="static")
    _register_meta_routes(app)
    _register_compute_routes(app)
    _register_pro_routes(app)
    _register_explain_and_project_routes(app)
    return app


app = create_app()
