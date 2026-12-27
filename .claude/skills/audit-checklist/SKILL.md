---
name: audit-checklist
description: Perform a repeatable 3D game audit across code, rendering, loading, gameplay, assets, browser support, testing, and release risk.
---

# Audit checklist

An audit produces evidence and prioritized recommendations. It does not implement fixes unless separately requested.

## Inspect

Confirm branch, worktree, project instructions, README, package scripts, and relevant source paths. Preserve unrelated user changes.

Cover:

- Rendering and shader/material setup
- Quality presets and dynamic resolution
- Visual reference match, hero-asset finish, close-up and wide views, and whether the current phase gate is met before scope expansion
- Loading, caching, asset size, and deployment
- Measured mobile frame-time, initial playable payload, representative draw calls/triangles, pixel-ratio behavior, and runtime network dependencies against the brief's targets
- Simulation, traffic, pedestrians, missions, input, camera, and HUD
- NPC pathfinding, door/interior traversal, stuck-agent recovery, social/player interactions, and crowd performance
- Story/mission continuity, dialogue state, branch reachability, age-rating fit, and content boundaries
- Interior room graphs, doors, traversal, collision, occlusion, and streaming for enterable buildings
- Browser and device support
- Unit, browser, visual, and controller tests
- Generated assets and source/licence records
- Startup/developer prerequisites, optional heavy tools, first-playable-slice scope, and AI context/model-routing assumptions when relevant
- Available/unknown hosted runner quotas, CI queue state, local fallback checks, and any verification deferred for resource limits
- Release and rollback procedures

## Verify

Run the smallest relevant test suite and available project checks. Prefer measured output over estimates.

Use `visual-check`, `playtest`, `mobile-playtest`, and `performance-capture` when they apply. Do not claim real-hardware or real-browser coverage that was not performed.

## Report

Organize findings by severity and subsystem. Include evidence, user impact, affected platforms, a practical root-cause fix, confidence, and missing validation.
