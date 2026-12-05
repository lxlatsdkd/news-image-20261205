#!/usr/bin/env python3
"""Generate entry.png: a newspaper front page summing up world news of
Saturday 5 December 2026. Drawn entirely with Pillow + DejaVu fonts.
Output: 1024x1024 PNG, well under the 1 MiB gate cap. Deterministic."""

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
FONT_DIR = "/usr/share/fonts/truetype/dejavu/"

def font(name, size):
    return ImageFont.truetype(FONT_DIR + name, size)

SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)

def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

img = Image.new("RGB", (W, H), "white")
d = ImageDraw.Draw(img)

NAVY = (14, 42, 71)
GOLD = (212, 175, 55)
INK = (20, 20, 20)
GREY = (80, 80, 80)

# ---------- masthead ----------
d.rectangle([0, 0, W, 118], fill=NAVY)
d.rectangle([0, 118, W, 122], fill=GOLD)
title = "THE WORLD IN ONE PICTURE"
tw = d.textlength(title, font=SERIF_B(54))
d.text(((W - tw) / 2, 12), title, font=SERIF_B(54), fill="white")
date = "SATURDAY, 5 DECEMBER 2026"
dw = d.textlength(date, font=SANS_B(32))
d.text(((W - dw) / 2, 74), date, font=SANS_B(32), fill=GOLD)

# ---------- lead panel: F-16 over the Strait of Hormuz ----------
PX, PY, PW, PH = 0, 122, W, 380
for y in range(PH):
    t = y / PH
    r = int(255 - (255 - 27) * t)
    g = int(154 - (154 - 58) * t)
    b = int(60 - (60 - 92) * t)
    d.line([(PX, PY + y), (PX + PW, PY + y)], fill=(r, g, b))
d.ellipse([770, PY + 24, 900, PY + 154], fill=(255, 214, 130))
# sea
SEA_Y = PY + 280
d.rectangle([PX, SEA_Y, PX + PW, PY + PH], fill=(18, 49, 78))
for i in range(14):
    x0 = (i * 173) % PW
    d.arc([x0, SEA_Y + 14 + (i % 4) * 14, x0 + 90, SEA_Y + 30 + (i % 4) * 14],
          200, 340, fill=(90, 140, 180), width=3)
# smoke trail (small fading puffs, ending before the jet)
for i in range(7):
    cx, cy = 80 + i * 30, PY + 88 + i * 9
    r = 6 + i * 2
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(150, 150, 150))
# jet silhouette diving down-right: tapered fuselage, swept wing, tail fin
d.polygon([(300, PY + 168), (472, PY + 224), (458, PY + 240), (290, PY + 190)],
          fill=(28, 28, 32))
d.polygon([(352, PY + 194), (424, PY + 262), (402, PY + 264), (336, PY + 204)],
          fill=(28, 28, 32))
d.polygon([(312, PY + 170), (332, PY + 128), (348, PY + 166)], fill=(28, 28, 32))
# parachute + pilot
d.arc([600, SEA_Y - 108, 656, SEA_Y - 54], 180, 360, fill=(255, 255, 255), width=4)
d.line([(600, SEA_Y - 81), (628, SEA_Y - 34)], fill=(255, 255, 255), width=3)
d.line([(656, SEA_Y - 81), (628, SEA_Y - 34)], fill=(255, 255, 255), width=3)
d.ellipse([622, SEA_Y - 34, 634, SEA_Y - 22], fill=(255, 255, 255))
# drone boat (Saronic Corsair) — no label; the deck text explains it
d.polygon([(700, SEA_Y + 6), (830, SEA_Y + 6), (800, SEA_Y + 30), (725, SEA_Y + 30)],
          fill=(210, 210, 210))
