#!/usr/bin/env python3
"""Render 'The World in One Day' - a one-page newspaper image for 3 Dec 2026.

Local build tool only: it draws entry.png (1024x1024) with Pillow. The graded
entrypoint is main.py, which simply copies the committed entry.png to /output,
so nothing in here runs at grade time and no font or library is needed there.
Layout v3: fixed vertical slots, text truncated to its slot, plus a dotted
world map with numbered pins for the 12 pictured stories (1-3 leads, 4-12
grid) - the element the 28 Nov entry was missing.
"""
from PIL import Image, ImageDraw, ImageFont
import stories

W = H = 1024
M = 34
CW = W - 2 * M
PAPER = (247, 242, 231)
INK = (20, 24, 31)
NAVY = (29, 53, 87)
RED = (163, 22, 33)
GOLD = (150, 106, 20)
MUTED = (96, 88, 74)
LIGHT = (233, 226, 208)
SKY = (214, 222, 230)
SEA = (46, 92, 128)

F = "/usr/share/fonts/truetype/noto/"
D = "/usr/share/fonts/truetype/dejavu/"
_cache = {}
def font(kind, size):
    path = {
        "serif_black": F + "NotoSerif-Black.ttf",
        "serif_bold": F + "NotoSerif-Bold.ttf",
        "serif": F + "NotoSerif-Regular.ttf",
        "sans": F + "NotoSans-Regular.ttf",
        "sans_bold": F + "NotoSans-Bold.ttf",
        "sans_semi": F + "NotoSans-SemiBold.ttf",
        "mono": D + "DejaVuSansMono.ttf",
    }[kind]
    key = (path, size)
    if key not in _cache:
        _cache[key] = ImageFont.truetype(path, size)
    return _cache[key]

img = Image.new("RGB", (W, H), PAPER)
dr = ImageDraw.Draw(img)

def tw(text, fnt):
    return dr.textlength(text, font=fnt)

def wrap(text, fnt, width):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if tw(t, fnt) <= width:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines

def trunc(text, fnt, width):
    if tw(text, fnt) <= width:
        return text
    while text and tw(text + "…", fnt) > width:
        text = text[:-1]
    return text.rstrip() + "…"

def center(text, y, fnt, fill=INK, x0=M, x1=W - M):
    dr.text((x0 + (x1 - x0 - tw(text, fnt)) / 2, y), text, font=fnt, fill=fill)

def rule(y, x0=M, x1=W - M, fill=INK, wdt=2):
    dr.line([(x0, y), (x1, y)], fill=fill, width=wdt)

def chip(x, y, text, fill):
    f = font("sans_bold", 9)
    wdt = tw(text, f) + 10
    dr.rectangle([x, y, x + wdt, y + 14], fill=fill)
    dr.text((x + 5, y + 2), text, font=f, fill=(255, 255, 255))
    return wdt

# ---------------------------------------------------------------- masthead (24-124)
rule(22, wdt=3); rule(28, wdt=1)
center(stories.PAPER_NAME, 36, font("serif_black", 54))
dr.text((M, 100), "ONE IMAGE · EVERY STORY CHECKED", font=font("sans_bold", 11), fill=MUTED)
r = "36 STORIES · 9 REGIONS · 1 PAGE"
dr.text((W - M - tw(r, font("sans_bold", 11)), 100), r, font=font("sans_bold", 11), fill=MUTED)
rule(120, wdt=3)
center(stories.DATE_LINE, 128, font("serif_bold", 40), fill=NAVY)
center(stories.TAGLINE, 176, font("serif", 14), fill=MUTED)

# ---------------------------------------------------------------- stat strip (198-244)
y = 198
box_w = CW // 6
for i, (label, value, sub) in enumerate(stories.STATS):
    x = M + i * box_w
    if i:
        dr.line([(x, y + 2), (x, y + 42)], fill=MUTED, width=1)
    center(label, y, font("sans_bold", 9), fill=RED, x0=x, x1=x + box_w)
    center(value, y + 12, font("serif_bold", 18), x0=x, x1=x + box_w)
    center(sub, y + 35, font("sans", 9), fill=MUTED, x0=x, x1=x + box_w)
