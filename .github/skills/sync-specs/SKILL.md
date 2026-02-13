---
name: sync-specs
description: Sync specifications (plans, constitution, features) from the 'Architecture' or 'main' branch of the remote GitHub repository to the local workspace.
---

# Specification & Plan Reader

## Description
Use this skill when the user asks to "sync plans", "get constitution", "download features", or "update specifications". This skill automatically fetches the latest versions of architectural artifacts from the remote repository. It prioritizes the `Architecture` branch and falls back to `main` if artifacts are missing.

## Actions
- **Sync Everything (Default):** Downloads plans, constitution, and features.
  `uv run .github/skills/plan-reader/scripts/sync-specs.py`

- **Sync Specific Target:** Downloads only the requested component.
  `uv run .github/skills/plan-reader/scripts/sync-specs.py --target plans`
  `uv run .github/skills/plan-reader/scripts/sync-specs.py --target constitution`
  `uv run .github/skills/plan-reader/scripts/sync-specs.py --target features`

## Dependencies
- **Runtime:** `uv` (handles python dependencies automatically).
- **Environment Variables:**
  - `GITHUB_TOKEN`: A token with repo read access.
  - `GITHUB_REPOSITORY`: The target repository in `owner/repo` format.

## Dependencies
- **Runtime:** `uv` (handles python dependencies automatically).
- **Environment Variables:**
  - `GITHUB_TOKEN`: A token with repo read access.
  - `GITHUB_REPOSITORY`: The target repository in `owner/repo` format.