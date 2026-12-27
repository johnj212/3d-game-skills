# 3D Game Skills

A reusable prompt and skill library for building polished, original GTA-inspired 3D games in the browser.

This project is not tied to a specific map or setting. Keep all generated art, stories, characters, vehicles, interfaces, and brands original. A user prompt should supply the setting, genre, story, technical stack, and quality targets.

## Start

Read [INITIAL_PROMPT.md](INITIAL_PROMPT.md) and adapt the bracketed design questions. For agent workflows, use the skills in [.claude/skills/](.claude/skills/).

## Core skills

- `visual-check`: inspect still frames and consecutive frames for visual and motion defects
- `playtest`: play missions and game systems through browser automation
- `mobile-playtest`: test touch, orientation, interrupts, HUD, and mobile performance
- `performance-capture`: capture repeatable benchmark evidence
- `rebuild-assets`: regenerate derived assets instead of hand-editing generated output
- `audit-checklist`: perform a repeatable readiness and risk audit
- `release-prep`: verify a branch before review or release
- `github-issues`: convert confirmed findings into actionable GitHub issues

## Licensing

Use only assets and code whose licences permit the intended use. Preserve copyright notices and credits. Record source, licence, and modifications for every imported asset.
