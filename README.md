# 3D Game Skills

A forkable AI-assisted starter kit for building polished, original GTA-inspired 3D games in the browser.

This project is not tied to a specific map or setting. Keep all generated art, stories, characters, vehicles, interfaces, and brands original. Its quality north star comes from the original game brief: make work that would impress a professional, study real references, then spend most of the effort inspecting and improving the result. Aim for the highest fidelity practical on selected platforms, while treating ambitious photorealism as a measured stretch goal rather than a claim. The initial prompt sets a hard hero-asset bar, measurable mobile budgets, and a visual-first showcase gate before world expansion.

## Start

See [SETUP.md](SETUP.md) for prerequisites, a first-run checklist, Windows/macOS commands, and setup for Codex, Antigravity, and Claude Code. Fill in [GAME_BRIEF.md](GAME_BRIEF.md), then adapt [INITIAL_PROMPT.md](INITIAL_PROMPT.md) to your game.

The shared project rules are in [AGENTS.md](AGENTS.md). Shared agent skills are in [.agents/skills/](.agents/skills/); Claude Code's copy is mirrored under [.claude/skills/](.claude/skills/).

## Use this repo in a game project

**Recommended:** fork this repository for one game and use that fork as the game's working repository. Keep `AGENTS.md`, `GAME_BRIEF.md`, and the selected `.agents/skills/` files at the game repo root so the coding agent can discover and follow them. Build the game's code, tests, assets, and README in that fork.

This repository is currently private. Only users with access can view or fork it (and private forking may depend on organization settings). To let people outside the authorized group use it, the owner must grant access or publish/distribute an accessible template or copy.

When working from a fork, keep `origin` pointed at the game fork and optionally add this repository as `upstream` to receive starter-kit improvements:

```sh
git remote add upstream https://github.com/johnj212/3d-game-skills.git
git fetch upstream
```

Review upstream changes and bring over only the relevant skill, setup, or script updates; do not blindly merge starter-kit changes over game-specific work. Record the upstream URL and the source commit in the game repo's README or brief.

If the game must live in a separate repository, do not rely on a URL alone: most coding agents cannot automatically load skills from an unrelated remote repository. Copy the selected skills into the game repo's root `.agents/skills/` and `.claude/skills/` trees, copy any required tools/tests and their setup notes, and add a short source URL/commit reference to its `AGENTS.md` or README. Keep only the workflows the game actually needs, then run the local mirror check.

## Core skills

- `visual-check`: inspect still frames and consecutive frames for visual and motion defects
- `playtest`: play missions and game systems through browser automation
- `input-controls`: implement a shared keyboard/mouse, touch, and gamepad input layer
- `interior-layouts`: design connected, enterable home and apartment layouts
- `narrative-design`: structure story arcs, mission flow, characters, and dialogue
- `npc-simulation`: build NPC navigation, routines, and social/player interactions
- `ai-orchestration`: budget context and decide when bounded parallel agents help
- `blender-assets`: optional Blender-based procedural asset creation and export
- `mobile-playtest`: test touch, orientation, interrupts, HUD, and mobile performance
- `performance-capture`: capture repeatable benchmark evidence
- `rebuild-assets`: build map/asset blockouts and regenerate derived runtime assets
- `audit-checklist`: perform a repeatable readiness and risk audit
- `release-prep`: verify a branch before review or release
- `github-issues`: convert confirmed findings into actionable GitHub issues

## Quick check

The included scripts and checks need Python 3.10+ and no third-party packages. `tools/find_blender.py` detects Blender via `BLENDER_EXECUTABLE`, `PATH`, and common platform install paths; it is a check only and never installs software.

```sh
python3 tools/check_starter.py
```

On Windows PowerShell use `py -3 tools\check_starter.py`. The repository includes an OSM road/building blockout, home/flat floorplan JSON generator, and OBJ interior blockout exporter; it does not include a finished game engine, terrain package, or interactive interiors.

Blender is optional and is not required by the starter checks. The original reference game used Blender's Python API (`bpy`) for generated vehicles, people, and trees; see [`blender-assets`](.agents/skills/blender-assets/SKILL.md) for a portable workflow and `tools/find_blender.py` for cross-platform executable discovery. Install Blender only if the chosen game needs it.

