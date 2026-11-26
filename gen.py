#!/usr/bin/env python3
"""Draw the front page for Wednesday 25 November 2026.

One image, 1024x1024 PNG, 15 stories, every one first reported on
25 November 2026. Written fresh for the news-image-20261125 entry.
Deterministic: running it twice writes identical bytes.
"""

from PIL import Image, ImageDraw, ImageFont
import os

W, H = 1024, 1024

# ---- palette ---------------------------------------------------------
PAPER = (248, 244, 232)
INK = (24, 24, 24)
NAVY = (20, 38, 74)
NAVY_LT = (38, 64, 110)
RED = (179, 38, 30)
GOLD = (197, 146, 44)
GREY = (105, 105, 100)
LINE = (200, 192, 172)
CARD = (255, 253, 247)
WHITE = (255, 255, 255)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


F_TITLE = font("DejaVuSerif-Bold.ttf", 52)
F_DATE = font("DejaVuSans-Bold.ttf", 21)
F_SUB = font("DejaVuSans.ttf", 14)
F_STAT_N = font("DejaVuSans-Bold.ttf", 30)
F_STAT_L = font("DejaVuSans.ttf", 12)
F_KICK = font("DejaVuSans-Bold.ttf", 13)
F_LEAD_H = font("DejaVuSans-Bold.ttf", 21)
F_LEAD_S = font("DejaVuSans.ttf", 14)
F_GRID_H = font("DejaVuSans-Bold.ttf", 15)
F_GRID_S = font("DejaVuSans.ttf", 12)
F_FOOT = font("DejaVuSans.ttf", 11)


