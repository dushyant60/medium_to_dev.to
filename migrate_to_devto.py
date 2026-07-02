#!/usr/bin/env python3
"""
Migrate Medium articles (as local markdown files with YAML front matter)
to Dev.to, creating them as unpublished drafts.

Usage:
    Create a .env file in the same directory:
        DEVTO_API_KEY="your_dev_to_api_key"
    Or export the environment variable:
        export DEVTO_API_KEY="your_dev_to_api_key"
    Then run:
        python migrate_to_devto.py

Requires: pip install requests pyyaml
"""

import os
import re
import sys
import yaml
import requests

DEVTO_API_URL = "https://dev.to/api/articles"

# Add/remove filenames here as needed
ARTICLE_FILES = [
    "article1_turn_server.md",
    "article2_ai_tools.md",
]


def parse_markdown_with_frontmatter(filepath):
    """Split a markdown file into (front_matter_dict, body_str)."""
    with open(filepath, "r", encoding="utf-8") as f:
        content = f.read()

    match = re.match(r"^---\s*\n(.*?)\n---\s*\n(.*)$", content, re.DOTALL)
    if not match:
        raise ValueError(f"{filepath} is missing YAML front matter (--- ... ---)")

    front_matter_raw, body = match.groups()
    front_matter = yaml.safe_load(front_matter_raw)
    return front_matter, body.strip()


def publish_draft(api_key, front_matter, body):
    tags = front_matter.get("tags", "")
    if isinstance(tags, str):
        tags = [t.strip() for t in tags.split(",") if t.strip()]

    payload = {
        "article": {
            "title": front_matter["title"],
            "published": False,  # always create as draft
            "body_markdown": body,
            "tags": tags,
            "canonical_url": front_matter.get("canonical_url"),
        }
    }

    headers = {
        "api-key": api_key,
        "Content-Type": "application/json",
    }

    resp = requests.post(DEVTO_API_URL, json=payload, headers=headers)

    if resp.status_code == 201:
        data = resp.json()
        print(f"✅ Draft created: {front_matter['title']}")
        print(f"   Edit at: https://dev.to{data.get('path', '')}/edit")
        return True
    else:
        print(f"❌ Failed to create draft for: {front_matter['title']}")
        print(f"   Status: {resp.status_code}")
        print(f"   Response: {resp.text}")
        return False


def load_dotenv(filepath=".env"):
    """Load environment variables from a .env file."""
    if os.path.exists(filepath):
        with open(filepath, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line or line.startswith("#"):
                    continue
                if "=" in line:
                    key, value = line.split("=", 1)
                    key = key.strip()
                    value = value.strip().strip("'").strip('"')
                    os.environ[key] = value


def main():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    
    # Load environment variables from .env if present
    load_dotenv(os.path.join(script_dir, ".env"))

    api_key = os.environ.get("DEVTO_API_KEY")
    if not api_key:
        print("ERROR: Set the DEVTO_API_KEY environment variable or define it in a .env file.")
        print("Option 1: Create a .env file in the same directory:")
        print("  DEVTO_API_KEY=your_api_key_here")
        print("Option 2: Export the environment variable:")
        print('  export DEVTO_API_KEY="your_dev_to_api_key"')
        sys.exit(1)
    results = []

    for filename in ARTICLE_FILES:
        filepath = os.path.join(script_dir, filename)
        if not os.path.exists(filepath):
            print(f"⚠️  Skipping missing file: {filepath}")
            continue

        front_matter, body = parse_markdown_with_frontmatter(filepath)
        success = publish_draft(api_key, front_matter, body)
        results.append((filename, success))

    print("\n--- Summary ---")
    for filename, success in results:
        status = "OK" if success else "FAILED"
        print(f"{status}: {filename}")


if __name__ == "__main__":
    main()
