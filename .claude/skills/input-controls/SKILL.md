---
name: input-controls
description: Design and implement one accessible input system for keyboard/mouse, touch screens, and browser gamepads including Xbox, PlayStation, and generic controllers.
---

# Cross-platform input controls

Use this skill when adding or changing player controls, vehicle controls, touch UI, keyboard/mouse bindings, gamepads, remapping, or input-device switching.

## Start by mapping actions

1. Read `GAME_BRIEF.md`, the project's input code, and the target browser/engine support list.
2. Define semantic actions such as move, look, interact, brake, accelerate, pause, and confirm. Keep gameplay code independent of device-specific keys, buttons, and axes.
3. Document the default bindings for keyboard/mouse, touch, and gamepad. Ask the project owner only when the control design materially changes gameplay; otherwise make a sensible, documented default.
4. Separate device sampling from action mapping and gameplay. Keep mapping/dead-zone/edge-detection helpers pure and unit-testable.

## Input architecture

- Produce one per-frame action state consumed by the game. Read keyboard, pointer, touch, and gamepad data only in the input layer.
- Support simultaneous devices without combining their values unpredictably. Define a clear last-active-device or explicit player-selection policy, including how UI prompts switch control glyphs.
- Handle press, held, and release edges explicitly so one press cannot trigger repeated menu or interaction actions.
- Handle focus loss, tab visibility, pointer unlock, device disconnect/reconnect, pause, and game-context changes by clearing stale held inputs.
- Keep mouse look, cursor UI, and pointer-lock behavior separate and make pointer lock opt-in and recoverable.
- Never make keyboard or controller the only way to play: retain usable touch controls for touch-first devices, and do not cover essential HUD/gameplay content.

## Keyboard and mouse

- Use semantic bindings, prevent browser scrolling only while the game owns the relevant input, and preserve text entry and normal page navigation in menus.
- Make bindings discoverable and remappable. Provide sensible alternatives for common movement/action keys and mouse sensitivity.
- Avoid browser-reserved shortcuts and explain when pointer lock is active.

## Touch

- Use Pointer Events when the target browser supports them; handle multiple simultaneous pointers and pointer cancellation.
- Provide large, separated, safe-area-aware controls. Support landscape and portrait layouts when the game is intended to allow both.
- Use a virtual stick or clearly labeled action buttons appropriate to the movement model. Provide adjustable placement/opacity or an alternate layout when practical.
- Add optional vibration only when supported and requested by the user; it must not be required for feedback.
- Test held buttons, multi-touch movement plus action, resize/orientation changes, safe areas, and interruption/resume on real phones.

## Gamepads and console controllers

- For browser games, use the standard Gamepad API where available. Poll `navigator.getGamepads()` once per animation frame in the input module; do not rely only on connection events because events report lifecycle, not continuous state.
- Prefer controllers reporting the browser's `standard` mapping. Handle unknown/nonstandard mappings through a configurable mapping screen rather than guessing button identity from a brand name.
- Normalize axes, apply a configurable radial dead zone, clamp values, and distinguish a button press edge from a held button. Add stick sensitivity and inversion options where they affect play.
- Support connect, disconnect, reconnect, focus changes, more than one connected pad, and a clear player/device ownership policy.
- Detect actual capabilities rather than assuming brand, operating system, or connection type. Xbox, PlayStation DualShock/DualSense, and generic HID devices can work through compatible browsers and OS drivers, but mapping, Bluetooth pairing, vibration, and browser access vary by model and platform.
- Preserve keyboard and touch fallback when the Gamepad API is missing, blocked, or the controller is unsupported. Do not claim universal PlayStation/Xbox compatibility without testing the exact controller, OS, and browser.
- Treat vibration/rumble as optional and feature-detect it. Never make it part of a required success/failure signal.

## Accessibility and settings

Where the game supports settings, provide remapping, sensitivity/dead-zone adjustment, stick inversion, vibration toggle, and hold/toggle alternatives for sustained actions. Show current bindings in the controls screen and use device-appropriate button glyphs only when reliably detected; otherwise show neutral labels.

## Tests and verification

- Add pure tests for axis normalization, dead zones, action mapping, press/release edges, remapping, and disconnect/reset behavior.
- Test that gameplay receives the same semantic actions from keyboard, touch, and gamepad paths.
- Run browser smoke tests for focus, pause, menu navigation, and control takeover.
- Test actual target devices, when available: Windows/macOS keyboard and mouse; an Xbox pad; a PlayStation pad; Android touch and Bluetooth pad; iPhone/iPad touch and a supported Bluetooth pad.
- Record controller model, connection type, OS, browser, and mapping result. Separate real-device tests from emulation and software-rendered checks.

## Report

List supported action mappings, accessibility/settings changes, devices and browsers tested, known compatibility gaps, fallback behavior, and untested hardware. Compatibility is a tested matrix, not a promise based only on controller brand.
