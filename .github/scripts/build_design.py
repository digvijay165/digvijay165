"""Draw the profile README's tiles: hero, buttons, focus strip, section headers,
project cards, toolbox and footer, each in a dark and a light version.

Edit the content below and run:  python .github/scripts/build_design.py
The SVGs land in assets/ and are committed. (The activity card is drawn
separately, every day, by build_stats.py.) Uses only the Python standard library.

Look: brutalist and monochrome. Sharp corners, hard 2px borders, solid offset
shadows, bold DIN-style headings and one blue accent. Fonts are system fonts
only, because GitHub shows these SVGs as images, which can't load web fonts.
"""

import base64
import os

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
ASSETS = os.path.join(ROOT, "assets")

# ---- Content --------------------------------------------------------------
NAME = "Digvijay Singh"
ROLE = "Full-stack developer and CS student in Kota, India"
BIO = ["I build web apps for everyday work in India: forms,",
       "billing, legal help and travel. And systems in plain Java."]
HINDI = "हिंदी और अंग्रेज़ी, दोनों में चलने वाले ऐप।"   # "Apps that work in both Hindi and English."
STATUS = "Open to internships"
NOW = "Now building an AI assistant that fills forms by voice"
EMAIL = "digvijaysingh5360@gmail.com"
LIVE_COUNT = 13

LIVE = [  # the board in the hero: name, what it does, where it runs
    ("Himvoya", "Travel planner", "onrender.com"),
    ("NyayMitra", "Legal help", "workers.dev"),
    ("ResumeIQ", "Resume checker", "workers.dev"),
    ("ForgeFlow", "GST billing", "pages.dev"),
    ("Shelfspace", "Book library", "vercel.app"),
    ("Terra Trust", "Land records", "onrender.com"),
    ("Little Lantern", "Café orders", "onrender.com"),
]

BUTTONS = [  # name, label, icon, icon colour (dark, light), primary
    ("portfolio", "Portfolio", "globe", None, True),
    ("email", "Email", "mail", ("#93c5fd", "#1d4ed8"), False),
    ("linkedin", "LinkedIn", "linkedin", ("#60a5fa", "#0a66c2"), False),
    ("leetcode", "LeetCode", "code", ("#fbbf24", "#b45309"), False),
    ("instagram", "Instagram", "instagram", ("#f9a8d4", "#be185d"), False),
]

FOCUS = [  # icon, title, text
    ("layers", "Apps people use",
     "Complete web apps, shipped and live: React front ends, Node and Express APIs, PostgreSQL."),
    ("cpu", "Systems from scratch",
     "A Redis-compatible server in plain Java: one NIO event loop, RESP pipelining, crash-safe persistence."),
    ("target", "Problem solving",
     "Data structures and algorithms in C++ and Java, and a Smart India Hackathon 2026 prototype."),
]

HEADERS = [  # slug, title, note
    ("work", "Selected work", "Click a card to open it"),
    ("more", "More projects", "Web apps, Python, C++ and DSA"),
    ("toolbox", "Toolbox", "What I reach for"),
    ("activity", "Activity", "Redrawn every day"),
]

PROJECTS = [  # slug, image, title, description, tags, status
    ("ai-assistant", "ai-assistant.webp", "AI Assistant",
     "Talk to it in Hindi or English on a video call. It fills web forms on a live screen, scans IDs, spots fraud messages and asks before submitting.",
     ["React", "Python", "FastAPI", "Groq"], "Runs on your PC"),
    ("nyaymitra", "nyaymitra.webp", "NyayMitra",
     "Free legal help for India: certificates, affidavits, stamp duty, notaries and legal aid, step by step in 10 Indian languages.",
     ["HTML", "CSS", "JavaScript", "Cloudflare"], "Live"),
    ("himvoya", "himvoya.webp", "Himvoya",
     "India-first travel planner: 106 destination guides, 30 Himalayan treks, live weather and a day-by-day trip planner.",
     ["React", "TypeScript", "Express", "SQLite"], "Live"),
    ("resumeiq", "resumeiq.webp", "ResumeIQ",
     "Resume analyzer and builder: an explainable score, ATS checks, job matching, skill gaps and a learning roadmap.",
     ["React", "TypeScript", "Vite", "Cloudflare"], "Live"),
    ("forgeflow", "forgeflow.webp", "ForgeFlow",
     "GST billing, stock and reports for machine-parts workshops. Type a part number, press Enter, done. Works offline.",
     ["JavaScript", "Cloudflare D1", "Supabase Auth"], "Live"),
    ("shelfspace", "shelfspace.webp", "Shelfspace",
     "A cozy book library with a 3D page-turning reader, soft paper sounds and an admin-approved community shelf.",
     ["JavaScript", "Node.js", "PostgreSQL"], "Live"),
    ("terra-trust", "terra-trust.webp", "Terra Trust",
     "Smart India Hackathon 2026: AI-verified land records with khasra search, a map pin and an application tracker, in English and Hindi.",
     ["React", "JavaScript"], "Live"),
    ("mini-redis", "mini-redis.svg", "mini-redis",
     "A Redis-compatible server in plain Java: one NIO event loop, RESP pipelining, 39 commands and crash-safe persistence.",
     ["Java 21", "NIO", "JUnit", "Maven"], "Open source"),
]

