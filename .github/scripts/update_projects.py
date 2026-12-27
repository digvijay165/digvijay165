"""Refresh the "Recently published" section of the profile README.

Lists public, non-fork repositories that the README doesn't already feature,
newest first. Only the text
between the PROJECTS markers is rewritten; the rest of the README is untouched.
Runs in GitHub Actions. Uses only the Python standard library.
"""

import datetime
import json
import os
import urllib.request

# ---- Edit these -----------------------------------------------------------
USER = "digvijay165"
# repos never shown in the section
EXCLUDE = {"digvijay165", "digvijay165.github.io", "cpp-assignments", "priv"}
MAX_PROJECTS = 0                   # 0 = show all
SKIP_FEATURED = True               # skip repos already linked elsewhere in the README
# A repo can also be hidden by giving it the topic "hide-from-profile".
# ---------------------------------------------------------------------------

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
README = os.path.join(ROOT, "README.md")
START = "<!-- PROJECTS:START -->"
END = "<!-- PROJECTS:END -->"


def api(path):
    request = urllib.request.Request(
        "https://api.github.com" + path,
        headers={"Accept": "application/vnd.github+json", "User-Agent": USER},
    )
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        request.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(request, timeout=30) as response:
        return json.load(response)


def load_repos(featured=""):
    repos, page = [], 1
    while True:
        batch = api(f"/users/{USER}/repos?type=owner&per_page=100&page={page}")
        repos += batch
        if len(batch) < 100:
            break
        page += 1
    repos = [
        r for r in repos
        if not r["fork"] and not r["archived"] and not r["private"]
        and r["name"] not in EXCLUDE
        and "hide-from-profile" not in r.get("topics", [])
        and not (SKIP_FEATURED and links_to(featured, r["name"]))
    ]
    repos.sort(key=lambda r: r["created_at"], reverse=True)
    return repos[:MAX_PROJECTS] if MAX_PROJECTS else repos


def links_to(text, name):
    """True if text links to this repo (or its GitHub Pages site)."""
    text = text.lower()
    name = name.lower()
    for prefix in (f"github.com/{USER.lower()}/{name}", f"{USER.lower()}.github.io/{name}"):
        at = text.find(prefix)
        while at != -1:
            nxt = text[at + len(prefix):at + len(prefix) + 1]
            if not (nxt.isalnum() or nxt in "-_."):
                return True
            at = text.find(prefix, at + 1)
    return False


def live_url(repo):
    if repo.get("homepage"):
        url = repo["homepage"].strip()
        return url if url.startswith("http") else "https://" + url
    if repo.get("has_pages"):
        return f"https://{USER}.github.io/{repo['name']}/"
    return ""


def cell(text):
    """Make text safe inside a Markdown table cell."""
    text = " ".join((text or "").split())
    return text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace("|", "\\|")


def row(repo):
    words = repo["name"].replace("-", " ").replace("_", " ")
    title = words if words != words.lower() else words.title()
    live = live_url(repo)
    links = ([f"[Live]({live})"] if live else []) + [f"[Source]({repo['html_url']})"]
    return f"| **{cell(title)}** | {cell(repo['description'])} | {'&nbsp;·&nbsp;'.join(links)} |"


def section(repos):
    if not repos:
        return START + "\n" + END
    rows = "\n".join(row(r) for r in repos)
    return f"""{START}

### Recently published

| Project | What it is | Links |
| :-- | :-- | :-- |
{rows}

{END}"""


def main():
    with open(README, encoding="utf-8") as f:
        current = f.read()
    start, end = current.find(START), current.find(END)
    featured = current[:start] + current[end:] if start != -1 and end != -1 else current
    block = section(load_repos(featured))

    if start != -1 and end != -1:
        new = current[:start] + block + current[end + len(END):]
    else:
        new = current.rstrip() + "\n\n---\n\n" + block + "\n"

    if new != current:
        with open(README, "w", encoding="utf-8", newline="\n") as f:
            f.write(new)
        print("README.md updated")
    else:
        print("README.md already up to date")


if __name__ == "__main__":
    main()
