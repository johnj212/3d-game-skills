import argparse
import json
import tempfile
import unittest
from pathlib import Path

from tools.build_osm_assets import (
    add_building,
    building_height,
    build_assets,
    load_elements,
    parse_bbox,
    project,
)


class OSMAssetBuilderTests(unittest.TestCase):
    def test_bbox_requires_ordered_coordinates(self):
        self.assertEqual(parse_bbox("1,2,3,4"), (1.0, 2.0, 3.0, 4.0))
        with self.assertRaises(argparse.ArgumentTypeError):
            parse_bbox("3,2,1,4")

    def test_projection_uses_local_east_and_south_axes(self):
        self.assertEqual(project(8.0, 47.0, 8.0, 47.0), (0.0, 0.0))
        east, south = project(8.001, 46.999, 8.0, 47.0)
        self.assertGreater(east, 0)
        self.assertGreater(south, 0)

    def test_building_height_uses_explicit_value_then_floor_count(self):
        self.assertEqual(building_height({"height": "12.5 m"}), 12.5)
        self.assertEqual(building_height({"building:levels": "4"}), 12.0)
        self.assertEqual(building_height({}), 8.0)

    def test_builds_obj_blockouts_and_attribution_from_fixture(self):
        bbox = (46.0, 7.0, 46.01, 7.01)
        elements = [
            {
                "type": "way",
                "tags": {"building": "apartments", "building:levels": "5"},
                "geometry": [
                    {"lat": 46.004, "lon": 7.004},
                    {"lat": 46.004, "lon": 7.005},
                    {"lat": 46.005, "lon": 7.005},
                    {"lat": 46.005, "lon": 7.004},
                    {"lat": 46.004, "lon": 7.004},
                ],
            },
            {
                "type": "way",
                "tags": {"highway": "residential"},
                "geometry": [
                    {"lat": 46.003, "lon": 7.002},
                    {"lat": 46.003, "lon": 7.008},
                ],
            },
        ]
        with tempfile.TemporaryDirectory() as temp_dir:
            output_dir = Path(temp_dir) / "map assets"
            self.assertEqual(build_assets(elements, bbox, output_dir), (1, 1))
            building_obj = (output_dir / "buildings.obj").read_text()
            road_obj = (output_dir / "roads.obj").read_text()
            self.assertIn("usemtl building", building_obj)
            self.assertIn("f ", building_obj)
            self.assertIn("usemtl road", road_obj)
            self.assertIn("newmtl road", (output_dir / "map.mtl").read_text())
            self.assertIn(
                "OpenStreetMap contributors",
                (output_dir / "attribution.txt").read_text(),
            )

    def test_loads_existing_overpass_json(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            source = Path(temp_dir) / "extract.json"
            source.write_text(json.dumps({"elements": [{"type": "way"}]}))
            self.assertEqual(load_elements(source), [{"type": "way"}])


if __name__ == "__main__":
    unittest.main()
