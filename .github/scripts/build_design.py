"""Draw the profile README's header and link buttons, in dark and light versions.

Edit the content below and run:  python .github/scripts/build_design.py
The SVGs land in assets/ and are committed. Everything else on the page is plain
Markdown in README.md. (The activity card is drawn daily by build_stats.py.)
Uses only the Python standard library. Fonts are system fonts, because GitHub
shows these SVGs as images, which can't load web fonts.
"""

import os

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
ASSETS = os.path.join(ROOT, "assets")

# ---- Content --------------------------------------------------------------
NAME = "Digvijay Singh"
ROLE = "Full-stack developer"
STUDY = "B.Tech, AI and Data Science, RTU Kota"
STATUS = "Open to internships"
FACTS = [  # big text, small text
    ("10", "live web apps"),
    ("React + Node", "and PostgreSQL"),
    ("Java", "systems from scratch"),
]
BUTTONS = [  # file name, label, icon, primary
    ("portfolio", "Portfolio", "globe", True),
    ("email", "Email", "mail", False),
    ("linkedin", "LinkedIn", "linkedin", False),
    ("leetcode", "LeetCode", "code", False),
]
# ---------------------------------------------------------------------------

THEMES = {
    "dark": {"bg": "#151b23", "border": "#3d444d", "primary": "#f0f6fc", "muted": "#9198a1",
             "accent": "#4493f8", "good": "#3fb950", "solid": "#1f6feb"},
    "light": {"bg": "#f6f8fa", "border": "#d1d9e0", "primary": "#1f2328", "muted": "#59636e",
              "accent": "#0969da", "good": "#1a7f37", "solid": "#0969da"},
}
SANS = "'Segoe UI', -apple-system, BlinkMacSystemFont, 'Helvetica Neue', 'Noto Sans', Arial, sans-serif"

ICONS = {  # 24x24
    "globe": '<g fill="none" stroke="{c}" stroke-width="2" stroke-linecap="round"><circle cx="12" cy="12" r="9"/><ellipse cx="12" cy="12" rx="4" ry="9"/><path d="M3 12h18"/></g>',
    "mail": '<g fill="none" stroke="{c}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3.5 7l8.5 6 8.5-6"/></g>',
    "linkedin": '<path fill="{c}" d="M20.447 20.452h-3.554v-5.569c0-1.328-.027-3.037-1.852-3.037-1.853 0-2.136 1.445-2.136 2.939v5.667H9.351V9h3.414v1.561h.046c.477-.9 1.637-1.85 3.37-1.85 3.601 0 4.267 2.37 4.267 5.455v6.286zM5.337 7.433a2.062 2.062 0 1 1 0-4.125 2.062 2.062 0 0 1 0 4.125zm1.782 13.019H3.555V9h3.564v11.452zM22.225 0H1.771C.792 0 0 .774 0 1.729v20.542C0 23.227.792 24 1.771 24h20.451C23.2 24 24 23.227 24 22.271V1.729C24 .774 23.2 0 22.222 0h.003z"/>',
    "code": '<g fill="none" stroke="{c}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M8 7l-5 5 5 5M16 7l5 5-5 5M14 4.5l-4 15"/></g>',
}


def esc(text):
    return str(text).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


def svg(width, height, label, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" '
            f'height="{height}" role="img" aria-label="{esc(label)}" font-family="{SANS}">\n{body}\n</svg>\n')


def hero(t):
    w, h = 1200, 340
    body = [
        f'  <rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="16" fill="{t["bg"]}" stroke="{t["border"]}" stroke-width="1.5"/>',
        f'  <circle cx="63" cy="67" r="7" fill="{t["good"]}"/>',
        f'  <text x="82" y="75" font-size="23" font-weight="600" fill="{t["good"]}">{esc(STATUS)}</text>',
        f'  <text x="52" y="174" font-size="82" font-weight="700" letter-spacing="-2" fill="{t["primary"]}">{esc(NAME)}</text>',
        f'  <text x="56" y="232" font-size="32" font-weight="600" fill="{t["accent"]}">{esc(ROLE)}</text>',
        f'  <text x="56" y="278" font-size="24" fill="{t["muted"]}">{esc(STUDY)}</text>',
        f'  <path d="M836 56V284" stroke="{t["border"]}" stroke-width="1.5"/>',
    ]
    for i, (big, small) in enumerate(FACTS):
        y = 84 + i * 82
        body.append(f'  <text x="880" y="{y}" font-size="30" font-weight="700" fill="{t["primary"]}">{esc(big)}</text>')
        body.append(f'  <text x="880" y="{y + 30}" font-size="21" fill="{t["muted"]}">{esc(small)}</text>')
    facts = ", ".join(f"{big} {small}" for big, small in FACTS)
    return svg(w, h, f"{NAME}. {ROLE}. {STUDY}. {STATUS}. {facts}.", "\n".join(body))


def button(t, label, icon, primary):
    h, w = 40, round(16 + 18 + 9 + len(label) * 8.6 + 16)
    ink = "#ffffff" if primary else t["primary"]
    fill, stroke = (t["solid"], t["solid"]) if primary else (t["bg"], t["border"])
    body = (f'  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="8" fill="{fill}" stroke="{stroke}"/>\n'
            f'  <svg x="16" y="11" width="18" height="18" viewBox="0 0 24 24">{ICONS[icon].format(c=ink)}</svg>\n'
            f'  <text x="43" y="25.5" font-size="15.5" font-weight="600" fill="{ink}">{esc(label)}</text>')
    return svg(w, h, label, body)


def write(path, content):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(content)


def main():
    for theme, t in THEMES.items():
        write(os.path.join(ASSETS, f"hero-{theme}.svg"), hero(t))
        for name, label, icon, primary in BUTTONS:
            write(os.path.join(ASSETS, "buttons", f"{name}-{theme}.svg"), button(t, label, icon, primary))
    print("assets written")


if __name__ == "__main__":
    main()
