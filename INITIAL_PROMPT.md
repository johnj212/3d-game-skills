# Initial prompt

Build a browser-playable, original 3D open-world game inspired by the freedom and scope of the genre, aiming for the highest visual fidelity achievable on the target devices in `GAME_BRIEF.md`. Make the result ambitious enough to impress a professional game developer, within the real limits of the chosen platforms. For late-2026 flagship mobile browsers, treat GTA 6-level photoreal lighting, materials, and atmosphere as a stretch goal: push real-time WebGPU or WebGL 2 as far as measured device budgets allow. This is an aspiration, not a claim that every browser/device supports the same renderer or quality. Keep an appropriate tested fallback for the chosen platforms. Treat commercial games as quality references only; do not copy their protected content.

The setting is [SETTING], based on [REAL OR FICTIONAL LOCATION AND REFERENCES]. The player starts at [START LOCATION]. Build the first playable area to approximately [SIZE OR TRAVEL TIME], including [MUST-HAVE ROUTES / LANDMARKS / ACTIVITIES]; defer [LATER EXPANSION] until the core slice works.

The intended audience is [PLAYER AGE RANGE / REGION / CONTENT RATING]. The tone is [TONE], with these content boundaries: [VIOLENCE, LANGUAGE, THEMES, AND OTHER LIMITS]. Set challenge, failure penalties, and accessibility for that audience; do not assume older players want more violence.

The story type is [STORY TYPE OR NONE]. The central premise is [PREMISE], with [KEY CHARACTERS / RELATIONSHIPS / CHOICES]. The player goals are [GOALS]. The primary vehicle and movement types are [MOVEMENT]. The game should feel as impressive as a professional commercial 3D game production, while remaining achievable as a maintainable project.

Before implementation, review the planned first slice and ask me for a concise, itemized permission plan. Include only the capabilities this plan needs: workspace paths to read/write, exact build/test or shell commands, named network hosts, local servers/browser automation, optional package/tool installs, and Git actions (branch, commit, push, deploy). For each, state its purpose and scope, then ask whether it may be used interactively or auto-approved if my AI tool supports that choice. Also ask for an unattended time/iteration budget and stop conditions.

Do not request blanket auto-approval or broader access than the plan needs. Keep destructive operations, access outside the workspace, credentials, external services, publishing/deployment, and permission changes behind individual explicit approval unless I specifically approve a narrow action. If a requested capability is unavailable or I decline it, continue with the available permissions and report the limitation; never bypass the tool's permission system. Only run for an extended period after I approve the bounded task, permission list, time budget, and stop conditions.

Before a long task, check any visible AI token/context, rate/hourly, GitHub Actions runner/minute, and local compute limits; state which limits cannot be observed. Split work into small checkpoints and reserve enough budget for focused tests and a concise handoff. If a limit is near or reached, stop launching expensive work, preserve the current branch/worktree, record completed work and exact next steps, and resume only when capacity is available or I approve a fallback. Use a different AI tool/provider or paid runner only if I preapprove it and specify what project data may be shared. Do not blindly rerun queued/failed jobs or claim an unrun remote check passed. If hosted CI is unavailable, run equivalent local checks where possible and label remote CI as pending/unverified.

You have enough time to study references, create an end-to-end playable vertical slice, then spend most of the work looking at the result and improving it.

## Quality bar

- Make creative decisions without waiting for trivial approvals.
- Start with a rough playable version, then refine rendering, scale, layout, motion, lighting, and interaction.
- Study reference photography and real-world observations before building; compare architecture, terrain, roads, vegetation, vehicles, weather, and atmosphere against those references.
- Once the game works end to end, spend most of the remaining effort looking closely at what was made and improving it. Use quick previews while iterating, inspect full-size close-ups and wide views, and reserve time for a sharp final render and review.
- Create an original world, story, characters, music, vehicles, shops, and interface. Do not copy a named commercial game, brand, logo, mission, or copyrighted asset.
- Judge the result visually, not only through tests. Render close-ups and wide views.
- Check consecutive frames for shimmer, popping, z-fighting, sliding, teleporting, and unstable animation.
- Play the game with real keyboard, touch, controller, and scripted input where available.
- Fix the weakest obvious defect, verify the fix, and repeat.
- Treat the first apparently complete result as a first draft. For major visual gates, have a fresh picky reviewer critique the frames, then make another full pass; rebuild a weak asset or system if repeated tweaks do not fix it.
- Leave a short honest report covering what changed, what remains weak, and what could not be checked.

## Hard visual bar

