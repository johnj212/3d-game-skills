---
name: mobile-playtest
description: Test 3D game touch and Bluetooth gamepad controls, responsive layout, orientation, safe areas, audio interruption, visibility changes, and mobile quality on Android and iPhone.
---

# Mobile playtest

Desktop tests cannot certify touch layout or real mobile behavior.

## When to run

Use after changes to input, touch controls, controller takeover, HUD, responsive CSS, canvas sizing, dynamic resolution, audio, page visibility, fullscreen, or PWA behavior.

## Real-device checks

Test on Android and iPhone where available:

- Portrait and landscape orientation
- Safe areas and device notches
- Touch targets, held input, and multi-touch
- Keyboard and gamepad takeover
- Pair and test an Xbox, PlayStation, or generic Bluetooth controller when available; record the exact model, OS, browser, and whether its buttons use a standard mapping
- Pause/resume and page visibility
- Calls, notifications, audio interruption, lock/unlock, and background tabs
- Loading, reconnecting, and resize behavior
- Low, medium, high, and dynamic quality modes
- Frame pacing, thermals, memory, and battery during a sustained run

Record browser, OS, device, orientation, quality, and viewport.

## Report

Separate confirmed real-device behavior from desktop emulation. State missing devices and browsers explicitly. Controller support varies by model, OS, browser, and connection method; a pass on one gamepad does not prove compatibility with every Xbox or PlayStation controller.
