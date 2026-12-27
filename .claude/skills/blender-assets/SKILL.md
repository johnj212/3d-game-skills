---
name: blender-assets
description: Optionally create, process, validate, and export original game assets with Blender on Windows or macOS without making Blender a base or runtime dependency.
---

# Optional Blender asset workflow

Use this skill only when the brief or a specific asset task benefits from Blender for procedural modeling, geometry processing, baking, rendering, or export. Blender is not required by the starter kit's tests or by a browser game's runtime.

## Select and document the workflow

1. Read the game brief, asset rebuild workflow, target engine/import constraints, and source-licensing requirements.
2. Decide whether Blender is needed; prefer the smallest existing tool when it can meet the asset requirement.
3. Record the Blender release, supported OS, add-ons, Python modules, command line, and output formats in the fork's setup/brief.
4. Keep Blender-only scripts and dependencies under a clearly named asset-tools area. Never import `bpy` from the game runtime.
5. Use Blender's bundled executable and Python API for scripts that import `bpy`, for example:

   ```sh
   blender --background --python tools/blender/build_asset.py
   ```

   PowerShell:

   ```powershell
   blender --background --python tools\blender\build_asset.py
   ```

6. Pin tested versions and make scripts accept explicit input/output paths and compact parameters. Do not assume system Python can import Blender's binary `bpy` module.

## Asset pipeline requirements

- Keep editable source inputs, generators, and generated game-ready outputs distinct. Rebuild outputs from source; do not hand-edit generated files.
- Use Blender to create original, sculpted and beveled hero assets when it is appropriate; do not ship primitive blockouts as hero architecture, vehicles, characters, or trees. A driving/pedestrian game's representative assets may need vehicle wheel wells/interiors/clearcoat, layered branching foliage, architectural kits, and a detailed enterable hero building. Adapt this list to the actual game brief and camera distance.
- Spend detail where it can be seen: prioritize the first playable area and the default roughly 150 m player bubble before generating large distant batches. Match models and materials to real-world or approved art-direction references.
- Use deterministic seeds where possible. Report randomness and external resources when output cannot be bit-for-bit deterministic.
- Validate exported scale, axis, origin, transforms, normals, material/texture references, triangle count, UVs, and target-engine import.
- Keep geometry, materials, textures, and LODs within the device and hosting budgets in `GAME_BRIEF.md`.
- For browser glTF delivery, evaluate Meshopt or Draco geometry compression and KTX2/BasisU PBR textures. Verify that the selected runtime decoders, target browsers, mipmaps, and material channels work; compare visual quality and measured transfer size.
- Preserve asset licences, attribution, and modifications. Do not use Blender to reproduce protected game assets, brands, or characters.
- Provide small previews or measurable summaries; do not commit large temporary renders or caches unless the project requires them.

## Verification

- Run one small generator example and confirm outputs open/import in the target engine.
- Test the documented invocation on each claimed OS when available. Clearly distinguish a cross-platform script from a workflow actually tested on both OSes.
- Compare generated output against the intended reference, inspect scale and close-up details, and capture before/after views for visual changes.
- Record Blender version, command, output files and sizes, determinism, test results, and any unavailable visual/engine checks.

## Token-efficient workflow

Install Blender only after selecting a task that needs it. Pass compact parameters to scripts; inspect one representative asset and summary statistics before scaling a batch. Keep asset source and Blender logs out of prompts unless a specific failure requires a narrow excerpt.
