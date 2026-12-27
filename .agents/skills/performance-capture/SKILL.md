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
- Interior enter/exit and streaming time, room draw calls, and memory during repeated transitions
- Frame-time percentiles over a sustained run
- Draw calls and triangles
- Texture sampler and shader limits
- Memory and allocation trends
- Dynamic-resolution changes
- GPU or thermal throttling if observable

For motion-sensitive work, compare consecutive frames or run the project's flicker check.

## Interpretation

Do not convert a single screenshot or one software-rendered frame into a FPS claim. Compare like-for-like scenes and warm-up conditions. A software renderer is useful for functionality and rendering defects, not hardware performance.

## Report

Report machine/browser/quality/scene, warm-up, measured results, errors, and untested platforms.
