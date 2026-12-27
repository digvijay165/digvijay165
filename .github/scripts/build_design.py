"""Draw the profile README's header, link buttons and skill tags.

Edit the content below and run:  python .github/scripts/build_design.py
The SVGs land in assets/ and are committed. Everything else on the page is plain
Markdown in README.md. (The activity card is drawn daily by build_stats.py.)
Logos come from Simple Icons (logos.json).
Uses only the Python standard library. Fonts are system fonts, because GitHub
shows these SVGs as images, which can't load web fonts.
"""

import base64
import json
import os
import re

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
ASSETS = os.path.join(ROOT, "assets")

# ---- Content --------------------------------------------------------------
NAME = "Digvijay Singh"
ROLE = "Full-stack developer"
STUDY = "B.Tech, AI and Data Science, RTU Kota"
STATUS = "Open to internships"
TAGLINE = "10 live web apps, built end to end"
WINDOWS = [  # screenshots in the header, back to front: file, x, y, width
    ("nyaymitra.webp", 800, 44, 370),
    ("resumeiq.webp", 690, 128, 370),
    ("himvoya.webp", 830, 214, 400),
]
BUTTONS = [  # file name, label, icon, primary
    ("portfolio", "Portfolio", "globe", True),
    ("email", "Email", "mail", False),
    ("linkedin", "LinkedIn", "linkedin", False),
    ("leetcode", "LeetCode", "code", False),
]
SKILLS = {  # label: logo name in logos.json, or None for text only
    "TypeScript": "typescript", "JavaScript": "javascript", "Python": "python", "Java": "openjdk",
    "C++": "cplusplus", "SQL": None,
    "React": "react", "HTML": "html5", "CSS": "css", "Tailwind": "tailwindcss",
    "Bootstrap": "bootstrap", "Three.js": "threedotjs", "Vite": "vite",
    "Node.js": "nodedotjs", "Express": "express", "FastAPI": "fastapi", "Django": "django",
    "Flask": "flask", "REST APIs": None,
    "PostgreSQL": "postgresql", "SQLite": "sqlite", "Supabase": "supabase",
    "Cloudflare D1": "cloudflare", "Neon": None, "IndexedDB": None,
    "Git": "git", "GitHub Actions": "githubactions", "Docker": "docker", "Vercel": "vercel",
    "Render": "render", "Playwright": None,
}
# ---------------------------------------------------------------------------

THEMES = {
    "dark": {"bg": "#151b23", "border": "#3d444d", "primary": "#f0f6fc", "muted": "#9198a1",
             "accent": "#4493f8", "good": "#3fb950", "solid": "#1f6feb"},
    "light": {"bg": "#f6f8fa", "border": "#d1d9e0", "primary": "#1f2328", "muted": "#59636e",
              "accent": "#0969da", "good": "#1a7f37", "solid": "#0969da"},
}
SANS = "'Segoe UI', -apple-system, BlinkMacSystemFont, 'Helvetica Neue', 'Noto Sans', Arial, sans-serif"

WIDTHS = {  # letter widths of Segoe UI Semibold, as a share of the font size
    " ": 0.27, "+": 0.69, ".": 0.24, "1": 0.4, "A": 0.67, "B": 0.6, "C": 0.62, "D": 0.72, "E": 0.52,
    "F": 0.5, "G": 0.7, "H": 0.74, "I": 0.29, "J": 0.4, "L": 0.49, "M": 0.92, "N": 0.77, "P": 0.58,
    "Q": 0.76, "R": 0.62, "S": 0.54, "T": 0.55, "V": 0.64, "a": 0.52, "b": 0.6, "c": 0.47, "d": 0.6,
    "e": 0.53, "f": 0.34, "g": 0.6, "h": 0.58, "i": 0.26, "j": 0.26, "k": 0.52, "l": 0.26, "m": 0.89,
    "n": 0.58, "o": 0.6, "p": 0.6, "r": 0.37, "s": 0.43, "t": 0.36, "u": 0.58, "v": 0.51, "w": 0.76,
    "x": 0.5, "y": 0.51,
}

ICONS = {  # 24x24
    "globe": '<g fill="none" stroke="{c}" stroke-width="2" stroke-linecap="round"><circle cx="12" cy="12" r="9"/><ellipse cx="12" cy="12" rx="4" ry="9"/><path d="M3 12h18"/></g>',
    "mail": '<g fill="none" stroke="{c}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3.5 7l8.5 6 8.5-6"/></g>',
    "linkedin": '<path fill="{c}" d="M20.447 20.452h-3.554v-5.569c0-1.328-.027-3.037-1.852-3.037-1.853 0-2.136 1.445-2.136 2.939v5.667H9.351V9h3.414v1.561h.046c.477-.9 1.637-1.85 3.37-1.85 3.601 0 4.267 2.37 4.267 5.455v6.286zM5.337 7.433a2.062 2.062 0 1 1 0-4.125 2.062 2.062 0 0 1 0 4.125zm1.782 13.019H3.555V9h3.564v11.452zM22.225 0H1.771C.792 0 0 .774 0 1.729v20.542C0 23.227.792 24 1.771 24h20.451C23.2 24 24 23.227 24 22.271V1.729C24 .774 23.2 0 22.222 0h.003z"/>',
    "code": '<g fill="none" stroke="{c}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M8 7l-5 5 5 5M16 7l5 5-5 5M14 4.5l-4 15"/></g>',
}


def esc(text):
    return str(text).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


def text_width(text, size):
    return round(sum(WIDTHS.get(c, 0.6) for c in text) * size, 1)


def svg(width, height, label, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" '
            f'height="{height}" role="img" aria-label="{esc(label)}" font-family="{SANS}">\n{body}\n</svg>\n')


def data_uri(name):
    with open(os.path.join(ASSETS, "projects", name), "rb") as f:
        return "data:image/webp;base64," + base64.b64encode(f.read()).decode()


def window(i, image, x, y, w):
    """An app screenshot in a small browser window."""
    bar, h = 26, round(w * 0.6)
    return f'''  <g filter="url(#shadow)">
    <clipPath id="w{i}"><rect x="{x}" y="{y}" width="{w}" height="{h + bar}" rx="12"/></clipPath>
    <g clip-path="url(#w{i})">
      <rect x="{x}" y="{y}" width="{w}" height="{h + bar}" fill="#e8edf5"/>
      <circle cx="{x + 18}" cy="{y + 13}" r="4.5" fill="#a9b6cb"/><circle cx="{x + 34}" cy="{y + 13}" r="4.5" fill="#a9b6cb"/><circle cx="{x + 50}" cy="{y + 13}" r="4.5" fill="#a9b6cb"/>
      <image x="{x}" y="{y + bar}" width="{w}" height="{h}" preserveAspectRatio="xMidYMin slice" href="{data_uri(image)}"/>
    </g>
  </g>'''


def hero():
    w, h = 1200, 440
    windows = "\n".join(window(i, *spec) for i, spec in enumerate(WINDOWS))
    body = f'''  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0a1630"/><stop offset="1" stop-color="#1d4fb8"/></linearGradient>
    <clipPath id="card"><rect width="{w}" height="{h}" rx="18"/></clipPath>
    <filter id="shadow" x="-20%" y="-20%" width="140%" height="150%"><feDropShadow dx="0" dy="12" stdDeviation="16" flood-color="#030a1c" flood-opacity="0.5"/></filter>
  </defs>
  <g clip-path="url(#card)">
  <rect width="{w}" height="{h}" fill="url(#bg)"/>
{windows}
  </g>
  <circle cx="63" cy="83" r="7" fill="#4ade80"/>
  <text x="82" y="91" font-size="24" font-weight="600" fill="#bbf7d0">{esc(STATUS)}</text>
  <text x="52" y="196" font-size="78" font-weight="700" letter-spacing="-2" fill="#ffffff">{esc(NAME)}</text>
  <text x="56" y="256" font-size="34" font-weight="600" fill="#a9cbff">{esc(ROLE)}</text>
  <text x="56" y="330" font-size="25" fill="#dbe7fb">{esc(TAGLINE)}</text>
  <text x="56" y="368" font-size="25" fill="#dbe7fb">{esc(STUDY)}</text>'''
    return svg(w, h, f"{NAME}. {ROLE}. {STATUS}. {TAGLINE}. {STUDY}.", body)


def luminance(colour):
    parts = [int(colour[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    parts = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in parts]
    return 0.2126 * parts[0] + 0.7152 * parts[1] + 0.0722 * parts[2]


def chip(t, label, slug, logos):
    """A skill tag: the technology's logo and its name."""
    h, x, icon = 36, 14, ""
    if slug:
        logo = logos[slug]
        hi, lo = sorted((luminance(logo["hex"]), luminance(t["bg"][1:])), reverse=True)
        colour = "#" + logo["hex"] if (hi + 0.05) / (lo + 0.05) >= 2.2 else t["primary"]
        icon = f'  <svg x="13" y="10" width="16" height="16" viewBox="0 0 24 24"><path fill="{colour}" d="{logo["path"]}"/></svg>\n'
        x = 37
    text = text_width(label, 14.5)
    w = round(x + text + 14)
    body = (f'  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="8" fill="{t["bg"]}" stroke="{t["border"]}"/>\n'
            + icon + f'  <text x="{x}" y="23" textLength="{text}" font-size="14.5" font-weight="600" fill="{t["primary"]}">{esc(label)}</text>')
    return svg(w, h, label, body)


def button(t, label, icon, primary):
    text = text_width(label, 15.5)
    h, w = 40, round(43 + text + 17)
    ink = "#ffffff" if primary else t["primary"]
    fill, stroke = (t["solid"], t["solid"]) if primary else (t["bg"], t["border"])
    body = (f'  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="8" fill="{fill}" stroke="{stroke}"/>\n'
            f'  <svg x="16" y="11" width="18" height="18" viewBox="0 0 24 24">{ICONS[icon].format(c=ink)}</svg>\n'
            f'  <text x="43" y="25.5" textLength="{text}" font-size="15.5" font-weight="600" fill="{ink}">{esc(label)}</text>')
    return svg(w, h, label, body)


def write(path, content):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(content)


def slugify(label):
    return re.sub(r"[^a-z0-9]+", "-", label.lower().replace("+", "p")).strip("-")


def main():
    with open(os.path.join(os.path.dirname(__file__), "logos.json"), encoding="utf-8") as f:
        logos = json.load(f)
    write(os.path.join(ASSETS, "hero.svg"), hero())
    for theme, t in THEMES.items():
        for name, label, icon, primary in BUTTONS:
            write(os.path.join(ASSETS, "buttons", f"{name}-{theme}.svg"), button(t, label, icon, primary))
        for label, slug in SKILLS.items():
            write(os.path.join(ASSETS, "skills", f"{slugify(label)}-{theme}.svg"), chip(t, label, slug, logos))
    print("assets written")


if __name__ == "__main__":
    main()
