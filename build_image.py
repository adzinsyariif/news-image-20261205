#!/usr/bin/env python3
"""Render news-image-20261205 v4 entry: one-day world news broadsheet, 1024x1024."""
from PIL import Image, ImageDraw, ImageFont
import os

W = H = 1024
PAPER = (247, 243, 232)
INK = (20, 20, 20)
NAVY = (31, 58, 95)
RED = (176, 42, 31)
GREY = (90, 90, 90)
RULE = (120, 115, 100)
BOXBG = (255, 253, 247)
TAGCOL = {"CONFIRMED": (31, 110, 60), "OFFICIAL": (31, 58, 95), "TODAY": (176, 42, 31), "CLAIM": (150, 100, 10)}

F = "/usr/share/fonts/truetype/dejavu/"
def font(name, size):
    return ImageFont.truetype(F + name, size)

SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

def wrap(text, fnt, maxw):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textbbox((0, 0), t, font=fnt)[2] <= maxw:
            cur = t
        else:
            if cur: lines.append(cur)
            cur = w
    if cur: lines.append(cur)
    return lines

def draw_lines(x, y, lines, fnt, fill, leading):
    for ln in lines:
        d.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y

def tag(x, y, label):
    f = SANS_B(10)
    tw = d.textbbox((0, 0), label, font=f)[2] + 8
    d.rounded_rectangle([x, y, x + tw, y + 15], radius=3, fill=TAGCOL[label])
    d.text((x + 4, y + 2), label, font=f, fill=(255, 255, 255))
    return x + tw + 6

def num_badge(x, y, n):
    d.ellipse([x, y, x + 20, y + 20], fill=NAVY)
    f = SANS_B(11)
    t = str(n)
    tw = d.textbbox((0, 0), t, font=f)[2]
    d.text((x + (20 - tw) / 2, y + 3), t, font=f, fill=(255, 255, 255))

M = 16
# ---------- Masthead ----------
d.rectangle([M, 12, W - M, 15], fill=INK)
d.text((M, 20), "SATURDAY 5 DECEMBER 2026", font=SERIF_B(36), fill=INK)
d.text((W - M, 24), "ONE DAY • ONE PAGE", font=SANS_B(13), fill=RED, anchor="ra")
d.text((W - M, 44), "30 stories • 6 regions", font=SANS(12), fill=GREY, anchor="ra")
kicker = "US jobs shock rattles the Fed • AI trade unwinds • Gambia votes • Gaza floods • Ukraine mourns"
d.text((M, 64), kicker, font=SANS_B(13), fill=NAVY)
d.rectangle([M, 86, W - M, 88], fill=INK)

# ---------- KPI strip ----------
kpis = [
    ("-6,000", "US jobs in Nov\n(exp. +90,000) [1]"),
    ("4.0%", "US jobless rate\nOct rev. 144k [1]"),
    ("-7%+", "Nvidia shares\n~$139.63 Fri [2]"),
    ("$50bn", "OpenAI run rate\nflat, -20% target [3]"),
    ("62", "Papua unrest toll\npolice figure [14]"),
    ("1.15m", "Gambia voters\n1,773 stations [10]"),
]
ky, kh = 94, 68
kw = (W - 2 * M) // 6
for i, (big, lab) in enumerate(kpis):
    x = M + i * kw
    d.rectangle([x, ky, x + kw - 6, ky + kh], outline=RULE, fill=BOXBG)
    d.text((x + 8, ky + 5), big, font=SERIF_B(24), fill=RED if i in (0, 2, 4) else NAVY)
    draw_lines(x + 8, ky + 34, lab.split("\n"), SANS(11), INK, 13)

