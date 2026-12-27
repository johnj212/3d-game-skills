#!/usr/bin/env python3
"""Generate deterministic, engine-neutral residential floorplan JSON."""

from __future__ import annotations

import argparse
import json
import math
import sys
from pathlib import Path
from typing import Any

SCHEMA = "3d-game-skills/floorplans-v1"
HALL_WIDTH = 1.2
SHARED_HALL_WIDTH = 1.5
STAIR_WIDTH = 0.9
STAIR_DEPTH = 2.4
DOOR_WIDTH = 0.85
DOOR_HEIGHT = 2.05
WINDOW_SILL = 0.85
WINDOW_HEIGHT = 1.15
MIN_WIDTH = 8.5
MIN_DEPTH = 6.0


def _finite_positive(value: Any, label: str) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError(f"{label} must be a positive number")
    result = float(value)
    if not math.isfinite(result) or result <= 0:
        raise ValueError(f"{label} must be a positive finite number")
    return result


def _room(
    room_id: str,
    room_type: str,
    unit_id: str,
    floor_index: int,
    x: float,
    z: float,
    width: float,
    depth: float,
    floor_height: float,
) -> dict[str, Any]:
    return {
        "id": room_id,
        "type": room_type,
        "unit_id": unit_id,
        "floor_index": floor_index,
        "floor_y_m": round(floor_index * floor_height, 3),
        "x_m": round(x, 3),
        "z_m": round(z, 3),
        "width_m": round(width, 3),
        "depth_m": round(depth, 3),
    }


def _door(
    door_id: str,
    from_room: str,
    to_room: str,
    wall_axis: str,
    x: float,
    z: float,
    floor_index: int,
    floor_height: float,
    width: float = DOOR_WIDTH,
    kind: str = "interior",
) -> dict[str, Any]:
    return {
        "id": door_id,
        "kind": kind,
        "from_room": from_room,
        "to_room": to_room,
        "wall_axis": wall_axis,
        "center_m": [round(x, 3), round(z, 3)],
        "floor_y_m": round(floor_index * floor_height, 3),
        "width_m": round(width, 3),
        "height_m": DOOR_HEIGHT,
    }


def _add_windows(
    rooms: list[dict[str, Any]],
    doors: list[dict[str, Any]],
    width: float,
    depth: float,
) -> list[dict[str, Any]]:
    windows: list[dict[str, Any]] = []
    for room in rooms:
        x, z = room["x_m"], room["z_m"]
        room_width, room_depth = room["width_m"], room["depth_m"]
        candidates = []
        if math.isclose(x, 0.0, abs_tol=0.002):
            candidates.append(("z", x, z + room_depth / 2, room_depth))
        if math.isclose(x + room_width, width, abs_tol=0.002):
            candidates.append(
                ("z", x + room_width, z + room_depth / 2, room_depth)
            )
        if math.isclose(z, 0.0, abs_tol=0.002):
            candidates.append(("x", x + room_width / 2, z, room_width))
        if math.isclose(z + room_depth, depth, abs_tol=0.002):
            candidates.append(
                ("x", x + room_width / 2, z + room_depth, room_width)
            )
        for wall_axis, cx, cz, span in candidates:
            opening_width = min(1.2, span - 0.4)
            if opening_width < 0.6:
                continue
            door_clearance = any(
                door["kind"] == "exterior"
                and door["wall_axis"] == wall_axis
                and abs(
                    door["center_m"][1 if wall_axis == "x" else 0]
                    - (cz if wall_axis == "x" else cx)
                )
                < 0.01
                and abs(
                    door["center_m"][0 if wall_axis == "x" else 1]
                    - (cx if wall_axis == "x" else cz)
                )
                < (door["width_m"] + opening_width) / 2
                for door in doors
            )
            if door_clearance:
                continue
            windows.append(
                {
                    "id": f"window-{room['id']}-{len(windows) + 1}",
                    "room_id": room["id"],
                    "wall_axis": wall_axis,
                    "center_m": [round(cx, 3), round(cz, 3)],
                    "floor_y_m": room["floor_y_m"],
                    "sill_m": WINDOW_SILL,
                    "width_m": round(opening_width, 3),
                    "height_m": WINDOW_HEIGHT,
                }
            )
    return windows