TOOLBOX = [  # row label, [(tool, colour)]
    ("Languages", [("TypeScript", "#3178c6"), ("JavaScript", "#f7df1e"), ("Python", "#3776ab"),
                   ("Java", "#ed8b00"), ("C++", "#00599c"), ("SQL", "#94a3b8")]),
    ("Front-end", [("React", "#61dafb"), ("HTML and CSS", "#e34f26"), ("Tailwind", "#38bdf8"),
                   ("Bootstrap", "#7952b3"), ("Three.js", "#94a3b8"), ("Vite", "#a855f7")]),
    ("Back-end", [("Node.js", "#5fa04e"), ("Express", "#94a3b8"), ("FastAPI", "#009688"),
                  ("Django", "#44b78b"), ("Flask", "#94a3b8"), ("REST APIs", "#38bdf8")]),
    ("Data", [("PostgreSQL", "#4169e1"), ("Neon", "#00e599"), ("SQLite", "#0f80cc"),
              ("Supabase", "#3ecf8e"), ("Cloudflare D1", "#f38020"), ("IndexedDB", "#f59e0b")]),
    ("Tools", [("Git", "#f05032"), ("GitHub Actions", "#2088ff"), ("Docker", "#2496ed"),
               ("Vercel", "#94a3b8"), ("Render", "#46e3b7"), ("Playwright", "#2ead33")]),
]
# ---------------------------------------------------------------------------

# Monochrome zinc with one blue accent (UI/UX Pro Max: brutalism, "monochrome + blue accent").
THEMES = {
    "dark": {
        "tile": "#18181b", "sunk": "#111113", "border": "#52525b", "rule": "#3f3f46",
        "shadow": "#3f3f46", "accent_shadow": "#2563eb",
        "primary": "#fafafa", "secondary": "#d4d4d8", "muted": "#a1a1aa",
        "accent": "#60a5fa", "good": "#4ade80",
        "solid": "#fafafa", "on_solid": "#09090b",
    },
    "light": {
        "tile": "#ffffff", "sunk": "#f4f4f5", "border": "#18181b", "rule": "#d4d4d8",
        "shadow": "#18181b", "accent_shadow": "#2563eb",
        "primary": "#09090b", "secondary": "#3f3f46", "muted": "#52525b",
        "accent": "#2563eb", "good": "#15803d",
        "solid": "#18181b", "on_solid": "#ffffff",
    },
}

DISPLAY = "Bahnschrift, 'DIN Alternate', 'DIN Condensed', 'Roboto Condensed', 'Arial Narrow', 'Segoe UI', sans-serif"
SANS = "'Segoe UI', -apple-system, BlinkMacSystemFont, 'Helvetica Neue', Roboto, Arial, sans-serif"
DEVANAGARI = "'Nirmala UI', 'Kohinoor Devanagari', 'Devanagari Sangam MN', 'Noto Sans Devanagari', 'Mangal', sans-serif"

SHADOW = 6     # offset of the solid shadow under a block
STROKE = 2     # border width

