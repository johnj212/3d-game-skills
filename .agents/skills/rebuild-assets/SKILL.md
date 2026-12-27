---
name: rebuild-assets
description: Acquire and rebuild source map data, terrain, roads, buildings, models, textures, and runtime assets through reproducible, cross-platform generators instead of hand-editing generated output.
---

# Build and rebuild assets

Generated runtime assets are outputs, not source files. Treat the asset workflow as a pipeline:

1. Choose a map/data source and confirm its licence, attribution, permitted use, and update policy.
2. Fetch a small, bounded area and retain the original source or a reproducible source reference.
3. Convert geographic coordinates to the game's documented local coordinate system and units.
4. Generate terrain, roads, building footprints/masses, and other world assets.
5. Add project-specific materials, architectural detail, collision, LODs, and gameplay markers.
6. Validate the generated world in-engine, then pack/export the runtime assets.

The included `tools/build_osm_assets.py` is a dependency-free Python starter for turning OpenStreetMap road and building way geometry into OBJ blockout meshes. It is useful for a first map pass, not a complete production asset pipeline: it does not generate terrain, finished architecture, interior geometry, collision, or LODs.

`tools/generate_floorplans.py` creates rectangular home or multi-flat floorplan JSON with room bounds, door/window opening metadata, stairs, and a connected traversal graph. It does not create engine meshes or make a building enterable by itself. Follow the `interior-layouts` skill to integrate plans into the selected game engine.

## Cross-platform starter

The included OSM builder uses Python's standard library and `pathlib`; it does not require Bash, Blender, Node, or platform-specific path syntax. Install Python 3.10 or newer.

macOS:

```sh
python3 tools/build_osm_assets.py --bbox SOUTH,WEST,NORTH,EAST --out build/map
```

Windows PowerShell:

```powershell
py -3 tools\build_osm_assets.py --bbox SOUTH,WEST,NORTH,EAST --out build\map
```

Example (replace the coordinates with the selected game area):

```text
--bbox 46.85,9.85,46.89,9.90
```

The builder requests OpenStreetMap ways from the public Overpass API and writes `roads.obj`, `buildings.obj`, `map.mtl`, and an attribution file to the chosen output directory. Keep the area small and run it sparingly; public Overpass instances have usage limits. The OBJ blockout is flat unless the project subsequently conforms roads and buildings to its terrain.

To build from an existing Overpass JSON export without network access:

macOS:

```sh
python3 tools/build_osm_assets.py --input path/to/osm.json --bbox SOUTH,WEST,NORTH,EAST --out build/map
```

Windows PowerShell:

```powershell
py -3 tools\build_osm_assets.py --input path\to\osm.json --bbox SOUTH,WEST,NORTH,EAST --out build\map
```

Run the cross-platform smoke/unit tests with:

```sh
python3 tools/check_starter.py
```

On Windows use `py -3 tools\check_starter.py`.

## Before changing

Run the relevant generator unchanged and inspect the worktree. Investigate unexpected output differences before applying source changes.

Record source, licence, attribution text, date/release, region, and any modifications for map data, elevation, imagery, geometry, photos, audio, models, and textures. OpenStreetMap data is © OpenStreetMap contributors and licensed under ODbL; provide attribution and review ODbL obligations for a derivative database. Other map/elevation providers have different terms. Never assume that a freely accessible source is public domain or cleared for commercial use.

## Rebuild

Change the generator or source recipe, rebuild only the affected asset family, and run the project's packer or exporter. Commit source, generator, recipe, and output together only when the project intentionally tracks generated files.

Verify:

- Geographic bounds, projection, local origin, axis orientation, and metres/feet conversion
- Building footprints, multipart geometry, units, and floor/height fallbacks
- Road widths, intersections, bridges, tunnels, and terrain conformity
- DEM resolution, vertical datum, no-data cells, and terrain seams
- Model orientation
- Ground placement and terrain sampling
- Object rotation and scale
- LOD and collision meshes
- Atlas/texture packing
- Texture sampling limits
- Payload size and per-file deployment limits

## Windows and macOS compatibility

- Prefer Python scripts using `pathlib` and standard-library interfaces for shared pipeline steps. Avoid assuming `/`, Bash, GNU utilities, or executable file permissions.
- Document both `python3 ...` (macOS) and `py -3 ...` (Windows) invocations when presenting setup/build commands.
- If a project requires Blender, GDAL, or another native tool, detect or configure its executable explicitly and document supported versions for both operating systems. Do not hard-code installation paths.
- Use argument arrays when launching subprocesses; do not construct shell command strings from paths or user input.
- Keep generated output, caches, and downloads outside tracked source directories unless deliberately committed.
- Test quoting and paths containing spaces. Treat missing tools, failed downloads, HTTP errors, and generator failures as errors, not successful empty output.

## Verification

Run unit tests, playtest affected missions and map areas, run visual checks, and capture performance evidence if output or materials changed.

## Report

List rebuilt asset families, source data/licences, generator outputs, size changes, platform commands tested, visual checks, known limitations, and missing real-world reference material.
