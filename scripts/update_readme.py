#!/usr/bin/env python3
"""Refresh the "Just pushed" block of README.md from the GitHub API.

Run by .github/workflows/readme.yml every day. You can also run it by hand:
    GITHUB_USER=Anamijames python scripts/update_readme.py
"""
import json
import os
import re
import sys
import urllib.error
import urllib.request
from datetime import datetime, timezone

USER = os.environ.get("GITHUB_USER", "Anamijames")
TOKEN = os.environ.get("GITHUB_TOKEN")
README = "README.md"
LIMIT = 5

# Repos that should never appear in the list. Add a name here to hide a repo.
EXCLUDE = {USER, f"{USER}.github.io"}

START, END = "<!-- RECENT:START -->", "<!-- RECENT:END -->"


def fetch_repos():
    url = (
        f"https://api.github.com/users/{USER}/repos"
        "?sort=pushed&direction=desc&per_page=30&type=owner"
    )
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "profile-readme"}
    if TOKEN:
        headers["Authorization"] = f"Bearer {TOKEN}"
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=30) as r:
            return json.load(r)
    except urllib.error.HTTPError as err:
        sys.exit(f"GitHub API returned {err.code} {err.reason}. README left unchanged.")


def ago(iso):
    then = datetime.fromisoformat(iso.replace("Z", "+00:00"))
    days = (datetime.now(timezone.utc) - then).days
    if days <= 0:
        return "today"
    if days == 1:
        return "yesterday"
    if days < 30:
        return f"{days} days ago"
    months = days // 30
    if months < 12:
        return f"{months} month{'s' if months > 1 else ''} ago"
    years = days // 365
    return f"{years} year{'s' if years > 1 else ''} ago"


def render(repos):
    rows = []
    for repo in repos:
        if repo["fork"] or repo["archived"] or repo["name"] in EXCLUDE:
            continue
        desc = (repo["description"] or "No description yet.").strip()
        meta = ", ".join(x for x in (repo["language"], f"pushed {ago(repo['pushed_at'])}") if x)
        rows.append(f"- [**{repo['name']}**]({repo['html_url']}): {desc} <sub>({meta})</sub>")
        if len(rows) == LIMIT:
            break
    return "\n".join(rows) if rows else "_Nothing pushed recently._"


def main():
    with open(README, encoding="utf-8") as f:
        text = f.read()
    if START not in text or END not in text:
        sys.exit(f"Markers {START} / {END} not found in {README}")
    block = f"{START}\n{render(fetch_repos())}\n{END}"
    new = re.sub(re.escape(START) + r".*?" + re.escape(END), lambda _: block, text, flags=re.S)
    if new != text:
        with open(README, "w", encoding="utf-8") as f:
            f.write(new)
        print("README updated")
    else:
        print("No change")


if __name__ == "__main__":
    main()
