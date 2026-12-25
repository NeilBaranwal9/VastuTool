"""Pydantic v2 request models wrapping vastu_core APIs cleanly."""

from __future__ import annotations

from typing import Any, Dict, List, Optional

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
    height: Optional[float] = Field(default=None, gt=0)
    thickness: Optional[float] = Field(default=None, gt=0)
