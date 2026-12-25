"""Local offline FastAPI studio wrapping the deterministic vastu_core engine."""

from __future__ import annotations

from .api import app, create_app

__all__ = ["app", "create_app"]
