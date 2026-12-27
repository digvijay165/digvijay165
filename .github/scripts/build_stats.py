"""Draw the "GitHub activity" card for the profile README.

Writes activity-dark.svg and activity-light.svg into the folder given on the
command line (default: dist). Replaces the hosted stats cards, which are often
rate-limited and then show as broken images. Runs in GitHub Actions. Uses only
the Python standard library.
"""

import datetime
import json
import os
import sys
import urllib.request

# ---- Edit these -----------------------------------------------------------
USER = "digvijay165"
LEETCODE_USER = "DIGVIJAY5360"
TOP_LANGUAGES = 6          # rows in the languages panel; the rest fold into "Other"
RECENT_REPOS = 6           # rows in the "Recently pushed" list
EXCLUDE = {"digvijay165", "digvijay165.github.io", "cpp-assignments", "priv"}  # repos never listed
SKIP_LANGUAGES = {"Batchfile", "Dockerfile", "PLpgSQL"}  # build/config files, not code I write
# ---------------------------------------------------------------------------

# Colours match the header drawn by build_design.py.
THEMES = {
    "dark": {"bg": "#151b23", "border": "#3d444d", "primary": "#f0f6fc", "muted": "#9198a1",
             "accent": "#4493f8", "track": "#2a313c"},
    "light": {"bg": "#f6f8fa", "border": "#d1d9e0", "primary": "#1f2328", "muted": "#59636e",
              "accent": "#0969da", "track": "#d1d9e0"},
}
SANS = "'Segoe UI', -apple-system, BlinkMacSystemFont, 'Helvetica Neue', 'Noto Sans', Arial, sans-serif"


def graphql(query, **variables):
    request = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": query, "variables": variables}).encode(),
        headers={"Authorization": f"Bearer {os.environ['GITHUB_TOKEN']}", "User-Agent": USER},
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        body = json.load(response)
    if body.get("errors"):
        raise RuntimeError(body["errors"])
    return body["data"]


def load():
    return graphql("""
      query($login: String!) {
        user(login: $login) {
          contributionsCollection {
            totalCommitContributions
            contributionCalendar { totalContributions }
          }
          pullRequests(states: MERGED) { totalCount }
          repositories(ownerAffiliations: OWNER, isFork: false, privacy: PUBLIC, first: 100,
                       orderBy: {field: PUSHED_AT, direction: DESC}) {
            totalCount
            nodes {
              name
              pushedAt
              primaryLanguage { name }
              languages(first: 20, orderBy: {field: SIZE, direction: DESC}) {
                edges { size node { name } }
              }
            }
          }
        }
      }""", login=USER)["user"]


def leetcode():
    """Solved counts by difficulty, e.g. {"All": 57, "Easy": 14, ...}.

    LeetCode sometimes blocks CI runners, so fall back to the counts the last
    successful run saved on the output branch. None if neither is available.
    """
    try:
        request = urllib.request.Request(
            "https://leetcode.com/graphql",
            data=json.dumps({
                "query": "query($u: String!) { matchedUser(username: $u) "
                         "{ submitStats { acSubmissionNum { difficulty count } } } }",
                "variables": {"u": LEETCODE_USER},
            }).encode(),
            headers={"Content-Type": "application/json", "Referer": "https://leetcode.com",
                     "User-Agent": "Mozilla/5.0"},
        )
        with urllib.request.urlopen(request, timeout=30) as response:
            solved = json.load(response)["data"]["matchedUser"]["submitStats"]["acSubmissionNum"]
        return {row["difficulty"]: row["count"] for row in solved}
    except Exception as error:
        print("LeetCode unavailable, using the last saved counts:", error)
    try:
        url = f"https://raw.githubusercontent.com/{USER}/{USER}/output/leetcode.json"
        with urllib.request.urlopen(url, timeout=30) as response:
            return json.load(response)
    except Exception as error:
        print("No saved LeetCode counts either:", error)
        return None


def top_languages(repos):
    sizes = {}
    for repo in repos:
        for edge in repo["languages"]["edges"]:
            name = edge["node"]["name"]
            if name not in SKIP_LANGUAGES:
                sizes[name] = sizes.get(name, 0) + edge["size"]
    total = sum(sizes.values()) or 1
    ranked = sorted(sizes.items(), key=lambda item: item[1], reverse=True)
    rows = [(name, size / total) for name, size in ranked[:TOP_LANGUAGES]]
    other = sum(size for _, size in ranked[TOP_LANGUAGES:])
    if other:
        rows.append(("Other", other / total))
    return rows


