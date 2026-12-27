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

## Visual-first phase gate

Read the visual scope and acceptance targets in `GAME_BRIEF.md` before reviewing. Do not approve map expansion based on a successful build or a distant screenshot alone.

- For the first showcase, inspect the spawn-area hero assets at close range and in context. Temporary graybox primitives are not acceptable as finished hero architecture, vehicles, characters, or trees.
- Include the real-location or art-direction references that informed the scene. Check material response, silhouette, scale, detail density, and lighting against them.
- Before the outer world is built, get an independent reviewer to rank the ten strongest fake/amateur-looking elements. Verify each item, rebuild the weakest confirmed elements, then recapture the same close and wide views.
- After expansion, confirm that chunk boundaries, LOD changes, impostors, and streaming do not reduce the approved close-up quality or introduce popping.

## Review

Mark issues that are visible and persistent: wrong scale, unnatural occlusion, floating or sunk objects, stretched textures, hard seams, popping, shimmer, bad shadowing, stiff animation, repeated structures, lighting leaks, door/window misalignment, or lighting inconsistent with the scene. Reject generic AI-looking filler: repeated kit pieces without intentional variation, placeholder geometry presented as finished work, flat/unmotivated materials, and decorative detail that does not match the reference or gameplay. Adding more objects is not a substitute for fixing a weak design.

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
