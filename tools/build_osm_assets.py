#!/usr/bin/env python3
"""Create simple OBJ road and building blockouts from an Overpass JSON extract."""

from __future__ import annotations

import argparse
import json
import math
import re
import sys
from datetime import date
from pathlib import Path
from urllib.error import URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

OVERPASS_URL = "https://overpass-api.de/api/interpreter"
METERS_PER_DEGREE_LAT = 111_132.0
METERS_PER_DEGREE_LON = 111_320.0
DEFAULT_USER_AGENT = (
    "3DGameSkills-OSMAssetBuilder/1.0 "
    "(https://github.com/johnj212/3d-game-skills)"
)
ROAD_WIDTHS = {
    "motorway": 12.0,
    "trunk": 10.0,
    "primary": 9.0,
    "secondary": 7.5,
    "tertiary": 6.5,
    "residential": 5.5,
    "unclassified": 5.0,
    "service": 3.5,
    "living_street": 4.0,
    "pedestrian": 3.0,
    "footway": 1.8,
    "path": 1.5,
    "cycleway": 2.2,
    "steps": 1.5,
}


def parse_bbox(value: str) -> tuple[float, float, float, float]:
    try:
        south, west, north, east = (float(part) for part in value.split(","))
    except ValueError as exc:
        raise argparse.ArgumentTypeError(
            "bbox must be SOUTH,WEST,NORTH,EAST"
        ) from exc
    if not all(math.isfinite(v) for v in (south, west, north, east)):
        raise argparse.ArgumentTypeError("bbox values must be finite numbers")
    if not (-90 <= south < north <= 90 and -180 <= west < east <= 180):
        raise argparse.ArgumentTypeError(
            "bbox coordinates must be valid and ordered south,west,north,east"
        )
    return south, west, north, east


def project(
    lon: float, lat: float, origin_lon: float, origin_lat: float
) -> tuple[float, float]:
    """Project lon/lat into a local x/east, z/south plane in metres."""
    x = (lon - origin_lon) * METERS_PER_DEGREE_LON * math.cos(
        math.radians(origin_lat)
    )
    z = (origin_lat - lat) * METERS_PER_DEGREE_LAT
    return x, z


def number(value: str | None) -> float | None:
    if value is None:
        return None
    match = re.match(r"^\s*(-?\d+(?:\.\d+)?)", value)
    if not match:
        return None
    result = float(match.group(1))
    return result if math.isfinite(result) and result > 0 else None


def building_height(tags: dict[str, str]) -> float:
    explicit = number(tags.get("height"))
    if explicit is not None:
        return explicit
    levels = number(tags.get("building:levels"))
    return (levels * 3.0) if levels is not None else 8.0


class ObjMesh:
    def __init__(self, name: str, material: str) -> None:
        self.name = name
        self.material = material
        self.vertices: list[tuple[float, float, float]] = []
        self.faces: list[tuple[int, ...]] = []

    def vertex(self, x: float, y: float, z: float) -> int:
        self.vertices.append((x, y, z))
        return len(self.vertices)

    def write(self, path: Path) -> None:
        with path.open("w", encoding="utf-8", newline="\n") as output:
            output.write(f"mtllib map.mtl\no {self.name}\nusemtl {self.material}\n")
            for x, y, z in self.vertices:
                output.write(f"v {x:.3f} {y:.3f} {z:.3f}\n")
            for face in self.faces:
                output.write("f " + " ".join(map(str, face)) + "\n")


def way_is_in_bounds(
    geometry: list[dict[str, float]],
    bbox: tuple[float, float, float, float],
) -> bool:
    south, west, north, east = bbox
    return any(
        west <= point["lon"] <= east and south <= point["lat"] <= north
        for point in geometry
    )


def add_building(
    mesh: ObjMesh,
    geometry: list[dict[str, float]],
    height: float,
    origin_lon: float,
    origin_lat: float,
) -> None:
    coords = [
        project(point["lon"], point["lat"], origin_lon, origin_lat)
        for point in geometry
    ]
    if len(coords) > 1 and coords[0] == coords[-1]:
        coords.pop()
    if len(coords) < 3:
        return

    bottom = [mesh.vertex(x, 0.0, z) for x, z in coords]
    top = [mesh.vertex(x, height, z) for x, z in coords]
    for index in range(len(coords)):
        following = (index + 1) % len(coords)
        mesh.faces.append(
            (bottom[index], bottom[following], top[following], top[index])
        )
    mesh.faces.append(tuple(top))


def add_road(
    mesh: ObjMesh,
    geometry: list[dict[str, float]],
    width: float,
    origin_lon: float,
    origin_lat: float,
) -> None:
    coords = [
        project(point["lon"], point["lat"], origin_lon, origin_lat)
        for point in geometry
    ]
    half_width = width / 2.0
    for start, end in zip(coords, coords[1:]):
        dx, dz = end[0] - start[0], end[1] - start[1]
        length = math.hypot(dx, dz)
        if length < 0.01:
            continue
        px, pz = -dz / length * half_width, dx / length * half_width
        corners = (
            (start[0] + px, start[1] + pz),
            (start[0] - px, start[1] - pz),
            (end[0] - px, end[1] - pz),
            (end[0] + px, end[1] + pz),
        )
        face = tuple(mesh.vertex(x, 0.02, z) for x, z in corners)
        mesh.faces.append(face)