d.rectangle([745, SEA_Y - 14, 790, SEA_Y + 6], fill=(160, 160, 160))
d.line([(767, SEA_Y - 38), (767, SEA_Y - 14)], fill=(230, 230, 230), width=4)
d.line([(690, SEA_Y + 36), (662, SEA_Y + 44)], fill=(200, 220, 240), width=3)
d.line([(840, SEA_Y + 36), (868, SEA_Y + 44)], fill=(200, 220, 240), width=3)

# headline over the sky (white with dark shadow), two lines max
def headline(text, y, size=48):
    fnt = SANS_B(size)
    lines = wrap(d, text, fnt, PW - 64)
    for ln in lines:
        w = d.textlength(ln, font=fnt)
        x = (W - w) / 2
        d.text((x + 2, y + 2), ln, font=fnt, fill=(0, 0, 0))
        d.text((x, y), ln, font=fnt, fill="white")
        y += size + 6
    return y

headline("F-16 DOWN OVER STRAIT OF HORMUZ", PY + 8, 48)
# deck strip: 64px, two short lines
strip = Image.new("RGBA", (W, 64), (0, 0, 0, 170))
img.paste(strip, (0, PY + PH - 64), strip)
d2 = ImageDraw.Draw(img)
deck = ("Pilot ejects and is picked up by an unmanned drone boat — “in great shape”, Trump says. "
        "Cause unclear; likely shot down as the Iran war enters its 10th month.")
for i, ln in enumerate(wrap(d2, deck, SANS(21), W - 56)):
    d2.text((28, PY + PH - 58 + i * 26), ln, font=SANS(21), fill="white")

# ---------- story rows: one-line headline + one-line deck each ----------
rows = [
    ("U.S.", (178, 34, 34), "FIRST MILITARY EXECUTION SINCE 1961",
     "Fort Hood shooter Nidal Hasan faces a firing squad at 1 p.m. CST."),
    ("WAR & PEACE", (46, 110, 60), "CONGO–RWANDA PEACE DEAL, THEN FIGHTING",
     "Treaty signed in Washington; clashes flare within hours."),
    ("SUMMIT", (14, 42, 71), "PUTIN TO SKIP TRUMP'S G20 IN FLORIDA",
     "Russia will send a top official instead, Trump says."),
    ("ECONOMY", (0, 120, 120), "U.S. SHEDS 6,000 JOBS IN NOVEMBER",
     "Hiring misses forecasts as the labour market cools."),
    ("RUSSIA", (120, 30, 30), "5 DEAD IN FIRE AT NUCLEAR ARMS CENTRE",
     "Blast at a top-secret facility; cause under investigation."),
    ("WORLD", (90, 60, 130), "LAGARDE TO LEAD WORLD ECONOMIC FORUM",
     "The outgoing ECB chief takes over the Forum."),
]
y = PY + PH
ROW_H = 80
for i, (tag, color, head, sub) in enumerate(rows):
    if i % 2 == 1:
        d.rectangle([0, y, W, y + ROW_H], fill=(242, 244, 247))
    d.rectangle([0, y + 10, 150, y + ROW_H - 10], fill=color)
    tf = SANS_B(19)
    while d.textlength(tag, font=tf) > 138 and tf.size > 13:
        tf = SANS_B(tf.size - 1)
    twd = d.textlength(tag, font=tf)
    d.text(((150 - twd) / 2, y + 28), tag, font=tf, fill="white")
    d.text((168, y + 8), head, font=SANS_B(26), fill=INK)
    d.text((168, y + 44), sub, font=SANS(20), fill=GREY)
    y += ROW_H

# ---------- footer ----------
d.rectangle([0, 982, W, H], fill=NAVY)
foot = "Saturday 5 December 2026  ·  The day's world news in one image  ·  Sources: WSJ, Reuters, AP, SCMP"
fw = d.textlength(foot, font=SANS(19))
d.text(((W - fw) / 2, 995), foot, font=SANS(19), fill=(200, 210, 220))

img.save("entry.png", optimize=True)
print("saved entry.png", img.size)