The initial brief now records intended age/content rating, story type, player spawn, first playable map footprint, NPC needs, AI/compute budgets, requested tool permissions, visual quality gates, and measurable mobile budgets. Before a long unattended run, ask for an itemized, least-privilege permission plan, explicit auto-approval choices where supported, and time/iteration limits. The `ai-orchestration` skill also explains how to checkpoint and resume if AI quotas or GitHub runner capacity run out, without blind retries or unapproved paid fallbacks. Build and visually approve the compact showcase before map expansion. Use `narrative-design` and `npc-simulation` when those systems are in scope; use `ai-orchestration` to decide if parallel workers are worth their context and integration cost.

## Optional / experimental free asset resources

These are optional suggestions, not required dependencies, and have **not been integrated or tested by this starter project**. No account was connected and no assets were downloaded, generated, imported, or used in a game test. Free-plan terms and asset licences can change; the limits below were checked against vendor pages on **2026-12-27**, not verified by exercising those services. “Free” means no charge for the stated offer; it does not necessarily mean unrestricted or commercially reusable. Verify the linked terms and test each choice in your own project.

| Resource | Useful for / free offer | Sign-in needed? | Rights and limits |
|---|---|---|---|
| [Poly Haven](https://polyhaven.com/license) | 3D models, textures, and HDRIs; free library | No account for public downloads | CC0, including commercial use. |
| [ambientCG](https://docs.ambientcg.com/license/) | Materials, textures, and models; free library | No account for public downloads | CC0; attribution is optional. |
| [Kenney](https://kenney.nl/support) | Game-ready props, UI, and asset packs; free packs | No account for free downloads | Asset-page packs are CC0; keep each downloaded pack's license file. |
| [itch.io game assets](https://itch.io/game-assets) | Free and paid asset packs | Varies by creator/download | Check the individual pack's license, attribution, and commercial-use terms; some downloads may require an account or payment. |
| [OpenGameArt](https://opengameart.org/) | Community-created 2D/3D art, music, and sound | Usually no account for public downloads | Licenses vary by item (including CC, GPL, and public-domain options); follow its [license/credit guide](https://opengameart.org/content/faq). |
| [Sketchfab downloads](https://sketchfab.com/features/gltf) | Downloadable 3D models | Free account generally required to download | Model licenses vary; confirm the individual model permits your intended use and attribution. |
| [Godot Asset Library](https://godotengine.org/asset-library/asset) | Free Godot add-ons, tools, demos, and assets | Usually no account for public entries | Engine-specific; each entry has its own license and compatibility. |
| [Blender](https://www.blender.org/) | Make, modify, optimize, and export original assets | No account to download/use locally | Free local software; uses your machine's compute. See the optional `blender-assets` skill. |
| [Meshy Free](https://www.meshy.ai/pricing) | Generate 3D models from prompts or images | Account required | Currently lists 100 monthly credits, up to 10 assets, and CC BY 4.0 licensing with attribution. |
| [Tripo Free](https://www.tripo3d.ai/pricing) | Generate 3D models; free plan lists agent/MCP creation | Account required | Currently lists 200 monthly credits; free models are public and non-commercial, so do not use them in a commercial release without appropriate rights. |

Treat generated meshes as drafts: inspect scale, topology, UVs, materials, collisions, and target-device cost, then clean them up and test them in the game. Record the source, asset ID, licence, attribution, and date in the project's asset manifest. Do not upload private or unreleased material to an asset-generation service unless its access and data terms have been approved.

### Public GitHub projects with game assets or code

Public repositories can generally be browsed, cloned, or downloaded without signing in; a GitHub account is needed to fork, push, or contribute. These are references or sample assets, not complete game starters:

| Project | Useful for | Free access and license notes |
|---|---|---|
| [three.js](https://github.com/mrdoob/three.js) | Browser-based 3D renderer, examples, loaders, and rendering patterns | Public code is MIT; check licenses for individual example media/assets. |
| [Godot demo projects](https://github.com/godotengine/godot-demo-projects) | Small 2D/3D gameplay examples and templates | Public repo; demos are MIT-licensed, but confirm bundled asset notices and use the matching Godot version. |
| [Khronos glTF Sample Assets](https://github.com/KhronosGroup/glTF-Sample-Assets) | Sample models for testing model import, materials, animation, and glTF features | Public downloads; each model has its own license and credit requirements. Best treated as importer/test assets unless its individual license permits game release. |
| [OSM2World](https://github.com/tordanik/OSM2World) | Convert OpenStreetMap data to 3D glTF/GLB/OBJ output | Public MIT-licensed code; underlying OSM data has separate ODbL/attribution requirements. Output is a starting blockout, not finished game art. |

## Optional / experimental hosted compute for builds and assets

These are possible alternatives for tests, development environments, or bounded data/asset jobs; none is configured or integration-tested here. They are not interchangeable, and hosted AI/model inference is not a general-purpose build runner.

| Service | Useful for | Sign-in needed? | Free allowance and limits |
|---|---|---|---|
| [GitHub Actions](https://docs.github.com/en/actions/how-tos/write-workflows/choose-where-workflows-run/choose-the-runner-for-a-job) | CI tests and builds | GitHub account and repository write/workflow permissions | Standard hosted runners are free and unlimited for public repositories. Private repository compute uses the owner's plan allowance and may incur charges after it is used. This starter repository is private; do not make a game public just to obtain free runner time. |
| [GitLab CI](https://docs.gitlab.com/ci/pipelines/compute_minutes/) | An alternative hosted CI runner | GitLab account and project | GitLab.com Free namespaces currently include 400 compute minutes/month; runner type and size affect consumption, and parallel jobs add together. |
| [GitHub Codespaces](https://docs.github.com/en/billing/concepts/product-billing/github-codespaces) | A remote development machine for tests, builds, and small asset jobs | GitHub account | Personal GitHub Free accounts currently include 120 compute hours and 15 GB-month storage. Organization accounts do not get that personal free quota; Codespaces usage is separate from AI model quotas. |
| [Google Colab](https://research.google.com/colaboratory/faq.html) | Interactive notebook tasks, including some data preparation and GPU/TPU experiments | Google account | Free compute is variable, not guaranteed, and runtimes are ephemeral. Its free managed runtime is not for distributed workers, remote-control services, or persistent unattended CI. |
| [Cloudflare Workers AI](https://developers.cloudflare.com/workers-ai/platform/pricing/) | A small custom model-inference feature or asset helper | Cloudflare account | Currently lists 10,000 Neurons/day free. This is model inference, not general CPU/GPU time for builds or Blender renders; some models require paid billing. |

Prefer local tests or a small Linux CI job for routine changes. Trial any hosted option with a small, non-sensitive task first; check usage before launching large renders or asset batches, and label CI as pending if capacity is unavailable. Free limits and eligibility may change; the service owner should confirm current pricing, terms, and data handling before connecting a private game repository.

## Cross-platform map asset starter

The [`rebuild-assets` skill](.claude/skills/rebuild-assets/SKILL.md) now includes a Python starter that downloads bounded OpenStreetMap building/road geometry and exports OBJ blockout meshes. It uses only Python's standard library and runs on Windows and macOS. It is a starting point for a map pipeline, not a complete terrain or finished-building generator.

Example (replace the bounding box with your game's area):

```sh
python3 tools/build_osm_assets.py --bbox 46.85,9.85,46.89,9.90 --out build/map
```

On Windows PowerShell:

```powershell
py -3 tools\build_osm_assets.py --bbox 46.85,9.85,46.89,9.90 --out build\map
```

See the skill for offline-input mode, tests, output files, map attribution, and the pipeline's limitations.

## Interior floorplans

Generate a single home, or a multi-floor apartment building. Layouts are checked for room connectivity and exported as engine-neutral JSON:

```sh
python3 tools/generate_floorplans.py --id house-01 --type home --width 10 --depth 11 --floors 2 --out build/house.json
python3 tools/generate_floorplans.py --id flats-01 --type apartments --width 18 --depth 18 --floors 5 --units-per-floor 4 --out build/flats.json
```

On Windows PowerShell, use `py -3` and Windows-style output paths. For batch generation, provide a compact `--spec` JSON file. Export a selected plan to OBJ walls/floors with door and window openings:

```sh
python3 tools/export_floorplan_obj.py --input build/flats.json --building flats-01 --out build/flats-interior.obj
```

See the [`interior-layouts` skill](.agents/skills/interior-layouts/SKILL.md); this blockout does not cut stairwell holes through floors. The game still needs floor openings, interactive doors, walkable stairs, collision, streaming, and engine integration.

## Free hosting options

For a no-backend 3D browser game, these static hosts are the easiest starting points:

- [Vercel](https://vercel.com/) - Hobby hosting is free for personal projects. It offers fast global delivery, HTTPS, custom domains, Git-based deployments, previews, and no-sign-up temporary deployments. It is a strong default for a React, Vite, or plain static build.
- [Cloudflare Pages](https://pages.cloudflare.com/) - A free static hosting and global CDN option with Git deployments and custom domains. It is particularly attractive for large, public game assets and low-latency delivery.
- [GitHub Pages](https://pages.github.com/) - Free static hosting directly from a public GitHub repository, with optional custom domains. It is the simplest option for an open-source, no-build game or a project already using GitHub Actions. Private repository publishing is limited by GitHub's account and plan rules.
- [Netlify](https://www.netlify.com/) - A free personal tier with Git deployments, deploy previews, global CDN delivery, custom domains, HTTPS, and form/function services. It is useful if the game later needs serverless features.
- [itch.io](https://itch.io/) - Free HTML5 game hosting with a game page, iframe embedding, ZIP uploads, downloads, and discovery. It is a good choice for demos and playtesting, especially when public marketing or donation support matters.
- [Render](https://render.com/) - Static sites are available on a free tier, with managed TLS and custom domains. Static hosting is preferable to a free web service for a game with no backend, because free web services spin down when idle.
- [Firebase Hosting](https://firebase.google.com/docs/hosting) - Free hosting is available through Google's no-cost tier. It is convenient for projects that may later use Firebase authentication, Firestore, Storage, or serverless functions.

### Quick choice

| Use case | Recommended starting point |
|---|---|
| Plain static files and simple automatic deployments | GitHub Pages or Cloudflare Pages |
| Vite or framework-based build with previews | Vercel or Netlify |
| Public game demo and discoverability | itch.io |
| Large assets and global delivery | Cloudflare Pages |
| An open-source project already on GitHub | GitHub Pages |
| Potential Firebase backend later | Firebase Hosting |

### Alternatives

The following are also worth considering:

- [Google Cloud Storage](https://cloud.google.com/storage/docs/hosting-static-website) for static objects and a CDN, depending on Google Cloud's pricing and free-tier eligibility.
- [Amazon S3](https://docs.aws.amazon.com/AmazonS3/latest/userguide/WebsiteHosting.html) with CloudFront for a highly configurable AWS deployment.
- [Azure Static Web Apps](https://azure.microsoft.com/products/app-service/static) for GitHub/Azure DevOps deployments and optional serverless APIs.
- [Cloudinary](https://cloudinary.com/documentation) for hosted media, but not as a complete primary game host.
- [Neocities](https://neocities.org/) for a tiny, free personal demo with deliberate size limits.
- [Surge](https://surge.sh/) for a simple command-line static deployment.
- [Replit](https://replit.com/) or [Glitch](https://glitch.com/) for quick experiments, though neither should be chosen for dependable public game hosting because of usage limits and service lifecycle rules.

### Before choosing

Check the provider's current limits for:

- Repository privacy and build access
- Deploy count, build minutes, bandwidth, and storage
- Maximum file size and total payload size
- Custom-domain and HTTPS support
- CORS, caching, compression, and range-request behavior
- Idle shutdown or cold starts
- Commercial use and account eligibility
- Terms that may change on a free tier

For the most portable setup, keep the game in plain static files with relative paths and no runtime dependency on a particular host.

## Licensing

Use only assets and code whose licences permit the intended use. Preserve copyright notices and credits. Record source, licence, and modifications for every imported asset.
