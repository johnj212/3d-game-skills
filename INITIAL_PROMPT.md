# Initial prompt

Build a polished, original GTA-inspired 3D open-world game for the browser.

The setting is [SETTING]. The tone is [TONE]. The player goals are [GOALS]. The primary vehicle and movement types are [MOVEMENT]. The game should feel as impressive as a professional commercial 3D game production, while remaining achievable as a maintainable project.

You have enough time to study references, create an end-to-end playable vertical slice, then spend most of the work looking at the result and improving it.

## Quality bar

- Make creative decisions without waiting for trivial approvals.
- Start with a rough playable version, then refine rendering, scale, layout, motion, lighting, and interaction.
- Use reference photography and real-world observations for architecture, terrain, roads, vegetation, vehicles, weather, and atmosphere.
- Create an original world, story, characters, music, vehicles, shops, and interface. Do not copy a named commercial game, brand, logo, mission, or copyrighted asset.
- Judge the result visually, not only through tests. Render close-ups and wide views.
- Check consecutive frames for shimmer, popping, z-fighting, sliding, teleporting, and unstable animation.
- Play the game with real keyboard, touch, controller, and scripted input where available.
- Fix the weakest obvious defect, verify the fix, and repeat.
- Treat completion as a first draft. Request or perform a fresh expert critique, then make a second full pass.
- Leave a short honest report covering what changed, what remains weak, and what could not be checked.

## Required deliverables

Before implementation, establish:

- The setting and source references
- Target browsers and target hardware
- Required gameplay loop and missions
- Which homes, flats, or other buildings are enterable, with their floorplan and traversal requirements
- Technical stack and quality presets
- Asset licence and credit requirements
- Test, benchmark, and release procedures

## Engineering principles

- Keep core simulation logic separable from browser APIs.
- Use consistent world units and a documented coordinate system.
- Route all input through one control-state layer.
- Separate source assets, generators, and generated runtime assets.
- Never hand-edit generated runtime assets.
- Preserve deterministic tests and deterministic previews where practical.
- Add quality-preset values deliberately rather than only for the highest preset.
- Avoid unnecessary runtime network dependencies.
- Measure asset size and deployment limits throughout development.
- Preserve existing behavior and add focused tests for fixes.

## Verification

Use the applicable repository skills:

- `visual-check` for visible changes
- `playtest` for gameplay, map, physics, vehicles, pedestrians, and missions
- `interior-layouts` for enterable homes/flats, room graphs, doors, windows, stairs, and engine integration
- Use the floorplan generator and OBJ exporter for rectangular home/flat blockouts; wire openings, stairs, collision, streaming, and interactions into the selected engine
- `mobile-playtest` for touch, HUD, responsive layout, interruption, and quality changes
- `performance-capture` for rendering and loading work
- `rebuild-assets` for map data or generated models, textures, terrain, and runtime assets
- `audit-checklist` for broad project audits
- `release-prep` before review or release
