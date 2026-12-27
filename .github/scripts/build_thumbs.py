"""Frame the project screenshots so they all match.

Reads assets/projects/<name>.webp and writes assets/cards/<name>.webp. Run it by
hand after changing a screenshot:  python .github/scripts/build_thumbs.py
Needs Pillow (pip install pillow).
"""

import os

from PIL import Image, ImageDraw, ImageFilter

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
ASSETS = os.path.join(ROOT, "assets")
PROJECTS = {  # name: background, top-left to bottom-right
    "ai-assistant": ("#4f5bd5", "#1e2a78"),
    "nyaymitra": ("#d9a441", "#96621a"),
    "himvoya": ("#2f9e78", "#0f5a43"),
    "resumeiq": ("#f08a4b", "#b8481f"),
    "forgeflow": ("#2aa5a0", "#0d5c66"),
    "mini-redis": ("#e0565b", "#8f1f33"),
}
TERMINALS = {"mini-redis"}
W, H, SS = 960, 600, 2        # output size; drawn at double size for smooth edges
SIDE, TOP, BAR, RADIUS = 60, 52, 30, 16


def rgb(colour):
    return tuple(int(colour[i:i + 2], 16) for i in (1, 3, 5))


def rounded(size, box, radius):
    mask = Image.new("L", size, 0)
    ImageDraw.Draw(mask).rounded_rectangle(box, radius, fill=255)
    return mask


def frame(name, start, end):
    w, h, side, top, bar, radius = (v * SS for v in (W, H, SIDE, TOP, BAR, RADIUS))
    a, b = rgb(start), rgb(end)
    small = Image.new("RGB", (64, 40))
    small.putdata([tuple(round(p + (q - p) * (x / 63 + y / 39) / 2) for p, q in zip(a, b))
                   for y in range(40) for x in range(64)])
    canvas = small.resize((w, h), Image.BICUBIC)

    box = (side, top, w - side, h + 2 * radius)  # the window runs off the bottom edge
    shadow = rounded((w, h), (box[0], box[1] + 16 * SS, box[2], box[3]), radius)
    shadow = shadow.filter(ImageFilter.GaussianBlur(20 * SS)).point(lambda v: v * 0.45)
    canvas.paste((8, 12, 28), (0, 0), shadow)

    terminal = name in TERMINALS       # already has its own title bar
    window = Image.new("RGB", (w, h), "#0f172a" if terminal else "#eef1f6")
    if terminal:
        bar = 0
    draw = ImageDraw.Draw(window)
    for i in range(0 if terminal else 3):
        x, y, r = side + (22 + i * 18) * SS, top + bar // 2, 5 * SS
        draw.ellipse((x - r, y - r, x + r, y + r), fill="#b4bfd0")
    shot = Image.open(os.path.join(ASSETS, "projects", f"{name}.webp")).convert("RGB")
    width = w - 2 * side
    window.paste(shot.resize((width, round(shot.height * width / shot.width)), Image.LANCZOS), (side, top + bar))
    canvas.paste(window, (0, 0), rounded((w, h), box, radius))

    out = canvas.resize((W, H), Image.LANCZOS).convert("RGBA")
    corners = rounded((w, h), (0, 0, w - 1, h - 1), 20 * SS).resize((W, H), Image.LANCZOS)
    out.putalpha(corners)
    return out


def main():
    os.makedirs(os.path.join(ASSETS, "cards"), exist_ok=True)
    for name, colours in PROJECTS.items():
        frame(name, *colours).save(os.path.join(ASSETS, "cards", f"{name}.webp"), quality=86, method=6)
    print("cards written")


if __name__ == "__main__":
    main()
