---
name: playtest
description: Exercise a 3D game through browser automation and scripted input; cover missions, vehicles, physics, traffic, pedestrians, and failure recovery.
---

# Playtest

Use the project-provided browser test runner or add one as part of the change.

## Run

1. Run pure unit tests.
2. Run focused activities related to the change.
3. Run the complete mission and activity suite.
4. Repeat with at least one alternate seeded state.
5. Reproduce failures with logs and named locations.

## Coverage

Where the project supports it, verify:

- Story missions and side activities
- Vehicles, route following, collisions, damage, and recovery
- Pedestrians and traffic for invalid positions or stuck actors
- NPC routes from spawn to destinations and back, including blocked routes, doors, stairs, narrow passages, crowds, and recovery from unreachable goals
- NPC-to-NPC and NPC-to-player interactions, repeated triggers, cancellation, mission-state changes, and save/load behavior
- Input, camera, HUD, pause, save, load, arrest/death/reset, and return to control
- Enterable buildings: exterior entry/exit, room routes, doors, wall/floor/ceiling collision, stairs, streaming, and mission-state preservation
- Mission targets, rewards, timers, and failure conditions
- Map placement for hidden objects, invalid spawn points, and inaccessible goals

Automation proves reachability and state transitions, not fun or difficulty. State any limitations in the report.

## Failure handling

Repeat failures across seeds. Compare a bot bug with a game bug. Use coordinates or named views to inspect the location. Fix the game or bot as appropriate. Do not weaken checks merely to hide a real defect.

Also test critical paths manually with real keyboard and controller input where available.

## Report

List pass/fail for each activity, seeds, reproduction data, affected locations, and what the automation skipped.
