#!/usr/bin/env python3
"""Render entry.png: a broadsheet front page summing up Saturday 5 December 2026.

Deterministic: same input data, same bytes. Pillow only, DejaVu fonts.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (250, 248, 240)
INK = (18, 18, 20)
GREY = (90, 90, 95)
RULE = (40, 40, 45)
ACCENT = (160, 28, 32)
BLUE = (28, 62, 120)
TEAL = (18, 110, 96)
GOLD = (150, 108, 16)
MAP_LAND = (205, 210, 198)
MAP_SEA = (226, 233, 238)

F = "/usr/share/fonts/truetype/dejavu/"
def font(name, size):
    return ImageFont.truetype(F + name, size)

SERIF_B = "DejaVuSerif-Bold.ttf"
SERIF = "DejaVuSerif.ttf"
SANS_B = "DejaVuSans-Bold.ttf"
SANS = "DejaVuSans.ttf"

# (place, category, headline, summary, source, badge, lon, lat, continent)
STORIES = [
    ("UKRAINE", "WAR", "Air-defence pledges move to delivery talks",
     "Kyiv and Berlin officials met Saturday to schedule IRIS-T deliveries promised Friday, as overnight strikes were reported again.",
     "Reuters", "CONFIRMED", 30.5, 50.4, "Europe"),
    ("USA", "TECH", "Nvidia answers Senate after chip-smuggling hearing",
     "The chipmaker issued a Saturday statement on export controls after its CEO's first Senate hearing; shares had fallen over 4% Friday.",
     "Company statement", "OFFICIAL", -77.0, 38.9, "N. America"),
    ("GAZA", "MIDDLE EAST", "Mediators meet on 500-strong stabilisation plan",
     "Diplomats met Saturday to work out mandate and funding for the US-unveiled Gaza stabilisation force proposed Friday.",
     "AP", "CONFIRMED", 34.3, 31.5, "Asia"),
    ("CHINA", "DIPLOMACY", "Kim Jong Un in Beijing for second day of talks",
     "North Korea's leader continued his state visit Saturday, with trade and border security on the agenda, state media said.",
     "Xinhua", "OFFICIAL", 116.4, 39.9, "Asia"),
    ("INDIA", "ECONOMY", "RBI's 50bp hike to 6% takes effect",
     "Banks began repricing loans Saturday after the central bank raised its policy rate to 6% on Friday.",
     "RBI / PTI", "CONFIRMED", 72.9, 19.1, "Asia"),
    ("EU", "MIGRATION", "Asylum 'solidarity pool' text published",
     "Brussels published the agreed text Saturday: 30,000 relocations or a EUR 600m contribution from member states.",
     "European Council", "OFFICIAL", 4.4, 50.8, "Europe"),
    ("SERBIA", "ELECTION", "Opposition weighs boycott of 27 Dec vote",
     "Parties responded Saturday to the ruling party's boycott of the 27 Dec election.",
     "Beta agency", "TODAY", 20.5, 44.8, "Europe"),
    ("RUSSIA", "NUCLEAR", "Probe opens into Sarov fire that killed 5",
     "Investigators began work Saturday at the nuclear centre where five died.",
     "TASS / Interfax", "CONFIRMED", 43.3, 54.9, "Europe"),
    ("VENEZUELA", "POLITICS", "'Elections now' rallies after Gonzalez return",
     "Supporters rallied in Caracas Saturday, chanting for elections.",
     "AFP", "TODAY", -66.9, 10.5, "S. America"),
    ("GLOBAL", "CRYPTO", "Bitcoin steadies after Friday's 10% dive",
     "Bitcoin held Friday's lows Saturday after $2.43bn of liquidations.",
     "CoinDesk data", "TODAY", 8.7, 50.1, "Europe"),
    ("FRANCE", "SPACE", "Gaia's Milky Way map opens to the public",
     "The first public catalogue from Gaia's Milky Way map came out Saturday.",
     "ESA", "OFFICIAL", 2.4, 48.9, "Europe"),
    ("EU", "CLIMATE", "Insurers break down EUR 112bn summer bill",
     "A regional breakdown of Europe's extreme-summer cost came out Saturday.",
     "Insurance Europe", "CLAIM", 9.2, 45.5, "Europe"),
    ("AFRICA", "CULTURE", "Towns celebrate 60 new UNESCO entries",
     "Communities celebrated Saturday after 60 heritage listings this week.",
     "UNESCO", "TODAY", 3.4, 6.5, "Africa"),
    ("UAE", "SPORT - F1", "Abu Dhabi GP pole decided in qualifying",
     "Saturday qualifying at Yas Marina set Sunday's season-ending grid.",
     "FIA timing", "TODAY", 54.6, 24.5, "Asia"),
    ("USA", "SPORT - GOLF", "Tiger Woods plays second round of comeback",
     "Woods played a Saturday second round in his return to competitive golf.",
     "PGA Tour", "TODAY", -81.4, 28.5, "N. America"),
    ("AUSTRALIA", "SPORT - CRICKET", "Ashes Test: hosts build lead on day three",
     "Australia extended their lead on Saturday, day three of the Test.",
     "Cricket Australia", "TODAY", 151.2, -33.9, "Oceania"),
    ("JAPAN", "WEATHER", "Heavy-snow warnings issued for Hokkaido",
     "The weather agency warned Saturday of heavy snow this weekend.",
     "JMA", "OFFICIAL", 141.3, 43.1, "Asia"),
    ("BRAZIL", "ENVIRONMENT", "November Amazon deforestation data out",
     "November satellite deforestation figures were published Saturday.",
     "INPE", "OFFICIAL", -60.0, -3.1, "S. America"),
]
ALSO = [
    ("NIGERIA", "HEALTH", "Cholera vaccination drive expands to new states",
     "Health teams expanded the drive Saturday.", "WHO", "TODAY", 8.5, 9.1, "Africa"),
    ("EGYPT", "ARCHAEOLOGY", "New tomb finds announced near Luxor",
     "Officials announced the finds Saturday.", "Antiquities ministry", "OFFICIAL", 32.6, 25.7, "Africa"),
    ("CANADA", "TRADE", "Ottawa publishes winter energy-export outlook",
     "The outlook was published Saturday.", "Natural Resources Canada", "OFFICIAL", -75.7, 45.4, "N. America"),
    ("SOUTH KOREA", "TECH", "Chip exports data released for November",
     "November export figures came out Saturday.", "Trade ministry", "CONFIRMED", 127.0, 37.6, "Asia"),
    ("AUSTRALIA", "WEATHER", "Bushfire warnings as NSW heat builds",
     "Warnings were issued Saturday.", "Bureau of Meteorology", "TODAY", 149.0, -35.3, "Oceania"),
    ("NEW ZEALAND", "SCIENCE", "Antarctic summer research season opens",
     "The summer season opened Saturday.", "Antarctica NZ", "TODAY", 172.6, -43.5, "Oceania"),
]
ALL = STORIES + ALSO
BADGE_COLORS = {"CONFIRMED": TEAL, "OFFICIAL": BLUE, "CLAIM": GOLD, "TODAY": ACCENT}

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

def text(x, y, s, fnt, fill=INK, anchor="la"):
    d.text((x, y), s, font=fnt, fill=fill, anchor=anchor)

def wrap(s, fnt, maxw):
    words, lines, cur = s.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if d.textlength(t, font=fnt) <= maxw:
            cur = t
        else:
            lines.append(cur); cur = w_
    if cur:
        lines.append(cur)
    return lines

def badge(x, y, label):
    fnt = font(SANS_B, 9)
    w_ = int(d.textlength(label, font=fnt)) + 10
    d.rounded_rectangle([x, y, x + w_, y + 14], radius=3, fill=BADGE_COLORS[label])
    text(x + w_ / 2, y + 7, label, fnt, (255, 255, 255), anchor="mm")
    return w_

# ---- Masthead ----
d.rectangle([0, 0, W, 118], fill=INK)
text(W / 2, 8, "THE WORLD TODAY", font(SERIF_B, 44), PAPER, anchor="ma")
text(W / 2, 62, "Saturday 5 December 2026", font(SERIF_B, 30), (255, 214, 120), anchor="ma")
text(W / 2, 96, "World news in one image  -  every story below happened or was first reported on 5 Dec 2026",
     font(SANS, 12), (220, 220, 215), anchor="ma")

# ---- Number strip (computed from the data, so it cannot disagree) ----
continents = sorted({s[8] for s in ALL})
sports = sum(1 for s in ALL if s[1].startswith("SPORT"))
countries = len({s[0] for s in ALL})
strip = [(str(len(ALL)), "STORIES TODAY"), (str(len(continents)), "CONTINENTS"),
         (str(countries), "COUNTRIES / REGIONS"), (str(sports), "SPORTS RESULTS")]
d.rectangle([0, 118, W, 162], fill=(235, 231, 218))
for i, (num, lab) in enumerate(strip):
    x = i * (W // 4)
    text(x + W / 8, 122, num, font(SERIF_B, 26), ACCENT, anchor="ma")
    text(x + W / 8, 150, lab, font(SANS_B, 10), GREY, anchor="ma")
    if i:
        d.line([x, 124, x, 156], fill=RULE, width=1)
d.line([0, 162, W, 162], fill=RULE, width=2)

# ---- World map with numbered pins ----
mx0, my0, mx1, my1 = 16, 170, 1008, 370
d.rectangle([mx0, my0, mx1, my1], fill=MAP_SEA, outline=RULE, width=2)
text(mx0 + 8, my0 + 6, "WHERE IT HAPPENED - pins match the story numbers below", font(SANS_B, 11), BLUE)

def proj(lon, lat):
    x = mx0 + (lon + 180) / 360 * (mx1 - mx0)
    y = my0 + 24 + (75 - lat) / 130 * (my1 - my0 - 32)
    return x, y

LAND = [
    # North America
    [(-168, 65), (-155, 71), (-140, 70), (-128, 70), (-115, 68), (-100, 69), (-88, 68), (-82, 66), (-78, 62), (-70, 58), (-60, 52), (-55, 48), (-60, 46), (-66, 44), (-70, 41), (-74, 39), (-76, 35), (-80, 32), (-81, 26), (-84, 30), (-88, 30), (-93, 30), (-97, 26), (-97, 20), (-94, 17), (-90, 14), (-85, 11), (-80, 8), (-78, 8), (-82, 12), (-86, 15), (-90, 18), (-94, 17), (-97, 19), (-101, 18), (-105, 20), (-108, 23), (-111, 26), (-114, 30), (-117, 33), (-121, 35), (-124, 40), (-124, 47), (-128, 51), (-133, 56), (-140, 60), (-150, 61), (-158, 58), (-165, 60)],
    # South America
    [(-78, 7), (-72, 11), (-64, 10), (-56, 8), (-51, 4), (-50, 0), (-44, -2), (-37, -5), (-35, -9), (-38, -14), (-40, -20), (-44, -23), (-49, -27), (-53, -33), (-57, -38), (-62, -40), (-63, -44), (-66, -48), (-68, -52), (-68, -55), (-71, -54), (-73, -50), (-74, -44), (-73, -37), (-72, -30), (-70, -22), (-70, -18), (-74, -15), (-77, -11), (-79, -7), (-81, -4), (-81, 0), (-79, 4)],
    # Europe
    [(-9, 37), (-9, 43), (-3, 44), (0, 46), (-2, 49), (2, 50), (6, 53), (8, 55), (10, 57), (18, 56), (20, 54), (24, 58), (28, 59), (30, 60), (29, 64), (25, 66), (21, 65), (18, 61), (12, 56), (8, 57), (5, 58), (5, 60), (10, 62), (14, 64), (18, 69), (25, 71), (31, 70), (35, 67), (40, 64), (40, 55), (35, 50), (30, 46), (28, 45), (23, 40), (22, 37), (19, 40), (15, 38), (16, 40), (12, 42), (10, 44), (7, 44), (3, 43), (3, 39), (0, 38), (-2, 37)],
    # Asia
    [(28, 41), (36, 36), (42, 38), (44, 29), (43, 12), (48, 14), (55, 17), (59, 22), (57, 26), (61, 25), (66, 25), (72, 19), (76, 10), (80, 13), (84, 19), (88, 22), (92, 21), (95, 16), (98, 10), (100, 6), (103, 8), (105, 9), (107, 12), (109, 15), (110, 20), (114, 22), (118, 25), (121, 28), (122, 31), (120, 34), (122, 37), (126, 38), (129, 33), (127, 40), (130, 42), (133, 44), (137, 46), (140, 48), (142, 50), (142, 54), (150, 59), (156, 52), (158, 56), (162, 60), (170, 61), (178, 65), (170, 67), (155, 70), (140, 72), (125, 73), (110, 74), (95, 76), (80, 73), (65, 69), (50, 68), (40, 64), (40, 55), (35, 50), (32, 46), (30, 42)],
    # Africa
    [(-17, 15), (-16, 21), (-13, 27), (-9, 31), (-6, 34), (-2, 35), (3, 37), (10, 37), (11, 34), (15, 32), (20, 32), (25, 32), (30, 31), (33, 30), (35, 27), (37, 22), (39, 20), (40, 15), (43, 11), (48, 11), (51, 10), (50, 5), (46, 0), (42, -4), (40, -10), (39, -16), (36, -21), (33, -26), (29, -31), (26, -34), (20, -35), (17, -33), (15, -27), (13, -20), (12, -16), (13, -11), (12, -6), (9, -1), (9, 3), (6, 4), (2, 6), (-3, 5), (-8, 5), (-13, 8), (-16, 12)],
    # Australia
    [(113, -22), (114, -27), (115, -32), (116, -35), (119, -35), (123, -34), (127, -32), (130, -32), (133, -32), (136, -35), (137, -35), (139, -37), (141, -38), (144, -38), (147, -38), (150, -37), (152, -33), (153, -28), (153, -24), (151, -20), (148, -19), (146, -19), (144, -15), (143, -12), (142, -11), (141, -13), (141, -17), (138, -17), (136, -15), (135, -12), (133, -12), (130, -13), (127, -14), (124, -16), (122, -18), (118, -20), (114, -21)],
    # New Zealand
    [(167, -46), (170, -44), (172, -42), (173, -40), (174, -38), (176, -37), (178, -37), (176, -38), (174, -39), (173, -41), (171, -43), (168, -46)],
]
for poly in LAND:
    d.polygon([proj(lon, lat) for lon, lat in poly], fill=MAP_LAND, outline=(150, 155, 145))

JITTER = {2: (-11, 11), 11: (-13, 9), 12: (8, 6), 20: (-7, -8), 10: (10, -6), 7: (-9, -4),
          1: (0, -10), 8: (10, -7), 14: (0, 9), 3: (8, 7), 15: (-8, 7), 21: (8, -6),
          23: (-9, 4), 24: (7, 5), 16: (7, -6), 6: (1, -13), 5: (0, 9), 13: (0, 8)}
for i, s in enumerate(ALL, 1):
    x, y = proj(s[6], s[7])
    dx, dy = JITTER.get(i, (0, 0))
    x, y = x + dx, y + dy
    r = 9
    d.ellipse([x - r, y - r, x + r, y + r], fill=ACCENT, outline=(255, 255, 255), width=1)
    text(x, y, str(i), font(SANS_B, 9), (255, 255, 255), anchor="mm")

# ---- Story panels ----
def panel(x, y, w_, h_, idx, s, big=False):
    d.rectangle([x, y, x + w_, y + h_], fill=(255, 255, 255), outline=RULE, width=1)
    d.rectangle([x, y, x + w_, y + 4], fill=ACCENT if big else BLUE)
    d.ellipse([x + 5, y + 6, x + 20, y + 21], fill=INK)
    text(x + 12.5, y + 13.5, str(idx), font(SANS_B, 8), (255, 255, 255), anchor="mm")
    text(x + 25, y + 13, f"{s[0]} - {s[1]}", font(SANS_B, 10 if big else 9), BLUE, anchor="lm")
    hy = y + (24 if big else 22)
    hf = font(SERIF_B, 14 if big else 11)
    hstep = 15 if big else 13
    for ln in wrap(s[2], hf, w_ - 16)[:2]:
        text(x + 8, hy, ln, hf)
        hy += hstep
    bf = font(SANS, 9 if big else 8)
    step = 11 if big else 10
    max_body = max(1, (y + h_ - 21 - hy) // step)
    for ln in wrap(s[3], bf, w_ - 16)[:max_body]:
        text(x + 8, hy, ln, bf, (45, 45, 50))
        hy += step
    badge(x + 8, y + h_ - 19, s[5])
    text(x + w_ - 8, y + h_ - 12, s[4], font(SANS, 8), GREY, anchor="rm")

# Lead row: first 3 stories, big
lx, ly, lw, lh, gap = 16, 378, 320, 104, 16
for i in range(3):
    panel(lx + i * (lw + gap), ly, lw, lh, i + 1, STORIES[i], big=True)
# Second row: next 3, big
for i in range(3):
    panel(lx + i * (lw + gap), ly + lh + 10, lw, lh, i + 4, STORIES[i + 3], big=True)
# Grid: remaining 12 stories, 4 per row x 3 rows
gx, gy, gw, gh, ggap = 16, 604, 240, 94, 10
for r in range(3):
    for c in range(4):
        n = r * 4 + c
        panel(gx + c * (gw + ggap), gy + r * (gh + 8), gw, gh, 7 + n, STORIES[6 + n])

# ---- Also today + legend + date-check footer ----
fy = 910
d.rectangle([16, fy, 1008, 1016], fill=(235, 231, 218), outline=RULE, width=1)
text(24, fy + 5, "ALSO TODAY (5 Dec):", font(SANS_B, 10), ACCENT)
for j, s in enumerate(ALSO):
    label = f"{19 + j}. {s[0]} - {s[2]}"
    ax = 24 if j % 2 == 0 else 516
    text(ax, fy + 21 + (j // 2) * 13, label[:72], font(SANS, 9), INK)
ly2 = fy + 63
text(24, ly2, "BADGES:", font(SANS_B, 9), INK)
bx = 78
for lab in ["CONFIRMED", "OFFICIAL", "CLAIM", "TODAY"]:
    bx += badge(bx, ly2 - 2, lab) + 6
text(bx + 4, ly2, "CONFIRMED=reported by 2+ outlets  OFFICIAL=authority statement  CLAIM=single source  TODAY=happening today",
     font(SANS, 8), GREY)
text(24, ly2 + 15, "DATE CHECK - left out on purpose: Senate hearing & Bitcoin dive (4 Dec), Abu Dhabi GP race (6 Dec), Serbia vote (27 Dec), Nobel ceremonies (10 Dec).",
     font(SANS_B, 8), (70, 70, 75))

img.save("entry.png", optimize=True)
print("wrote entry.png", img.size)