def fetch_elements(
    bbox: tuple[float, float, float, float], user_agent: str
) -> list[dict]:
    south, west, north, east = bbox
    query = (
        "[out:json][timeout:60];"
        f"(way[building]({south},{west},{north},{east});"
        f"way[highway]({south},{west},{north},{east}););"
        "out geom;"
    )
    request = Request(
        OVERPASS_URL,
        data=urlencode({"data": query}).encode("ascii"),
        headers={
            "Content-Type": "application/x-www-form-urlencoded",
            "User-Agent": user_agent,
        },
        method="POST",
    )
    with urlopen(request, timeout=90) as response:
        data = json.loads(response.read().decode("utf-8"))
    elements = data.get("elements")
    if not isinstance(elements, list):
        raise ValueError("Overpass response has no elements array")
    return elements


def load_elements(path: Path) -> list[dict]:
    with path.open(encoding="utf-8") as source:
        data = json.load(source)
    elements = data.get("elements") if isinstance(data, dict) else None
    if not isinstance(elements, list):
        raise ValueError("input JSON must contain an Overpass 'elements' array")
    return elements


def build_assets(
    elements: list[dict],
    bbox: tuple[float, float, float, float],
    output_dir: Path,
) -> tuple[int, int]:
    south, west, north, east = bbox
    origin_lon, origin_lat = (west + east) / 2.0, (south + north) / 2.0
    buildings = ObjMesh("buildings", "building")
    roads = ObjMesh("roads", "road")
    building_count = road_count = 0

    for element in elements:
        if element.get("type") != "way":
            continue
        tags = element.get("tags") or {}
        geometry = element.get("geometry") or []
        if len(geometry) < 2 or not way_is_in_bounds(geometry, bbox):
            continue
        if tags.get("building") and len(geometry) >= 3:
            before = len(buildings.faces)
            add_building(
                buildings,
                geometry,
                building_height(tags),
                origin_lon,
                origin_lat,
            )
            if len(buildings.faces) > before:
                building_count += 1
        highway = tags.get("highway")
        if highway:
            before = len(roads.faces)
            add_road(
                roads,
                geometry,
                ROAD_WIDTHS.get(highway, 4.0),
                origin_lon,
                origin_lat,
            )
            if len(roads.faces) > before:
                road_count += 1

    if not building_count and not road_count:
        raise ValueError("no usable building or highway ways found in the input")

    output_dir.mkdir(parents=True, exist_ok=True)
    buildings.write(output_dir / "buildings.obj")
    roads.write(output_dir / "roads.obj")
    (output_dir / "map.mtl").write_text(
        "newmtl road\nKd 0.16 0.18 0.20\nillum 1\n\n"
        "newmtl building\nKd 0.68 0.62 0.52\nillum 1\n",
        encoding="utf-8",
        newline="\n",
    )
    (output_dir / "attribution.txt").write_text(
        "Map geometry © OpenStreetMap contributors, "
        f"retrieved {date.today().isoformat()}.\n"
        "OpenStreetMap data is available under the Open Database Licence "
        "(ODbL): https://www.openstreetmap.org/copyright\n"
        "This output is a simplified derivative of the source map data. "
        "Review ODbL attribution and share-alike requirements before "
        "redistribution.\n",
        encoding="utf-8",
        newline="\n",
    )
    return building_count, road_count


def main() -> int:
    parser = argparse.ArgumentParser(
        description=(
            "Build flat OBJ blockout meshes for OSM building and highway ways. "
            "Provide --input for an existing Overpass JSON file, or omit it "
            "to query Overpass."
        )
    )
    parser.add_argument(
        "--bbox",
        required=True,
        type=parse_bbox,
        metavar="S,W,N,E",
        help="geographic bounds in decimal degrees: south,west,north,east",
    )
    parser.add_argument(
        "--out",
        type=Path,
        default=Path("build/map"),
        help="output directory (default: build/map)",
    )
    parser.add_argument(
        "--input",
        type=Path,
        help="read an existing Overpass JSON extract instead of downloading",
    )
    parser.add_argument(
        "--user-agent",
        default=DEFAULT_USER_AGENT,
        help="identifying User-Agent sent to Overpass when downloading",
    )
    args = parser.parse_args()

    try:
        elements = (
            load_elements(args.input)
            if args.input
            else fetch_elements(args.bbox, args.user_agent)
        )
        building_count, road_count = build_assets(
            elements, args.bbox, args.out
        )
    except (OSError, ValueError, URLError) as exc:
        parser.error(str(exc))
    print(
        f"Built {building_count} building footprints and {road_count} road ways "
        f"in {args.out}"
    )
    print("These are blockout meshes; conform them to terrain and add detail.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