- Do not use programmer-art primitives (`BoxGeometry`, `ConeGeometry`, `SphereGeometry`, or equivalents) as finished hero architecture, vehicles, characters, or trees. Simple blockouts are allowed only as temporary graybox placeholders; replace them before a visual gate or release.
- Build distinctive hero assets as sculpted, beveled, well-proportioned models with close-up detail appropriate to their camera distance. For a driving/pedestrian game, this can include vehicle wheel wells, interiors, and clearcoat; layered branching trees; architectural kits; and a detailed, enterable hero building. Make Blender an explicit asset-pipeline decision: if the brief calls for Blender-authored assets, run `tools/find_blender.py` to check PATH, common OS install locations, and `BLENDER_EXECUTABLE` before deciding it is unavailable. If it is missing, suggest the official installer for the current OS and ask before installing; do not silently skip a required Blender workflow. A CC0 asset pipeline may be used instead only when the brief permits it. Record source, licence, attribution, and modifications.
- For browser-delivered glTF assets, use Meshopt or Draco geometry compression and KTX2/BasisU PBR textures where the selected runtime/importer supports them. Validate loading on target devices and measure the shipped result; do not trade compatibility or visible quality for a compression checkbox.
- Target a coherent, physically grounded lighting/material pipeline. In Three.js, use PMREM-backed environment lighting (`scene.environment`) and `ACESFilmicToneMapping`; use equivalent features in other engines. Use near-camera cascaded shadows, restrained selective bloom, animated normal-mapped water where water is present, height-aware/aerial fog, and varied road roughness or wetness where appropriate. Profile effects and scale them through quality presets rather than silently exceeding the device budget.
- Study reference imagery for the chosen location before building. Put close-up detail where players can see it: by default, a roughly 150 m bubble around the spawn/player with curbs, sidewalks, guardrails, lamps, markings, signage, fences, vegetation, recessed windows, roof overhangs, and interior furnishings as appropriate. Do not spend equivalent detail on distant scenery.
- For a larger open world, use streamed chunks (250 m tiles by default), three LOD tiers, and distant impostors or equivalent. Adjust tile size to the brief and verify seams, transitions, and memory use.

## Phased visual-first build order

Do not expand the map or feature set ahead of the visual quality gates.

1. **Phase 1 — Look-dev showcase:** Build only the first playable area, approximately 250 m around spawn by default. Deliver representative hero assets, local terrain/roads/foliage, lighting, and sky. For a driving/pedestrian game, the representative set is a detailed safehouse with enterable interior, one hero vehicle, and one rigged character; adapt this to the brief's actual core loop. Render close-up and wide views. A fresh reviewer should list the ten most fake/amateur-looking elements; verify the critique, rebuild the weakest assets, and repeat. Do not begin the outer map until this gate passes and performance targets have evidence.
2. **Phase 2 — Streaming world:** Expand only toward the map extent requested in the brief (up to a 2 km radius when that is the target). Add chunk streaming, LODs, distant impostors, traffic, and pedestrians as needed. Preserve Phase 1 visual quality and remeasure frame-time, memory, and payload budgets.
3. **Phase 3 — Missions, audio, and polish:** Add story and missions, ambient/engine sound, and final mobile/controller tuning. Retest the representative visual and performance scenes after integration.

## Mobile efficiency targets

Use these as default acceptance targets unless the completed brief records a justified alternative. They are goals to measure, not assumed results:

- Sustain 60 fps on a named flagship mobile device/browser; achieve at least 30 fps on the named low-tier device/browser using the Low preset. Test physical devices where possible and label emulation/software rendering honestly.
- Keep the initial playable download at or below 12 MB compressed; load later world chunks on demand.
- Keep the representative visible scene at or below 100 draw calls and 250,000 visible triangles.
- Cap device pixel ratio and use dynamic resolution or other measured quality scaling where needed.
- Make zero runtime external API requests. Package or explicitly consent to any runtime-hosted content; do not make core play depend on an external service.

## Required deliverables

Before implementation, establish:

- The setting and source references
- Target browsers and target hardware
- Required gameplay loop and missions
- Intended age range, content rating region, tone, content boundaries, and challenge level
- Story premise/type, key characters, relationships, and choice structure (or an explicit no-main-story choice)
- Player start point, initial map footprint or travel time, first-slice landmarks/routes, and later expansion boundaries
- NPC roles, navigation needs, and expected interactions with one another and the player
- Which homes, flats, or other buildings are enterable, with their floorplan and traversal requirements
- Technical stack and quality presets
- Visual fidelity target and references, hero-asset bar, phased quality gates, named device/browser targets, and measurable performance budgets
- Asset licence and credit requirements
- Test, benchmark, and release procedures
- Asset tools such as Blender: whether it is required, recommended, or not needed; detected executable/version; and an approved install or alternative plan if absent
- AI session/token budget and rules for model/effort selection or parallel delegation, when supported by the chosen tool
- An itemized permission plan for file, command, network, browser, installation, and Git capabilities, plus explicit auto-approval choices and bounded unattended-run limits
- Known or unknown AI quota, hourly/rate, GitHub runner/minute, and local compute constraints, with a graceful stop/resume and local-verification plan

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
- `narrative-design` for plot structure, mission flow, character continuity, and dialogue
- `npc-simulation` for NPC pathfinding, doors, routines, and social/player interactions
- `interior-layouts` for enterable homes/flats, room graphs, doors, windows, stairs, and engine integration
- Use the floorplan generator and OBJ exporter for rectangular home/flat blockouts; wire openings, stairs, collision, streaming, and interactions into the selected engine
- `mobile-playtest` for touch, HUD, responsive layout, interruption, and quality changes
- `performance-capture` for rendering and loading work
- `rebuild-assets` for map data or generated models, textures, terrain, and runtime assets
- `audit-checklist` for broad project audits
- `ai-orchestration` when deciding whether to parallelize work or route bounded tasks to lower-cost models
- `blender-assets` only when Blender-based asset generation or cleanup is needed
- `release-prep` before review or release

Start with one small end-to-end playable slice around the chosen spawn point. Keep later map regions, missions, and high-detail assets out of scope until the slice is tested. Add scope in explicit increments; when a repeated need appears, decide whether it merits a reusable skill, script, or focused test before adding more instructions.
