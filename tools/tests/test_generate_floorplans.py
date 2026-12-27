import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from tools.export_floorplan_obj import export_building, main as export_main
from tools.generate_floorplans import generate_layout, main


class FloorplanGeneratorTests(unittest.TestCase):
    def test_multistorey_home_has_connected_stairs_and_exterior_entry(self):
        layout = generate_layout("home-a", "home", 10, 11, floors_count=2)
        self.assertEqual(len(layout["stairs"]), 1)
        link = layout["stairs"][0]
        self.assertEqual(link["from_floor"], 0)
        self.assertEqual(link["to_floor"], 1)
        self.assertEqual(link["from_room"], "f0-hall")
        self.assertEqual(link["to_room"], "f1-hall")
        self.assertTrue(
            any(
                door["kind"] == "exterior" and door["from_room"] == "outside"
                for door in layout["floors"][0]["doors"]
            )
        )
        self.assertFalse(
            any(
                door["kind"] == "exterior"
                for door in layout["floors"][1]["doors"]
            )
        )
        self.assertGreater(len(layout["floors"][0]["windows"]), 0)

    def test_apartment_floorplan_has_separate_flats_and_shared_stairwell(self):
        layout = generate_layout(
            "block-a",
            "apartments",
            18,
            18,
            floors_count=3,
            units_per_floor=4,
        )
        floor = layout["floors"][0]
        unit_ids = {room["unit_id"] for room in floor["rooms"] if room["unit_id"] != "shared"}
        self.assertEqual(len(unit_ids), 4)
        self.assertTrue(any(room["type"] == "stairwell" for room in floor["rooms"]))
        self.assertEqual(layout["stairs"][0]["from_room"], "f0-stairwell")
        self.assertEqual(layout["stairs"][0]["to_room"], "f1-stairwell")
        self.assertEqual(len(layout["stairs"]), 2)
        self.assertEqual(
            sum(door["kind"] == "exterior" for door in floor["doors"]),
            1,
        )
        self.assertEqual(layout["stairs"][1]["from_floor"], 1)
        with tempfile.TemporaryDirectory() as temp_dir:
            vertices, faces = export_building(
                layout, Path(temp_dir) / "apartments.obj"
            )
            self.assertGreater(vertices, 0)
            self.assertGreater(faces, 0)

    def test_single_flat_entry_does_not_overlap_a_window(self):
        layout = generate_layout("flat-a", "apartments", 10, 10)
        door = next(
            door for door in layout["floors"][0]["doors"]
            if door["kind"] == "exterior"
        )
        self.assertFalse(
            any(
                window["wall_axis"] == door["wall_axis"]
                and window["center_m"] == door["center_m"]
                for window in layout["floors"][0]["windows"]
            )
        )

    def test_obj_export_contains_floors_and_cuts_exterior_doorway(self):
        layout = generate_layout("home-a", "home", 10, 10)
        with tempfile.TemporaryDirectory() as temp_dir:
            output = Path(temp_dir) / "interior blockout.obj"
            vertices, faces = export_building(layout, output)
            self.assertGreater(vertices, 0)
            self.assertGreater(faces, 0)
            self.assertTrue((Path(temp_dir) / "interior.mtl").exists())
            obj_lines = output.read_text(encoding="utf-8").splitlines()
            points = [None]
            for line in obj_lines:
                if line.startswith("v "):
                    points.append(tuple(float(value) for value in line.split()[1:]))
            current_material = ""
            entry = next(
                door
                for door in layout["floors"][0]["doors"]
                if door["kind"] == "exterior"
            )
            center_x = entry["center_m"][0]
            half_width = entry["width_m"] / 2
            for line in obj_lines:
                if line.startswith("usemtl "):
                    current_material = line.split()[1]
                elif line.startswith("f ") and current_material == "wall":
                    face_points = [
                        points[int(index.split("/")[0])]
                        for index in line.split()[1:]
                    ]
                    xs = [point[0] for point in face_points]
                    ys = [point[1] for point in face_points]
                    zs = [point[2] for point in face_points]
                    covers_door = (
                        max(xs) > center_x - half_width + 0.01
                        and min(xs) < center_x + half_width - 0.01
                        and min(ys) < entry["height_m"] - 0.01
                        and abs(min(zs)) < 0.01
                        and abs(max(zs)) < 0.01
                    )
                    self.assertFalse(covers_door)

    def test_generator_and_obj_exporter_work_end_to_end(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            floorplans = root / "plans with spaces.json"
            obj_path = root / "mesh with spaces" / "interior.obj"
            with patch(
                "sys.argv",
                [
                    "generate_floorplans.py",
                    "--id",
                    "flat-01",
                    "--type",
                    "apartments",
                    "--width",
                    "10",
                    "--depth",
                    "10",
                    "--out",
                    str(floorplans),
                ],
            ):
                self.assertEqual(main(), 0)
            with patch(
                "sys.argv",
                [
                    "export_floorplan_obj.py",
                    "--input",
                    str(floorplans),
                    "--building",
                    "flat-01",
                    "--out",
                    str(obj_path),
                ],
            ):
                self.assertEqual(export_main(), 0)
            self.assertTrue(obj_path.exists())
            self.assertTrue(obj_path.with_name("interior.mtl").exists())

    def test_layout_is_deterministic_and_rejects_impossible_room_sizes(self):
        first = generate_layout("flat-a", "apartments", 14, 14, floors_count=2, units_per_floor=2)
        second = generate_layout("flat-a", "apartments", 14, 14, floors_count=2, units_per_floor=2)
        self.assertEqual(first, second)
        with self.assertRaisesRegex(ValueError, "depth is too small"):
            generate_layout("small", "apartments", 12, 8, floors_count=3, units_per_floor=4)
        with self.assertRaisesRegex(ValueError, "floor height"):
            generate_layout("low", "home", 10, 10, floor_height_m=2.0)

    def test_batch_cli_writes_json_to_a_path_with_spaces(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            spec = root / "building specs.json"
            output = root / "floor plans" / "generated.json"
            spec.write_text(
                json.dumps(
                    {
                        "buildings": [
                            {
                                "id": "starter-home",
                                "layout_type": "home",
                                "width_m": 10,
                                "depth_m": 10,
                                "floors": 1,
                            }
                        ]
                    }
                ),
                encoding="utf-8",
            )
            with patch(
                "sys.argv",
                [
                    "generate_floorplans.py",
                    "--spec",
                    str(spec),
                    "--out",
                    str(output),
                ],
            ):
                self.assertEqual(main(), 0)
            result = json.loads(output.read_text(encoding="utf-8"))
            self.assertEqual(result["schema"], "3d-game-skills/floorplans-v1")
            self.assertEqual(result["buildings"][0]["id"], "starter-home")


if __name__ == "__main__":
    unittest.main()