def _home_floor(
    floor_index: int,
    width: float,
    depth: float,
    floor_height: float,
) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    left_width = (width - HALL_WIDTH) / 2.0
    right_x = left_width + HALL_WIDTH
    right_width = width - right_x
    living_depth = depth * 0.55
    half_depth = depth * 0.5
    bath_width = right_width * 0.4
    prefix = f"f{floor_index}"
    hall_id = f"{prefix}-hall"
    living_id = f"{prefix}-living"
    kitchen_id = f"{prefix}-kitchen"
    bedroom_front_id = f"{prefix}-bedroom-front"
    bedroom_rear_id = f"{prefix}-bedroom-rear"
    bathroom_id = f"{prefix}-bathroom"

    rooms = [
        _room(
            hall_id, "hall", "home", floor_index,
            left_width, 0, HALL_WIDTH, depth, floor_height,
        ),
        _room(
            living_id, "living_room", "home", floor_index,
            0, 0, left_width, living_depth, floor_height,
        ),
        _room(
            kitchen_id, "kitchen", "home", floor_index,
            0, living_depth, left_width, depth - living_depth, floor_height,
        ),
        _room(
            bedroom_front_id, "bedroom", "home", floor_index,
            right_x, 0, right_width, half_depth, floor_height,
        ),
        _room(
            bedroom_rear_id, "bedroom", "home", floor_index,
            right_x, half_depth, right_width - bath_width,
            depth - half_depth, floor_height,
        ),
        _room(
            bathroom_id, "bathroom", "home", floor_index,
            width - bath_width, half_depth, bath_width,
            depth - half_depth, floor_height,
        ),
    ]
    doors = [
        _door(
            f"{prefix}-door-entry", "outside", hall_id, "x",
            width / 2, 0, floor_index, floor_height, kind="exterior",
        ),
        _door(
            f"{prefix}-door-living", hall_id, living_id, "z",
            left_width, living_depth / 2, floor_index, floor_height,
        ),
        _door(
            f"{prefix}-door-kitchen", hall_id, kitchen_id, "z",
            left_width,
            living_depth + (depth - living_depth) / 2,
            floor_index, floor_height,
        ),
        _door(
            f"{prefix}-door-living-kitchen", living_id, kitchen_id, "x",
            left_width / 2, living_depth, floor_index, floor_height,
        ),
        _door(
            f"{prefix}-door-front-bedroom", hall_id, bedroom_front_id, "z",
            right_x, half_depth / 2, floor_index, floor_height,
        ),
        _door(
            f"{prefix}-door-rear-bedroom", hall_id, bedroom_rear_id, "z",
            right_x, half_depth + (depth - half_depth) / 2,
            floor_index, floor_height,
        ),
        _door(
            f"{prefix}-door-bathroom", bedroom_rear_id, bathroom_id, "z",
            width - bath_width, half_depth + (depth - half_depth) / 2,
            floor_index, floor_height, width=0.75,
        ),
    ]
    return rooms, doors


def _flat_unit(
    floor_index: int,
    unit_id: str,
    x: float,
    z: float,
    width: float,
    depth: float,
    floor_height: float,
    entrance: tuple[str, str, float, float] | None,
) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    prefix = f"f{floor_index}-{unit_id}"
    living_depth = depth * 0.58
    rear_depth = depth - living_depth
    bedroom_width = width * 0.62
    living_id = f"{prefix}-living"
    bedroom_id = f"{prefix}-bedroom"
    bathroom_id = f"{prefix}-bathroom"
    rooms = [
        _room(
            living_id, "living_kitchen", unit_id, floor_index,
            x, z, width, living_depth, floor_height,
        ),
        _room(
            bedroom_id, "bedroom", unit_id, floor_index,
            x, z + living_depth, bedroom_width, rear_depth, floor_height,
        ),
        _room(
            bathroom_id, "bathroom", unit_id, floor_index,
            x + bedroom_width, z + living_depth,
            width - bedroom_width, rear_depth, floor_height,
        ),
    ]
    doors = [
        _door(
            f"{prefix}-door-bedroom", living_id, bedroom_id, "x",
            x + bedroom_width / 2, z + living_depth,
            floor_index, floor_height,
        ),
        _door(
            f"{prefix}-door-bathroom", living_id, bathroom_id, "x",
            x + bedroom_width + (width - bedroom_width) / 2,
            z + living_depth, floor_index, floor_height, width=0.75,
        ),
    ]
    if entrance is None:
        doors.append(
            _door(
                f"{prefix}-door-entry",
                "outside",
                living_id,
                "x",
                x + width / 2,
                z,
                floor_index,
                floor_height,
                kind="exterior",
            )
        )
    else:
        from_room, wall_axis, door_x, door_z = entrance
        doors.append(
            _door(
                f"{prefix}-door-entry",
                from_room,
                living_id,
                wall_axis,
                door_x,
                door_z,
                floor_index,
                floor_height,
                kind="unit_entry",
            )
        )
    return rooms, doors