ICONS = {  # 24x24 line icons
    "globe": '<g fill="none" stroke="{c}" stroke-width="2" stroke-linecap="round"><circle cx="12" cy="12" r="9"/><ellipse cx="12" cy="12" rx="4" ry="9"/><path d="M3 12h18"/></g>',
    "mail": '<g fill="none" stroke="{c}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="5" width="18" height="14" rx="1"/><path d="M3.5 7l8.5 6 8.5-6"/></g>',
    "linkedin": '<path fill="{c}" d="M20.447 20.452h-3.554v-5.569c0-1.328-.027-3.037-1.852-3.037-1.853 0-2.136 1.445-2.136 2.939v5.667H9.351V9h3.414v1.561h.046c.477-.9 1.637-1.85 3.37-1.85 3.601 0 4.267 2.37 4.267 5.455v6.286zM5.337 7.433a2.062 2.062 0 1 1 0-4.125 2.062 2.062 0 0 1 0 4.125zm1.782 13.019H3.555V9h3.564v11.452zM22.225 0H1.771C.792 0 0 .774 0 1.729v20.542C0 23.227.792 24 1.771 24h20.451C23.2 24 24 23.227 24 22.271V1.729C24 .774 23.2 0 22.222 0h.003z"/>',
    "code": '<g fill="none" stroke="{c}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M8 7l-5 5 5 5M16 7l5 5-5 5M14 4.5l-4 15"/></g>',
    "instagram": '<g fill="none" stroke="{c}" stroke-width="2" stroke-linecap="round"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="0.6" fill="{c}"/></g>',
    "pin": '<g fill="none" stroke="{c}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 21s-7-6.2-7-11.5a7 7 0 0 1 14 0C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/></g>',
    "layers": '<g fill="none" stroke="{c}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3l9 5-9 5-9-5 9-5z"/><path d="M3 13l9 5 9-5"/></g>',
    "cpu": '<g fill="none" stroke="{c}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="5" y="5" width="14" height="14" rx="1"/><rect x="9" y="9" width="6" height="6"/><path d="M9 2v3M15 2v3M9 19v3M15 19v3M2 9h3M2 15h3M19 9h3M19 15h3"/></g>',
    "target": '<g fill="none" stroke="{c}" stroke-width="2" stroke-linecap="round"><circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1.2" fill="{c}"/></g>',
    "spark": '<g fill="none" stroke="{c}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3v4M12 17v4M3 12h4M17 12h4M6 6l2.5 2.5M15.5 15.5L18 18M6 18l2.5-2.5M15.5 8.5L18 6"/></g>',
}


def esc(text):
    return str(text).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


def text_width(text, size, display=False):
    """A generous estimate of rendered width; fonts differ between systems."""
    per = 0.50 if display else 0.53
    wide = sum(1 for ch in text if ch.isupper() or ch in "mwMW@")
    return (len(text) * per + wide * 0.12) * size


def wrap(text, size, width):
    lines, line = [], ""
    for word in text.split():
        trial = f"{line} {word}".strip()
        if line and text_width(trial, size) > width:
            lines.append(line)
            line = word
        else:
            line = trial
    return lines + [line]


def icon(name, colour, x, y, size):
    return (f'<svg x="{x:.0f}" y="{y:.0f}" width="{size}" height="{size}" viewBox="0 0 24 24">'
            + ICONS[name].format(c=colour) + "</svg>")


def data_uri(path):
    mime = "image/svg+xml" if path.endswith(".svg") else "image/webp"
    with open(path, "rb") as f:
        return f"data:{mime};base64," + base64.b64encode(f.read()).decode()


def svg(width, height, label, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" '
            f'height="{height}" role="img" aria-label="{esc(label)}">\n{body}\n</svg>\n')


def block(t, x, y, w, h, fill=None, shadow=None, rx=0):
    """A brutalist block: solid offset shadow, flat fill, hard 2px border."""
    out = []
    if shadow:
        out.append(f'  <rect x="{x + SHADOW}" y="{y + SHADOW}" width="{w}" height="{h}" rx="{rx}" fill="{shadow}"/>')
    out.append(f'  <rect x="{x + STROKE / 2}" y="{y + STROKE / 2}" width="{w - STROKE}" height="{h - STROKE}" rx="{rx}" '
               f'fill="{fill or t["tile"]}" stroke="{t["border"]}" stroke-width="{STROKE}"/>')
    return "\n".join(out)


def tile(t, w, h, shadow=True):
    """The outer tile of a full-width image: leaves room for its shadow."""
    return block(t, 0, 0, w - SHADOW, h - SHADOW, shadow=t["shadow"] if shadow else None)


