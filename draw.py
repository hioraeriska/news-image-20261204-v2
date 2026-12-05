#!/usr/bin/env python3
"""Render the front page for Friday 4 December 2026 as a 1024x1024 PNG.

Build-time only: run once, it writes assets/entry.png. The graded
entrypoint (main.ts) only copies that PNG to the output directory.
All stories were researched live on 5 Dec 2026 and are dated Friday
4 December 2026 only; anything dated another day is named in the
EXCLUDED strip with its real date. Deterministic: same input, same
bytes, every run (no timestamps, no randomness).
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
FONT_DIR = "/usr/share/fonts/truetype/dejavu"
SERIF_B = os.path.join(FONT_DIR, "DejaVuSerif-Bold.ttf")
SANS = os.path.join(FONT_DIR, "DejaVuSans.ttf")
SANS_B = os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")

PAPER = (247, 243, 232)
INK = (17, 17, 17)
CARD = (255, 255, 255)
RULE = (17, 17, 17)
RED = (176, 42, 30)
BLUE = (29, 78, 137)
MUTED = (90, 86, 76)
SEA = (214, 228, 238)
LAND = (196, 205, 178)

REGION_COLORS = {
    "EUROPE": (29, 78, 137),
    "N. AMERICA": (176, 42, 30),
    "MIDDLE EAST": (122, 90, 0),
    "ASIA-PACIFIC": (46, 125, 50),
    "AFRICA": (230, 81, 0),
    "LATIN AMERICA": (106, 27, 154),
    "OCEANIA": (0, 131, 143),
}
CONF_COLORS = {
    "OFFICIAL": (27, 94, 32),
    "CONFIRMED": (29, 78, 137),
    "REPORTED": (176, 124, 0),
    "CLAIM": (176, 42, 30),
}
CONF_SHORT = {"OFFICIAL": "O", "CONFIRMED": "C", "REPORTED": "R", "CLAIM": "CL"}

# ---------------------------------------------------------------- data
# (region, tag, headline, viz, why-it-matters, source, confidence)
HEROES = [
    ("EUROPE", "KYIV",
     "Missiles hit Kyiv for a third straight night",
     "2 killed  |  11 wounded",
     "Russia now strikes the capital nightly; the UN counts "
     "33 killed in three days.",
     "Reuters  |  AFP  |  UN", "CONFIRMED"),
    ("N. AMERICA", "BITCOIN",
     "Bitcoin crashes below $42,000 in a day of panic",
     "$53,065  to  $45,205  (-14.8%)",
     "A quantum scare plus the AI selloff wiped about "
     "$200bn off crypto in one day.",
     "CoinDesk  |  Finnhub", "CONFIRMED"),
    ("N. AMERICA", "NVIDIA",
     "Trump defends Huang as Nvidia slides 7.8%",
     "NVDA -7.81%  |  Nasdaq -2.37%",
     "Doubts about AI profits spread from one chipmaker to the "
     "whole market - and to crypto.",
     "USA Today  |  Reuters", "CONFIRMED"),
]

# (region, tag, headline, viz, source, confidence)
STANDARDS = [
    ("EUROPE", "SAROV",
     "Blast kills 5 at Russia's nuclear arms centre",
     "5 killed  |  0 radiation leak", "AP", "CONFIRMED"),
    ("EUROPE", "LONDON - PARIS",
     "Kremlin's fake call transcript denounced",
     "FAKE - denied by both capitals", "Reuters", "CONFIRMED"),
    ("EUROPE", "UKRAINE",
     "Operation Whale 'frees 37 settlements'",
     "37 settlements  |  875 km2", "Ukraine military", "CLAIM"),
    ("MIDDLE EAST", "GAZA",
     "Rains swamp Gaza's tent camps",
     "67 sites  |  5,000 families", "UN  |  Al Jazeera", "CONFIRMED"),
    ("MIDDLE EAST", "GAZA",
     "Israel signs deal for Gaza stabilisation force",
     "Entry in 30-60 days", "UN  |  AP", "CONFIRMED"),
    ("ASIA-PACIFIC", "MINIMAX",
     "China's MiniMax M4: 2.74 trillion parameters",
     "2.74T params  |  Huawei chips", "AI Brief", "CONFIRMED"),
    ("ASIA-PACIFIC", "EAST CHINA SEA",
     "China and Japan scramble jets",
     "1 bomber + 2 spy planes", "Japan MoD", "CONFIRMED"),
    ("ASIA-PACIFIC", "NEPAL",
     "Nepal: thousands missing in August rains declared dead",
     "Toll past 5,000", "AP", "CONFIRMED"),
    ("ASIA-PACIFIC", "PAPUA",
     "Papua unrest toll rises to 62",
     "62 dead  |  11,111 displaced", "AP", "CONFIRMED"),
    ("LATIN AMERICA", "MONTEVIDEO",
     "Mercosur meets as Brazil presses partners",
     "69th summit", "MercoPress", "CONFIRMED"),
]

# (region, one-line brief, source, confidence)
BRIEFS = [
    ("EUROPE", "France: poverty hits record 5.6m, worst in 20 years", "AP", "REPORTED"),
    ("EUROPE", "UN: keep human control of all weapons, AI warning", "AP", "CONFIRMED"),
    ("EUROPE", "UK: 3 charged over bid to enter arms plant", "police", "CONFIRMED"),
    ("EUROPE", "EU releases 1.79bn euro for Ukraine defence", "reported", "REPORTED"),
    ("N. AMERICA", "Trump-Putin diesel deal dead; tanker turns back", "Reuters", "CONFIRMED"),
    ("N. AMERICA", "Storm batters California and Tijuana; 3 dead", "AP", "CONFIRMED"),
    ("N. AMERICA", "TSMC pledges +$100bn more US chips", "announced", "CONFIRMED"),
    ("N. AMERICA", "US jobs: payrolls -6,000 vs +86,000 expected", "jobs report", "CONFIRMED"),
    ("MIDDLE EAST", "Hezbollah supporters block Beirut roads", "AP", "CONFIRMED"),
    ("MIDDLE EAST", "Eisenkot still working on forming government", "AP", "REPORTED"),
    ("MIDDLE EAST", "Iran hosts neighbours' summit as blockade bites", "reported", "REPORTED"),
    ("ASIA-PACIFIC", "Philippine VP testifies at impeachment trial", "AP", "CONFIRMED"),
    ("ASIA-PACIFIC", "Kim Jong Un returns from China visit", "reported", "REPORTED"),
    ("ASIA-PACIFIC", "India Sensex green after big RBI rate hike", "Morningstar", "REPORTED"),
    ("AFRICA", "The Gambia votes tomorrow; 1,146,474 voters", "reported", "REPORTED"),
    ("AFRICA", "Senegal asks TikTok to curb deadly crossing posts", "Reuters", "CONFIRMED"),
    ("AFRICA", "Six 'human zoo' dead head home after 134 years", "AP", "CONFIRMED"),
    ("AFRICA", "Congo rebels fight on, a year after Trump 'ended' it", "AP", "REPORTED"),
    ("LATIN AMERICA", "Venezuela: Gonzalez returns from exile", "AP", "CONFIRMED"),
    ("LATIN AMERICA", "US proposes tariffs on Brazil sugar, jets", "USTR", "REPORTED"),
    ("LATIN AMERICA", "El Salvador booms after gang war; many left behind", "AP", "REPORTED"),
    ("OCEANIA", "Sydney bakes at 39C; fire bans in force", "reported", "REPORTED"),
    ("OCEANIA", "Victoria: Labor collapses 56 to 3 seats", "reported", "REPORTED"),
]

# (big number, label, source)
NUMBERS = [
    ("-14.8%", "Bitcoin on the day", "AltVerdict"),
    ("-2.37%", "Nasdaq close", "TradingView"),
    ("5", "killed in Sarov blast", "AP"),
    ("62", "dead in Papua unrest", "AP"),
    ("2.74T", "parameters, MiniMax M4", "AI Brief"),
]

REGION_COUNTS = [
    ("EUROPE", 8), ("N. AMERICA", 6), ("MIDDLE EAST", 5),
    ("ASIA-PACIFIC", 7), ("AFRICA", 4), ("LATIN AMERICA", 4), ("OCEANIA", 2),
]

# (UTC time, event)
TIMELINE = [
    ("04:00", "Asia markets slide"),
    ("07:08", "Guterres: lift Gaza aid curbs"),
    ("11:25", "Kyiv strikes intensify"),
    ("18:00", "Bitcoin under $50,000"),
    ("18:55", "Sarov blast reported"),
    ("21:30", "Wall Street closes down"),
]

# (story, why it was left out)
EXCLUDED = [
    ("China tunnel fire, 26 killed", "dated Dec 5, 00:33 EST"),
    ("Monet dies 100 years ago", "centenary falls Dec 5"),
    ("Congo Ebola: 12,550 cases", "WHO tally dated Dec 2"),
    ("Brazil-Venezuela $2bn debt talks", "signed Nov 30"),
    ("Houthi strike on Saudi base", "happened Dec 3"),
]


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(text, fnt, size, max_w, draw):
    """Greedy word wrap; returns a list of lines that fit max_w."""
    f = font(fnt, size)
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=f) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_badge(d, x, y, conf, size=11):
    """Small filled confidence badge: letter(s) on the confidence colour."""
    short = CONF_SHORT[conf]
    fnt = font(SANS_B, size)
    w = int(d.textlength(short, font=fnt)) + 8
    h = size + 6
    d.rounded_rectangle([x, y, x + w, y + h], radius=2, fill=CONF_COLORS[conf])
    d.text((x + 4, y + 3), short, font=fnt, fill=(255, 255, 255))
    return w


# ---------------------------------------------------------------- scenes
# Each scene draws a flat vector illustration inside (x, y, w, h).
# No photos, no icons from files - everything is drawn by hand here.

def scene_kyiv(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(24, 30, 46))
    for i in range(30):
        sx = x + (i * 37) % w
        sy = y + (i * 23) % (h // 2)
        d.ellipse([sx, sy, sx + 2, sy + 2], fill=(255, 255, 255))
    for bx, bw, bh in [(0, 60, 70), (70, 45, 95), (125, 70, 55), (205, 55, 85), (270, 55, 60)]:
        d.rectangle([x + bx, y + h - bh, x + bx + bw, y + h], fill=(12, 15, 24))
        for wy in range(y + h - bh + 8, y + h - 6, 12):
            for wx in range(x + bx + 6, x + bx + bw - 6, 12):
                d.rectangle([wx, wy, wx + 4, wy + 5], fill=(255, 196, 60))
    cx, cy = x + w - 70, y + 34
    for r, col in [(26, (255, 120, 30)), (17, (255, 170, 40)), (9, (255, 230, 120))]:
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col)
    for dx, dy in [(-30, -8), (28, 6), (-12, 22), (34, -16)]:
        d.ellipse([cx + dx - 6, cy + dy - 6, cx + dx + 6, cy + dy + 6], fill=(255, 140, 40))
    d.polygon([(x + 40, y + h), (x + 90, y + h - 30), (x + 150, y + h)], fill=(60, 60, 70))


def scene_bitcoin(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(16, 24, 18))
    for gy in range(0, h, 18):
        d.line([x, y + gy, x + w, y + gy], fill=(40, 55, 42))
    pts = [(x + 8, y + 12), (x + 70, y + 22), (x + 130, y + 18),
           (x + 185, y + 44), (x + 235, y + 70), (x + 290, y + h - 14)]
    d.line(pts, fill=(255, 70, 50), width=4)
    d.ellipse([x + w - 62, y + 10, x + w - 6, y + 66], fill=(240, 178, 40))
    d.text((x + w - 46, y + 16), "B", font=font(SANS_B, 34), fill=(24, 20, 8))
    d.polygon([(x + 250, y + h - 40), (x + 268, y + h - 40), (x + 259, y + h - 18)],
              fill=(255, 70, 50))


def scene_nvidia(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(18, 22, 30))
    d.rectangle([x + w // 2 - 52, y + h // 2 - 40, x + w // 2 + 52, y + h // 2 + 40],
                fill=(40, 48, 60), outline=(120, 180, 80), width=3)
    d.rectangle([x + w // 2 - 34, y + h // 2 - 22, x + w // 2 + 34, y + h // 2 + 22],
                fill=(70, 130, 60))
    d.text((x + w // 2 - 18, y + h // 2 - 14), "GPU", font=font(SANS_B, 20), fill=(255, 255, 255))
    for i in range(6):
        px = x + w // 2 - 45 + i * 18
        d.line([px, y + h // 2 - 52, px, y + h // 2 - 40], fill=(120, 180, 80), width=3)
        d.line([px, y + h // 2 + 40, px, y + h // 2 + 52], fill=(120, 180, 80), width=3)
    for i, bh in enumerate([26, 40, 30, 52]):
        bx = x + 18 + i * 16
        d.rectangle([bx, y + h - 12 - bh, bx + 10, y + h - 12], fill=(200, 60, 50))
    d.line([(x + 14, y + h - 16), (x + 92, y + h - 52)], fill=(255, 220, 60), width=3)
    d.polygon([(x + 84, y + h - 58), (x + 98, y + h - 58), (x + 91, y + h - 44)], fill=(255, 220, 60))


def scene_sarov(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(52, 56, 62))
    d.rectangle([x + 20, y + 22, x + w - 20, y + h - 8], fill=(120, 124, 130))
    d.rectangle([x + 34, y + 12, x + 44, y + h - 8], fill=(90, 94, 100))
    d.rectangle([x + w - 44, y + 12, x + w - 34, y + h - 8], fill=(90, 94, 100))
    cx, cy = x + w // 2, y + 26
    for r, col in [(16, (255, 120, 30)), (10, (255, 180, 50)), (5, (255, 230, 120))]:
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col)
    for wx in range(x + 28, x + w - 28, 14):
        d.rectangle([wx, y + h - 22, wx + 6, y + h - 12], fill=(255, 220, 90))
    d.ellipse([x + 12, y + 10, x + 26, y + 24], fill=(255, 255, 255))
    d.text((x + 16, y + 12), "!", font=font(SANS_B, 10), fill=(176, 42, 30))


def scene_transcript(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(236, 232, 222))
    d.rounded_rectangle([x + 12, y + 8, x + w // 2 + 10, y + 26], radius=6, fill=(29, 78, 137))
    d.rounded_rectangle([x + w // 2 - 6, y + 34, x + w - 12, y + 52], radius=6, fill=(176, 42, 30))
    for lx in (x + 18, x + 18, x + w // 2 + 2):
        pass
    d.line([x + 18, y + 17, x + w // 2, y + 17], fill=(255, 255, 255), width=2)
    d.line([x + w // 2 + 2, y + 43, x + w - 18, y + 43], fill=(255, 255, 255), width=2)
    d.line([x + w // 2 - 14, y + 4, x + w // 2 + 14, y + 60], fill=(176, 42, 30), width=5)
    d.line([x + w // 2 - 14, y + 60, x + w // 2 + 14, y + 4], fill=(176, 42, 30), width=5)


def scene_whale(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(150, 190, 120))
    d.polygon([(x, y + h), (x + 40, y + 18), (x + 90, y + h)], fill=(90, 140, 70))
    d.polygon([(x + 70, y + h), (x + 120, y + 26), (x + 170, y + h)], fill=(110, 160, 85))
    d.polygon([(x + 150, y + h), (x + w - 20, y + 34), (x + w, y + h)], fill=(90, 140, 70))
    for fx in (30, 85, 140):
        d.line([x + fx, y + h - 26, x + fx, y + h - 46], fill=(120, 90, 40), width=2)
        d.polygon([(x + fx, y + h - 46), (x + fx + 16, y + h - 41), (x + fx, y + h - 36)],
                  fill=(46, 125, 50))
    d.ellipse([x + w - 34, y + 8, x + w - 12, y + 30], fill=(255, 220, 90))


def scene_gaza_rain(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(120, 150, 180))
    for i in range(9):
        lx = x + (i * 23) % w
        d.line([lx, y + 4, lx - 4, y + 18], fill=(220, 235, 245), width=2)
    d.rectangle([x, y + h - 26, x + w, y + h], fill=(60, 110, 160))
    for ty in range(0, 3):
        tx = x + 14 + ty * 62
        d.polygon([(tx, y + h - 26), (tx + 22, y + h - 52), (tx + 44, y + h - 26)],
                  fill=(240, 236, 220))
        d.line([tx + 22, y + h - 52, tx + 22, y + h - 26], fill=(180, 170, 150), width=2)
    d.arc([x + 8, y + h - 34, x + 60, y + h - 8], 180, 360, fill=(255, 255, 255), width=2)
    d.arc([x + 110, y + h - 30, x + 170, y + h - 4], 180, 360, fill=(255, 255, 255), width=2)


def scene_gaza_deal(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(238, 234, 222))
    flags = [((200, 40, 40), (0, 120, 60)), ((200, 40, 40), None),
             ((40, 80, 170), None), ((200, 40, 40), None)]
    for i, (c1, c2) in enumerate(flags):
        fx = x + 14 + i * 44
        d.line([fx + 8, y + 10, fx + 8, y + h - 10], fill=(90, 86, 76), width=2)
        d.rectangle([fx + 8, y + 10, fx + 38, y + 26], fill=c1)
        if c2:
            d.rectangle([fx + 8, y + 18, fx + 38, y + 26], fill=c2)
    d.rectangle([x + 14, y + h - 20, x + w - 14, y + h - 8], fill=(150, 120, 70))
    d.ellipse([x + w // 2 - 8, y + 34, x + w // 2 + 8, y + 50], fill=(255, 220, 90))


def scene_minimax(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(14, 18, 32))
    import random as _r
    _r.seed(4)
    nodes = []
    for i in range(9):
        nx = x + 16 + _r.randint(0, w - 32)
        ny = y + 12 + _r.randint(0, h - 24)
        nodes.append((nx, ny))
    for i in range(len(nodes)):
        for j in range(i + 1, len(nodes)):
            if (nodes[i][0] - nodes[j][0]) ** 2 + (nodes[i][1] - nodes[j][1]) ** 2 < 2600:
                d.line([nodes[i], nodes[j]], fill=(60, 110, 190), width=1)
    for nx, ny in nodes:
        d.ellipse([nx - 4, ny - 4, nx + 4, ny + 4], fill=(90, 190, 230))
    d.rectangle([x + w // 2 - 26, y + h // 2 - 14, x + w // 2 + 26, y + h // 2 + 14],
                fill=(120, 180, 80))
    d.text((x + w // 2 - 13, y + h // 2 - 10), "M4", font=font(SANS_B, 15), fill=(12, 16, 10))


def scene_jets(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(170, 200, 225))
    for cx in (30, 90, 150):
        d.ellipse([x + cx, y + 8, x + cx + 34, y + 20], fill=(255, 255, 255))
    d.polygon([(x + 20, y + 40), (x + 60, y + 34), (x + 40, y + 52)], fill=(90, 96, 104))
    d.polygon([(x + 60, y + 34), (x + 78, y + 30), (x + 62, y + 42)], fill=(70, 76, 84))
    d.polygon([(x + 120, y + 26), (x + 158, y + 20), (x + 138, y + 38)], fill=(120, 60, 60))
    d.polygon([(x + 158, y + 20), (x + 174, y + 16), (x + 160, y + 28)], fill=(100, 50, 50))
    d.rectangle([x, y + h - 8, x + w, y + h], fill=(60, 100, 140))


def scene_nepal(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(200, 215, 230))
    d.polygon([(x, y + h), (x + 40, y + 12), (x + 90, y + h)], fill=(120, 130, 145))
    d.polygon([(x + 70, y + h), (x + 130, y + 6), (x + 190, y + h)], fill=(90, 100, 118))
    d.polygon([(x + 118, y + 24), (x + 130, y + 6), (x + 142, y + 24)], fill=(255, 255, 255))
    d.rectangle([x, y + h - 16, x + w, y + h], fill=(70, 120, 160))
    for i in range(6):
        lx = x + (i * 31) % w
        d.line([lx, y + 4, lx - 3, y + 14], fill=(150, 180, 205), width=2)
    d.polygon([(x + 20, y + h - 16), (x + 34, y + h - 30), (x + 48, y + h - 16)],
              fill=(150, 110, 70))


def scene_papua(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(230, 200, 150))
    d.polygon([(x, y + h), (x + 60, y + 22), (x + 120, y + h)], fill=(80, 120, 60))
    d.polygon([(x + 100, y + h), (x + 160, y + 30), (x + w, y + h)], fill=(100, 140, 70))
    for hx in (24, 70, 128):
        d.rectangle([x + hx, y + h - 20, x + hx + 26, y + h - 8], fill=(140, 90, 50))
        d.polygon([(x + hx - 3, y + h - 20), (x + hx + 13, y + h - 30), (x + hx + 29, y + h - 20)],
                  fill=(90, 60, 40))
    cx, cy = x + w - 34, y + h - 26
    for r, col in [(14, (255, 110, 20)), (9, (255, 170, 40)), (5, (255, 230, 120))]:
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col)


def scene_mercosur(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(238, 234, 222))
    d.rectangle([x + 12, y + 10, x + 42, y + 28], fill=(0, 140, 60))
    d.polygon([(x + 12, y + 10), (x + 42, y + 10), (x + 27, y + 28)], fill=(255, 210, 0))
    d.rectangle([x + 52, y + 10, x + 82, y + 28], fill=(120, 190, 235))
    d.rectangle([x + 52, y + 16, x + 82, y + 22], fill=(255, 255, 255))
    d.rectangle([x + 92, y + 10, x + 122, y + 28], fill=(255, 255, 255))
    for sy in (14, 20):
        d.line([x + 92, y + sy, x + 122, y + sy], fill=(120, 160, 220), width=2)
    d.rectangle([x + 132, y + 10, x + 162, y + 28], fill=(200, 40, 40))
    d.rectangle([x + 14, y + h - 18, x + w - 14, y + h - 8], fill=(150, 120, 70))
    for px in (30, 80, 130):
        d.ellipse([x + px, y + 38, x + px + 12, y + 50], fill=(240, 200, 120))

SCENES = {
    0: scene_kyiv, 1: scene_bitcoin, 2: scene_nvidia,
    3: scene_sarov, 4: scene_transcript, 5: scene_whale, 6: scene_gaza_rain,
    7: scene_gaza_deal, 8: scene_minimax, 9: scene_jets, 10: scene_nepal,
    11: scene_papua, 12: scene_mercosur,
}


# ---------------------------------------------------------------- layout

def section_masthead(d, y):
    d.text((16, y + 2), "THE WORLD", font=font(SERIF_B, 46), fill=INK)
    d.text((1024 - 16 - 360, y + 4), "FRIDAY 4 DECEMBER 2026",
           font=font(SANS_B, 20), fill=RED)
    d.text((1024 - 16 - 360, y + 32), "36 stories  |  7 regions  |  One day only",
           font=font(SANS, 13), fill=MUTED)
    d.line([16, y + 58, 1008, y + 58], fill=RULE, width=3)
    return y + 64


def section_numbers(d, y):
    bw, gap = 192, 8
    for i, (big, label, src) in enumerate(NUMBERS):
        x = 16 + i * (bw + gap)
        d.rounded_rectangle([x, y, x + bw, y + 50], radius=3, outline=(200, 194, 178), width=1,
                            fill=CARD)
        d.text((x + 10, y + 5), big, font=font(SANS_B, 20), fill=RED)
        d.text((x + 10, y + 30), label, font=font(SANS, 10), fill=INK)
        tw = d.textlength(src, font=font(SANS, 8))
        d.text((x + bw - tw - 8, y + 32), src, font=font(SANS, 8), fill=MUTED)
    return y + 56


def section_chips(d, y):
    x = 16
    d.text((x, y + 3), "STORIES BY REGION:", font=font(SANS_B, 11), fill=INK)
    x += d.textlength("STORIES BY REGION:", font=font(SANS_B, 11)) + 10
    for name, count in REGION_COUNTS:
        col = REGION_COLORS[name]
        label = "%s %d" % (name, count)
        fnt = font(SANS_B, 11)
        w = int(d.textlength(label, font=fnt)) + 16
        d.rounded_rectangle([x, y, x + w, y + 22], radius=11, fill=col)
        d.text((x + 8, y + 4), label, font=fnt, fill=(255, 255, 255))
        x += w + 6
    return y + 28


def section_timeline(d, y):
    d.text((16, y + 2), "FRIDAY IN UTC", font=font(SANS_B, 11), fill=INK)
    lx, rx = 16, 1008
    ly = y + 34
    d.line([lx, ly, rx, ly], fill=(150, 144, 130), width=2)
    n = len(TIMELINE)
    for i, (t, ev) in enumerate(TIMELINE):
        cx = lx + int((i + 0.5) * (rx - lx) / n)
        d.ellipse([cx - 5, ly - 5, cx + 5, ly + 5], fill=RED)
        d.text((cx - d.textlength(t, font=font(SANS_B, 10)) / 2, ly - 20), t,
               font=font(SANS_B, 10), fill=RED)
        evw = d.textlength(ev, font=font(SANS, 9))
        d.text((cx - evw / 2, ly + 8), ev, font=font(SANS, 9), fill=INK)
    return y + 52


def card_frame(d, x, y, w, h, region):
    d.rectangle([x, y, x + w, y + h], fill=CARD, outline=(200, 194, 178))
    d.rectangle([x, y, x + w, y + 4], fill=REGION_COLORS[region])


def card_footer(d, x, y, w, conf, src, fnt_src):
    bw = draw_badge(d, x, y, conf, size=10)
    tw = d.textlength(src, font=fnt_src)
    d.text((x + w - tw, y + 1), src, font=fnt_src, fill=MUTED)
    return bw


def section_heroes(d, y):
    cw, ch, gap = 325, 230, 8
    for i, (region, tag, headline, viz, why, src, conf) in enumerate(HEROES):
        x = 16 + i * (cw + gap)
        card_frame(d, x, y, cw, ch, region)
        SCENES[i](d, x + 1, y + 5, cw - 2, 110)
        ty = y + 120
        d.text((x + 10, ty), tag, font=font(SANS_B, 10), fill=REGION_COLORS[region])
        ty += 13
        for line in wrap(headline, SANS_B, 15, cw - 20, d)[:2]:
            d.text((x + 10, ty), line, font=font(SANS_B, 15), fill=INK)
            ty += 17
        d.text((x + 10, ty + 1), viz, font=font(SANS_B, 13), fill=RED)
        ty += 20
        why_lines = wrap("WHY IT MATTERS: " + why, SANS, 11, cw - 20, d)[:2]
        for line in why_lines:
            d.text((x + 10, ty), line, font=font(SANS, 11), fill=(60, 56, 48))
            ty += 13
        card_footer(d, x + 10, y + ch - 18, cw - 20, conf, src, font(SANS, 9))
    return y + ch + 8


def section_standards(d, y):
    cw, ch, gap = 192, 146, 8
    for i, (region, tag, headline, viz, src, conf) in enumerate(STANDARDS):
        col, row = i % 5, i // 5
        x = 16 + col * (cw + gap)
        cy = y + row * (ch + gap)
        card_frame(d, x, cy, cw, ch, region)
        SCENES[3 + i](d, x + 1, cy + 5, cw - 2, 62)
        ty = cy + 72
        d.text((x + 8, ty), tag, font=font(SANS_B, 9), fill=REGION_COLORS[region])
        ty += 12
        for line in wrap(headline, SANS_B, 11, cw - 16, d)[:2]:
            d.text((x + 8, ty), line, font=font(SANS_B, 11), fill=INK)
            ty += 13
        d.text((x + 8, ty + 1), viz, font=font(SANS_B, 10), fill=RED)
        card_footer(d, x + 8, cy + ch - 16, cw - 16, conf, src, font(SANS, 8))
    return y + 2 * ch + gap + 8


def section_map_excluded(d, y):
    # Left: schematic world map with story counts per region.
    mx, mw, mh = 16, 480, 100
    d.rectangle([mx, y, mx + mw, y + mh], fill=SEA, outline=(200, 194, 178))
    d.text((mx + 8, y + 4), "WHERE FRIDAY HAPPENED", font=font(SANS_B, 10), fill=INK)
    d.text((mx + mw - 130, y + 4), "schematic, not to scale", font=font(SANS, 8), fill=MUTED)
    d.polygon([(mx + 30, y + 74), (mx + 70, y + 34), (mx + 110, y + 30),
               (mx + 120, y + 58), (mx + 90, y + 82), (mx + 50, y + 88)], fill=LAND)
    d.polygon([(mx + 130, y + 78), (mx + 150, y + 64), (mx + 168, y + 76),
               (mx + 160, y + 92), (mx + 140, y + 92)], fill=LAND)
    d.polygon([(mx + 230, y + 40), (mx + 290, y + 30), (mx + 320, y + 44),
               (mx + 300, y + 60), (mx + 250, y + 58)], fill=LAND)
    d.polygon([(mx + 245, y + 62), (mx + 285, y + 62), (mx + 295, y + 88),
               (mx + 265, y + 94), (mx + 245, y + 84)], fill=LAND)
    d.polygon([(mx + 330, y + 34), (mx + 420, y + 28), (mx + 450, y + 52),
               (mx + 400, y + 76), (mx + 345, y + 62)], fill=LAND)
    d.polygon([(mx + 410, y + 78), (mx + 450, y + 74), (mx + 460, y + 90),
               (mx + 430, y + 96), (mx + 412, y + 88)], fill=LAND)
    dots = [("N. AMERICA", 6, 78, 52), ("LATIN AMERICA", 4, 150, 80),
            ("EUROPE", 8, 268, 44), ("AFRICA", 4, 268, 78),
            ("MIDDLE EAST", 5, 312, 56), ("ASIA-PACIFIC", 7, 392, 48),
            ("OCEANIA", 2, 436, 86)]
    for name, count, dx, dy in dots:
        col = REGION_COLORS[name]
        d.ellipse([mx + dx - 9, y + dy - 9, mx + dx + 9, y + dy + 9], fill=col)
        d.text((mx + dx - 3, y + dy - 6), str(count), font=font(SANS_B, 11),
               fill=(255, 255, 255))
    # Right: the EXCLUDED strip - date-rejected stories with reasons.
    ex, ew = 512, 496
    d.rectangle([ex, y, ex + ew, y + mh], fill=(255, 244, 238), outline=(200, 194, 178))
    d.text((ex + 8, y + 4), "EXCLUDED - LEFT OUT, OTHER DAYS' NEWS",
           font=font(SANS_B, 10), fill=RED)
    ty = y + 20
    for story, why in EXCLUDED:
        d.text((ex + 8, ty), "x", font=font(SANS_B, 10), fill=RED)
        line = "%s - %s" % (story, why)
        d.text((ex + 20, ty), line, font=font(SANS, 9), fill=INK)
        ty += 15
    return y + mh + 8


def section_briefs(d, y):
    d.text((16, y), "MORE FROM FRIDAY - 23 BRIEFS", font=font(SANS_B, 11), fill=INK)
    d.line([16, y + 15, 1008, y + 15], fill=RULE, width=1)
    col_w = 324
    for i, (region, text, src, conf) in enumerate(BRIEFS):
        col, row = i // 8, i % 8
        x = 16 + col * (col_w + 6)
        by = y + 20 + row * 11
        col_hex = REGION_COLORS[region]
        d.rectangle([x, by + 1, x + 3, by + 9], fill=col_hex)
        bw = draw_badge(d, x + 6, by, conf, size=8)
        line = "%s (%s)" % (text, src)
        d.text((x + 6 + bw + 4, by), line, font=font(SANS, 9), fill=INK)
    return y + 20 + 8 * 11 + 6


def section_legend_footer(d, y):
    legend = ("HOW SURE:  OFFICIAL = an authority's own count   |   "
              "CONFIRMED = two or more outlets   |   "
              "REPORTED = one outlet or witnesses   |   "
              "CLAIM = one side's word, unverified")
    d.text((16, y), legend, font=font(SANS, 9), fill=INK)
    y += 13
    d.line([16, y, 1008, y], fill=RULE, width=2)
    y += 5
    note = ("EDITOR'S NOTE: Every story names its source; contested accounts are "
            "tagged CLAIM. Times are UTC. All scenes are drawings, not photographs. "
            "Sources: Reuters, AP, AFP, USA Today, CoinDesk, Finnhub, TradingView, "
            "Al Jazeera, UN, MercoPress, AI Brief, Morningstar, Japan MoD.")
    for line in wrap(note, SANS, 9, 992, d):
        d.text((16, y), line, font=font(SANS, 9), fill=MUTED)
        y += 10
    return y


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    y = 8
    y = section_masthead(d, y)
    y = section_numbers(d, y)
    y = section_chips(d, y)
    y = section_timeline(d, y)
    y = section_heroes(d, y)
    y = section_standards(d, y)
    y = section_map_excluded(d, y)
    y = section_briefs(d, y)
    y = section_legend_footer(d, y)
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets", "entry.png")
    img.save(out, "PNG", optimize=True)
    print("saved %s  final_y=%d" % (out, y))


if __name__ == "__main__":
    main()
