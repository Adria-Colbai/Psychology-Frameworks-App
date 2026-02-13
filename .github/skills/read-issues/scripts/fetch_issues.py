# /// script
# requires-python = ">=3.10"
# dependencies = [
#     "requests",
#     "python-dotenv",
# ]
# ///

import os
import requests
import sys
from dotenv import load_dotenv

load_dotenv()

# Ensure you have GITHUB_TOKEN set in your environment
TOKEN = os.getenv("GITHUB_TOKEN")
# You might need to dynamically get the repo name, or set it via env
REPO = os.getenv("GITHUB_REPOSITORY")  # e.g., "owner/repo"

if not TOKEN or not REPO:
    print("Error: GITHUB_TOKEN or GITHUB_REPOSITORY environment variables are missing.")
    sys.exit(1)

url = f"https://api.github.com/repos/{REPO}/issues?state=open"
headers = {"Authorization": f"token {TOKEN}", "Accept": "application/vnd.github.v3+json"}

try:
    response = requests.get(url, headers=headers)
    response.raise_for_status()
    issues = response.json()
    
    if not issues:
        print("No open issues found.")
    else:
        print(f"Found {len(issues)} open issues:")
        for issue in issues:
            # Skip pull requests, which are also returned in the issues endpoint
            if 'pull_request' in issue:
                continue
            body = issue.get('body') or ""
            print(f"- #{issue['number']}: {issue['title']}")
            print(f"  Body: {body[:100]}...") # Truncate body for readability
            print("---")
except Exception as e:
    print(f"Failed to fetch issues: {e}")