def hero(t):
    w, h = 1200, 524
    body = [tile(t, w, h)]

    # Left column
    x = 56
    body.append(f'''  <circle cx="{x + 6}" cy="74" r="6" fill="{t["good"]}"/>
  <circle cx="{x + 6}" cy="74" r="6" fill="none" stroke="{t["good"]}" stroke-width="2">
    <animate attributeName="r" values="6;14" dur="2s" repeatCount="indefinite"/>
    <animate attributeName="opacity" values="0.8;0" dur="2s" repeatCount="indefinite"/>
  </circle>
  <text x="{x + 22}" y="80" font-family="{SANS}" font-size="17" font-weight="700" fill="{t["good"]}">{esc(STATUS)}</text>
  <text x="{x - 4}" y="184" font-family="{DISPLAY}" font-size="92" font-weight="700" fill="{t["primary"]}" letter-spacing="-2">{esc(NAME)}</text>
  <rect x="{x}" y="206" width="96" height="8" fill="{t["accent"]}"/>
  <text x="{x}" y="256" font-family="{SANS}" font-size="22" font-weight="600" fill="{t["primary"]}">{esc(ROLE)}</text>''')
    for i, line in enumerate(BIO):
        body.append(f'  <text x="{x}" y="{298 + i * 30}" font-family="{SANS}" font-size="19" fill="{t["muted"]}">{esc(line)}</text>')
    body.append(f'  <text x="{x}" y="380" font-family="{DEVANAGARI}" font-size="20" font-weight="600" fill="{t["secondary"]}">{esc(HINDI)}</text>')
    body.append(f'  <rect x="{x}" y="414" width="560" height="2" fill="{t["rule"]}"/>')
    body.append("  " + icon("pin", t["accent"], x, 438, 20))
    body.append(f'  <text x="{x + 30}" y="454" font-family="{SANS}" font-size="17" fill="{t["secondary"]}">Kota, Rajasthan</text>')
    body.append("  " + icon("spark", t["accent"], x + 200, 438, 20))
    body.append(f'  <text x="{x + 230}" y="454" font-family="{SANS}" font-size="17" fill="{t["secondary"]}">{LIVE_COUNT} live apps</text>')
    body.append(f'  <text x="{x}" y="494" font-family="{SANS}" font-size="17" fill="{t["muted"]}">{esc(NOW)}</text>')

    # Right column: the board of live apps
    bx, by, bw = 690, 48, 438
    row_h, top = 46, 78
    bh = top + row_h * len(LIVE) + 16
    body.append(block(t, bx, by, bw, bh, fill=t["sunk"], shadow=t["accent_shadow"]))
    body.append(f'''  <text x="{bx + 24}" y="{by + 46}" font-family="{DISPLAY}" font-size="26" font-weight="700" fill="{t["primary"]}">Live right now</text>
  <text x="{bx + bw - 24}" y="{by + 46}" text-anchor="end" font-family="{SANS}" font-size="15" fill="{t["muted"]}">{LIVE_COUNT} apps, {len(LIVE)} shown</text>
  <rect x="{bx + STROKE}" y="{by + 66}" width="{bw - 2 * STROKE}" height="2" fill="{t["border"]}"/>''')
    for i, (name, what, host) in enumerate(LIVE):
        y = by + top + i * row_h + 28
        if i:
            body.append(f'  <rect x="{bx + 24}" y="{y - 30}" width="{bw - 48}" height="1" fill="{t["rule"]}"/>')
        body.append(f'  <rect x="{bx + 24}" y="{y - 11}" width="10" height="10" fill="{t["good"]}"/>'
                    f'\n  <text x="{bx + 46}" y="{y}" font-family="{DISPLAY}" font-size="20" font-weight="700" fill="{t["primary"]}">{esc(name)}</text>'
                    f'\n  <text x="{bx + 196}" y="{y}" font-family="{SANS}" font-size="16" fill="{t["secondary"]}">{esc(what)}</text>'
                    f'\n  <text x="{bx + bw - 24}" y="{y}" text-anchor="end" font-family="{SANS}" font-size="14" fill="{t["muted"]}">{esc(host)}</text>')

    label = (f"{NAME}. {ROLE}. {' '.join(BIO)} {STATUS}. {LIVE_COUNT} live apps. {NOW}. "
             f"Live right now: {', '.join(f'{n}, {wh}' for n, wh, _ in LIVE)}.")
    return svg(w, h, label, "\n".join(body))


