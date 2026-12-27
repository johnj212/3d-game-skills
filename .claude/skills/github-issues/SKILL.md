---
name: github-issues
description: Convert confirmed 3D game findings into deduplicated, actionable GitHub issues using gh without changing source code.
---

# GitHub issues

## Before creating

Confirm the repository with `gh repo view --json nameWithOwner,url`. Read open issues and search likely duplicates before creating anything.

## Contents

Use a concise subsystem-focused title. Include:

- Goal and affected behavior/platform
- Reproduction or audit evidence
- Current and desired behavior
- Suggested scope
- Testable acceptance criteria
- Known limitations

Do not create tickets for speculative findings unless asked. Remove secrets and personal data.

## After creation

Report every issue number and URL. Do not assign, label, edit, close, commit, or change source code unless separately requested.
