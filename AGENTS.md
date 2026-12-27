# Shared project instructions

This file is the canonical, tool-neutral project guide. Codex and Antigravity read it directly; Claude Code imports it from `CLAUDE.md`.

## Start here

1. Read `README.md`, `SETUP.md`, and `INITIAL_PROMPT.md`.
2. Fill in `GAME_BRIEF.md` with the audience/age rating, content boundaries, story, starting location, first-slice map size, NPC needs, target platforms, and technical choices. If a choice is intentionally undecided, record that instead of silently inventing a costly scope.
3. Confirm the current branch and worktree before editing. Preserve unrelated user changes.
4. Build original game content. Do not copy commercial game names, stories, characters, missions, brands, logos, music, or assets.
5. Use `.agents/skills/` for shared workflows. Claude Code uses the synchronized `.claude/skills/` mirror.

## Engineering and quality

- Make small, relevant changes and follow the chosen engine's existing patterns.
- Aim for the highest visual fidelity practical on the brief's target platforms; keep aspirational references distinct from measured results.
- Do not ship primitive blockouts as hero architecture, vehicles, characters, or trees. Temporary grayboxing is acceptable only until the relevant visual gate.
- Follow the visual-first phase gates in `INITIAL_PROMPT.md` and `GAME_BRIEF.md`: finish and critique the spawn-area showcase before expanding the world; preserve its quality and remeasure costs during expansion.
- Use the brief's measurable frame-rate, payload, draw-call, triangle, and runtime-network targets. Record evidence on named target devices and browsers; never present an unmeasured budget as achieved.
- Keep geographic source data, generators, and generated runtime files distinct.
- Record every external source, licence, attribution, date/release, region, and modification.
- Do not hand-edit generated assets; update the generator and rebuild.
- Keep paths and scripts portable across Windows and macOS. Prefer Python `pathlib` and argument arrays; do not assume Bash, GNU utilities, or executable file permissions.
- Surface failed downloads, missing tools, and failed checks. Do not silently substitute empty output or pretend an operation succeeded.
- When debugging, reproduce the failure with the smallest useful case, capture the exact error and relevant state, trace the root cause before editing, make a focused fix, and add a regression check when appropriate. Do not weaken a valid test to hide the failure.
- Test behavior, render affected views, inspect consecutive frames for visual changes, and play affected flows.
- State what remains weak and what could not be tested. Do not claim real-device results from emulation.
- Never commit credentials, personal access tokens, or private user data.
- Before the first implementation run, summarize the planned task and request only the permissions it actually needs. Ask separately about workspace read/write, exact commands, named network hosts, local browser/server tools, package installs, and Git operations. Explain each permission's purpose and scope.
- If the AI platform supports auto-approval, ask which specific low-risk actions may be auto-approved. Never request or imply blanket approval. Keep destructive actions, workspace-external access, credential handling, external services, publishing/deployment, and permission escalation individually approved unless the user grants a precise exception.
- Long unattended work requires explicit user approval of a bounded task, permission allowlist, time/iteration budget, and stop conditions. Stop when any limit is reached; if the platform cannot enforce a requested limit or auto-approval scope, say so and use interactive approvals rather than claiming it is enforced.
- Before long work, check only quota/compute information the chosen tools actually expose: AI context/token/rate/hourly limits, GitHub Actions runner/minute status, and local compute/time. Record unavailable or unknown limits instead of guessing.
- Break long work into small verifiable milestones and reserve capacity for tests and a concise handoff. When a limit approaches, stop starting expensive work, preserve the branch/worktree, and record exact completed checks and next steps. If a limit interrupts unexpectedly, inspect `git status` and resume from the last verified checkpoint rather than replaying the whole task.
- If GitHub runners are queued, unavailable, or out of quota, use bounded waits and documented retry delays; do not repeatedly rerun jobs. Run equivalent local checks when possible, mark hosted CI pending/unverified, and wait for reset or ask before using paid/third-party compute. Never switch AI providers or send project data elsewhere without permission.

## Efficient AI workflow

