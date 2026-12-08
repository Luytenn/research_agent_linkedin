#!/usr/bin/env python3
"""Render a 16:9 (1920x1080) LinkedIn card locally with Pillow. No third-party APIs.

Usage:
  python3 scripts/generate_image.py \
    --title "531 sites are trying to trick AI coding agents" \
    --subtitle "Indirect prompt injection goes after your git remotes" \
    --category "AI Agents" --tags "Prompt Injection,AI Security,Claude Code" \
    --out output/2026-12-08/generated_image.png

Exit codes: 0 success, 1 render error, 2 Pillow missing.
"""
import argparse
import hashlib
import json
import os
import random
import sys

try:
    from PIL import Image, ImageDraw, ImageFont
except ImportError:
    print("Pillow is not installed (pip install pillow)", file=sys.stderr)
    sys.exit(2)

WIDTH, HEIGHT = 1920, 1080
MARGIN = 120
CONTENT_WIDTH = 1180  # left column; the right side holds the motif

# Accent colours per category (background stays dark navy for a consistent series look).
ACCENTS = {
    "ai": (94, 234, 212),             # teal
    "ai agents": (129, 140, 248),     # indigo
    "claude": (244, 162, 97),         # warm orange
    "android": (61, 220, 132),        # Android green
    "kotlin/compose": (167, 139, 250),  # violet
    "automation": (56, 189, 248),     # sky
}
DEFAULT_ACCENT = (94, 234, 212)
BG_TOP, BG_BOTTOM = (11, 18, 38), (20, 33, 66)
TEXT_PRIMARY, TEXT_SECONDARY = (241, 245, 249), (148, 163, 184)

FONT_CANDIDATES = {
    "bold": [
        "/usr/share/fonts/opentype/inter/Inter-Bold.otf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
        "C:/Windows/Fonts/segoeuib.ttf",
        "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
    ],
    "regular": [
        "/usr/share/fonts/opentype/inter/Inter-Regular.otf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
        "C:/Windows/Fonts/segoeui.ttf",
        "/System/Library/Fonts/Supplemental/Arial.ttf",
    ],
}


def font(weight, size):
    for path in FONT_CANDIDATES[weight]:
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default(size=size)


def wrap(draw, text, fnt, max_width):
    lines, line = [], ""
    for word in text.split():
        candidate = f"{line} {word}".strip()
        if draw.textlength(candidate, font=fnt) <= max_width:
            line = candidate
        else:
            if line:
                lines.append(line)
            line = word
    if line:
        lines.append(line)
    return lines


def fit_title(draw, text, max_width, max_lines=4):
    for size in range(96, 47, -4):
        fnt = font("bold", size)
        lines = wrap(draw, text, fnt, max_width)
        if len(lines) <= max_lines:
            return fnt, lines, size
    fnt = font("bold", 48)
    return fnt, wrap(draw, text, fnt, max_width)[:max_lines], 48


def gradient(img):
    draw = ImageDraw.Draw(img)
    for y in range(HEIGHT):
        t = y / (HEIGHT - 1)
        color = tuple(int(BG_TOP[i] + (BG_BOTTOM[i] - BG_TOP[i]) * t) for i in range(3))
        draw.line([(0, y), (WIDTH, y)], fill=color)


def network_motif(img, accent, seed):
    """Deterministic node graph on the right side, seeded by the title."""
    rng = random.Random(seed)
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    x0 = CONTENT_WIDTH + MARGIN + 40
    nodes = [(rng.randint(x0, WIDTH - 60), rng.randint(80, HEIGHT - 80)) for _ in range(26)]
    max_link = 260
    for i, (ax, ay) in enumerate(nodes):
        for bx, by in nodes[i + 1:]:  # 26 nodes: O(n^2) is trivial here
            dist = ((ax - bx) ** 2 + (ay - by) ** 2) ** 0.5
            if dist < max_link:
                alpha = int(110 * (1 - dist / max_link))
                d.line([(ax, ay), (bx, by)], fill=accent + (alpha,), width=2)
    for x, y in nodes:
        r = rng.choice((5, 7, 9))
        d.ellipse([x - r * 2.4, y - r * 2.4, x + r * 2.4, y + r * 2.4], fill=accent + (28,))
        d.ellipse([x - r, y - r, x + r, y + r], fill=accent + (230,))
    img.alpha_composite(layer)


def render(title, subtitle, category, tags, footer, out):
    accent = ACCENTS.get(category.strip().lower(), DEFAULT_ACCENT)
    seed = int(hashlib.sha256(title.encode()).hexdigest(), 16) % (2 ** 32)

    img = Image.new("RGBA", (WIDTH, HEIGHT))
    gradient(img)
    network_motif(img, accent, seed)
    draw = ImageDraw.Draw(img)

    y = MARGIN
    # Category label with accent bar
    draw.rectangle([MARGIN, y, MARGIN + 12, y + 44], fill=accent)
    draw.text((MARGIN + 32, y + 2), category.upper(), font=font("bold", 34), fill=accent)
    y += 110

    title_font, title_lines, size = fit_title(draw, title, CONTENT_WIDTH)
    line_h = int(size * 1.18)
    for line in title_lines:
        draw.text((MARGIN, y), line, font=title_font, fill=TEXT_PRIMARY)
        y += line_h
    y += 30

    if subtitle:
        sub_font = font("regular", 42)
        for line in wrap(draw, subtitle, sub_font, CONTENT_WIDTH)[:3]:
            draw.text((MARGIN, y), line, font=sub_font, fill=TEXT_SECONDARY)
            y += 56

    # Tag chips along the bottom
    chip_font = font("bold", 30)
    x, chip_y = MARGIN, HEIGHT - MARGIN - 64
    for tag in tags[:5]:
        label = f"#{tag.replace(' ', '')}"
        w = draw.textlength(label, font=chip_font) + 48
        if x + w > CONTENT_WIDTH + MARGIN:
            break
        draw.rounded_rectangle([x, chip_y, x + w, chip_y + 60], radius=30, outline=accent, width=3)
        draw.text((x + 24, chip_y + 12), label, font=chip_font, fill=TEXT_PRIMARY)
        x += w + 20

    if footer:
        f = font("regular", 28)
        draw.text((WIDTH - MARGIN - draw.textlength(footer, font=f), HEIGHT - 70), footer,
                  font=f, fill=TEXT_SECONDARY)

    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    img.convert("RGB").save(out, "PNG", optimize=True)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--title", required=True, help="Main headline (short, ~4-12 words)")
    p.add_argument("--subtitle", default="", help="One-line supporting idea")
    p.add_argument("--category", default="AI", help="AI | AI Agents | Claude | Android | Kotlin/Compose | Automation")
    p.add_argument("--tags", default="", help="Comma-separated, max 5")
    p.add_argument("--footer", default="", help="Optional small text bottom-right, e.g. 'Source: Unit 42'")
    p.add_argument("--out", required=True)
    a = p.parse_args()
    tags = [t.strip() for t in a.tags.split(",") if t.strip()]
    try:
        render(a.title, a.subtitle, a.category, tags, a.footer, a.out)
    except Exception as e:  # report, never fake
        print(f"Render error: {e}", file=sys.stderr)
        sys.exit(1)
    print(json.dumps({"provider": "local/pillow", "path": a.out, "size": [WIDTH, HEIGHT]}))


if __name__ == "__main__":
    main()
