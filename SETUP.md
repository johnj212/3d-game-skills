# Fork and setup guide

This repository is an AI-assisted game-building starter kit: a prompt, shared agent rules, repeatable skills, small OpenStreetMap and floorplan generators, and their tests. It does **not** include a finished game, a selected engine, terrain data, or production-ready/imported interiors. Choose those for your game in `GAME_BRIEF.md`.

## Required to use this starter kit

- A Windows 10/11 or macOS computer
- Git
- Python 3.10 or newer (`python3` on macOS; `py -3` on Windows)
- One supported AI coding tool: Codex, Antigravity, or Claude Code
- Internet access only when downloading map data or installing/updating the AI tool

The included generators, unit tests, and repository check script use only Python's standard library. No Python packages, Node.js, Blender, API key, or shell-specific setup is required for those checks. OSM downloads require an internet connection and remain subject to the public Overpass service's usage limits.

## Optional tools for the game fork

Install these only if your chosen engine or asset workflow needs them:

- A current Node.js LTS release and npm for JavaScript game tooling, local development servers, browser automation, or build tools
- Blender LTS for procedural modeling, mesh cleanup, and export
- A browser with WebGL 2 support (Chrome, Edge, Firefox, or Safari) for browser builds
- Playwright and its browser runtime for automated screenshots and interaction tests
- GIS utilities such as QGIS or GDAL when preparing elevation rasters, large map extracts, or coordinate transforms
- A game engine/editor if the project is not a custom browser game

Document exact versions and install steps in the fork's own `GAME_BRIEF.md` or README once selected. Avoid installing large tools before the project needs them.

Blender is intentionally not a base dependency. If the brief selects Blender-based generation, follow the optional [`blender-assets` skill](.agents/skills/blender-assets/SKILL.md), pin a compatible Blender version, and run generation through Blender's bundled Python (for example, `blender --background --python tools/blender/build_asset.py`). Do not assume a system Python can import `bpy`, and do not install Blender's binary Python module into the starter kit just to run its checks.

When a game selects Blender, check the installation before planning around it:

```sh
python3 tools/find_blender.py
```

On Windows PowerShell:

```powershell
py -3 tools\find_blender.py
```

The helper checks `BLENDER_EXECUTABLE`, `PATH`, and common install locations, including the standard macOS app bundle. If it cannot find a usable executable, it prints the paths checked and links the official installer; it never installs Blender. Ask before installing or replacing a Blender-required workflow.

