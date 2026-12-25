"""Pure-Python 2D computational geometry package for VastuTool."""

from __future__ import annotations

from .devtas import devta_table_for_profile, map_devtas_to_zones
from .marma import build_equal_81_home_grid, compute_marma_metrics
from .polygon import (
    azimuth_from_north_deg,
    compute_aspect_ratio,
    compute_effective_north_deg,
    normalize_angle_deg,
    point_in_polygon,
    polygon_area_and_centroid,
)
from .rooms import project_openings, project_rooms_and_fixtures
from .zones import (
    build_geometry_result,
    build_pada_boundaries,
    build_zone_boundaries,
    clip_polygon_to_wedge,
    classify_balance_flags,
    compute_building_prakriti,
)

__all__ = [
    "azimuth_from_north_deg",
    "build_equal_81_home_grid",
    "build_geometry_result",
    "build_pada_boundaries",
    "build_zone_boundaries",
    "classify_balance_flags",
    "clip_polygon_to_wedge",
    "compute_aspect_ratio",
    "compute_building_prakriti",
    "compute_effective_north_deg",
    "compute_marma_metrics",
    "devta_table_for_profile",
    "map_devtas_to_zones",
    "normalize_angle_deg",
    "point_in_polygon",
    "polygon_area_and_centroid",
    "project_openings",
    "project_rooms_and_fixtures",
]
