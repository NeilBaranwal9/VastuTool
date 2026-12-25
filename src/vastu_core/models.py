"""Immutable canonical enums and dataclasses matching the frozen Stage 6 schemas."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Mapping, Tuple

DIRECTION_8: Tuple[str, ...] = ("N", "NE", "E", "SE", "S", "SW", "W", "NW", "CENTER")

ZONE_16: Tuple[str, ...] = (
    "N",
    "NNE",
    "NE",
    "ENE",
    "E",
    "ESE",
    "SE",
    "SSE",
    "S",
    "SSW",
    "SW",
    "WSW",
    "W",
    "WNW",
    "NW",
    "NNW",
)

PADA_32: Tuple[str, ...] = (
    "N5", "N6", "N7", "N8",
    "E1", "E2", "E3", "E4", "E5", "E6", "E7", "E8",
    "S1", "S2", "S3", "S4", "S5", "S6", "S7", "S8",
    "W1", "W2", "W3", "W4", "W5", "W6", "W7", "W8",
    "N1", "N2", "N3", "N4",
)

ELEMENT_5: Tuple[str, ...] = ("WATER", "AIR", "FIRE", "EARTH", "SPACE")

COLOR_FAMILIES: Tuple[str, ...] = (
    "RED", "ORANGE", "YELLOW", "GREEN", "BLUE", "INDIGO", "VIOLET",
    "WHITE", "CREAM", "OFF_WHITE", "BLACK", "GREY", "BROWN", "PINK",
    "METALLIC_GOLD", "METALLIC_SILVER", "METALLIC_COPPER", "OTHER",
)

SEVERITY_ORDER: Mapping[str, int] = {
    "CRITICAL": 5,
    "HIGH": 4,
    "MEDIUM": 3,
    "LOW": 2,
    "INFO": 1,
}

ZONE_16_TO_ELEMENT: Mapping[str, str] = {
    "NNW": "WATER", "N": "WATER", "NNE": "WATER", "NE": "WATER",
    "ENE": "AIR", "E": "AIR", "ESE": "AIR",
    "SE": "FIRE", "SSE": "FIRE", "S": "FIRE",
    "SSW": "EARTH", "SW": "EARTH",
    "WSW": "SPACE", "W": "SPACE", "WNW": "SPACE", "NW": "SPACE",
}

CORNER_ZONES_16: Tuple[str, ...] = ("NE", "SE", "SW", "NW")
NON_CORNER_ZONES_16: Tuple[str, ...] = tuple(z for z in ZONE_16 if z not in CORNER_ZONES_16)

Point2D = Tuple[float, float]


@dataclass(frozen=True)
class ZoneSlice:
    zone_code: str
    start_deg: float
    end_deg: float
    span_deg: float
    area: float
    area_share_pct: float
    balance_flag: str


@dataclass(frozen=True)
class EntranceProjection:
    opening_id: str
    is_main_entrance: bool
    azimuth_deg: float
    pada_32: str
    straddles_boundary: bool
    boundary_delta_deg: float


@dataclass(frozen=True)
class RoomProjection:
    room_id: str
    room_type: str
    primary_zone_16: str
    zone_area_shares_pct: Mapping[str, float]
    from_polygon: bool


@dataclass(frozen=True)
class FixtureProjection:
    fixture_id: str
    fixture_type: str
    room_id: str | None
    zone_16: str | None
    direction_8: str | None
    from_position: bool


@dataclass(frozen=True)
class GeometryResult:
    centroid_xy: Point2D
    centroid_inside_polygon: bool
    plot_area: float
    aspect_ratio: float
    true_north_deg: float
    gridding_method: str
    north_anchor_mode: str
    zone_slices: Tuple[ZoneSlice, ...]
    zone_area_shares_pct: Mapping[str, float]
    zone_balance_flags: Mapping[str, str]
    min_balance_line_pct: float
    max_balance_line_pct: float
    building_prakriti: str
    entrance_projections: Tuple[EntranceProjection, ...]
    room_projections: Tuple[RoomProjection, ...]
    fixture_projections: Tuple[FixtureProjection, ...]
    devta_45_mappings: Tuple[Mapping[str, Any], ...]
    compare_diff: Mapping[str, Any] | None = None
    extra_notes: Tuple[str, ...] = field(default_factory=tuple)
