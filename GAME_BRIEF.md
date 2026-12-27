# Game brief

Copy and complete this brief for each game fork. Keep project-specific choices here rather than in the shared skills.

## Concept

- Working title:
- Setting and map area:
- Real or fictional location, with references and source-data constraints:
- Player start location / first spawn:
- Initial playable area from that start point (approximate dimensions, radius, or travel time):
- Which streets, landmarks, routes, and activities must be in the first playable slice:
- What should be deferred to later map-expansion phases:
- Genre and tone:
- Story type or premise desired (for example: mystery, comedy, adventure, crime drama, slice of life, or no main story):
- Main story arc, key characters, relationships, and player choices:
- Core player fantasy:
- Originality constraints / inspirations to avoid copying:

## Gameplay

- Player character and movement:
- Vehicles and traversal:
- Core gameplay loop:
- Missions / activities:
- Multiplayer or single-player:
- Input: keyboard/mouse, touch layout, controller types, remapping/accessibility:
- NPC roles and density (residents, workers, crowds, traffic, mission characters):
- How NPCs should navigate streets, paths, doors, interiors, and obstacles:
- How NPCs should interact with each other and respond to the player:
- NPC schedules, routines, reactions, and behaviors that matter to the story:

## Audience, content, and target platforms

- Intended player age range and primary audience:
- Desired content rating system/region (such as ESRB, PEGI, USK, or other):
- Content boundaries: violence and its depiction, language, frightening themes, substances, and other sensitive topics:
- How should age and audience shape tone, challenge, failure penalties, and accessibility?
- Which platforms should this game support? Choose any: desktop browser (Windows/macOS/Linux), mobile phone browser (Android/iPhone), tablet browser (including iPad), all of these, or other:
- Which platform is the primary target, if not all are equally important?
- Which specific browsers and minimum device capabilities must be supported?
- Should controls and UI adapt between touch, keyboard/mouse, and gamepad?

Treat age and rating as design constraints, not as proof of legal age verification. Do not assume that an adult audience wants more violence. Keep conflict non-graphic and age-appropriate for younger audiences; only include mature themes when explicitly requested and suitable for the chosen rating and platforms.

## Visual direction

- Reference sources and what to study:
- Time of day, weather, season:
- Art style and quality targets:
- Required world detail (terrain, roads, houses/flats, interiors, foliage):
- Which buildings are enterable, and what home/flat layouts, floor counts, shared areas, and interior detail are needed:
- What should be procedural vs hand-authored:

## Technical choices

- Browser(s) and rendering requirements:
- Engine / renderer:
- Language and runtime:
- If undecided, consider plain JavaScript ES modules + Three.js/WebGL 2 and a static-hostable build:
- Coordinate axes and world units:
- Quality/performance targets:
- Minimum and recommended devices:

## World data and assets

- Map data provider and licence:
- Elevation / terrain source and licence:
- Asset sources and licence:
- Downloaded or generated asset libraries/services, per-asset rights, attribution, and data/privacy limits:
- Account/sign-in requirements for selected asset and compute services:
- Data region and date/release:
- Attribution location in game and repository:
- Generator and export formats:

## Setup and verification

- Required software and exact versions:
- Install / first-run commands for Windows:
- Install / first-run commands for macOS:
- Optional asset tools (for example Blender), why they are needed, and exact versions:
- Project paths the AI may read or edit:
- Commands/builds/tests the AI may run automatically:
- Network hosts or data providers the AI may contact:
- Browser automation or local services the AI may start:
- Package/tool installation permissions needed, if any:
- Git permissions: read, branch, commit, push, deploy (choose each explicitly):
- Which of these actions may use the AI tool's auto-approval feature, if available:
- Which actions must always pause for individual approval:
- Maximum unattended run duration, tool-call/iteration budget, and stop conditions:
- Tests and browser checks:
- Visual review views:
- Asset size / deployment limits:
- Known untestable requirements:

## AI workflow and project growth

- Starter-kit source URL and pinned commit:
- Where selected instructions, skills, and tools are installed in the game repository:
- Session or token budget, if the chosen AI tool exposes one:
- AI rate/hourly limits and known reset time (or mark unknown):
- Preapproved fallback AI model/tool if the primary quota is exhausted, and which project data it may receive:
- GitHub Actions minutes, runner availability, or other hosted-compute constraints (or mark unknown):
- Approved alternate CI/development/asset compute services and their quotas:
- Local compute/time limits for builds, renders, asset generation, and tests:
- What should the AI do if a token, rate, time, or runner limit is reached:
- Which equivalent local checks may replace unavailable hosted CI, and what must remain marked unverified:
- Permission plan: requested capabilities, purpose, exact scope, and approval choice for each:
- May the AI continue unattended for a bounded task after this permission plan is approved?
- Which tasks need a stronger primary model, and which bounded tasks can use a lower-cost model:
- When should work be delegated in parallel, and what is the maximum useful number of workers:
- What evidence should be saved as concise handoffs between sessions:
- How should new repeatable needs become skills, scripts, tests, or setup guidance:
- What is the next small, playable expansion after the first vertical slice:
