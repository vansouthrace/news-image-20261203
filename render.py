#!/usr/bin/env python3
"""Render the news poster for Thursday, 3 December 2026.

Draws a 1024x1024 front page: a big date masthead and six story panels,
each with a simple drawn illustration, a headline and one short line.
No borrowed photos, no network. Output: entry.png next to this script.
"""
import math
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (26, 26, 26)
RED = (178, 38, 30)
RULE = (26, 26, 26)
MUTED = (90, 86, 78)

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"
def font(name, size):
    return ImageFont.truetype(FONT_DIR + name, size)

F_SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
F_SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)
F_SANS = lambda s: font("DejaVuSans.ttf", s)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img, "RGBA")

# ---------- masthead ----------
d.text((32, 22), "THE WORLD IN ONE DAY", font=F_SANS_B(26), fill=RED)
d.text((W - 32, 22), "No. 337", font=F_SANS(22), fill=MUTED, anchor="ra")
d.text((32, 52), "Thursday, 3 December 2026", font=F_SERIF_B(58), fill=INK)
d.text((32, 126), "Six stories that defined the day  —  from Beijing to Kyiv, Washington to orbit",
       font=F_SANS(24), fill=MUTED)
d.line([(32, 162), (W - 32, 162)], fill=RULE, width=4)

# ---------- layout ----------
GX, GY = 32, 178          # grid origin
PW, PH = 472, 258         # panel size
GAPX, GAPY = 16, 14

def wrap(text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def panel(x, y, tag, headline, sub, art):
    d.rounded_rectangle([x, y, x + PW, y + PH], radius=10,
                        fill=(255, 255, 255), outline=(210, 204, 190), width=2)
    art(x + 12, y + 12, PW - 24, 108)   # illustration strip
    d.text((x + 16, y + 132), tag, font=F_SANS_B(19), fill=RED)
    lines = wrap(headline, F_SANS_B(27), PW - 32)
    ty = y + 158
    for ln in lines[:2]:
        d.text((x + 16, ty), ln, font=F_SANS_B(27), fill=INK)
        ty += 32
    d.text((x + 16, y + PH - 34), sub, font=F_SANS(20), fill=MUTED)

def star(cx, cy, r, fill):
    pts = []
    for i in range(10):
        ang = -math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * 0.42
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    d.polygon(pts, fill=fill)

# ---------- illustrations ----------
def art_train(x, y, w, h):  # Kim's armoured train + Chinese flag
    d.rectangle([x, y, x + w, y + h], fill=(178, 38, 30))
    star(x + 46, y + 34, 22, (255, 222, 0))
    for sx, sy, r in [(x + 92, y + 18, 8), (x + 104, y + 36, 8),
                      (x + 98, y + 56, 8), (x + 80, y + 66, 8)]:
        star(sx, sy, r, (255, 222, 0))
    d.rectangle([x, y + h - 46, x + w, y + h - 40], fill=(60, 60, 60))
    for i in range(3):
        cx = x + 90 + i * 130
        d.rounded_rectangle([cx, y + h - 62, cx + 118, y + h - 12], radius=8,
                            fill=(30, 30, 34))
        d.rectangle([cx + 12, y + h - 54, cx + 106, y + h - 34], fill=(180, 220, 240))
        d.ellipse([cx + 22, y + h - 12, cx + 38, y + h + 4], fill=(20, 20, 20))
        d.ellipse([cx + 80, y + h - 12, cx + 96, y + h + 4], fill=(20, 20, 20))
    d.polygon([(x + 30, y + h - 62), (x + 62, y + h - 62), (x + 46, y + h - 78)],
              fill=(30, 30, 34))

def art_kyiv(x, y, w, h):  # Kyiv skyline, smoke, German flag
    d.rectangle([x, y, x + w, y + h], fill=(38, 48, 74))
    for bx, bw, bh in [(x + 10, 70, 60), (x + 92, 60, 80), (x + 164, 80, 55),
                       (x + 256, 55, 88), (x + 322, 66, 62), (x + 396, 52, 70)]:
        d.rectangle([bx, y + h - bh, bx + bw, y + h], fill=(18, 22, 34))
        for wy in range(y + h - bh + 8, y + h - 6, 14):
            for wx in range(bx + 8, bx + bw - 8, 14):
                d.rectangle([wx, wy, wx + 5, wy + 6], fill=(255, 214, 90))
    for cx, cy, r in [(x + 150, y + 22, 16), (x + 168, y + 12, 20), (x + 190, y + 24, 14)]:
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(120, 120, 120))
    d.polygon([(x + 330, y + 8), (x + 344, y + 34), (x + 322, y + 30),
               (x + 338, y + 52), (x + 316, y + 44), (x + 326, y + 66)],
              fill=(255, 170, 30))
    for i, col in enumerate([(0, 0, 0), (221, 0, 0), (255, 206, 0)]):
        d.rectangle([x + w - 66, y + 10 + i * 12, x + w - 14, y + 20 + i * 12], fill=col)

def art_space(x, y, w, h):  # satellite in orbit
    d.rectangle([x, y, x + w, y + h], fill=(10, 16, 40))
    for sx, sy in [(x + 30, y + 16), (x + 90, y + 44), (x + 160, y + 12), (x + 230, y + 30),
                   (x + 300, y + 14), (x + 380, y + 40), (x + 420, y + 18), (x + 60, y + 70)]:
        star(sx, sy, 4, (255, 255, 255))
    d.ellipse([x + 20, y + 18, x + w - 20, y + h + 60], outline=(90, 140, 220), width=3)
    d.rectangle([x + 200, y + 40, x + 250, y + 68], fill=(200, 200, 210))
    d.rectangle([x + 150, y + 46, x + 200, y + 62], fill=(40, 90, 200))
    d.rectangle([x + 250, y + 46, x + 300, y + 62], fill=(40, 90, 200))
    d.line([(x + 225, y + 40), (x + 225, y + 28)], fill=(200, 200, 210), width=3)
    d.ellipse([x + 60, y + 78, x + 110, y + 100], fill=(70, 120, 180))
    d.ellipse([x + 70, y + 84, x + 100, y + 96], fill=(40, 80, 140))

def art_court(x, y, w, h):  # Supreme Court columns + scales
    d.rectangle([x, y, x + w, y + h], fill=(232, 226, 210))
    d.polygon([(x + 30, y + 18), (x + w // 2, y - 6), (x + w - 30, y + 18)], fill=(120, 110, 92))
    for i in range(4):
        cx = x + 70 + i * 100
        d.rectangle([cx - 12, y + 26, cx + 12, y + h - 14], fill=(245, 242, 232),
                    outline=(120, 110, 92), width=2)
    d.rectangle([x + 20, y + h - 14, x + w - 20, y + h - 6], fill=(120, 110, 92))
    d.line([(x + w - 110, y + 26), (x + w - 110, y + 66)], fill=(90, 70, 40), width=4)
    d.line([(x + w - 150, y + 40), (x + w - 70, y + 40)], fill=(90, 70, 40), width=4)
    for cx in (x + w - 150, x + w - 70):
        d.line([(cx, y + 40), (cx, y + 52)], fill=(90, 70, 40), width=3)
        d.polygon([(cx - 16, y + 52), (cx + 16, y + 52), (cx, y + 70)], fill=(200, 160, 60))

def art_un(x, y, w, h):  # UN emblem on blue
    d.rectangle([x, y, x + w, y + h], fill=(0, 122, 185))
    cx, cy = x + w // 2, y + h // 2 - 6
    d.ellipse([cx - 42, cy - 42, cx + 42, cy + 42], fill=(255, 255, 255))
    d.ellipse([cx - 30, cy - 30, cx + 30, cy + 30], outline=(0, 122, 185), width=2)
    d.ellipse([cx - 14, cy - 30, cx + 14, cy + 30], outline=(0, 122, 185), width=2)
    d.line([(cx - 30, cy), (cx + 30, cy)], fill=(0, 122, 185), width=2)
    d.line([(cx - 26, cy - 16), (cx + 26, cy - 16)], fill=(0, 122, 185), width=2)
    d.line([(cx - 26, cy + 16), (cx + 26, cy + 16)], fill=(0, 122, 185), width=2)
    for s in (-1, 1):
        # olive-branch arc curving under the globe
        d.arc([cx + s * 46 - 26, cy + 6, cx + s * 46 + 26, cy + 52],
              200 if s < 0 else 340, 340 if s < 0 else 160,
              fill=(255, 255, 255), width=4)
        for i in range(3):
            a = math.radians(205 + s * i * 22) if s < 0 else math.radians(-25 - s * i * 22)
            lx, ly = cx + s * 52 + 20 * math.cos(a), cy + 28 + 20 * math.sin(a)
            d.ellipse([lx - 4, ly - 3, lx + 4, ly + 3], fill=(255, 255, 255))

def art_starlink(x, y, w, h):  # satellite dish beaming to satellites
    d.rectangle([x, y, x + w, y + h], fill=(24, 34, 44))
    d.pieslice([x + 30, y + 40, x + 130, y + 140], 200, 340, fill=(230, 230, 230))
    d.line([(x + 80, y + 90), (x + 60, y + h - 8)], fill=(180, 180, 180), width=6)
    for k in range(3):
        d.arc([x + 120 + k * 26, y + 8 + k * 26, x + 220 + k * 26, y + 108 + k * 26],
              -50, 40, fill=(90, 200, 255), width=4)
    for sx, sy in [(x + 300, y + 24), (x + 370, y + 44), (x + 410, y + 20)]:
        d.rectangle([sx - 16, sy - 6, sx + 16, sy + 6], fill=(200, 200, 210))
        d.rectangle([sx - 5, sy - 5, sx + 5, sy + 12], fill=(150, 150, 160))

# ---------- panels ----------
stories = [
    ("ASIA  ·  BEIJING", "Kim Jong Un arrives in Beijing",
     "First state visit to China, at Xi's invitation", art_train),
    ("EUROPE  ·  KYIV", "Russian strikes kill 25 in Ukraine",
     "German embassy damaged in the capital", art_kyiv),
    ("SPACE  ·  DEFENCE", "China's space weapon test",
     "Pentagon confirms an in-orbit test in October", art_space),
    ("USA  ·  LAW", "Top court split on rifle bans",
     "Supreme Court divided over assault-style rifles", art_court),
    ("MIDDLE EAST", "UN: Israel committed war crimes",
     "Report finds violations in the Lebanon conflict", art_un),
    ("TECH  ·  WAR", "Iran used Starlink in attacks",
     "Satellites aided strikes on US forces, report says", art_starlink),
]
for i, (tag, head, sub, art) in enumerate(stories):
    px = GX + (i % 2) * (PW + GAPX)
    py = GY + (i // 2) * (PH + GAPY)
    panel(px, py, tag, head, sub, art)

# ---------- footer ----------
fy = GY + 3 * PH + 2 * GAPY + 6
d.line([(32, fy), (W - 32, fy)], fill=RULE, width=2)
d.text((32, fy + 10), "Sources: BBC, Reuters, AP, Washington Post, Pentagon, UN  ·  All events of 3 December 2026",
       font=F_SANS(19), fill=MUTED)

img.save("entry.png", optimize=True)
print("saved entry.png")
