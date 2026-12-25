"""Pydantic v2 request models wrapping vastu_core APIs cleanly."""

from __future__ import annotations

from typing import Any, Dict, List, Literal, Optional

from pydantic import BaseModel, Field


class ValidateRequest(BaseModel):
    property_input: Dict[str, Any]
    engine_config: Optional[Dict[str, Any]] = None


class AuditRequest(BaseModel):
    property_input: Dict[str, Any]
    engine_config: Optional[Dict[str, Any]] = None
    preset: Optional[str] = None


class CompareRequest(BaseModel):
    property_input: Dict[str, Any]
    presets: List[str] = Field(min_length=2, max_length=5)
    overrides: Optional[Dict[str, Any]] = None


class WhatIfRequest(BaseModel):
    property_input: Dict[str, Any]
    mutations: List[Dict[str, Any]] = Field(min_length=1)
    engine_config: Optional[Dict[str, Any]] = None
    preset: Optional[str] = None


class AyadiRequest(BaseModel):
    length: float = Field(gt=0)
    width: float = Field(gt=0)
    unit: str = "FEET"
    hasta_standard: str = "ACHARYA_18IN"
    custom_hasta_cm: Optional[float] = None
    ayadi_c_parameter: str = "CIRCUMFERENCE"
    ayadi_variant: str = "MANASARA"
    tithi_pournima_mode: str = "MOD_30_TABLE"
    vkp_aay_formula_mode: str = "PIND_TIMES_9_MOD_8"
    height: Optional[float] = Field(default=None, gt=0)
    thickness: Optional[float] = Field(default=None, gt=0)


class LLMConfigModel(BaseModel):
    base_url: Optional[str] = None
    api_key: Optional[str] = None
    model: Optional[str] = None
    temperature: Optional[float] = Field(default=0.1, ge=0.0, le=0.3)


class ExplainRequest(BaseModel):
    audit_report: Dict[str, Any]
    focus_type: Optional[str] = None
    focus_id: Optional[str] = None
    mode: Literal["deterministic", "llm"] = "deterministic"
    llm_config: Optional[LLMConfigModel] = None


class ExplainChatRequest(BaseModel):
    question: str = Field(min_length=1, max_length=1200)
    audit_report: Dict[str, Any]
    mode: Literal["deterministic", "llm"] = "deterministic"
    history: Optional[List[Dict[str, str]]] = None
    llm_config: Optional[LLMConfigModel] = None


class TestConnectionRequest(BaseModel):
    llm_config: Optional[LLMConfigModel] = None


class ProjectValidateRequest(BaseModel):
    project: Dict[str, Any]


class AnalyticsRequest(BaseModel):
    property_input: Dict[str, Any]
    engine_config: Optional[Dict[str, Any]] = None
    preset: Optional[str] = None


class BlueprintPdfRequest(BaseModel):
    pdf_base64: str = Field(min_length=4)
    page: int = Field(default=1, ge=1)


class PlacementRecommendRequest(BaseModel):
    property_input: Dict[str, Any]
    item_code: str = Field(min_length=2, max_length=8)
    engine_config: Optional[Dict[str, Any]] = None
    preset: Optional[str] = None


class PlacementAutoRequest(BaseModel):
    property_input: Dict[str, Any]
    item_codes: List[str] = Field(min_length=1, max_length=45)
    engine_config: Optional[Dict[str, Any]] = None
    preset: Optional[str] = None
