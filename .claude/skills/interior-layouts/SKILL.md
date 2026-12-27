---
name: interior-layouts
description: Plan and implement enterable homes, flats, and apartment buildings with connected room layouts, doors, windows, stairs, streaming, collision, lighting, and reusable procedural layout scripts.
---

# Enterable buildings and interior layouts

Use this skill when a player can enter homes, flats, shops, garages, or other buildings, or when generating floor plans and interior blockouts.

## Plan before building

1. Read `GAME_BRIEF.md`, the asset source data, and the chosen engine's world/streaming/collision conventions.
2. Decide which buildings are enterable. Do not make every mapped building an interior by default: use a deliberate mix of enterable hero buildings, repeatable modular interiors, and non-enterable exterior-only buildings.
3. Record each selected building's footprint, floor count, floor-to-floor height, entrance side, layout type, and expected use. Check dimensions against the exterior; do not guess scale from a screenshot.
4. Use `tools/generate_floorplans.py` to create deterministic, engine-neutral room/door/window/stair layout JSON. For many buildings, make a JSON `buildings` spec and generate them together.
5. Use `tools/export_floorplan_obj.py` to export a selected layout as a 3D OBJ blockout with floors, walls, and actual door/window openings.
6. Inspect the generated plans and mesh before engine integration. These scripts create a rough architectural blockout, not a complete or playable game interior.

Example batch spec:

```json
{
  "buildings": [
    {"id": "home-01", "layout_type": "home", "width_m": 10, "depth_m": 11, "floors": 2},
    {"id": "block-01", "layout_type": "apartments", "width_m": 18, "depth_m": 18, "floors": 5, "units_per_floor": 4}
  ]
}
```

Run it with `python3 tools/generate_floorplans.py --spec build/buildings.json --out build/floorplans.json` on macOS, or `py -3 tools\generate_floorplans.py --spec build\buildings.json --out build\floorplans.json` in Windows PowerShell.

## Layout and traversal requirements

- Every enterable building needs a plausible entrance from the exterior, a connected walkable route through the intended rooms, and a usable route back out.
- Every room should have a stable ID, floor, local bounds, semantic type, and explicit doorway connections. The room/door graph must be connected from the entrance.
- Door locations must lie on the shared boundary of their connected rooms. Preserve realistic door width/height, wall thickness, head clearance, and space to open or slide doors.
- Multi-storey buildings need stair/elevator connectors between floors, aligned floor openings, headroom, collision, and a reachable exit. Never put a stair connector in metadata without implementing its geometry and traversal in-game.
- Windows and exterior doors must agree with the facade. Prevent sealed rooms, doors opening into walls, stairs through ceilings, and rooms smaller than a person can use.
- Separate shared apartment circulation (lobby, hall, stairwell) from private flat interiors. Preserve unit privacy and prevent unintended entry to neighboring units.
- Place furniture, props, lights, sound, and interactables only after the walkable plan is verified. Leave required paths clear and use collision that matches visible geometry.

## Engine integration

Import the OBJ and JSON into the chosen engine. Add door leaves and interaction, walkable stairs and floor openings, collision, navigation, lighting, ceilings as appropriate, and interaction volumes. Use stable room/building IDs for streaming and save state. Open the door or transition only after the entrance interaction; load/unload interiors without resetting the outdoor world or mission state.

For large worlds, prefer a small number of reusable interior kits and material/mesh instances over a unique high-detail interior for every footprint. Use exterior occlusion, interior culling, LODs, and asynchronous streaming as the selected engine supports them.

## Verification

- Unit-test layout bounds, door adjacency, room-graph reachability, stair connections, deterministic seeds/specs, and invalid dimensions.
- Import a sample home and a multi-unit apartment into the game. Walk every path from exterior entrance to each intended room and back.
- Test doors, wall/floor/ceiling collision, stairs in both directions, camera clearance, load/unload, save/load, and mission interactions.
- Render plan views and in-game interiors with ceilings hidden and visible. Inspect door openings, lighting leaks, z-fighting, floor gaps, repeated layouts, and exterior/interior alignment.
- Test frame time and memory during enter/exit and streaming. Do not infer interior performance from the floorplan JSON size.

## Token-efficient workflow

Pass the generator only compact building specs (ID, dimensions, floors, layout type). Let it write the generated JSON to an ignored build directory. Inspect a concise summary or selected floor plan, not full map extracts or every generated file. Load only this skill and the relevant engine integration files for a specific interior task.

## Report

Report selected buildings, generated layout counts, connected-route/import results, tested entry/exit paths, performance observations, asset/licence notes, and any devices or engine behavior not verified.
