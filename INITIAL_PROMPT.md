# Initial prompt

Build a polished, original GTA-inspired 3D open-world game for the browser.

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
- Intended age range, content rating region, tone, content boundaries, and challenge level
- Story premise/type, key characters, relationships, and choice structure (or an explicit no-main-story choice)
- Player start point, initial map footprint or travel time, first-slice landmarks/routes, and later expansion boundaries
- NPC roles, navigation needs, and expected interactions with one another and the player
- Which homes, flats, or other buildings are enterable, with their floorplan and traversal requirements
- Technical stack and quality presets
- Asset licence and credit requirements
- Test, benchmark, and release procedures
- Optional asset tools such as Blender, with exact versions and a reason to install them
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