def _apartment_floor(
    floor_index: int,
    width: float,
    depth: float,
    floor_height: float,
    units_per_floor: int,
    stairs: bool,
) -> tuple[
    list[dict[str, Any]],
    list[dict[str, Any]],
]:
    prefix = f"f{floor_index}"
    if units_per_floor == 1:
        rooms, doors = _flat_unit(
            floor_index, "flat-01", 0, 0, width, depth, floor_height, None
        )
        return rooms, doors

    hall_width = SHARED_HALL_WIDTH
    hall_x = (width - hall_width) / 2.0
    side_width = hall_x
    stair_depth = 2.8 if stairs else 0.0
    side_start = stair_depth
    side_depth = depth - side_start
    hall_id = f"{prefix}-corridor"
    rooms = [
        _room(
            hall_id, "shared_corridor", "shared", floor_index,
            hall_x, side_start, hall_width, side_depth, floor_height,
        )
    ]
    doors: list[dict[str, Any]] = []
    if stairs:
        stairwell_id = f"{prefix}-stairwell"
        rooms.append(
            _room(
                stairwell_id, "stairwell", "shared", floor_index,
                hall_x, 0, hall_width, stair_depth, floor_height,
            )
        )
        doors.append(
            _door(
                f"{prefix}-door-stair-corridor",
                stairwell_id,
                hall_id,
                "x",
                width / 2,
                stair_depth,
                floor_index,
                floor_height,
                kind="shared",
            )
        )
        if floor_index == 0:
            doors.append(
                _door(
                    f"{prefix}-door-entry",
                    "outside",
                    stairwell_id,
                    "x",
                    width / 2,
                    0,
                    floor_index,
                    floor_height,
                    kind="exterior",
                )
            )
    elif floor_index == 0:
        doors.append(
            _door(
                f"{prefix}-door-entry",
                "outside",
                hall_id,
                "x",
                width / 2,
                0,
                floor_index,
                floor_height,
                kind="exterior",
            )
        )

    left_count = (units_per_floor + 1) // 2
    right_count = units_per_floor // 2
    unit_index = 0
    for side, count in (("left", left_count), ("right", right_count)):
        if not count:
            continue
        unit_depth = side_depth / count
        unit_x = 0.0 if side == "left" else hall_x + hall_width
        for slot in range(count):
            unit_index += 1
            unit_id = f"flat-{unit_index:02d}"
            unit_z = side_start + slot * unit_depth
            if side == "left":
                door_x = unit_x + side_width
            else:
                door_x = unit_x
            unit_rooms, unit_doors = _flat_unit(
                floor_index,
                unit_id,
                unit_x,
                unit_z,
                side_width,
                unit_depth,
                floor_height,
                (hall_id, "z", door_x, unit_z + unit_depth * 0.29),
            )
            rooms.extend(unit_rooms)
            doors.extend(unit_doors)
    return rooms, doors


