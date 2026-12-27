---
name: release-prep
description: Prepare a 3D game branch for review or release with tests, asset checks, visual checks, payload checks, and an explicit publish/merge boundary.
---

# Release preparation

Prepare and verify a branch. Never merge, push, publish, or commit unless explicitly requested.

## Inspect

Check branch, worktree, target base, and complete diff. Preserve unrelated changes. Read project instructions and applicable skills.

## Verify

- Run unit tests
- Run browser smoke tests
- Run playtests for gameplay/map/physics changes
- Run visual checks for visible changes
- Run mobile tests for touch/HUD/responsive changes
- Capture performance evidence for rendering/loading changes
- Verify generated assets match their generators
- Check payload and per-file deployment limits
- Check licences and credits
- Review the diff for secrets, accidental output, and unrelated edits

Update shipped version metadata only according to the project's rules and after all other public-file changes are complete.

## Report

Include branch/worktree state, test outcomes, payload changes, version changes, blockers, untested platforms, and whether publish/merge is still pending.