rule(248, wdt=1)

# ---------------------------------------------------------------- region bar (256-282)
y = 256
dr.text((M, y + 2), "REGIONS", font=font("sans_bold", 9), fill=NAVY)
seg_x = M + 52
seg_w = CW - 52
total = sum(c for _, c in stories.REGIONS)
cx = seg_x
for region, count in stories.REGIONS:
    wdt = seg_w * count / total
    shade = GOLD if count >= 5 else (NAVY if count >= 3 else MUTED)
    dr.rectangle([cx + 1, y, cx + wdt - 1, y + 10], fill=shade)
    cx += wdt
lbl = "  ·  ".join(f"{region} {count}" for region, count in stories.REGIONS) + f"  =  {total} STORIES"
center(lbl, y + 14, font("sans", 9), fill=MUTED)
rule(284, wdt=1)

# ---------------------------------------------------------------- timeline (292-330)
y = 292
dr.text((M, y), "THE DAY IN UTC", font=font("sans_bold", 11), fill=NAVY)
col = CW // 8
short = ["Houthi debris, Riyadh", "Kyiv mall hit; 5 dead",
         "Huang: chips smuggled", "Senate: Epstein files",
         "Court doubts gun bans", "Bitcoin: 2-year low",
         "Europa Clipper flyby", "Nobel chair ousted"]
for i, (time, _text) in enumerate(stories.TIMELINE):
    cx = M + i * col
    dr.ellipse([cx, y + 17, cx + 6, y + 23], fill=RED)
    dr.text((cx + 10, y + 13), time, font=font("sans_bold", 12), fill=INK)
    for j, ln in enumerate(wrap(short[i], font("sans", 8), col - 6)[:1]):
        dr.text((cx, y + 28 + j * 10), ln, font=font("sans", 8), fill=MUTED)
rule(338, wdt=2)

