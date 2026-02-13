# /// script
# requires-python = ">=3.10"
# dependencies = [
#     "requests",
#     "python-dotenv",
# ]
# ///

import os
import sys
import base64
import argparse
import requests
from dotenv import load_dotenv

# 1. Load Environment Config
load_dotenv()

TOKEN = os.getenv("GITHUB_TOKEN")
REPO = os.getenv("GITHUB_REPOSITORY") 

# 2. Validation
if not TOKEN or not REPO:
    print("Error: GITHUB_TOKEN or GITHUB_REPOSITORY environment variables are missing.")
    sys.exit(1)

HEADERS = {
    "Authorization": f"token {TOKEN}",
    "Accept": "application/vnd.github.v3+json"
}

def sync_file(remote_path, local_path, branch, silent=False):
    """Fetches a single file from remote and saves it locally."""
    url = f"https://api.github.com/repos/{REPO}/contents/{remote_path}"
    params = {'ref': branch}
    
    try:
        response = requests.get(url, headers=HEADERS, params=params)
        
        if response.status_code == 404:
            if not silent:
                print(f"File '{remote_path}' not found on branch '{branch}'.")
            return False

        response.raise_for_status()
        data = response.json()
        
        if 'content' in data:
            file_content = base64.b64decode(data['content']).decode('utf-8')
            
            # Ensure local directory exists
            os.makedirs(os.path.dirname(local_path), exist_ok=True)
            
            with open(local_path, 'w', encoding='utf-8') as f:
                f.write(file_content)
            
            print(f"Saved: {local_path} (from {branch})")
            return True
        else:
            if not silent:
                print(f"Error: Content for {remote_path} is empty.")
            return False

    except Exception as e:
        if not silent:
            print(f"Error syncing file {remote_path}: {e}")
        return False

def sync_directory(remote_dir, local_dir, branch, silent=False):
    """Fetches all files from a remote directory and saves them locally."""
    url = f"https://api.github.com/repos/{REPO}/contents/{remote_dir}"
    params = {'ref': branch}
    if not silent:
        print(f"Listing contents of '{remote_dir}' from branch: {branch}")

    try:
        response = requests.get(url, headers=HEADERS, params=params)
        
        if response.status_code == 404:
            if not silent:
                print(f"Directory '{remote_dir}' not found on branch '{branch}'.")
            return False
        
        response.raise_for_status()
        items = response.json()
        
        # Filter for files only
        files = [item['name'] for item in items if item['type'] == 'file']
        
        if not files:
            if not silent:
                print(f"No files found in '{remote_dir}'.")
            return False

        success_count = 0
        for filename in files:
            remote_file_path = f"{remote_dir}/{filename}"
            local_file_path = os.path.join(local_dir, filename)
            if sync_file(remote_file_path, local_file_path, branch, silent=silent):
                success_count += 1
        
        return success_count > 0

    except Exception as e:
        if not silent:
            print(f"Error listing directory {remote_dir}: {e}")
        return False

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Sync specifications from GitHub.")
    parser.add_argument("--target", choices=["plans", "constitution", "features", "all"], default="all", help="What to sync.")
    args = parser.parse_args()

    # Define targets: (remote_path, local_path, is_dir)
    targets = {
        "plans": (".specs/memory/plans", ".specs/memory/plans", True),
        "constitution": (".specs/memory/constitution.md", ".specs/memory/constitution.md", False),
        "features": (".specs/memory/features.md", ".specs/memory/features.md", False)
    }
    
    # Select which keys to process
    if args.target == "all":
        keys_to_sync = targets.keys()
    else:
        keys_to_sync = [args.target]

    primary_branch = "Architecture"
    fallback_branch = "main"

    print(f"Starting sync (Target: {args.target})...")

    for key in keys_to_sync:
        remote, local, is_dir = targets[key]
        
        # Try Primary Branch
        success = False
        if is_dir:
            success = sync_directory(remote, local, primary_branch, silent=True)
        else:
            success = sync_file(remote, local, primary_branch, silent=True)
            
        if success:
            continue # Successfully synced from primary

        # Try Fallback Branch
        print(f"'{key}' not found on '{primary_branch}', checking '{fallback_branch}'...")
        if is_dir:
            sync_directory(remote, local, fallback_branch)
        else:
            sync_file(remote, local, fallback_branch)

    print("Sync process completed.")
