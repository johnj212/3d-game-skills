---
name: npc-simulation
description: Implement believable, testable NPC navigation and interactions with the world, doors, other NPCs, and the player, within the game's audience and performance budgets.
---

# NPC simulation

Use this skill when adding or changing pedestrians, civilians, mission characters, crowds, NPC movement, navigation, schedules, or social/player interactions.

## Design from the brief

1. Read `GAME_BRIEF.md`, the relevant world/character code, and only the related input, navigation, dialogue, and playtest skills.
2. Define NPC roles, important behaviors, density, player reactions, and story relationships from the brief. Do not add complex schedules or dialogue to every background pedestrian by default.
3. Keep behavior age-appropriate and consistent with the game's tone and content limits. Use clear, non-graphic reactions for a younger audience.
4. Identify navigable surfaces and explicit routes between spawns, destinations, streets, interiors, and exits. Reuse the engine's navigation system; do not invent a second pathfinder without a measured need.

## Movement and doors

- Use one coordinate convention, consistent collision dimensions, and valid spawn/destination points.
- Route NPCs over walkable navigation data; account for slopes, stairs, doors, narrow passages, blocked paths, crowds, and dynamic obstacles.
- Treat doors as traversable transitions: approach the correct side, open/use the door, pass the threshold, and close or release it without getting stuck in the doorway.
- Detect invalid or unreachable destinations, stalled agents, repeated route failure, and crowd deadlocks. Provide a safe, visible recovery behavior; do not teleport NPCs through walls or silently discard them.
- Keep animation, facing, gaze, foot placement, and movement speed coherent with actual motion. Separate high-detail behavior near the player from cheaper distant/off-screen simulation where the engine allows it.

## Social and player interaction

- Define small, explicit behavior/state transitions for greeting, conversation, following, avoidance, assistance, conflict, or mission response as appropriate.
- Make NPC-to-NPC interactions respect role, relationship, schedule, and current state; avoid unbounded dialogue loops or repeated triggering.
- Make player interactions use the project's shared input/action layer, clear prompts, range/line-of-sight checks, cooldowns, and cancellation behavior.
- Connect key characters to the story's mission and dialogue state without coupling the whole crowd system to narrative scripts.

## Verification

- Unit-test navigation and interaction logic in pure modules where possible: path success/failure, door transition, blocked-route recovery, state changes, and deterministic behavior.
- In the game, test routes from spawn to destinations and back, including doors, stairs, crowded corridors, moving obstacles, and inaccessible goals.
- Test NPC-to-NPC and NPC-to-player interactions for repeated triggers, mission-state changes, save/load, and reset behavior.
- Playtest multiple seeds and population levels. Record stuck time, failed routes, invalid coordinates, collisions, interaction success, and frame-time impact.
- Review consecutive frames and full-body views for foot sliding, snapping, clipping, frozen poses, and mismatched facing.

## Token-efficient workflow

Start with one representative NPC and a few explicit routes. Reuse role data and behavior states; scale population only after navigation and performance measurements. Inspect concise route/error summaries instead of dumping per-frame logs or every agent state.

## Report

List NPC roles and routes covered, doors/interactions exercised, seeds and population tested, failures and recovery behavior, performance evidence, and unverified platform behavior.