# ---------- Lead stories ----------
leads = [
    (1, "UNITED STATES — ECONOMY", "CONFIRMED",
     "US loses 6,000 jobs in November as Fed weighs Dec 9 hike",
     "Nonfarm payrolls fell 6,000 vs +90,000 expected; jobless rate eased to 4.0%; Sep–Oct revised down 78,000. S&P 500 -1.5%, Nasdaq 100 -2.6% Friday.",
     "Why it matters: weak print, low joblessness — complicates the Fed's Dec 9 rise.",
     "Sources: Reuters • PBS • BLS data"),
    (6, "UKRAINE — WAR", "CONFIRMED",
     "Russian strikes kill 11, injure 77; Kyiv holds day of mourning",
     "71 drones overnight, 44 downed or suppressed, Air Force said. Energy sector hit 40+ times in first 3 days of winter; outages in Dnipro and 4 regions.",
     "Why it matters: winter grid attacks raise civilian risk as US–Europe peace talks continue without a settlement.",
     "Sources: Kyiv Independent • Ukrainska Pravda • Ukrinform"),
    (8, "GAZA — HUMANITARIAN", "OFFICIAL",
     "Floods swamp Gaza camps as UN chief demands aid access",
     "Heavy rain flooded 67 displacement sites, ~5,000 families affected; ~200,000 children at high flood risk. Guterres urged Israel to lift aid curbs.",
     "Why it matters: fourth winter without adequate shelter; 100,000 tents still awaiting entry, IOM said.",
     "Sources: UN statement • Al Jazeera • ANI"),
]
ly, lh = 168, 172
lw = (W - 2 * M - 12) // 3
for i, (n, place, tg, head, body, why, src) in enumerate(leads):
    x = M + i * (lw + 6)
    d.rectangle([x, ly, x + lw, ly + lh], outline=RULE, fill=BOXBG)
    d.rectangle([x, ly, x + lw, ly + 4], fill=RED)
    num_badge(x + 8, ly + 10, n)
    d.text((x + 34, ly + 13), place, font=SANS_B(11), fill=NAVY)
    tag(x + 8, ly + 34, tg)
    y = ly + 54
    y = draw_lines(x + 8, y, wrap(head, SANS_B(14), lw - 16)[:3], SANS_B(14), INK, 17)
    y += 1
    y = draw_lines(x + 8, y, wrap(body, SANS(11), lw - 16)[:4], SANS(11), INK, 13)
    y += 1
    y = draw_lines(x + 8, y, wrap(why, SANS(11), lw - 16)[:2], SANS(11), NAVY, 13)
    d.text((x + 8, ly + lh - 16), src, font=SANS(11), fill=GREY)

# ---------- Mid stories (10) ----------
mids = [
    (2, "USA — TECH/MARKETS", "CLAIM", "Nvidia may delay 10-Q filing; shares slide over 7%",
     "Reuters/Semafor cite sources; no company comment yet.", "Reuters • Semafor"),
    (3, "USA — TECH", "CLAIM", "OpenAI revenue stalls near $50bn run rate, WSJ reports",
     "Flat vs 2 months ago, ~20% below Q4 target.", "Wall Street Journal"),
    (10, "GAMBIA — POLITICS", "TODAY", "Gambia votes today: Barrow seeks third term",
     "7 candidates, single-round plurality, marble-in-drum voting; polls 08:00–17:00 GMT.", "Al Jazeera • The Point • CDD"),
    (9, "GAZA — DIPLOMACY", "OFFICIAL", "Stabilization force 'could enter Gaza in 30–60 days'",
     "Mladenov told AP; ~500 troops first wave, police training soon.", "AP (updated 5 Dec)"),
    (11, "INDIA — ECONOMY", "OFFICIAL", "India raises key rate 50bp to 6.0%, signals more possible",
     "RBI hike larger than markets expected; rare hawkish guidance on inflation.", "RBI via Money UDN"),
    (12, "TAIWAN/USA — TECH", "CONFIRMED", "TSMC breaks ground on Arizona fab phase 5",
     "Trump cited $365bn US investment; TSMC clarified announced total is $265bn.", "SCMP • LTN • UDN"),
    (5, "USA — COURTS", "OFFICIAL", "John Bolton sentenced to 6 months in prison",
     "Maryland judge: probation 'insufficient' for retaining classified information.", "PBS • Japan Today"),
    (21, "SWITZERLAND — CHESS", "CONFIRMED", "Gukesh draws Game 9; Sindarov keeps 2-point lead",
     "41-move draw in Geneva world title match; champion still trails challenger.", "Sportstar • Chess reports"),
    (23, "UAE — SPORT", "TODAY", "F1 season finale: Abu Dhabi qualifying today 14:00 UTC",
     "Yas Marina, final round. Norris topped Friday practice ahead of Verstappen.", "F1 timetable • Radio Times"),
    (14, "INDONESIA — POLITICS", "OFFICIAL", "Papua unrest death toll rises to 62, police say",
     "Days of unrest after independence anniversary; most victims beaten, police said.", "Japan Today (police)"),
]
my, mh = 346, 405
colw = (W - 2 * M - 8) // 2
rowh = mh // 5
for idx, (n, place, tg, head, body, src) in enumerate(mids):
    col, row = idx % 2, idx // 2
    x = M + col * (colw + 8)
    y = my + row * rowh
    d.rectangle([x, y, x + colw, y + rowh - 5], outline=RULE, fill=BOXBG)
    num_badge(x + 7, y + 6, n)
    d.text((x + 32, y + 9), place, font=SANS_B(11), fill=NAVY)
    tx = tag(x + 7, y + 28, tg)
    d.text((tx, y + 30), src, font=SANS(11), fill=GREY)
    yy = draw_lines(x + 7, y + 46, wrap(head, SANS_B(12), colw - 14)[:1], SANS_B(12), INK, 15)
    draw_lines(x + 7, yy, wrap(body, SANS(11), colw - 14)[:2], SANS(11), INK, 13)

