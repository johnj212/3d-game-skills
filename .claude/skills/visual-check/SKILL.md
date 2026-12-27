---
name: visual-check
description: Inspect a 3D game like a picky art director; compare before-and-after frames, review consecutive frames for flicker and motion, criticize weak visuals, fix the worst defects, and repeat.
---

# Visual check

Look at the result. Tests cannot detect fake scale, plastic materials, weak lighting, stretches, seams, float/sink defects, or repeated scenery.

## Capture

Use the project's view or screenshot tooling. Capture:

- Before and after frames for the same seed, view, weather, and quality preset
- Wide and close views
- Day and night or high/low-light variants
- Characters, vehicles, terrain, water, vegetation, architecture, and UI
- Enterable interiors: entrance, representative rooms, stairs, window views, and exterior/interior transitions
- Consecutive frames around the changed object or effect

Keep large captures outside the repository unless the project explicitly tracks visual baselines.

## Review

Mark issues that are visible and persistent: wrong scale, unnatural occlusion, floating or sunk objects, stretched textures, hard seams, popping, shimmer, bad shadowing, stiff animation, repeated structures, lighting leaks, door/window misalignment, or lighting inconsistent with the scene.

Compare with the real-world or intended-art references. Fix the worst confirmed defect, recapture the same view, and repeat. If incremental tweaks fail, rebuild or replace the weak asset or system.

## Motion

Inspect a few consecutive frames at suspected locations. Verify:

- No high-frequency shimmer on standing surfaces
- No unstable shadows or level-of-detail popping
- Character feet remain planted
- Vehicles, doors, and moving parts follow believable trajectories
- Camera motion remains smooth

## Fresh critique

For a large visual change, ask a fresh agent or independent reviewer that has not seen the implementation to identify the ten strongest amateur or fake-looking elements, worst first. Provide exact image names and regions. Verify claims in the images, fix true issues, and do a second full pass.

## Report

State what changed, include the strongest before/after evidence, identify weak areas still visible, and list checks that could not be run. Do not claim real-GPU or real-device results from software rendering.
