---
name: ai-orchestration
description: Plan token-efficient, multi-session AI game-development work and decide whether model routing or bounded parallel agents are worth their cost.
---

# AI orchestration and context budget

Use this skill when a task spans multiple sessions, has independent workstreams, approaches a context/token limit, or may benefit from model routing or a parallel critique.

## Permission and autonomy setup

- Before implementation, summarize the planned slice and ask for an itemized permission plan covering only required capabilities: workspace paths, exact commands, named network hosts, local servers/browser automation, optional installs, and Git actions.
- For every capability, state its purpose, scope, and whether it can be avoided. Ask whether the user wants it handled interactively or auto-approved if the platform supports that exact scope.
- Request the user's explicit approval for a bounded unattended run, including allowed actions, maximum duration or iteration/tool-call budget, and stop conditions. An unanswered field or general enthusiasm is not permission; only explicit choices in the permission plan count.
- Use least privilege. Never request blanket auto-approval. Keep destructive actions, access outside the workspace, credentials, external services, publishing/deployment, and permission escalation behind individual approval unless the user explicitly grants a narrow, specific exception.
- If the platform cannot enforce auto-approval scope or runtime limits, state that clearly and continue with interactive approval. Never bypass permission prompts or claim a run can continue unattended when the tool cannot do so.
- Reconfirm if the task, paths, command classes, network hosts, or side effects exceed the approved plan.

## Handle quota and compute limits gracefully

- Before lengthy work, check only limits the selected tools expose: AI context/token budget, message or rate limits, hourly/session caps, GitHub Actions runner/queue/minute status, and local compute/time. Record hidden or unknown limits as unknown; do not infer billing or reset details.
- Split the task into short milestones with a verifiable result. Reserve budget for targeted tests, a clean worktree/status check, and a concise resume handoff instead of using every available token or minute on implementation.
- If a context, token, rate, or time limit is near, stop starting large renders, asset rebuilds, broad scans, or new delegated work. Finish a safe atomic edit if practical, run the smallest valuable local check, and capture completed work, changed paths, exact check results, open issues, and the next command.
- If AI capacity is exhausted, pause rather than repeatedly retrying or switching without approval. Honor documented `Retry-After` or reset guidance. A fallback model/tool may be used only if the user preapproved that fallback and the project data it may receive; otherwise wait for reset or ask.
- For GitHub Actions, distinguish a queued runner from a failed job or exhausted minutes. Use bounded waits and documented retry/backoff; do not create rerun loops. If runners/minutes are unavailable, run equivalent local checks where possible, leave remote CI clearly marked pending/unverified, and resume after capacity returns or after the user approves a specific alternative.
- Never switch to paid/third-party compute, reduce required test coverage, or report success for checks that did not run without explicit authorization and clear disclosure.
- If execution stops unexpectedly, inspect the existing branch and worktree before continuing. Resume from the last verified checkpoint; do not replay completed work or overwrite partial user changes.

## Choose the smallest effective workflow

1. Read the game brief, root agent instructions, and only skills relevant to the current work.
2. Split the task into outcomes, dependencies, and acceptance checks before delegating.
3. Keep one primary agent responsible for the plan, shared files, integration, and final verification.
4. If model selection and reasoning effort are supported, let the primary agent route each bounded task to the least expensive capable model/effort. Escalate when evidence shows the task needs stronger reasoning, domain expertise, high-stakes review, or integration.
5. Delegate only independent tasks whose results can be integrated cleanly. Each worker gets a narrow scope, exact deliverable, relevant context, and a stop condition. Avoid duplicate scans, overlapping edits, and delegating a single end-to-end trace.
6. Start with one worker; add another only when parallelism or a genuinely independent review saves more time/context than coordination costs. Do not swarm routine edits or five-minute investigations.
7. Never claim a model tier, token cap, or privacy guarantee was enforced unless the chosen platform exposes and confirms that control.

## Preserve progress across sessions

- Keep `GAME_BRIEF.md` the concise source of game-specific decisions.
- At a milestone or context handoff, retain only: current objective, completed outcomes, changed paths, commands/results, open risks, and the next bounded action.
- Prefer durable code/tests/docs and short checkpoints over pasting prior transcripts, full generated data, or repeated explanations.
- Search and read only the files needed for the current task. Ask tools for summaries, counts, and focused excerpts instead of entire maps, meshes, logs, or source trees.
- Do not repeat successful checks unless relevant files changed or a failure makes retesting necessary.

## Grow the project deliberately

- Deliver a compact playable slice around the chosen start point before expanding map area, NPC population, story branches, asset detail, or dependencies.
- Break expansion into explicit milestones with a testable acceptance criterion and a visible or playable result.
- When a need repeats, update the smallest existing skill/script/test. Add a new skill only for a stable reusable workflow; synchronize its agent-tool mirrors and update the README index.
- Keep optional heavy tooling (including Blender) out of first-run setup until a selected milestone needs it.

## Report

State which permissions and auto-approval controls were actually granted and available, the approved run limits, observable or unknown AI/compute quotas, work delegated and why, model/effort controls actually used, checks that verified integration, and any checks deferred because capacity ran out.