For optional hosted compute and ready-made/generated art, see the [experimental asset resources and compute table in the README](README.md#optional--experimental-free-asset-resources). The tables list whether an account is needed and the current free offer. These suggestions are not setup prerequisites and have not been integrated or tested by this starter project. Check the current free quota, licence, attribution, privacy, and commercial-use terms before connecting a private game or spending a monthly allowance.

### Suggested default for a browser game

If the brief does not pick a stack, start with plain JavaScript ES modules and Three.js/WebGL 2, keep the game static-hostable, and use a local development server. Vendor or locally install the renderer so the shipped game does not depend on a third-party runtime URL. Add Node.js/Vite only if the project benefits from bundling, TypeScript, or a richer development server. Keep Python for optional asset-generation scripts. This is a starting recommendation, not a requirement; have the agent explain trade-offs before changing engines or adding large dependencies.

For an eventual no-build static project, Python's built-in server can serve files during local development:

macOS:

```sh
python3 -m http.server 8000
```

Windows PowerShell:

```powershell
py -3 -m http.server 8000
```

Open `http://localhost:8000/` in a WebGL 2-capable browser. The current skills repository itself does not contain a game page to launch.

## First run

1. Fork this repository on GitHub and clone your fork. This repository is currently private, so the owner must grant you access; check organization policy if the fork option is unavailable. For public use, the owner must make an accessible template/copy or change repository visibility.
2. Open the fork root as the workspace in **one** coding agent.
3. Keep `AGENTS.md`, `GAME_BRIEF.md`, and the selected skills in the fork's root. Read `AGENTS.md`, `SETUP.md`, `INITIAL_PROMPT.md`, and the relevant skill. This keeps the instructions inside the workspace where the coding agent can discover them.
4. Fill in `GAME_BRIEF.md` (including age/content rating, story type, player start, first map size, NPC needs, AI/compute limits, selected asset sources, and permissions). Before implementation, have the agent present an itemized permission request for the planned slice: workspace paths, commands, network hosts, browser/local services, installs, and Git actions. Choose which specific capabilities are interactive or auto-approved if the tool supports it; set a maximum unattended duration/iteration count and stop conditions. Record visible or unknown AI quotas and runner limits, and agree on local fallback checks and how to resume after capacity runs out. Defer map/story expansion until the slice works.
5. Optionally add the original starter-kit repository as an upstream remote so you can review future skill/tool improvements:

   ```sh
   git remote add upstream https://github.com/johnj212/3d-game-skills.git
   git fetch upstream
   ```

   Keep `origin` pointed to your game fork. Review upstream changes and selectively bring over relevant skills, scripts, and setup updates; do not overwrite your game's brief or implementation. Record the starter-kit source commit in your game README.
6. Run the local checks, or use `tools/check_starter.py` to run all checks together:

   macOS:

   ```sh
   python3 tools/check_starter.py
   ```

   Windows PowerShell:

   ```powershell
   py -3 tools\check_starter.py
   ```

7. If you want OSM blockout geometry, replace the example with a small bounding box for your chosen location:

   macOS:

   ```sh
   python3 tools/build_osm_assets.py --bbox SOUTH,WEST,NORTH,EAST --out build/map
   ```

   Windows PowerShell:

   ```powershell
   py -3 tools\build_osm_assets.py --bbox SOUTH,WEST,NORTH,EAST --out build\map
   ```

   This queries the public Overpass API. For repeatability and to avoid repeated downloads, save an Overpass JSON extract and pass it with `--input path/to/extract.json`.

8. To create an engine-neutral floorplan for a home or a multi-unit apartment building:

   macOS:

   ```sh
   python3 tools/generate_floorplans.py --id flats-01 --type apartments --width 18 --depth 18 --floors 5 --units-per-floor 4 --out build/flats.json
   ```

   Windows PowerShell:

   ```powershell
   py -3 tools\generate_floorplans.py --id flats-01 --type apartments --width 18 --depth 18 --floors 5 --units-per-floor 4 --out build\flats.json
   ```

   Batch generation accepts a `--spec` JSON file. The plan emits connected rooms, door/window opening metadata, and stair links. Export a selected layout to an OBJ blockout with wall/floor geometry and real door/window holes:

   ```sh
   python3 tools/export_floorplan_obj.py --input build/flats.json --building flats-01 --out build/flats-interior.obj
   ```

   On Windows, use `py -3 tools\export_floorplan_obj.py --input build\flats.json --building flats-01 --out build\flats-interior.obj`. The OBJ does not cut stairwell holes through floors. Floor openings, door interaction, walkable stairs, collision, streaming, and engine integration still need to be implemented and tested in the game.

## Use with Codex, Antigravity, or Claude Code

The repository avoids requiring a particular agent or subscription. Use one tool at a time against the same Git worktree; do not run multiple agents that edit the same files concurrently unless their changes are isolated.

If you keep game code in a separate repository, copy the selected instructions and skills into that repository's root. A remote URL or a nested submodule alone does not guarantee automatic skill discovery. Keep the source repository URL and pinned commit in your project docs so future updates can be reviewed and imported selectively.

| Tool | Shared instructions | Skills |
|---|---|---|
| OpenAI Codex | Root `AGENTS.md` | `.agents/skills/` |
| Google Antigravity | Root `AGENTS.md` | `.agents/skills/` |
| Claude Code | Root `CLAUDE.md`, which imports `AGENTS.md` | `.claude/skills/` |

The common `SKILL.md` files use the Agent Skills format. Codex and Antigravity discover the canonical `.agents/skills/` tree. Claude Code discovers the mirrored `.claude/skills/` tree. If a skill is edited, synchronize and verify the mirror:

```sh
python3 tools/sync_skills.py
python3 tools/sync_skills.py --check
```

On Windows, replace `python3` with `py -3`. See the current official [Codex instructions](https://developers.openai.com/codex/guides/agents-md/), [Codex skills](https://developers.openai.com/codex/skills/), [Antigravity rules](https://antigravity.google/docs/rules/), [Antigravity skills](https://antigravity.google/docs/skills/), [Claude Code memory](https://code.claude.com/docs/en/memory), and [Claude Code skills](https://code.claude.com/docs/en/skills).

Some coding-tool sessions also provide global or built-in skills for planning, brainstorming, debugging, handoffs, browser automation, or skill authoring. These are optional and are not installed by this starter. Use them when available, but keep the project's own instructions and skills sufficient to complete the workflow in Codex, Antigravity, or Claude Code.

## Privacy and credentials

- Do not put API keys or account credentials in prompts, game assets, or tracked config. Use each agent's secure sign-in and environment variables for any game service.
- Review public map providers' terms and attribution before publishing. The included builder writes an attribution notice for OSM-derived output.
- Do not upload private code, player data, or secrets to unapproved third-party services.
- Public Overpass endpoints can rate-limit or change availability; cached input data or a project-approved provider may be more reliable.

## Before sharing a fork

- Replace the example brief with the game's own setting and requirements.
- Add the selected engine's actual setup, run, test, and build commands.
- Add or choose terrain/elevation, collision, roads, building detail, and LOD workflows.
- Check source-data attribution, licence compatibility, platform limits, and generated download size.
- Test the clean-clone setup on Windows and macOS; commands documented here have not been run on Windows in this environment.