def button(t, theme, label, icon_name, icon_colours, primary):
    h, icon_size, sh = 44, 18, 4
    w = round(18 + icon_size + 10 + text_width(label, 16) + 22)
    fill = t["solid"] if primary else t["tile"]
    text_colour = t["on_solid"] if primary else t["primary"]
    icon_colour = t["on_solid"] if primary else (icon_colours[0] if theme == "dark" else icon_colours[1])
    body = (f'  <rect x="{sh}" y="{sh}" width="{w}" height="{h}" fill="{t["accent_shadow"] if primary else t["shadow"]}"/>'
            f'\n  <rect x="1" y="1" width="{w - 2}" height="{h - 2}" fill="{fill}" stroke="{t["border"]}" stroke-width="2"/>'
            + "\n  " + icon(icon_name, icon_colour, 18, 13, icon_size)
            + f'\n  <text x="{18 + icon_size + 10}" y="28" font-family="{SANS}" font-size="16" font-weight="700" fill="{text_colour}">{esc(label)}</text>')
    return svg(w + sh, h + sh, label, body)


def focus(t):
    w, h, pad, gap = 1200, 250, 40, 24
    inner = w - SHADOW
    col = (inner - 2 * pad - 2 * gap) / 3
    body = [tile(t, w, h)]
    for i, (name, title, text) in enumerate(FOCUS):
        x = pad + i * (col + gap)
        if i:
            body.append(f'  <rect x="{x - gap / 2 - 1:.0f}" y="{STROKE}" width="2" height="{h - SHADOW - 2 * STROKE}" fill="{t["border"]}"/>')
        body.append("  " + icon(name, t["accent"], x, 42, 28))
        body.append(f'  <text x="{x:.0f}" y="112" font-family="{DISPLAY}" font-size="28" font-weight="700" fill="{t["primary"]}">{esc(title)}</text>')
        for j, line in enumerate(wrap(text, 17, col - 16)[:3]):
            body.append(f'  <text x="{x:.0f}" y="{148 + j * 27}" font-family="{SANS}" font-size="17" fill="{t["muted"]}">{esc(line)}</text>')
    label = "What I do. " + " ".join(f"{title}: {text}" for _, title, text in FOCUS)
    return svg(w, h, label, "\n".join(body))


def header(t, title, note):
    w, h = 1200, 92
    tw = text_width(title, 44, display=True)
    body = f'''  <rect x="0" y="16" width="14" height="48" fill="{t["accent"]}"/>
  <text x="30" y="60" font-family="{DISPLAY}" font-size="46" font-weight="700" fill="{t["primary"]}" letter-spacing="-0.5">{esc(title)}</text>
  <text x="{w}" y="58" text-anchor="end" font-family="{SANS}" font-size="17" fill="{t["muted"]}">{esc(note)}</text>
  <rect x="0" y="82" width="{w}" height="2" fill="{t["primary"]}"/>'''
    return svg(w, h, f"{title}. {note}", body)


def project(t, image, title, description, tags, status):
    w, h = 560, 590
    cw, ch = w - SHADOW, h - SHADOW
    fx, fy, fw, fh = STROKE, STROKE, cw - 2 * STROKE, 320
    body = [block(t, 0, 0, cw, ch, shadow=t["shadow"])]
    body.append(f'''  <defs><clipPath id="frame"><rect x="{fx}" y="{fy}" width="{fw}" height="{fh}"/></clipPath></defs>
  <image x="{fx}" y="{fy}" width="{fw}" height="{fh}" preserveAspectRatio="xMidYMin slice" clip-path="url(#frame)" href="{data_uri(os.path.join(ASSETS, "projects", image))}"/>
  <rect x="{STROKE}" y="{fy + fh}" width="{fw}" height="2" fill="{t["border"]}"/>
  <text x="26" y="{fy + fh + 58}" font-family="{DISPLAY}" font-size="36" font-weight="700" fill="{t["primary"]}" letter-spacing="-0.5">{esc(title)}</text>''')
    y = fy + fh + 94
    for line in wrap(description, 17, cw - 52)[:4]:
        body.append(f'  <text x="26" y="{y}" font-family="{SANS}" font-size="17" fill="{t["muted"]}">{esc(line)}</text>')
        y += 26
    by = ch - 30
    body.append(f'  <rect x="{STROKE}" y="{by - 30}" width="{fw}" height="2" fill="{t["rule"]}"/>')
    body.append(f'  <text x="26" y="{by}" font-family="{SANS}" font-size="15" font-weight="600" fill="{t["secondary"]}">{esc(", ".join(tags))}</text>')
    dot = t["good"] if status == "Live" else t["accent"]
    sw = text_width(status, 15)
    body.append(f'  <rect x="{cw - 26 - sw - 20:.0f}" y="{by - 11}" width="10" height="10" fill="{dot}"/>'
                f'\n  <text x="{cw - 26}" y="{by}" text-anchor="end" font-family="{SANS}" font-size="15" font-weight="700" fill="{t["primary"]}">{esc(status)}</text>')
    return svg(w, h, f"{title}: {description} Built with {', '.join(tags)}. {status}.", "\n".join(body))


def toolbox(t):
    w, row_h, top = 1200, 58, 34
    h = top * 2 + row_h * len(TOOLBOX) - 12 + SHADOW
    body = [tile(t, w, h)]
    for r, (group, tools) in enumerate(TOOLBOX):
        y = top + r * row_h
        if r:
            body.append(f'  <rect x="{STROKE}" y="{y - 13}" width="{w - SHADOW - 2 * STROKE}" height="1" fill="{t["rule"]}"/>')
        body.append(f'  <text x="40" y="{y + 26}" font-family="{DISPLAY}" font-size="21" font-weight="700" fill="{t["primary"]}">{esc(group)}</text>')
        x = 220
        for tool, colour in tools:
            body.append(f'  <rect x="{x}" y="{y + 12}" width="12" height="12" fill="{colour}" stroke="{t["border"]}" stroke-width="1"/>'
                        f'\n  <text x="{x + 22}" y="{y + 25}" font-family="{SANS}" font-size="17" font-weight="600" fill="{t["secondary"]}">{esc(tool)}</text>')
            x += round(22 + text_width(tool, 17) + 30)
    label = "Toolbox. " + " ".join(f"{g}: {', '.join(n for n, _ in tools)}." for g, tools in TOOLBOX)
    return svg(w, h, label, "\n".join(body))


def footer(t):
    w, h = 1200, 280
    body = [tile(t, w, h)]
    pill_w = round(text_width(EMAIL, 18) + 84)
    body.append(f'''  <text x="52" y="100" font-family="{DISPLAY}" font-size="56" font-weight="700" fill="{t["primary"]}" letter-spacing="-1">Hiring an intern who ships?</text>
  <text x="56" y="144" font-family="{SANS}" font-size="20" fill="{t["muted"]}">I'm open to internships and collaborations. Email is the fastest way to reach me.</text>
  <rect x="{56 + 5}" y="{178 + 5}" width="{pill_w}" height="56" fill="{t["accent_shadow"]}"/>
  <rect x="57" y="179" width="{pill_w - 2}" height="54" fill="{t["solid"]}" stroke="{t["border"]}" stroke-width="2"/>
  {icon("mail", t["on_solid"], 80, 195, 22)}
  <text x="116" y="213" font-family="{SANS}" font-size="18" font-weight="700" fill="{t["on_solid"]}">{esc(EMAIL)}</text>
  <text x="{w - SHADOW - 48}" y="226" text-anchor="end" font-family="{DEVANAGARI}" font-size="64" font-weight="700" fill="{t["rule"]}">नमस्ते</text>''')
    return svg(w, h, f"Hiring an intern who ships? I'm open to internships and collaborations. Email {EMAIL}", "\n".join(body))


def write(path, content):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(content)


def main():
    for theme, t in THEMES.items():
        write(os.path.join(ASSETS, f"hero-{theme}.svg"), hero(t))
        write(os.path.join(ASSETS, f"focus-{theme}.svg"), focus(t))
        write(os.path.join(ASSETS, f"toolbox-{theme}.svg"), toolbox(t))
        write(os.path.join(ASSETS, f"footer-{theme}.svg"), footer(t))
        for name, label, icon_name, colours, primary in BUTTONS:
            write(os.path.join(ASSETS, "buttons", f"{name}-{theme}.svg"), button(t, theme, label, icon_name, colours, primary))
        for slug, title, note in HEADERS:
            write(os.path.join(ASSETS, "headers", f"{slug}-{theme}.svg"), header(t, title, note))
        for slug, image, title, description, tags, status in PROJECTS:
            write(os.path.join(ASSETS, "cards", f"{slug}-{theme}.svg"),
                  project(t, image, title, description, tags, status))
    print("assets written")


if __name__ == "__main__":
    main()