# ---------- Bottom: briefs + map + timeline ----------
by = 757
d.rectangle([M, by, W - M, by + 2], fill=INK)
d.text((M, by + 6), "AND ALSO — 17 MORE STORIES OF THE DAY", font=SANS_B(13), fill=NAVY)
briefs = [
    (4, "UK/Tech", "King Charles + Google, Microsoft, Nvidia agree 10 AI principles [BBC]"),
    (7, "Ukraine/Russia", "Kyiv: Stavropol plant hit; Moscow: ships hit, 918 drones downed"),
    (13, "Japan/USA", "US troops: earlier bar curfew, Japan-law training after Okinawa case"),
    (15, "Iran", "Pezeshkian: Iran ready for dialogue, peaceful resolution with US"),
    (16, "Russia", "5 staff killed in blast at nuclear-weapons research centre plant"),
    (17, "UK/France", "London, Paris call alleged leaders' transcript a crude forgery"),
    (18, "USA/Courts", "2nd judge blocks Trump arch; Kennedy Center may close, no razing"),
    (19, "Netherlands", "The Hague: US must drop Match Act curbing ASML exports to China"),
    (20, "China/Tech", "Tesla launches Supervised FSD as Level 2 driver assistance"),
    (22, "S.Africa/Cricket", "Proteas beat Bangladesh by 123 runs, lead ODI series 2-0"),
    (24, "UK/Snooker", "Judd Trump beats O'Sullivan 6-4 into UK Championship semis"),
    (25, "Sudan", "Report: UAE sent vehicles to RSF via Berbera port [MEE]"),
    (26, "Africa/Finance", "AfDB approves $250m green-mobility fund for 6 countries"),
    (27, "Venezuela", "Gonzalez back from exile; Guanare event with Machado due today"),
    (28, "Hong Kong", "Abby Choi murder: ex-husband, in-laws convicted, life sentences"),
    (29, "Global/Culture", "YouTube to demonetize fully AI-generated music [Variety]"),
    (30, "Global", "World Soil Day today; WBBL final: Sixers v Scorchers today"),
]
bx, bw = M, 560
yy = by + 26
for n, pl, txt in briefs:
    d.text((bx, yy), f"{n}.", font=SANS_B(11), fill=RED)
    d.text((bx + 26, yy), f"{pl} — {txt}", font=SANS(11), fill=INK)
    yy += 12