# ---- text helpers ----------------------------------------------------
def wrap(draw, text, fnt, max_w):
    """Greedy word wrap using real text widths."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, xy, lines, fnt, fill, leading):
    x, y = xy
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y


def tile(draw, box, bg):
    draw.rounded_rectangle(box, radius=10, fill=bg)


# ---- icons -----------------------------------------------------------
# Each draws a small flat illustration inside the given box (x0,y0,x1,y1).
# All coordinates are computed from the box so icons scale.

def icon_tower(d, b, c):
    x0, y0, x1, y1 = b
    w, h = x1 - x0, y1 - y0
    tile(d, b, (226, 232, 240))
    # skyscraper
    bx0, bx1 = x0 + w * 0.30, x0 + w * 0.62
    by0, by1 = y0 + h * 0.30, y1 - h * 0.06
    d.rectangle([bx0, by0, bx1, by1], fill=(52, 68, 96))
    for r in range(4):
        for col in range(2):
            wx = bx0 + 4 + col * ((bx1 - bx0 - 8) / 2)
            wy = by0 + 5 + r * ((by1 - by0 - 10) / 4)
            d.rectangle([wx, wy, wx + 6, wy + 6], fill=(240, 200, 90))
    # impact burst near the top
    cx, cy = x0 + w * 0.46, y0 + h * 0.22
    for ang in range(0, 360, 45):
        import math
        a = math.radians(ang)
        d.line([cx, cy, cx + 13 * math.cos(a), cy + 13 * math.sin(a)],
               fill=(217, 83, 25), width=3)
    d.ellipse([cx - 5, cy - 5, cx + 5, cy + 5], fill=(217, 83, 25))
    # smoke
    d.ellipse([x0 + w * 0.60, y0 + h * 0.10, x0 + w * 0.78, y0 + h * 0.26],
              fill=(150, 150, 150))


def icon_court(d, b, c):
    x0, y0, x1, y1 = b
    w, h = x1 - x0, y1 - y0
    tile(d, b, (232, 226, 214))
    # pediment
    d.polygon([(x0 + w * 0.08, y0 + h * 0.34), (x0 + w * 0.92, y0 + h * 0.34),
               (x0 + w * 0.50, y0 + h * 0.12)], fill=(120, 84, 50))
    # columns
    for i in range(3):
        cx = x0 + w * (0.22 + i * 0.28)
        d.rectangle([cx - 5, y0 + h * 0.36, cx + 5, y0 + h * 0.82],
                    fill=(240, 234, 214))
    # base + steps
    d.rectangle([x0 + w * 0.10, y0 + h * 0.82, x0 + w * 0.90, y0 + h * 0.90],
                fill=(90, 64, 38))
    # gavel resting on the base
    d.rectangle([x0 + w * 0.60, y0 + h * 0.62, x0 + w * 0.86, y0 + h * 0.70],
                fill=(90, 64, 38))
    d.rectangle([x0 + w * 0.72, y0 + h * 0.70, x0 + w * 0.76, y0 + h * 0.86],
                fill=(90, 64, 38))


def icon_shield(d, b, c):
    x0, y0, x1, y1 = b
    w, h = x1 - x0, y1 - y0
    tile(d, b, (222, 232, 226))
    cx = x0 + w * 0.50
    # shield
    pts = [(cx - w * 0.30, y0 + h * 0.10), (cx + w * 0.30, y0 + h * 0.10),
           (cx + w * 0.30, y0 + h * 0.48), (cx, y0 + h * 0.88),
           (cx - w * 0.30, y0 + h * 0.48)]
    d.polygon(pts, fill=(38, 80, 60))
    # crack
    d.line([(cx - 4, y0 + h * 0.18), (cx + 6, y0 + h * 0.38),
            (cx - 6, y0 + h * 0.55)], fill=(240, 200, 90), width=3)
    # keyhole
    d.ellipse([cx - 5, y0 + h * 0.52, cx + 5, y0 + h * 0.62], fill=WHITE)
    d.polygon([(cx - 3, y0 + h * 0.60), (cx + 3, y0 + h * 0.60),
               (cx + 6, y0 + h * 0.76), (cx - 6, y0 + h * 0.76)], fill=WHITE)


def icon_rocket(d, b, c):
    x0, y0, x1, y1 = b
    w, h = x1 - x0, y1 - y0
    tile(d, b, (222, 228, 242))
    cx = x0 + w * 0.50
    # flame
    d.polygon([(cx - 7, y0 + h * 0.74), (cx + 7, y0 + h * 0.74),
               (cx, y0 + h * 0.92)], fill=(240, 140, 40))
    # body
    d.rounded_rectangle([cx - 11, y0 + h * 0.22, cx + 11, y0 + h * 0.76],
                        radius=10, fill=(240, 240, 240))
    d.polygon([(cx - 11, y0 + h * 0.30), (cx + 11, y0 + h * 0.30),
               (cx, y0 + h * 0.10)], fill=(179, 38, 30))
    d.ellipse([cx - 5, y0 + h * 0.36, cx + 5, y0 + h * 0.48], fill=(90, 160, 220))
    # fins
    d.polygon([(cx - 11, y0 + h * 0.60), (cx - 22, y0 + h * 0.80),
               (cx - 11, y0 + h * 0.78)], fill=(179, 38, 30))
    d.polygon([(cx + 11, y0 + h * 0.60), (cx + 22, y0 + h * 0.80),
               (cx + 11, y0 + h * 0.78)], fill=(179, 38, 30))
    # stars
    for sx, sy in [(0.16, 0.18), (0.84, 0.16), (0.86, 0.82), (0.14, 0.78)]:
        d.ellipse([x0 + w * sx - 2, y0 + h * sy - 2, x0 + w * sx + 2,
                   y0 + h * sy + 2], fill=GOLD)


def icon_shirt(d, b, c):
    x0, y0, x1, y1 = b
    w, h = x1 - x0, y1 - y0
    tile(d, b, (240, 228, 214))
    # t-shirt
    pts = [(x0 + w * 0.30, y0 + h * 0.14), (x0 + w * 0.14, y0 + h * 0.28),
           (x0 + w * 0.26, y0 + h * 0.44), (x0 + w * 0.26, y0 + h * 0.86),
           (x0 + w * 0.74, y0 + h * 0.86), (x0 + w * 0.74, y0 + h * 0.44),
           (x0 + w * 0.86, y0 + h * 0.28), (x0 + w * 0.70, y0 + h * 0.14)]
    d.polygon(pts, fill=(64, 120, 88))
    d.arc([x0 + w * 0.38, y0 + h * 0.10, x0 + w * 0.62, y0 + h * 0.30],
          0, 180, fill=(240, 240, 240), width=3)
    # coins
    for i, (ox, oy) in enumerate([(0.72, 0.68), (0.82, 0.80)]):
        d.ellipse([x0 + w * ox - 8, y0 + h * oy - 8, x0 + w * ox + 8,
                   y0 + h * oy + 8], fill=(212, 160, 44),
                  outline=(140, 100, 20))
        d.text((x0 + w * ox - 3, y0 + h * oy - 6), "$",
               font=font("DejaVuSans-Bold.ttf", 11), fill=(90, 60, 10))


def icon_cargo(d, b, c):
    x0, y0, x1, y1 = b
    w, h = x1 - x0, y1 - y0
    tile(d, b, (232, 226, 214))
    # stacked boxes
    d.rectangle([x0 + w * 0.12, y0 + h * 0.52, x0 + w * 0.48, y0 + h * 0.86],
                fill=(150, 90, 50))
    d.rectangle([x0 + w * 0.52, y0 + h * 0.52, x0 + w * 0.88, y0 + h * 0.86],
                fill=(90, 110, 150))
    d.rectangle([x0 + w * 0.32, y0 + h * 0.20, x0 + w * 0.68, y0 + h * 0.50],
                fill=(64, 120, 88))
    for bx0 in (0.12, 0.52, 0.32):
        d.line([x0 + w * bx0, y0 + h * 0.52, x0 + w * bx0, y0 + h * 0.86],
               fill=(255, 255, 255), width=2)
    # percent badge
    d.ellipse([x0 + w * 0.66, y0 + h * 0.06, x0 + w * 0.94, y0 + h * 0.34],
              fill=RED)
    d.text((x0 + w * 0.72, y0 + h * 0.11), "%",
           font=font("DejaVuSans-Bold.ttf", 15), fill=WHITE)


def icon_flags(d, b, c):
    x0, y0, x1, y1 = b
    w, h = x1 - x0, y1 - y0
    tile(d, b, (222, 234, 240))
    # pole
    d.line([x0 + w * 0.50, y0 + h * 0.16, x0 + w * 0.50, y0 + h * 0.90],
           fill=(90, 90, 90), width=3)
    # flag A (left, blue with stars)
    d.polygon([(x0 + w * 0.50, y0 + h * 0.16), (x0 + w * 0.14, y0 + h * 0.26),
               (x0 + w * 0.50, y0 + h * 0.40)], fill=(30, 60, 140))
    d.ellipse([x0 + w * 0.24, y0 + h * 0.26, x0 + w * 0.30, y0 + h * 0.32],
              fill=WHITE)
    # flag B (right, green/blue)
    d.polygon([(x0 + w * 0.50, y0 + h * 0.40), (x0 + w * 0.86, y0 + h * 0.50),
               (x0 + w * 0.50, y0 + h * 0.64)], fill=(40, 130, 90))
    d.polygon([(x0 + w * 0.50, y0 + h * 0.52), (x0 + w * 0.86, y0 + h * 0.50),
               (x0 + w * 0.50, y0 + h * 0.64)], fill=(30, 90, 160))
    # globe below
    d.ellipse([x0 + w * 0.30, y0 + h * 0.66, x0 + w * 0.70, y0 + h * 0.92],
              fill=(110, 170, 220))
    d.arc([x0 + w * 0.30, y0 + h * 0.66, x0 + w * 0.70, y0 + h * 0.92],
          200, 340, fill=(40, 90, 140), width=2)


def icon_plane(d, b, c):
    x0, y0, x1, y1 = b
    w, h = x1 - x0, y1 - y0
    tile(d, b, (226, 232, 244))
    # sun
    d.ellipse([x0 + w * 0.68, y0 + h * 0.10, x0 + w * 0.86, y0 + h * 0.28],
              fill=(240, 190, 70))
    # fuselage
    d.rounded_rectangle([x0 + w * 0.12, y0 + h * 0.44, x0 + w * 0.84,
                         y0 + h * 0.58], radius=7, fill=(70, 90, 130))
    # tail fin
    d.polygon([(x0 + w * 0.16, y0 + h * 0.46), (x0 + w * 0.26, y0 + h * 0.24),
               (x0 + w * 0.32, y0 + h * 0.46)], fill=(70, 90, 130))
    # wing
    d.polygon([(x0 + w * 0.42, y0 + h * 0.50), (x0 + w * 0.58, y0 + h * 0.78),
               (x0 + w * 0.68, y0 + h * 0.52)], fill=(50, 70, 110))
    # windows
    for i in range(3):
        wx = x0 + w * (0.34 + i * 0.12)
        d.ellipse([wx, y0 + h * 0.48, wx + 5, y0 + h * 0.54], fill=WHITE)
    # runway dashes
    for i in range(3):
        x = x0 + w * (0.18 + i * 0.26)
        d.line([x, y0 + h * 0.88, x + 12, y0 + h * 0.88], fill=GREY, width=2)


def icon_vault(d, b, c):
    x0, y0, x1, y1 = b
    w, h = x1 - x0, y1 - y0
    tile(d, b, (232, 230, 226))
    # safe body
    d.rounded_rectangle([x0 + w * 0.14, y0 + h * 0.18, x0 + w * 0.86,
                         y0 + h * 0.86], radius=8, fill=(90, 100, 116))
    # dial
    cx, cy = x0 + w * 0.50, y0 + h * 0.46
    d.ellipse([cx - 13, cy - 13, cx + 13, cy + 13], fill=(220, 220, 220),
              outline=(60, 60, 60))
    d.line([cx, cy, cx + 8, cy - 6], fill=(60, 60, 60), width=2)
    # keyhole
    d.ellipse([cx - 3, y0 + h * 0.66, cx + 3, y0 + h * 0.72], fill=(40, 40, 40))
    d.rectangle([cx - 2, y0 + h * 0.70, cx + 2, y0 + h * 0.78], fill=(40, 40, 40))
    # warning triangle
    d.polygon([(x0 + w * 0.78, y0 + h * 0.10), (x0 + w * 0.88, y0 + h * 0.26),
               (x0 + w * 0.68, y0 + h * 0.26)], fill=(220, 160, 40))
    d.text((x0 + w * 0.765, y0 + h * 0.15), "!",
           font=font("DejaVuSans-Bold.ttf", 12), fill=(60, 40, 0))

def icon_satellite(d, b, c):
    x0, y0, x1, y1 = b
    w, h = x1 - x0, y1 - y0
    tile(d, b, (224, 226, 240))
    # stars
    for sx, sy in [(0.12, 0.16), (0.88, 0.20), (0.16, 0.82), (0.86, 0.78)]:
        d.ellipse([x0 + w * sx - 2, y0 + h * sy - 2, x0 + w * sx + 2,
                   y0 + h * sy + 2], fill=GOLD)
    # body
    cx, cy = x0 + w * 0.50, y0 + h * 0.50
    d.rectangle([cx - 14, cy - 12, cx + 14, cy + 12], fill=(200, 200, 205),
                outline=(90, 90, 100))
    # panels
    d.rectangle([cx - 36, cy - 9, cx - 16, cy + 9], fill=(40, 80, 160))
    d.rectangle([cx + 16, cy - 9, cx + 36, cy + 9], fill=(40, 80, 160))
    d.line([cx - 36, cy, cx - 16, cy], fill=(120, 170, 220), width=1)
    d.line([cx + 16, cy, cx + 36, cy], fill=(120, 170, 220), width=1)
    # dish
    d.arc([cx - 8, cy - 26, cx + 8, cy - 6], 180, 360, fill=(90, 90, 100),
          width=3)
    d.line([cx, cy - 10, cx, cy - 20], fill=(90, 90, 100), width=2)


def icon_bag(d, b, c):
    x0, y0, x1, y1 = b
    w, h = x1 - x0, y1 - y0
    tile(d, b, (240, 232, 224))
    # bag
    d.polygon([(x0 + w * 0.24, y0 + h * 0.34), (x0 + w * 0.76, y0 + h * 0.34),
               (x0 + w * 0.84, y0 + h * 0.90), (x0 + w * 0.16, y0 + h * 0.90)],
              fill=(179, 38, 30))
    # handles
    d.arc([x0 + w * 0.34, y0 + h * 0.12, x0 + w * 0.66, y0 + h * 0.42],
          180, 360, fill=(90, 40, 30), width=4)
    # price tag
    d.polygon([(x0 + w * 0.62, y0 + h * 0.52), (x0 + w * 0.86, y0 + h * 0.52),
               (x0 + w * 0.86, y0 + h * 0.72), (x0 + w * 0.62, y0 + h * 0.72)],
              fill=WHITE)
    d.text((x0 + w * 0.66, y0 + h * 0.55), "$",
           font=font("DejaVuSans-Bold.ttf", 14), fill=(179, 38, 30))


def icon_chart(d, b, c):
    x0, y0, x1, y1 = b
    w, h = x1 - x0, y1 - y0
    tile(d, b, (226, 236, 228))
    # axes
    d.line([x0 + w * 0.14, y0 + h * 0.16, x0 + w * 0.14, y0 + h * 0.84],
           fill=(60, 60, 60), width=3)
    d.line([x0 + w * 0.14, y0 + h * 0.84, x0 + w * 0.88, y0 + h * 0.84],
           fill=(60, 60, 60), width=3)
    # rising line
    pts = [(x0 + w * 0.18, y0 + h * 0.70), (x0 + w * 0.36, y0 + h * 0.62),
           (x0 + w * 0.50, y0 + h * 0.66), (x0 + w * 0.68, y0 + h * 0.40),
           (x0 + w * 0.84, y0 + h * 0.26)]
    d.line(pts, fill=(179, 38, 30), width=4, joint="curve")
    # arrow head
    d.polygon([(x0 + w * 0.84, y0 + h * 0.26), (x0 + w * 0.72, y0 + h * 0.26),
               (x0 + w * 0.82, y0 + h * 0.40)], fill=(179, 38, 30))
    # bars
    for i, bh in enumerate([0.18, 0.30, 0.24, 0.44]):
        bx = x0 + w * (0.24 + i * 0.16)
        d.rectangle([bx, y0 + h * 0.84 - h * bh, bx + 8, y0 + h * 0.84],
                    fill=(120, 160, 120))


def icon_disco(d, b, c):
    x0, y0, x1, y1 = b
    w, h = x1 - x0, y1 - y0
    tile(d, b, (236, 228, 244))
    cx, cy = x0 + w * 0.50, y0 + h * 0.52
    r = w * 0.30
    # ball
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(180, 180, 200),
              outline=(120, 120, 140))
    d.arc([cx - r, cy - r, cx + r, cy + r], 90, 270, fill=(240, 240, 250),
          width=3)
    d.line([cx - r, cy, cx + r, cy], fill=(120, 120, 140), width=2)
    d.line([cx, cy - r, cx, cy + r], fill=(120, 120, 140), width=2)
    # hanger
    d.line([cx, y0 + h * 0.10, cx, cy - r], fill=(120, 120, 140), width=2)
    # sparkles
    for sx, sy in [(0.14, 0.20), (0.86, 0.24), (0.88, 0.80), (0.12, 0.78)]:
        x, y = x0 + w * sx, y0 + h * sy
        d.line([x - 5, y, x + 5, y], fill=GOLD, width=2)
        d.line([x, y - 5, x, y + 5], fill=GOLD, width=2)


def icon_basket(d, b, c):
    x0, y0, x1, y1 = b
    w, h = x1 - x0, y1 - y0
    tile(d, b, (244, 232, 218))
    cx, cy = x0 + w * 0.50, y0 + h * 0.50
    r = w * 0.32
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(226, 110, 40))
    # seams
    d.line([cx - r, cy, cx + r, cy], fill=(60, 40, 20), width=2)
    d.line([cx, cy - r, cx, cy + r], fill=(60, 40, 20), width=2)
    d.arc([cx - r, cy - r, cx + r, cy + r], 300, 60, fill=(60, 40, 20),
          width=2)
    d.arc([cx - r, cy - r, cx + r, cy + r], 120, 240, fill=(60, 40, 20),
          width=2)


def icon_tennis(d, b, c):
    x0, y0, x1, y1 = b
    w, h = x1 - x0, y1 - y0
    tile(d, b, (232, 240, 214))
    cx, cy = x0 + w * 0.46, y0 + h * 0.48
    r = w * 0.30
    # ball
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(190, 220, 60))
    d.arc([cx - r, cy - r, cx + r, cy + r], 60, 140, fill=WHITE, width=3)
    d.arc([cx - r, cy - r, cx + r, cy + r], 240, 320, fill=WHITE, width=3)
    # bandage cross
    bx, by = x0 + w * 0.78, y0 + h * 0.76
    d.line([bx - 9, by, bx + 9, by], fill=(240, 240, 240), width=7)
    d.line([bx, by - 9, bx, by + 9], fill=(240, 240, 240), width=7)
    d.line([bx - 9, by, bx + 9, by], fill=(200, 60, 60), width=2)
    d.line([bx, by - 9, bx, by + 9], fill=(200, 60, 60), width=2)


ICONS = {
    "tower": icon_tower,
    "court": icon_court,
    "shield": icon_shield,
    "rocket": icon_rocket,
    "shirt": icon_shirt,
    "cargo": icon_cargo,
    "flags": icon_flags,
    "plane": icon_plane,
    "vault": icon_vault,
    "satellite": icon_satellite,
    "bag": icon_bag,
    "chart": icon_chart,
    "disco": icon_disco,
    "basket": icon_basket,
    "tennis": icon_tennis,
}


# ---- stories ----------------------------------------------------------
# 15 stories, all first reported Wednesday 25 November 2026.
LEADS = [
    ("MIDDLE EAST", "Houthis hit Riyadh's tallest tower",
     "Drone strike on the PIF Tower wounds 11, the second hit on the "
     "capital's tallest skyscraper in a week.", "tower"),
    ("US / CHINA", "Huawei guilty in US trial",
     "Brooklyn jury convicts the tech giant on 10 of 12 counts: "
     "trade-secret theft, bank fraud and Iran sanctions.", "court"),
    ("CYBER", "CIA and ODNI hacked",
     "Intruders reach an unclassified intelligence network; some data "
     "exposed, classified systems untouched.", "shield"),
]

GRID = [
    ("SPACE", "First Pakistani in orbit",
     "Zeeshan Ali is the first foreigner aboard China's space station.",
     "rocket"),
    ("ASIA", "Garment wage up 36%",
     "Minimum pay rises to $139 a month after weeks of protests.",
     "shirt"),
    ("TRADE", "Trump's new tariff salvo",
     "US proposes 20-40% duties on 14 partners over excess capacity.",
     "cargo"),
    ("PACIFIC", "Australia-Solomons treaty",
     "Canberra becomes security partner of choice; no foreign bases.",
     "flags"),
    ("US", "Abrego Garcia leaves for Spain",
     "After a 20-month saga, the wrongly deported man flies to Madrid.",
     "plane"),
    ("TECH", "1Password discloses breach",
     "Hackers entered via an employee's GitHub account; vaults safe.",
     "vault"),
    ("SPACE", "FCC clears 1m satellites",
     "SpaceX wins approval for Starmind, orbital AI data centres.",
     "satellite"),
    ("BUSINESS", "Shein to pay $100m",
     "Fast-fashion giant settles FTC claims; court must approve.",
     "bag"),
    ("ECONOMY", "US inflation hits 3.8%",
     "October PCE up 3.8% on the year; a December Fed rise is likely.",
     "chart"),
    ("CULTURE", "Ezra Frech wins DWTS",
     "Paralympian wins season 35 with partner Daniella Karagach.",
     "disco"),
    ("NBA", "Lakers beat Jazz",
     "Luka Doncic scores 28 as LA avenges an earlier loss to Utah.",
     "basket"),
    ("TENNIS", "Sinner has knee surgery",
     "World No. 1 goes under the knife and faces a long spell out.",
     "tennis"),
]

STATS = [
    ("1,000,000", "satellites in SpaceX's Starmind plan"),
    ("3.8%", "US PCE inflation, October"),
    ("$139", "Bangladesh garment wage"),
    ("10 of 12", "Huawei guilty counts"),
]


# ---- page --------------------------------------------------------------
def draw_page():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # masthead
    d.rectangle([0, 0, W, 118], fill=NAVY)
    title = "THE WORLD IN ONE DAY"
    tw = d.textlength(title, font=F_TITLE)
    d.text(((W - tw) / 2, 16), title, font=F_TITLE, fill=WHITE)
    d.line([40, 96, W - 40, 96], fill=GOLD, width=3)
    date = "WEDNESDAY, 25 NOVEMBER 2026"
    dw = d.textlength(date, font=F_DATE)
    d.text(((W - dw) / 2, 66), date, font=F_DATE, fill=(240, 200, 90))
    d.text((24, 128), "15 stories  |  first reported today", font=F_SUB,
           fill=GREY)
    d.text((W - 24 - d.textlength("make.fun  ·  news-image-20261125",
                                  font=F_SUB), 128),
           "make.fun  ·  news-image-20261125", font=F_SUB, fill=GREY)

    # stats row
    y0, y1 = 156, 214
    d.rectangle([16, y0, W - 16, y1], fill=CARD, outline=LINE)
    col_w = (W - 32) / 4
    for i, (num, lab) in enumerate(STATS):
        cx = 16 + col_w * i + col_w / 2
        nw = d.textlength(num, font=F_STAT_N)
        d.text((cx - nw / 2, y0 + 8), num, font=F_STAT_N, fill=RED)
        lw = d.textlength(lab, font=F_STAT_L)
        d.text((cx - lw / 2, y0 + 38), lab, font=F_STAT_L, fill=GREY)
        if i:
            d.line([16 + col_w * i, y0 + 8, 16 + col_w * i, y1 - 8],
                   fill=LINE, width=1)

    # lead stories: 3 cards
    ly0, ly1 = 226, 540
    lw = 314
    gap = 14
    x = 16
    for kicker, head, summ, kind in LEADS:
        d.rectangle([x, ly0, x + lw, ly1], fill=CARD, outline=LINE)
        d.rectangle([x, ly0, x + lw, ly0 + 4], fill=RED)
        # illustration
        ICONS[kind](d, (x + 14, ly0 + 16, x + lw - 14, ly0 + 150), None)
        y = ly0 + 162
        d.text((x + 14, y), kicker, font=F_KICK, fill=RED)
        y += 20
        lines = wrap(d, head, F_LEAD_H, lw - 28)
        y = text_block(d, (x + 14, y), lines, F_LEAD_H, INK, 26)
        y += 6
        lines = wrap(d, summ, F_LEAD_S, lw - 28)
        text_block(d, (x + 14, y), lines, F_LEAD_S, (60, 60, 60), 19)
        x += lw + gap

    # grid: 12 stories, 3 columns x 4 rows
    gy0 = 552
    cell_w, cell_h = 314, 100
    for idx, (kicker, head, summ, kind) in enumerate(GRID):
        row, col = divmod(idx, 3)
        cx0 = 16 + col * (cell_w + gap)
        cy0 = gy0 + row * (cell_h + 8)
        d.rectangle([cx0, cy0, cx0 + cell_w, cy0 + cell_h], fill=CARD,
                    outline=LINE)
        # small illustration
        ICONS[kind](d, (cx0 + 8, cy0 + 8, cx0 + 76, cy0 + cell_h - 8), None)
        tx = cx0 + 84
        d.text((tx, cy0 + 8), kicker, font=F_KICK, fill=NAVY_LT)
        lines = wrap(d, head, F_GRID_H, cell_w - 92)
        y = text_block(d, (tx, cy0 + 26), lines[:2], F_GRID_H, INK, 18)
        lines = wrap(d, summ, F_GRID_S, cell_w - 92)
        text_block(d, (tx, y + 2), lines[:2], F_GRID_S, (60, 60, 60), 15)

    # footer
    fy = 972
    d.line([16, fy, W - 16, fy], fill=LINE, width=1)
    foot = ("All stories first reported Wednesday 25 November 2026  ·  "
            "Sources: Reuters, AP, AFP, NYT, BBC  ·  Illustrations drawn "
            "for this page")
    fw = d.textlength(foot, font=F_FOOT)
    d.text(((W - fw) / 2, fy + 10), foot, font=F_FOOT, fill=GREY)
    return img


def main():
    img = draw_page()
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, format="PNG")
    print("wrote", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