def _assert_connected(
    floors: list[dict[str, Any]], stairs: list[dict[str, Any]]
) -> None:
    room_ids = {
        room["id"] for floor in floors for room in floor["rooms"]
    }
    adjacency: dict[str, set[str]] = {room_id: set() for room_id in room_ids}
    adjacency["outside"] = set()
    for floor in floors:
        for door in floor["doors"]:
            first, second = door["from_room"], door["to_room"]
            if first != "outside" and first not in room_ids:
                raise ValueError(f"door {door['id']} references missing room {first}")
            if second != "outside" and second not in room_ids:
                raise ValueError(f"door {door['id']} references missing room {second}")
            adjacency.setdefault(first, set()).add(second)
            adjacency.setdefault(second, set()).add(first)
    for connector in stairs:
        first, second = connector["from_room"], connector["to_room"]
        if first not in room_ids or second not in room_ids:
            raise ValueError(f"stair {connector['id']} references a missing room")
        adjacency[first].add(second)
        adjacency[second].add(first)
    reached = {"outside"}
    pending = ["outside"]
    while pending:
        current = pending.pop()
        for neighbor in adjacency[current] - reached:
            reached.add(neighbor)
            pending.append(neighbor)
    missing = room_ids - reached
    if missing:
        raise ValueError(
            "layout contains rooms unreachable from the exterior: "
            + ", ".join(sorted(missing))
        )


def generate_layout(
    building_id: str,
    layout_type: str,
    width_m: float,
    depth_m: float,
    floors_count: int = 1,
    units_per_floor: int = 1,
    floor_height_m: float = 2.8,
) -> dict[str, Any]:
    if not isinstance(building_id, str) or not building_id.strip():
        raise ValueError("building id must not be empty")
    if not isinstance(layout_type, str) or layout_type not in {
        "home",
        "apartments",
    }:
        raise ValueError("layout_type must be 'home' or 'apartments'")
    width = _finite_positive(width_m, "width_m")
    depth = _finite_positive(depth_m, "depth_m")
    floor_height = _finite_positive(floor_height_m, "floor_height_m")
    if (
        isinstance(floors_count, bool)
        or not isinstance(floors_count, int)
        or floors_count < 1
    ):
        raise ValueError("floors must be a positive integer")
    if (
        isinstance(units_per_floor, bool)
        or not isinstance(units_per_floor, int)
        or units_per_floor < 1
    ):
        raise ValueError("units_per_floor must be a positive integer")
    if floor_height < DOOR_HEIGHT:
        raise ValueError(f"floor height must be at least {DOOR_HEIGHT}m")
    if width < MIN_WIDTH or depth < MIN_DEPTH:
        raise ValueError(
            f"building dimensions must be at least {MIN_WIDTH}m x {MIN_DEPTH}m"
        )
    if layout_type == "home" and units_per_floor != 1:
        raise ValueError("home layouts have exactly one household per floor")
    if layout_type == "apartments" and floors_count > 1 and units_per_floor < 2:
        raise ValueError("multi-storey apartment layouts need at least two flats per floor")
    if layout_type == "apartments" and units_per_floor > 1:
        side_width = (width - SHARED_HALL_WIDTH) / 2
        available_depth = depth - (2.8 if floors_count > 1 else 0)
        max_side_units = (units_per_floor + 1) // 2
        if side_width < 3.8:
            raise ValueError(
                "multi-flat buildings need at least 3.8m of usable width per side"
            )
        if available_depth / max_side_units < 5.0:
            raise ValueError(
                "building depth is too small for the requested flat count and stairs"
            )

    floors: list[dict[str, Any]] = []
    if layout_type == "home":
        stair_position = ((width - STAIR_WIDTH) / 2, 0.5)
    else:
        stair_position = (
            (width - SHARED_HALL_WIDTH) / 2
            + (SHARED_HALL_WIDTH - STAIR_WIDTH) / 2,
            0.2,
        )
    for floor_index in range(floors_count):
        if layout_type == "home":
            rooms, doors = _home_floor(
                floor_index, width, depth, floor_height
            )
        else:
            rooms, doors = _apartment_floor(
                floor_index,
                width,
                depth,
                floor_height,
                units_per_floor,
                floors_count > 1,
            )
        if floor_index > 0:
            doors = [
                door
                for door in doors
                if door["from_room"] != "outside"
                and door["to_room"] != "outside"
            ]
        floors.append(
            {
                "index": floor_index,
                "elevation_m": round(floor_index * floor_height, 3),
                "rooms": rooms,
                "doors": doors,
                "windows": _add_windows(rooms, doors, width, depth),
            }
        )

    vertical_links = []
    anchor_type = (
        "hall"
        if layout_type == "home"
        else "stairwell"
        if floors_count > 1
        else "living_kitchen"
        if units_per_floor == 1
        else "shared_corridor"
    )
    anchor_unit_id = (
        "home"
        if layout_type == "home"
        else "shared"
        if anchor_type in {"stairwell", "shared_corridor"}
        else "flat-01"
    )
    for floor_index in range(floors_count - 1):
        lower = next(
            room
            for room in floors[floor_index]["rooms"]
            if room["type"] == anchor_type and room["unit_id"] == anchor_unit_id
        )
        upper = next(
            room
            for room in floors[floor_index + 1]["rooms"]
            if room["type"] == anchor_type and room["unit_id"] == anchor_unit_id
        )
        link = {
            "id": f"stairs-{floor_index}-{floor_index + 1}",
            "type": "stairs",
            "from_room": lower["id"],
            "to_room": upper["id"],
            "from_floor": floor_index,
            "to_floor": floor_index + 1,
            "x_m": round(stair_position[0], 3),
            "z_m": round(stair_position[1], 3),
            "floor_y_m": round(floor_index * floor_height, 3),
            "width_m": STAIR_WIDTH,
            "depth_m": STAIR_DEPTH,
        }
        vertical_links.append(link)
    _assert_connected(floors, vertical_links)
    return {
        "id": building_id,
        "layout_type": layout_type,
        "width_m": width,
        "depth_m": depth,
        "floor_count": floors_count,
        "floor_height_m": floor_height,
        "units_per_floor": 1 if layout_type == "home" else units_per_floor,
        "coordinate_system": "local metres; x east, z south, y up; origin at front-left",
        "stairs": vertical_links,
        "floors": floors,
    }


