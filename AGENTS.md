# Shared project instructions

This file is the canonical, tool-neutral project guide. Codex and Antigravity read it directly; Claude Code imports it from `CLAUDE.md`.

## Start here

1. Read `README.md`, `SETUP.md`, and `INITIAL_PROMPT.md`.
2. Fill in `GAME_BRIEF.md` with the new game's setting, scope, visual direction, target platforms, and technical choices.
3. Confirm the current branch and worktree before editing. Preserve unrelated user changes.
4. Build original game content. Do not copy commercial game names, stories, characters, missions, brands, logos, music, or assets.
5. Use `.agents/skills/` for shared workflows. Claude Code uses the synchronized `.claude/skills/` mirror.

## Engineering and quality

- Make small, relevant changes and follow the chosen engine's existing patterns.
- Keep geographic source data, generators, and generated runtime files distinct.
- Record every external source, licence, attribution, date/release, region, and modification.
- Do not hand-edit generated assets; update the generator and rebuild.
- Keep paths and scripts portable across Windows and macOS. Prefer Python `pathlib` and argument arrays; do not assume Bash, GNU utilities, or executable file permissions.
- Surface failed downloads, missing tools, and failed checks. Do not silently substitute empty output or pretend an operation succeeded.
- Test behavior, render affected views, inspect consecutive frames for visual changes, and play affected flows.
- State what remains weak and what could not be tested. Do not claim real-device results from emulation.
- Never commit credentials, personal access tokens, or private user data.

## Asset builder boundaries

`tools/build_osm_assets.py` is an optional OpenStreetMap blockout generator for building ways and roads. It is not a terrain, finished architecture, interiors, traffic, collision, or production GIS pipeline. Terrain, detail, and engine-specific export must be selected and implemented for each fork.

## Checks

Run the portable asset checks:

```sh
python3 -m unittest discover -s tools/tests -t .
python3 tools/sync_skills.py --check
```

On Windows PowerShell:

```powershell
py -3 -m unittest discover -s tools\tests -t .
py -3 tools\sync_skills.py --check
```

When changing a shared skill in `.agents/skills/`, update the Claude mirror:

```sh
python3 tools/sync_skills.py
```

For input changes, use `input-controls` to implement device-independent actions and `mobile-playtest` to verify touch and real mobile/controller behavior.

## Agent skill format

`.agents/skills/<skill-name>/SKILL.md` is the canonical copy for Codex and Antigravity. `.claude/skills/<skill-name>/SKILL.md` mirrors it for Claude Code. Run `tools/sync_skills.py --check` to detect drift.