# Map panel (right of briefs)
mx, myy, mw, mh2 = 592, by + 26, 416, 140
d.rectangle([mx, myy, mx + mw, myy + mh2], outline=RULE, fill=(232, 238, 245))
d.text((mx + 8, myy + 5), "WHERE IT HAPPENED — pins = story numbers", font=SANS_B(11), fill=NAVY)
# crude continents (lon/lat -> xy)
def xy(lon, lat):
    return (mx + 8 + (lon + 180) / 360 * (mw - 16), myy + 26 + (75 - lat) / 140 * (mh2 - 34))
conts = [
    [(-168, 65), (-140, 70), (-110, 68), (-85, 66), (-75, 50), (-70, 42), (-80, 32), (-90, 20), (-105, 22), (-120, 35), (-125, 48), (-150, 60)],
    [(-80, 10), (-60, 8), (-50, -5), (-40, -20), (-58, -35), (-70, -50), (-75, -45), (-72, -20), (-77, -5)],
    [(-10, 50), (10, 57), (30, 60), (45, 48), (35, 36), (10, 37), (-10, 36)],
    [(-17, 15), (10, 32), (35, 28), (50, 12), (40, -5), (32, -28), (18, -34), (12, -18), (-8, 5)],
    [(45, 50), (90, 60), (140, 65), (170, 60), (140, 40), (122, 30), (108, 15), (100, 6), (80, 13), (72, 20), (55, 25), (45, 38)],
    [(113, -22), (130, -12), (145, -15), (150, -32), (140, -38), (118, -34)],
]
for c in conts:
    d.polygon([xy(a, b) for a, b in c], fill=(200, 210, 190), outline=(150, 160, 140))
pins = {1: (-98, 39), 2: (-124, 40), 3: (-120, 34), 4: (-3, 53), 5: (-75, 41), 6: (31, 50), 7: (40, 44),
        8: (32, 33), 9: (36, 29), 10: (-16, 13), 11: (78, 21), 12: (121, 23), 13: (138, 37), 14: (138, -4),
        15: (53, 32), 16: (60, 56), 17: (4, 47), 18: (-79, 36), 19: (7, 54), 20: (116, 40), 21: (8, 44),
        22: (25, -34), 23: (54, 24), 24: (1, 56), 25: (30, 15), 26: (38, 0), 27: (-66, 9), 28: (114, 22),
        29: (-95, 36), 30: (151, -34)}
for n, (lon, lat) in pins.items():
    x, y = xy(lon, lat)
    d.ellipse([x - 6, y - 6, x + 6, y + 6], fill=RED, outline=(255, 255, 255))
    f = SANS_B(8)
    t = str(n)
    tw = d.textbbox((0, 0), t, font=f)[2]
    d.text((x - tw / 2, y - 4), t, font=f, fill=(255, 255, 255))

# Timeline strip under map
ty = myy + mh2 + 8
d.text((mx, ty), "TODAY (UTC)", font=SANS_B(11), fill=NAVY)
tl = "08:00 Gambia polls open • 10:30 F1 FP3 • 14:00 F1 qualifying • 17:00 Gambia polls close • WBBL final (Sydney)"
draw_lines(mx, ty + 16, wrap(tl, SANS(11), mw)[:2], SANS(11), INK, 13)

# ---------- Footer ----------
fy = 992
d.rectangle([M, fy - 4, W - M, fy - 3], fill=INK)
d.text((M, fy), "Tags: CONFIRMED = 2+ outlets • OFFICIAL = court/govt/filing • TODAY = scheduled 5 Dec • CLAIM = one side, unverified. US Fri = Sat in Asia.", font=SANS(11), fill=GREY)
d.text((M, fy + 14), "Date check: excluded wrong-date items (e.g. 30 Nov Brazil–Venezuela debt pact; 2 Dec Paraguay charge) — not counted above.", font=SANS(11), fill=GREY)

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
img.save(out, "PNG", optimize=True)
print(out, os.path.getsize(out))
