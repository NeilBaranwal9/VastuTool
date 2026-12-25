"""Room, opening/entrance pada, and fixture zone projections."""

from __future__ import annotations

from typing import Any, Dict, Mapping, Sequence, Tuple

from ..models import EntranceProjection, FixtureProjection, Point2D, RoomProjection
from .polygon import azimuth_from_north_deg, normalize_angle_deg, polygon_area_and_centroid

ZONE_16_TO_DIR_8: Mapping[str, str] = {
    "N": "N", "NNE": "N", "NE": "NE", "ENE": "E",
    "E": "E", "ESE": "E", "SE": "SE", "SSE": "S",
    "S": "S", "SSW": "S", "SW": "SW", "WSW": "W",
    "W": "W", "WNW": "W", "NW": "NW", "NNW": "N",
}


def _angle_in_sector(angle: float, start: float, span: float) -> bool:
    delta = normalize_angle_deg(angle - start)
    return delta < span - 1e-12 or abs(delta) < 1e-12


def _lookup_sector(angle: float, bounds: Sequence[Tuple[str, float, float, float]]) -> Tuple[str, float]:
    for code, start, _end, span in bounds:
        if _angle_in_sector(angle, start, span):
            d_start = normalize_angle_deg(angle - start)
            d_end = normalize_angle_deg((start + span) - angle)
            return code, min(d_start, d_end)
    return bounds[0][0], 0.0


def _dir8_to_zone16(direction: str | None) -> str:
    mapping = {
        "N": "N", "NE": "NE", "E": "E", "SE": "SE",
        "S": "S", "SW": "SW", "W": "W", "NW": "NW", "CENTER": "N",
    }
    return mapping.get(direction or "N", "N")


def project_openings(
    openings: Sequence[Mapping[str, Any]],
    centroid: Point2D,
    effective_north_deg: float,
    pada_bounds: Sequence[Tuple[str, float, float, float]],
) -> Tuple[EntranceProjection, ...]:
    """Project every opening midpoint to azimuth & 32-entrance pada, flagging +-0.25 deg straddles."""
    results: list[EntranceProjection] = []
    for op in sorted(openings, key=lambda o: str(o["id"])):
        midpoint = op.get("midpoint_xy")
        if midpoint is not None:
            az = azimuth_from_north_deg(centroid, (float(midpoint[0]), float(midpoint[1])), effective_north_deg)
            pada, delta = _lookup_sector(az, pada_bounds)
            straddles = delta <= 0.25
        else:
            attrs = op.get("attributes") or {}
            pada = str(attrs.get("pada_32") or "")
            if not pada:
                continue
            az = 0.0
            delta = 0.0
            straddles = False
        results.append(
            EntranceProjection(
                opening_id=str(op["id"]),
                is_main_entrance=bool(op.get("is_main_entrance") or op.get("kind") == "MAIN_DOOR"),
                azimuth_deg=round(az, 4),
                pada_32=pada,
                straddles_boundary=straddles,
                boundary_delta_deg=round(delta, 4),
            )
        )
    return tuple(results)


def _project_single_room(
    room: Mapping[str, Any],
    centroid: Point2D,
    effective_north_deg: float,
    zone_bounds: Sequence[Tuple[str, float, float, float]],
    clip_fn: Any,
) -> RoomProjection:
    """Project one room polygon (or explicit zone/direction label) to 16 zones."""
    poly = room.get("polygon_vertices")
    if poly and len(poly) >= 3:
        r_area, _ = polygon_area_and_centroid(poly)
        shares: Dict[str, float] = {}
        for z, st, _en, sp in zone_bounds:
            clipped_area = clip_fn(poly, centroid, st, sp, effective_north_deg)
            pct = (clipped_area / r_area) * 100.0 if r_area > 0 else 0.0
            if pct > 0.01:
                shares[z] = round(pct, 4)
        primary = max(shares.items(), key=lambda kv: (kv[1], kv[0]))[0] if shares else _dir8_to_zone16(room.get("primary_direction_8"))
        from_poly = True
    else:
        primary = str(room.get("primary_zone_16") or _dir8_to_zone16(room.get("primary_direction_8")))
        shares = {primary: 100.0}
        from_poly = False
    return RoomProjection(
        room_id=str(room["id"]),
        room_type=str(room["type"]).upper(),
        primary_zone_16=primary,
        zone_area_shares_pct=shares,
        from_polygon=from_poly,
    )


def _project_single_fixture(
    fx: Mapping[str, Any],
    room_zone_by_id: Mapping[str, str],
    centroid: Point2D,
    effective_north_deg: float,
    zone_bounds: Sequence[Tuple[str, float, float, float]],
) -> FixtureProjection:
    """Project one fixture position (or fallback room/direction label) to zone_16 and direction_8."""
    room_id = fx.get("room_id")
    pos = fx.get("position_xy")
    if pos is not None:
        az = azimuth_from_north_deg(centroid, (float(pos[0]), float(pos[1])), effective_north_deg)
        z16, _ = _lookup_sector(az, zone_bounds)
        d8 = ZONE_16_TO_DIR_8[z16]
        from_pos = True
    else:
        z16 = fx.get("zone_16") or (room_zone_by_id.get(room_id) if room_id else None)
        d8 = fx.get("direction_8") or (ZONE_16_TO_DIR_8.get(z16) if z16 else None)
        from_pos = False
    return FixtureProjection(
        fixture_id=str(fx["id"]),
        fixture_type=str(fx["type"]).upper(),
        room_id=room_id,
        zone_16=z16,
        direction_8=d8,
        from_position=from_pos,
    )


def project_rooms_and_fixtures(
    rooms: Sequence[Mapping[str, Any]],
    fixtures: Sequence[Mapping[str, Any]],
    centroid: Point2D,
    effective_north_deg: float,
    zone_bounds: Sequence[Tuple[str, float, float, float]],
) -> Tuple[Tuple[RoomProjection, ...], Tuple[FixtureProjection, ...]]:
    """Project rooms (multi-zone polygon overlap or explicit label) and fixtures."""
    from .zones import clip_polygon_to_wedge

    room_projs = tuple(
        _project_single_room(room, centroid, effective_north_deg, zone_bounds, clip_polygon_to_wedge)
        for room in sorted(rooms, key=lambda r: str(r["id"]))
    )
    room_zone_by_id = {rp.room_id: rp.primary_zone_16 for rp in room_projs}
    fix_projs = tuple(
        _project_single_fixture(fx, room_zone_by_id, centroid, effective_north_deg, zone_bounds)
        for fx in sorted(fixtures, key=lambda f: str(f["id"]))
    )
    return room_projs, fix_projs
