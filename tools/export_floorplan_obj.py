#!/usr/bin/env python3
"""Export floorplan JSON as a simple OBJ mesh with door/window openings."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any


class ObjMesh:
    def __init__(self) -> None:
        self.vertices: list[tuple[float, float, float]] = []
        self.faces: list[tuple[str, tuple[int, ...]]] = []

    def face(
        self, points: list[tuple[float, float, float]], material: str
    ) -> None:
        indices = []
        for point in points:
            self.vertices.append(point)
            indices.append(len(self.vertices))
        face = tuple(indices)
        self.faces.append((material, face))
        if material == "wall":
            self.faces.append((material, tuple(reversed(face))))

    def write(self, path: Path) -> None:
        material_path = path.with_name("interior.mtl")
        with path.open("w", encoding="utf-8", newline="\n") as output:
            output.write(
                f"mtllib {material_path.name}\no interior_blockout\n"
            )
            for x, y, z in self.vertices:
                output.write(f"v {x:.3f} {y:.3f} {z:.3f}\n")
            current_material = None
            for material, face in self.faces:
                if material != current_material:
                    output.write(f"usemtl {material}\n")
                    current_material = material
                output.write("f " + " ".join(map(str, face)) + "\n")
        material_path.write_text(
            "newmtl wall\nKd 0.68 0.65 0.59\nillum 1\n\n"
            "newmtl floor\nKd 0.38 0.36 0.32\nillum 1\n",
            encoding="utf-8",
            newline="\n",
        )


def _wall_key(
    floor_index: int, wall_axis: str, center: list[float]
) -> tuple[int, str, float]:
    if wall_axis == "x":
        fixed, _along = center[1], center[0]
    elif wall_axis == "z":
        fixed, _along = center[0], center[1]
    else:
        raise ValueError(f"unsupported wall axis: {wall_axis}")
    return floor_index, wall_axis, round(fixed, 3)


def _wall_segments(
    layout: dict[str, Any],
) -> tuple[
    dict[tuple[int, str, float], list[tuple[float, float]]],
    dict[tuple[int, str, float], list[dict[str, float]]],
]:
    segments: dict[tuple[int, str, float], list[tuple[float, float]]] = {}
    openings: dict[tuple[int, str, float], list[dict[str, float]]] = {}
    floor_height = float(layout["floor_height_m"])
    for floor in layout["floors"]:
        floor_index = floor["index"]
        for room in floor["rooms"]:
            x, z = float(room["x_m"]), float(room["z_m"])
            width, depth = float(room["width_m"]), float(room["depth_m"])
            boundaries = (
                ("x", z, x, x + width),
                ("x", z + depth, x, x + width),
                ("z", x, z, z + depth),
                ("z", x + width, z, z + depth),
            )
            for axis, fixed, start, end in boundaries:
                key = (
                    floor_index,
                    axis,
                    round(fixed, 3),
                )
                segments.setdefault(key, []).append((start, end))
        for door in floor["doors"]:
            center = door["center_m"]
            key = _wall_key(floor_index, door["wall_axis"], center)
            along = center[0] if door["wall_axis"] == "x" else center[1]
            width = float(door["width_m"])
            height = float(door["height_m"])
            if height > floor_height:
                raise ValueError(f"door {door['id']} exceeds the floor height")
            openings.setdefault(key, []).append(
                {
                    "start": along - width / 2,
                    "end": along + width / 2,
                    "bottom": 0.0,
                    "top": height,
                    "id": door["id"],
                }
            )
        for window in floor["windows"]:
            center = window["center_m"]
            key = _wall_key(floor_index, window["wall_axis"], center)
            along = center[0] if window["wall_axis"] == "x" else center[1]
            width = float(window["width_m"])
            bottom = float(window["floor_y_m"]) + float(window["sill_m"])
            top = bottom + float(window["height_m"])
            if top > float(window["floor_y_m"]) + floor_height:
                raise ValueError(f"window {window['id']} exceeds the floor height")
            openings.setdefault(key, []).append(
                {
                    "start": along - width / 2,
                    "end": along + width / 2,
                    "bottom": float(window["sill_m"]),
                    "top": float(window["sill_m"]) + float(window["height_m"]),
                    "id": window["id"],
                }
            )
    return segments, openings


def _merged_intervals(
    intervals: list[tuple[float, float]],
) -> list[tuple[float, float]]:
    merged: list[list[float]] = []
    for start, end in sorted(intervals):
        if end <= start:
            raise ValueError("wall segment has non-positive length")
        if merged and start <= merged[-1][1] + 0.002:
            merged[-1][1] = max(merged[-1][1], end)
        else:
            merged.append([start, end])
    return [(start, end) for start, end in merged]


def export_building(layout: dict[str, Any], output_path: Path) -> tuple[int, int]:
    floor_height = float(layout["floor_height_m"])
    mesh = ObjMesh()

    for floor in layout["floors"]:
        y = float(floor["elevation_m"])
        for room in floor["rooms"]:
            x, z = float(room["x_m"]), float(room["z_m"])
            room_width, room_depth = float(room["width_m"]), float(room["depth_m"])
            mesh.face(
                [
                    (x, y, z),
                    (x, y, z + room_depth),
                    (x + room_width, y, z + room_depth),
                    (x + room_width, y, z),
                ],
                "floor",
            )

    segments, openings = _wall_segments(layout)
    for key, intervals in segments.items():
        floor_index, axis, fixed = key
        floor_y = floor_index * floor_height
        wall_openings = openings.get(key, [])
        for opening in wall_openings:
            if not any(
                opening["start"] >= wall_start - 0.002
                and opening["end"] <= wall_end + 0.002
                for wall_start, wall_end in _merged_intervals(intervals)
            ):
                raise ValueError(
                    f"opening {opening['id']} does not fit its wall"
                )
        for wall_start, wall_end in _merged_intervals(intervals):
            wall_openings = [
                opening
                for opening in openings.get(key, [])
                if opening["start"] >= wall_start - 0.002
                and opening["end"] <= wall_end + 0.002
            ]
            along_points = {wall_start, wall_end}
            vertical_points = {0.0, floor_height}
            for opening in wall_openings:
                along_points.update((opening["start"], opening["end"]))
                vertical_points.update((opening["bottom"], opening["top"]))
            along_values = sorted(along_points)
            vertical_values = sorted(vertical_points)
            for along_start, along_end in zip(along_values, along_values[1:]):
                for y_start, y_end in zip(vertical_values, vertical_values[1:]):
                    along_mid = (along_start + along_end) / 2
                    y_mid = (y_start + y_end) / 2
                    is_opening = any(
                        opening["start"] < along_mid < opening["end"]
                        and opening["bottom"] < y_mid < opening["top"]
                        for opening in wall_openings
                    )
                    if is_opening:
                        continue
                    y0, y1 = floor_y + y_start, floor_y + y_end
                    if axis == "x":
                        points = [
                            (along_start, y0, fixed),
                            (along_end, y0, fixed),
                            (along_end, y1, fixed),
                            (along_start, y1, fixed),
                        ]
                    else:
                        points = [
                            (fixed, y0, along_start),
                            (fixed, y0, along_end),
                            (fixed, y1, along_end),
                            (fixed, y1, along_start),
                        ]
                    mesh.face(points, "wall")

    if not mesh.faces:
        raise ValueError("floorplan contains no geometry to export")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    mesh.write(output_path)
    return len(mesh.vertices), len(mesh.faces)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Export one generated floorplan as an OBJ interior blockout."
    )
    parser.add_argument("--input", type=Path, required=True, help="floorplan JSON")
    parser.add_argument(
        "--building",
        help="building ID (required when the JSON contains more than one)",
    )
    parser.add_argument("--out", type=Path, default=Path("build/interior.obj"))
    args = parser.parse_args()
    try:
        with args.input.open(encoding="utf-8") as source:
            document = json.load(source)
        if not isinstance(document, dict):
            raise ValueError("floorplan JSON must contain an object")
        if document.get("schema") != "3d-game-skills/floorplans-v1":
            raise ValueError("input does not use the supported floorplan schema")
        buildings = document.get("buildings")
        if not isinstance(buildings, list) or not buildings:
            raise ValueError("floorplan JSON has no buildings")
        if not all(isinstance(item, dict) for item in buildings):
            raise ValueError("each building layout must be an object")
        if args.building:
            matches = [item for item in buildings if item.get("id") == args.building]
            if len(matches) != 1:
                raise ValueError(f"expected one building with id {args.building!r}")
            layout = matches[0]
        elif len(buildings) == 1:
            layout = buildings[0]
        else:
            raise ValueError("--building is required when the JSON contains multiple buildings")
        vertex_count, face_count = export_building(layout, args.out)
    except (OSError, json.JSONDecodeError, KeyError, TypeError, ValueError) as exc:
        parser.error(str(exc))
    print(
        f"Exported {layout['id']} as {args.out}: "
        f"{vertex_count} vertices, {face_count} faces"
    )
    print(
        "The OBJ has floors and walls with openings; add doors, stairs, "
        "collision, and interaction in-engine."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
