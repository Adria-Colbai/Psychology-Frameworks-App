---
name: read-issues
description: Fetch open issues from the current GitHub repository.
---

# GitHub Reader

## Description
Use this skill when the user asks about "issues", "tickets", or "tasks" in the repository.

## Actions
- To list issues, run the python script:
    `uv run ./scripts/fetch_issues.py`.
- The script requires a GITHUB_TOKEN environment variable.

## Usage
Run the script using `uv run ./scripts/fetch_issues.py` and output the list of issues to the user in a summarized format.