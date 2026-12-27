---
name: performance-capture
description: Capture comparable 3D game loading, frame-time, draw-call, triangle, shader, and motion evidence for rendering or performance changes.
---

# Performance capture

Capture repeatable evidence before and after a performance change. Keep logs and screenshots outside the repository unless baselines are intentional.

## Setup

Record device, CPU/GPU, browser, resolution, quality preset, internal resolution, power state, and renderer type. Distinguish hardware acceleration from software rendering.

## Capture

Use a deterministic scene, seed, warm-up period, and movement path. Capture at low, medium, high, and ultra presets when supported.

Where available, record:

- Startup and asset-load time
- Compressed transfer size up to the first playable state, separately from streamed chunks
- Runtime network requests, especially requests to external APIs or asset hosts
- Interior enter/exit and streaming time, room draw calls, and memory during repeated transitions
- Frame-time percentiles over a sustained run
- Draw calls and triangles
- Texture sampler and shader limits
- Memory and allocation trends
- Dynamic-resolution changes
- GPU or thermal throttling if observable

For motion-sensitive work, compare consecutive frames or run the project's flicker check.

## Default mobile budgets

Use `GAME_BRIEF.md` as the source of truth. If the brief has not changed the starter defaults, measure against:

- 60 fps sustained on the named flagship mobile device/browser and 30+ fps on the named low-tier device/browser at Low quality
- At most 12 MB compressed transfer before the first playable slice
- At most 100 draw calls and 250,000 visible triangles in the representative view
- A capped device pixel ratio, with dynamic scaling where needed
- Zero runtime external API requests

These are measured goals, not assumptions. Report the exact scene, device/browser, preset, resolution, warm-up and sustained-run duration, frame-time percentiles, and any unavailable physical-device test. If a budget is missed, identify the dominant cost and propose a targeted adjustment; do not silently lower visual quality or claim success based on desktop/software-rendered evidence.

## Interpretation

Do not convert a single screenshot or one software-rendered frame into a FPS claim. Compare like-for-like scenes and warm-up conditions. A software renderer is useful for functionality and rendering defects, not hardware performance.

## Report

Report machine/browser/quality/scene, warm-up, measured results, errors, and untested platforms.
