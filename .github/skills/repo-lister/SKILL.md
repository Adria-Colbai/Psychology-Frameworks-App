---
name: repo-lister
description: List the GitHub repositories available to the current user.
---

# Repository Lister

## Description
List the user's GitHub repositories, sorted by recent activity.

## Actions
- Run the script using `uv`:
  `uv run .github/skills/repo-lister/scripts/list_repos.py`

## Dependencies
- Requires `uv` installed.
- Requires `GITHUB_TOKEN` in `.env` file.