- Load `GAME_BRIEF.md`, then only the one task-specific skill and relevant source/tests. Do not read every skill by default.
- The repository's `.agents/skills/` and `.claude/skills/` are the portable source of truth. Global or built-in agent skills may supplement planning, brainstorming, debugging, handoff, browser automation, or skill authoring, but may be unavailable in another tool or session. Never make a task depend on them; follow the repository workflow when they are absent. Do not copy a global skill into this shared kit unless its licence and portability are clear.
- Search for the relevant symbols first and inspect narrow file ranges. Avoid pasting entire generated maps, meshes, logs, or dependency trees into context.
- For asset work, give generators compact specs and ask for counts, bounds, graph checks, and selected previews instead of rereading full output.
- Run `tools/check_starter.py` for repository checks; run only the affected game tests during development, then the relevant full checks before reporting.
- Summarize decisions and verification briefly; do not repeat unchanged project documentation in every response.
- Build a tested vertical slice around the chosen start point before expanding the map, story, cast, or asset detail. Keep a concise handoff of current milestone, changed files, test evidence, open risks, and next step so work can continue across sessions without replaying the full history.
- Use the main agent/model as the coordinator when the platform supports routing. It should choose the lowest-cost model and reasoning effort that can do each task reliably, escalating for ambiguous architecture, difficult debugging, safety/content review, or final integration.
- Fan out only independent, bounded tasks when parallel work will save time or provide a genuinely fresh critique. Prefer a small number of workers (normally no more than two); give each an exact scope, expected output, and stop condition. Avoid duplicate repository scans, overlapping edits, and delegating a single continuous trace. Integrate and verify all results in the main context.
- Treat model routing and worker limits as suggestions when a tool does not expose those controls; never imply that a model tier or token budget was enforced if it was not.
- Do not treat a permission prompt as a formality: obtain the user's explicit choice for every requested capability before using it. If the task or required permission scope changes, pause and request approval for the change.
- When a new need recurs, update the smallest applicable skill or script and its focused test. Do not create a new skill for a one-off task; synchronize the Claude mirror and update the skill index when a reusable workflow is added.

## Asset builder boundaries

`tools/build_osm_assets.py` is an optional OpenStreetMap blockout generator for building ways and roads. It is not a terrain, finished architecture, interiors, traffic, collision, or production GIS pipeline. Terrain, detail, and engine-specific export must be selected and implemented for each fork.

`tools/generate_floorplans.py` produces connected, rectangular home/flat layout JSON; `tools/export_floorplan_obj.py` exports wall/floor blockouts with door/window openings. Neither provides game-engine collision, working doors, walkable stairs, streaming, or complete enterable-game behavior.

Blender is optional. Do not add it to the base setup or runtime requirements unless the selected asset workflow needs it. When used, keep procedural scripts and their pinned tool versions separate from the game's runtime; document install and headless commands in the Blender skill.

When a selected workflow requires Blender, do not assume `blender` is on `PATH`. Run `tools/find_blender.py`, which checks an explicit `BLENDER_EXECUTABLE`, `PATH`, and common Windows, macOS, and Linux locations. If Blender is missing, suggest the official download for the current OS and request approval before installing; never silently skip the required asset step or switch workflows without approval.

## Checks

Run the portable repository checks:

```sh
python3 tools/check_starter.py
```

On Windows PowerShell:

```powershell
py -3 tools\check_starter.py
```

When changing a shared skill in `.agents/skills/`, update the Claude mirror:

```sh
python3 tools/sync_skills.py
```

For input changes, use `input-controls` to implement device-independent actions and `mobile-playtest` to verify touch and real mobile/controller behavior.

## Agent skill format

`.agents/skills/<skill-name>/SKILL.md` is the canonical copy for Codex and Antigravity. `.claude/skills/<skill-name>/SKILL.md` mirrors it for Claude Code. Run `tools/sync_skills.py --check` to detect drift.

Keep these instructions and selected skill files inside the game repository that the coding agent opens. If a game uses a separate repo, copy the chosen files into its root `.agents/skills/` and `.claude/skills/` trees, copy required scripts/tests with their setup notes, and record this starter kit's source URL and pinned commit. A URL or nested submodule by itself is not a reliable skill-discovery mechanism.