def ago(timestamp, now):
    days = (now - datetime.datetime.fromisoformat(timestamp.replace("Z", "+00:00"))).days
    if days < 1:
        return "today"
    if days == 1:
        return "yesterday"
    if days < 30:
        return f"{days} days ago"
    months = days // 30
    return "1 month ago" if months == 1 else f"{months} months ago"


def esc(text):
    return str(text).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def card(theme, data, solved, now):
    t = THEMES[theme]
    repos = data["repositories"]
    langs = top_languages(repos["nodes"])
    recent = [r for r in repos["nodes"] if r["name"] not in EXCLUDE][:RECENT_REPOS]
    contributions = data["contributionsCollection"]["contributionCalendar"]["totalContributions"]
    commits = data["contributionsCollection"]["totalCommitContributions"]
    merged = data["pullRequests"]["totalCount"]
    stats = [
        (f"{contributions:,}", "contributions, last year"),
        (f"{commits:,}", "commits, last year"),
        (f"{merged:,}", "pull requests merged"),
        (f"{solved['All']:,}", "LeetCode solved") if solved
        else (f"{repos['totalCount']:,}", "public repositories"),
    ]

    w, left, right = 1200, 48, 1152
    row, top = 40, 232
    h = top + row * max(len(langs), len(recent)) + 22
    label = (f"GitHub activity for {USER}: " + ", ".join(f"{value} {name}" for value, name in stats)
             + ". Top languages: " + ", ".join(f"{name} {share:.0%}" for name, share in langs) + ".")
    out = []
    add = out.append
    add(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
        f'role="img" aria-label="{esc(label)}" font-family="{SANS}">')
    add(f'  <rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="16" fill="{t["bg"]}" '
        f'stroke="{t["border"]}" stroke-width="1.5"/>')

    for i, (value, name) in enumerate(stats):
        x = left + i * 282
        add(f'  <text x="{x}" y="80" font-size="44" font-weight="700" fill="{t["primary"]}">{esc(value)}</text>')
        add(f'  <text x="{x}" y="112" font-size="20" fill="{t["muted"]}">{esc(name)}</text>')
    add(f'  <path d="M{left} 144H{right}" stroke="{t["border"]}" stroke-width="1.5"/>')

    # Recently pushed repositories
    edge = 610
    add(f'  <text x="{left}" y="190" font-size="21" font-weight="600" fill="{t["primary"]}">Recently pushed</text>')
    for i, repo in enumerate(recent):
        y = top + i * row
        add(f'  <text x="{left}" y="{y}" font-size="20" fill="{t["primary"]}">{esc(repo["name"])}</text>')
        add(f'  <text x="{edge}" y="{y}" text-anchor="end" font-size="18" fill="{t["muted"]}">'
            f'{ago(repo["pushedAt"], now)}</text>')

    # Top languages: share of all code in public repos
    px, bar, bar_w = 680, 830, 230
    add(f'  <text x="{px}" y="190" font-size="21" font-weight="600" fill="{t["primary"]}">Languages, by share of code</text>')
    for i, (name, share) in enumerate(langs):
        y = top + i * row
        add(f'  <text x="{px}" y="{y}" font-size="20" fill="{t["primary"]}">{esc(name)}</text>')
        add(f'  <rect x="{bar}" y="{y - 11}" width="{bar_w}" height="8" rx="4" fill="{t["track"]}"/>')
        add(f'  <rect x="{bar}" y="{y - 11}" width="{max(8, share * bar_w):.1f}" height="8" rx="4" fill="{t["accent"]}"/>')
        add(f'  <text x="{right}" y="{y}" text-anchor="end" font-size="18" fill="{t["muted"]}">{share * 100:.1f}%</text>')

    add("</svg>")
    return "\n".join(out) + "\n"


def main():
    folder = sys.argv[1] if len(sys.argv) > 1 else "dist"
    os.makedirs(folder, exist_ok=True)
    data = load()
    solved = leetcode()
    now = datetime.datetime.now(datetime.timezone.utc)
    for theme in THEMES:
        path = os.path.join(folder, f"activity-{theme}.svg")
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(card(theme, data, solved, now))
        print("wrote", path)
    if solved:
        with open(os.path.join(folder, "leetcode.json"), "w", encoding="utf-8") as f:
            json.dump(solved, f)


if __name__ == "__main__":
    main()
