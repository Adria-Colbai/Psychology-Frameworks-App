# /// script
# requires-python = ">=3.10"
# dependencies = [
#     "requests",
#     "python-dotenv",
# ]
# ///

import os
import sys
import requests
from dotenv import load_dotenv

# 1. Load Environment Variables
# By default, load_dotenv looks for .env in the current directory and parents.
load_dotenv()

TOKEN = os.getenv("GITHUB_TOKEN")

# 2. Validation
if not TOKEN:
    print("Error: GITHUB_TOKEN is missing from the environment.")
    print("Make sure you have a .env file in your project root.")
    sys.exit(1)

# 3. API Request
url = "https://api.github.com/user/repos"
headers = {
    "Authorization": f"token {TOKEN}",
    "Accept": "application/vnd.github.v3+json"
}
params = {
    "sort": "updated",
    "direction": "desc",
    "per_page": 20,
    "type": "all"
}

try:
    response = requests.get(url, headers=headers, params=params)
    response.raise_for_status()
    repos = response.json()

    if not repos:
        print("No repositories found.")
    else:
        print(f"Top {len(repos)} Most Recently Updated Repositories:")
        print(f"{'Name':<40} {'Visibility':<12} {'Description'}")
        print("-" * 100)

        for repo in repos:
            name = repo['full_name']
            private = "Private" if repo['private'] else "Public"
            desc = repo['description'] or "No description"
            if len(desc) > 50:
                desc = desc[:47] + "..."
            
            print(f"{name:<40} {private:<12} {desc}")

except Exception as e:
    print(f"Failed to list repositories: {e}")