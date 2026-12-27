---
name: rebuild-assets
description: Rebuild derived 3D game assets through generators and a reproducible pipeline instead of hand-editing generated terrain, maps, models, textures, or runtime data.
---

# Rebuild assets

Generated runtime assets are outputs, not source files.

## Before changing

Run the relevant generator unchanged and inspect the worktree. Investigate unexpected output differences before applying source changes.

Document source licences and credits for maps, geometry, photos, audio, models, and textures.

## Rebuild

Change the generator or source recipe, rebuild only the affected asset family, and run the project's packer or exporter. Commit source, generator, recipe, and output together only when the project intentionally tracks generated files.

Verify:

- Coordinate-system and unit conversions
- Model orientation
- Ground placement and terrain sampling
- Object rotation and scale
- LOD and collision meshes
- Atlas/texture packing
- Texture sampling limits
- Payload size and per-file deployment limits

## Verification

Run unit tests, playtest affected missions and map areas, run visual checks, and capture performance evidence if output or materials changed.

## Report

List rebuilt asset families, source data, generator outputs, size changes, visual checks, and missing real-world reference material.