def _layout_from_spec(spec: dict[str, Any]) -> dict[str, Any]:
    return generate_layout(
        building_id=spec.get("id", ""),
        layout_type=spec.get("layout_type", "home"),
        width_m=spec.get("width_m"),
        depth_m=spec.get("depth_m"),
        floors_count=spec.get("floors", 1),
        units_per_floor=spec.get("units_per_floor", 1),
        floor_height_m=spec.get("floor_height_m", 2.8),
    )


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Generate connected, engine-neutral home/apartment floorplans."
    )
    parser.add_argument(
        "--id", default="building-01", help="building ID for single-layout mode"
    )
    parser.add_argument(
        "--type",
        choices=("home", "apartments"),
        default="home",
        dest="layout_type",
    )
    parser.add_argument("--width", type=float, default=10.0, help="building width in metres")
    parser.add_argument("--depth", type=float, default=10.0, help="building depth in metres")
    parser.add_argument("--floors", type=int, default=1, help="number of storeys")
    parser.add_argument("--units-per-floor", type=int, default=1, help="flat count per storey")
    parser.add_argument(
        "--floor-height",
        type=float,
        default=2.8,
        help="floor-to-floor height in metres",
    )
    parser.add_argument(
        "--spec",
        type=Path,
        help="JSON file with a 'buildings' array for batch generation",
    )
    parser.add_argument("--out", type=Path, default=Path("build/floorplans.json"))
    args = parser.parse_args()

    try:
        if args.spec:
            with args.spec.open(encoding="utf-8") as source:
                spec_data = json.load(source)
            specs = spec_data.get("buildings") if isinstance(spec_data, dict) else None
            if not isinstance(specs, list) or not specs:
                raise ValueError("spec JSON must contain a non-empty 'buildings' array")
            if not all(isinstance(spec, dict) for spec in specs):
                raise ValueError("each entry in 'buildings' must be an object")
            layouts = [_layout_from_spec(spec) for spec in specs]
        else:
            layouts = [
                generate_layout(
                    args.id,
                    args.layout_type,
                    args.width,
                    args.depth,
                    args.floors,
                    args.units_per_floor,
                    args.floor_height,
                )
            ]
        ids = [layout["id"] for layout in layouts]
        if len(set(ids)) != len(ids):
            raise ValueError("building IDs in the layout set must be unique")
        document = {"schema": SCHEMA, "buildings": layouts}
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(
            json.dumps(document, indent=2, ensure_ascii=False) + "\n",
            encoding="utf-8",
        )
    except (OSError, json.JSONDecodeError, ValueError) as exc:
        parser.error(str(exc))
    room_count = sum(
        len(floor["rooms"])
        for layout in layouts
        for floor in layout["floors"]
    )
    print(
        f"Wrote {len(layouts)} building layouts ({room_count} rooms) to {args.out}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
