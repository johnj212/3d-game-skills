---
name: narrative-design
description: Design original game stories, mission flow, character relationships, branching choices, and dialogue that match the game brief and intended age rating.
---

# Narrative design

Use this skill when establishing or changing the main story, mission order, key characters, branching choices, or authored dialogue.

## Ground the story

1. Read `GAME_BRIEF.md` and only the relevant mission, character, and dialogue code or data.
2. Follow the selected audience, content rating, tone, and content boundaries. For younger audiences, keep conflict non-graphic, readable, and low-punishment. Mature content is not implied by an adult target; include it only when the brief requests it and it fits the chosen rating.
3. Build an original premise, cast, setting, and missions. Do not imitate the plot, dialogue, signature characters, or mission structure of a named game, film, or book.
4. Confirm the player's role, motivation, stakes, and connection to each key character. Make objectives and consequences understandable in the game's UI and target languages.

## Structure and continuity

- Start with a concise story bible: premise, themes, protagonist goal, cast/relationship notes, setting rules, and content limits.
- Outline the arc as playable beats and missions. For each beat, record prerequisites, location, objective, outcome, and the state it changes.
- Model branching conversations and missions as explicit choices and state transitions. Include reachability, convergence, and fail/retry paths; do not write branches that silently contradict earlier choices.
- Give each speaking character a distinct, consistent voice. Keep dialogue short enough for its delivery method, readable on target screens, and compatible with localization and subtitles.
- Track names, pronouns, motivations, timeline, facts revealed, and relationship changes in structured source files rather than relying on long chat history.
- Write only the next approved story slice. Do not generate a full game's dialogue before the first mission flow and interaction format have been tested.

## Verification

- Test mission and dialogue graph reachability, required state, choice persistence, and save/load behavior.
- Check that the player always has a clear next objective and that failure/retry cannot soft-lock story state.
- Review dialogue for age-rating fit, continuity, character voice, accessibility, localization length, and unsupported claims about the world.
- Play through representative paths, including important choice branches and recovery paths. Report branches not exercised.

## Token-efficient workflow

Keep the story bible and beat sheet brief. Load only the current chapter/mission and relevant state definitions. Ask for a concise continuity check against changed facts; do not repeatedly include the entire script or regenerate unchanged dialogue.

## Report

Summarize the story/mission scope changed, state and branch checks run, content-rating review, and paths not tested.