# ---------------------------------------------------------------- scenes (height 58)
def scene_mall(x, y, w, h):
    dr.rectangle([x, y, x + w, y + h], fill=SKY)
    dr.ellipse([x + w - 40, y + 6, x + w - 16, y + 30], fill=GOLD)
    base = y + h
    for bx, bw, bh in ((8, 52, 30), (66, 44, 38), (116, 60, 26), (182, 48, 34),
                       (236, 54, 28)):
        dr.rectangle([x + bx, base - bh, x + bx + bw, base], fill=(104, 112, 128))
        for r_ in range(bh // 9):
            for c_ in range(bw // 12):
                dr.rectangle([x + bx + 5 + c_ * 12, base - bh + 5 + r_ * 9,
                              x + bx + 11 + c_ * 12, base - bh + 11 + r_ * 9],
                             fill=(233, 226, 208))
    hx, hw, hh = x + 116, 60, 26
    dr.polygon([(hx + 8, base - hh), (hx + hw - 6, base - hh), (hx + hw - 16, base - hh - 12),
                (hx + 22, base - hh - 12)], fill=(60, 64, 72))
    for k, (sx, sy, sr) in enumerate(((hx + 30, base - hh - 26, 13),
                                      (hx + 44, base - hh - 40, 10),
                                      (hx + 58, base - hh - 52, 8))):
        dr.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=(120, 118, 112))
    dr.polygon([(hx + 18, base - hh), (hx + 30, base - hh - 14), (hx + 40, base - hh)],
               fill=(226, 122, 26))
    dr.polygon([(hx + 28, base - hh), (hx + 38, base - hh - 9), (hx + 46, base - hh)],
               fill=(240, 180, 60))

def scene_chip(x, y, w, h):
    dr.rectangle([x, y, x + w, y + h], fill=(18, 28, 44))
    dr.rectangle([x + 14, y + 10, x + w - 14, y + h - 10], fill=(16, 92, 58))
    for tx in (x + 30, x + 90, x + 150, x + 210, x + 260):
        dr.line([(tx, y + 10), (tx, y + h - 10)], fill=(212, 175, 55), width=2)
    for ty in (y + 16, y + 30, y + 44):
        dr.line([(x + 14, ty), (x + w - 14, ty)], fill=(212, 175, 55), width=1)
    cx, cy = x + w // 2, y + h // 2
    dr.rectangle([cx - 52, cy - 20, cx + 52, cy + 20], fill=(12, 14, 18))
    dr.rectangle([cx - 52, cy - 20, cx + 52, cy + 20], outline=(212, 175, 55), width=2)
    for k in range(7):
        px = cx - 44 + k * 15
        dr.line([(px, cy - 26), (px, cy - 20)], fill=(212, 175, 55), width=2)
        dr.line([(px, cy + 20), (px, cy + 26)], fill=(212, 175, 55), width=2)
    dr.text((cx - 12, cy - 7), "AI", font=font("sans_bold", 13), fill=(255, 255, 255))

def scene_tanker(x, y, w, h):
    dr.rectangle([x, y, x + w, y + h], fill=(168, 196, 214))
    for k in range(3):
        dr.polygon([(x, y + 12 + k * 8), (x + 90, y + 4 + k * 8), (x + 150, y + 14 + k * 8),
                    (x, y + 22 + k * 8)], fill=(96, 110, 96))
        dr.polygon([(x + w, y + 10 + k * 8), (x + w - 80, y + 2 + k * 8),
                    (x + w - 140, y + 12 + k * 8), (x + w, y + 20 + k * 8)],
                   fill=(96, 110, 96))
    dr.rectangle([x, y + 34, x + w, y + h], fill=SEA)
    for k in range(4):
        dr.arc([x + 20 + k * 70, y + 38, x + 80 + k * 70, y + 48], 200, 340,
               fill=(214, 222, 230), width=2)
    hx = x + 40
    dr.rectangle([hx, y + 40, hx + 210, y + 52], fill=(24, 28, 34))
    for c_ in range(5):
        dr.rectangle([hx + 8 + c_ * 40, y + 30, hx + 42 + c_ * 40, y + 40],
                     fill=(150, 106, 20) if c_ % 2 else (163, 22, 33))
    dr.rectangle([hx + 216, y + 36, hx + 226, y + 52], fill=(24, 28, 34))
    fx, fy = hx + 210, y + 34
    dr.polygon([(fx - 8, fy), (fx + 2, fy - 16), (fx + 12, fy), (fx + 22, fy - 10),
                (fx + 26, fy), (fx + 14, fy + 8), (fx + 4, fy + 8)], fill=(240, 180, 60))
    dr.polygon([(fx + 2, fy - 2), (fx + 8, fy - 12), (fx + 16, fy - 2)], fill=(226, 122, 26))
    mx, my = x + w - 34, y + h - 12
    dr.ellipse([mx - 7, my - 7, mx + 7, my + 7], fill=(20, 24, 31))
    for a in range(8):
        import math
        ang = a * math.pi / 4
        dr.line([(mx + 7 * math.cos(ang), my + 7 * math.sin(ang)),
                 (mx + 12 * math.cos(ang), my + 12 * math.sin(ang))],
                fill=(20, 24, 31), width=2)

SCENES = {"mall": scene_mall, "chip": scene_chip, "tanker": scene_tanker}

# ---------------------------------------------------------------- leads (344-590)
y = 344
col_w = (CW - 32) // 3
for i, lead in enumerate(stories.LEADS):
    x = M + i * (col_w + 16)
    SCENES[lead["scene"]](x, y, col_w, 58)
    dr.rectangle([x, y, x + col_w, y + 58], outline=INK, width=1)
    cy = y + 64
    dr.text((x, cy), f"{lead['n']} · {lead['region']}", font=font("sans_bold", 10), fill=RED)
    cy += 14
    for ln in wrap(lead["headline"], font("serif_bold", 15), col_w)[:2]:
        dr.text((x, cy), ln, font=font("serif_bold", 15), fill=INK)
        cy += 18
    cy += 2
    for ln in wrap(lead["body"], font("sans", 10), col_w)[:5]:
        dr.text((x, cy), ln, font=font("sans", 10), fill=(40, 42, 48))
        cy += 12
    why_lines = wrap("WHY IT MATTERS: " + lead["why"], font("sans_semi", 9), col_w - 10)[:3]
    wy = 526
    dr.rectangle([x, wy, x + col_w, wy + 6 + len(why_lines) * 11], fill=LIGHT)
    for j, ln in enumerate(why_lines):
        dr.text((x + 5, wy + 3 + j * 11), ln, font=font("sans_semi", 9), fill=NAVY)
    wdt = chip(x, 572, lead["tag"], RED if lead["tag"] in ("REPORTED", "CLAIM") else NAVY)
    dr.text((x + wdt + 7, 574), "via " + lead["source"], font=font("sans", 9), fill=MUTED)
rule(592, wdt=2)

# ---------------------------------------------------------------- grid 4-12 (600-764)
y = 600
dr.text((M, y), "AROUND THE WORLD", font=font("sans_bold", 12), fill=NAVY)
gy = y + 20
cell_h = 56
for i, (n, region, head, line, tag) in enumerate(stories.GRID):
    x = M + (i % 3) * (col_w + 16)
    cy = gy + (i // 3) * cell_h
    dr.ellipse([x, cy, x + 16, cy + 16], fill=NAVY)
    num = str(n)
    dr.text((x + (16 - tw(num, font("sans_bold", 9))) / 2, cy + 3), num, font=font("sans_bold", 9), fill=(255, 255, 255))
    tx = x + 22
    hl = wrap(head, font("sans_bold", 11), col_w - 22)[:2]
    for j, ln in enumerate(hl):
        dr.text((tx, cy - 1 + j * 12), ln, font=font("sans_bold", 11), fill=INK)
    ly = cy + 11 + len(hl) * 12
    body = line + f"  [{region} · {tag}]"
    for j, ln in enumerate(wrap(body, font("sans", 8), col_w - 22)[:1]):
        dr.text((tx, ly + j * 10), ln, font=font("sans", 8), fill=MUTED)
rule(gy + 3 * cell_h + 2, wdt=1)

# ---------------------------------------------------------------- map band (778-878)
MAP_LABELS = [
    "1 Kyiv mall hit", "2 Huang: chips smuggled", "3 Tanker mine in Hormuz",
    "4 Eisenkot's coalition bid", "5 Senate: Epstein files", "6 Court doubts AR-15 bans",
    "7 Russia summons envoys", "8 Syria officers killed", "9 November heat record",
    "10 Bitcoin 2-year low", "11 Sanchez era ends", "12 China hosts Taiwan opposition",
]
y = 798
dr.text((M, y), "WHERE IT HAPPENED", font=font("sans_bold", 11), fill=NAVY)
# dotted world map: land spans per row (52 cols x 19 rows), scale 4
LAND = {
    1: [(3, 15), (26, 31), (34, 48)],
    2: [(2, 17), (25, 31), (33, 50)],
    3: [(2, 16), (25, 30), (34, 50)],
    4: [(3, 15), (25, 29), (35, 49)],
    5: [(4, 14), (24, 32), (36, 47)],
    6: [(5, 13), (24, 31), (37, 45)],
    7: [(6, 12), (24, 30), (38, 44)],
    8: [(7, 11), (25, 29), (40, 43)],
    9: [(12, 16), (25, 29), (41, 44)],
    10: [(13, 17), (25, 28), (43, 46)],
    11: [(13, 16), (25, 28), (43, 48)],
    12: [(14, 16), (26, 27), (44, 48)],
    13: [(14, 15), (26, 27), (45, 47)],
    14: [(15, 15)],
}
mx0, my0, ms = M, 812, 4
dr.rectangle([mx0 - 2, my0 - 2, mx0 + 52 * ms + 2, my0 + 19 * ms + 2], fill=(233, 230, 220))
for row, spans in LAND.items():
    for c0, c1 in spans:
        for c in range(c0, c1 + 1):
            dr.rectangle([mx0 + c * ms + 1, my0 + row * ms + 1,
                          mx0 + c * ms + 3, my0 + row * ms + 3], fill=(120, 140, 160))
JITTER = {1: (0, -8), 3: (8, -6), 4: (-10, 10), 5: (12, -8), 6: (-12, 8),
          7: (10, -10), 8: (0, 0), 10: (14, 2), 11: (-6, 6)}
for n, lon, lat in stories.PINS:
    px = mx0 + (lon + 180) / 360 * 52 * ms + JITTER.get(n, (0, 0))[0]
    py = my0 + (90 - lat) / 180 * 19 * ms + JITTER.get(n, (0, 0))[1]
    dr.ellipse([px - 5, py - 5, px + 5, py + 5], fill=RED, outline=(255, 255, 255), width=1)
    t = str(n)
    dr.text((px - tw(t, font("sans_bold", 7)) / 2, py - 4), t, font=font("sans_bold", 7),
            fill=(255, 255, 255))
lx = M + 230
for i, lab in enumerate(MAP_LABELS):
    cx = lx + (i // 6) * 360
    cy = 814 + (i % 6) * 12
    dr.text((cx, cy), lab, font=font("sans", 9), fill=(40, 42, 48))
rule(894, wdt=1)

# ---------------------------------------------------------------- date check + legend band
y = 900
dr.text((M, y), "DATE CHECK", font=font("sans_bold", 10), fill=RED)
dc = ("Day covered: Thursday 3 December 2026 (UTC). Supreme Court arguments "
      "were heard Wed 2 Dec - Thursday's news is the justices' signals. Kyiv "
      "tolls differ by scope: AP 5 at the mall, Le Monde 25 across Ukraine.")
for j, ln in enumerate(wrap(dc, font("sans", 9), 560)):
    dr.text((M + 86, y + j * 11), ln, font=font("sans", 9), fill=(40, 42, 48))
lx = M + 672
dr.text((lx, y), "HOW SURE ARE WE?", font=font("sans_bold", 10), fill=NAVY)
leg = "OFFICIAL authority on record · CONFIRMED verified by named source · REPORTED not independently verified · CLAIM one side's assertion · ONGOING still unfolding"
for j, ln in enumerate(wrap(leg, font("sans", 8), CW - 672)[:3]):
    dr.text((lx, y + 13 + j * 10), ln, font=font("sans", 8), fill=MUTED)
dr.text((M, y + 30), "Sources: Reuters · AP · BBC · NYT · Le Monde · CNBC · SCMP · NSA · Just Security", font=font("sans", 8), fill=MUTED)
rule(y + 42, wdt=1)

# ---------------------------------------------------------------- index (13-36, 4 cols x 6 rows)
y += 50
dr.text((M, y), "THE REST OF THE DAY — INDEX", font=font("sans_bold", 11), fill=NAVY)
iy = y + 13
icol_w = CW // 4
for i, (n, region, head) in enumerate(stories.INDEX):
    cx = M + (i // 6) * icol_w
    cy = iy + (i % 6) * 10
    dr.text((cx, cy), f"{n:>2}", font=font("sans_bold", 9), fill=RED)
    dr.text((cx + 22, cy), trunc(head, font("sans", 9), icol_w - 30), font=font("sans", 9), fill=(40, 42, 48))

img.save("entry.png", optimize=True)
print("saved entry.png", img.size)
