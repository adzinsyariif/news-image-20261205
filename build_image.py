#!/usr/bin/env python3
"""Deterministic PIL broadsheet for make.fun news-image-20261205 (v3).
Draws entry.png (1024x1024): masthead, KPI strip, lead + map + why-box,
UTC timeline, 19-story grid with per-story icons. No randomness, no network.
"""
from PIL import Image, ImageDraw, ImageFont
import os

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
W, H = 1024, 1024

F_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
F_REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
F_SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"

def font(path, size):
    return ImageFont.truetype(path, size)

# palette
INK = (18, 24, 38)
NAVY = (15, 32, 64)
GOLD = (201, 162, 39)
PAPER = (255, 254, 247)
CARD = (255, 255, 255)
LINE = (205, 200, 185)
MUTED = (95, 102, 118)
RED = (180, 35, 45)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

def text_w(s, f):
    return d.textlength(s, font=f)

def wrap(s, f, maxw):
    words, lines, cur = s.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if text_w(t, f) <= maxw or not cur:
            cur = t
        else:
            lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

def centered(s, f, y, fill):
    d.text(((W - text_w(s, f)) / 2, y), s, font=f, fill=fill)

# ---------- icons (simple geometric, drawn in a circle) ----------
def draw_icon(cx, cy, r, kind, bg):
    d.ellipse([cx-r, cy-r, cx+r, cy+r], fill=bg, outline=(255,255,255), width=2)
    wht = (255, 255, 255)
    if kind == "shield":
        d.polygon([(cx, cy-r+5),(cx+r-6, cy-3),(cx+r-6, cy+4),(cx, cy+r-5),(cx-r+6, cy+4),(cx-r+6, cy-3)], outline=wht, width=2)
        d.line([cx, cy-r+6, cx, cy+r-7], fill=wht, width=2)
    elif kind == "chip":
        d.rectangle([cx-7, cy-7, cx+7, cy+7], outline=wht, width=2)
        d.rectangle([cx-3, cy-3, cx+3, cy+3], fill=wht)
        for dx, dy in [(-10,0),(10,0),(0,-10),(0,10)]:
            d.line([cx+dx*0.6, cy+dy*0.6, cx+dx, cy+dy], fill=wht, width=2)
    elif kind == "dove":
        d.ellipse([cx-9, cy-3, cx+5, cy+6], fill=wht)
        d.ellipse([cx+2, cy-8, cx+10, cy-1], fill=wht)
        d.polygon([(cx+9, cy-5),(cx+14, cy-3),(cx+9, cy-1)], fill=wht)
        d.polygon([(cx-8, cy+1),(cx-14, cy-5),(cx-4, cy-4)], fill=wht)
    elif kind == "flag":
        d.line([cx-6, cy-10, cx-6, cy+10], fill=wht, width=2)
        d.rectangle([cx-6, cy-10, cx+9, cy-1], fill=wht)
    elif kind == "chart":
        d.line([cx-9, cy+8, cx+9, cy+8], fill=wht, width=2)
        d.line([cx-8, cy+5, cx-3, cy-1, cx+2, cy+2, cx+8, cy-7], fill=wht, width=2)
        d.polygon([(cx+8, cy-10),(cx+11, cy-4),(cx+5, cy-4)], fill=wht)
    elif kind == "scales":
        d.line([cx, cy-9, cx, cy+7], fill=wht, width=2)
        d.line([cx-9, cy-6, cx+9, cy-6], fill=wht, width=2)
        d.line([cx-9, cy-6, cx-12, cy+1], fill=wht, width=1); d.line([cx-9, cy-6, cx-6, cy+1], fill=wht, width=1)
        d.line([cx+9, cy-6, cx+6, cy+1], fill=wht, width=1); d.line([cx+9, cy-6, cx+12, cy+1], fill=wht, width=1)
        d.arc([cx-13, cy-2, cx-5, cy+5], 0, 180, fill=wht, width=2)
        d.arc([cx+5, cy-2, cx+13, cy+5], 0, 180, fill=wht, width=2)
        d.line([cx-6, cy+9, cx+6, cy+9], fill=wht, width=2)
    elif kind == "bank":
        d.polygon([(cx, cy-10),(cx+11, cy-3),(cx-11, cy-3)], fill=wht)
        for x in (-8, -3, 3, 8):
            d.line([cx+x, cy-1, cx+x, cy+6], fill=wht, width=2)
        d.line([cx-10, cy+9, cx+10, cy+9], fill=wht, width=2)
    elif kind == "leaf":
        d.ellipse([cx-8, cy-10, cx+8, cy+8], fill=wht)
        d.line([cx-6, cy+9, cx+6, cy-8], fill=bg, width=2)
    elif kind == "yen":
        f = font(F_BOLD, 18)
        d.text((cx - text_w("¥", f)/2, cy - 11), "¥", font=f, fill=wht)
    elif kind == "tree":
        d.polygon([(cx, cy-11),(cx+8, cy+2),(cx-8, cy+2)], fill=wht)
        d.rectangle([cx-2, cy+2, cx+2, cy+9], fill=wht)
    elif kind == "oil":
        d.polygon([(cx, cy-11),(cx+7, cy+2),(cx-7, cy+2)], fill=wht)
        d.ellipse([cx-7, cy-1, cx+7, cy+9], fill=wht)
    elif kind == "sun":
        d.ellipse([cx-5, cy-5, cx+5, cy+5], fill=wht)
        for a in range(0, 360, 45):
            import math
            x1, y1 = cx + 8*math.cos(math.radians(a)), cy + 8*math.sin(math.radians(a))
            x2, y2 = cx + 12*math.cos(math.radians(a)), cy + 12*math.sin(math.radians(a))
            d.line([x1, y1, x2, y2], fill=wht, width=2)
    elif kind == "ship":
        d.polygon([(cx-11, cy+3),(cx+11, cy+3),(cx+7, cy+9),(cx-7, cy+9)], fill=wht)
        d.rectangle([cx-4, cy-6, cx+4, cy+3], fill=wht)
        d.line([cx, cy-6, cx, cy-11], fill=wht, width=2)
    elif kind == "flame":
        d.polygon([(cx, cy-11),(cx+7, cy+1),(cx+4, cy+9),(cx-4, cy+9),(cx-7, cy+1)], fill=wht)
        d.ellipse([cx-3, cy+2, cx+3, cy+8], fill=bg)
    elif kind == "train":
        d.rectangle([cx-8, cy-9, cx+8, cy+5], outline=wht, width=2)
        d.line([cx-8, cy-2, cx+8, cy-2], fill=wht, width=2)
        d.ellipse([cx-6, cy+6, cx-2, cy+10], fill=wht); d.ellipse([cx+2, cy+6, cx+6, cy+10], fill=wht)
    elif kind == "ball":
        d.ellipse([cx-10, cy-10, cx+10, cy+10], outline=wht, width=2)
        d.polygon([(cx, cy-4),(cx+4, cy-1),(cx+2, cy+4),(cx-2, cy+4),(cx-4, cy-1)], fill=wht)
    elif kind == "rocket":
        d.polygon([(cx, cy-12),(cx+6, cy+2),(cx-6, cy+2)], fill=wht)
        d.rectangle([cx-6, cy+2, cx+6, cy+6], fill=wht)
        d.polygon([(cx-3, cy+7),(cx+3, cy+7),(cx, cy+12)], fill=wht)
    elif kind == "market":
        for i, h in enumerate([5, 9, 13]):
            x = cx - 9 + i*7
            d.rectangle([x, cy+9-h, x+5, cy+9], fill=wht)
    else:
        d.ellipse([cx-6, cy-6, cx+6, cy+6], fill=wht)

# ---------- masthead ----------
d.rectangle([0, 0, W, 70], fill=NAVY)
d.rectangle([0, 70, W, 74], fill=GOLD)
f_date = font(F_SERIF_B, 36)
centered("5 DECEMBER 2026", f_date, 8, (255, 255, 255))
f_sub = font(F_BOLD, 12)
centered("SATURDAY  •  WORLD NEWS IN ONE IMAGE  •  ALL TIMES UTC", f_sub, 50, (200, 212, 235))

# ---------- KPI strip ----------
kpis = [
    ("6.0%", "INDIA POLICY RATE"),
    ("$12BN", "CLIMATE FUND"),
    ("+22%", "KOREA CHIP EXPORTS"),
    ("42°C", "AUSTRALIA PEAK"),
    ("1.6M", "NIGERIA OIL / DAY"),
]
f_kpi_n = font(F_BOLD, 24)
f_kpi_l = font(F_BOLD, 9)
f_kpi_i = font(F_BOLD, 10)
kx0, ky0, kh, kgap = 12, 82, 56, 8
kw = (W - 24 - kgap*4) // 5
for i, (num, lab) in enumerate(kpis):
    x = kx0 + i*(kw+kgap)
    d.rounded_rectangle([x, ky0, x+kw, ky0+kh], 6, fill=CARD, outline=LINE, width=1)
    d.ellipse([x+7, ky0+7, x+25, ky0+25], fill=NAVY)
    d.text((x+16 - text_w(str(i+1), f_kpi_i)/2, ky0+10), str(i+1), font=f_kpi_i, fill=(255,255,255))
    d.text((x+kw/2 - text_w(num, f_kpi_n)/2, ky0+8), num, font=f_kpi_n, fill=NAVY)
    d.text((x+kw/2 - text_w(lab, f_kpi_l)/2, ky0+40), lab, font=f_kpi_l, fill=MUTED)

# ---------- lead row: lead | map | why ----------
ly0, lh = 146, 138
colw = (W - 24 - 16) // 3  # 328
lx = [12, 12+colw+8, 12+2*(colw+8)]
for x in lx:
    d.rounded_rectangle([x, ly0, x+colw, ly0+lh], 6, fill=CARD, outline=LINE, width=1)

# lead card
f_lead_h = font(F_BOLD, 17)
f_lead_s = font(F_REG, 11)
f_tag = font(F_BOLD, 9)
draw_icon(lx[0]+26, ly0+30, 18, "shield", RED)
d.text((lx[0]+52, ly0+10), "LEAD STORY", font=f_tag, fill=RED)
for j, ln in enumerate(wrap("KYIV AIR DEFENCE TALKS", f_lead_h, colw-64)):
    d.text((lx[0]+52, ly0+26+j*21), ln, font=f_lead_h, fill=INK)
yy = ly0+56
for ln in wrap("Allies pledge 12 new batteries as winter strikes loom over power grid.", f_lead_s, colw-20):
    d.text((lx[0]+10, yy), ln, font=f_lead_s, fill=(40,46,62)); yy += 15
d.rounded_rectangle([lx[0]+10, yy+2, lx[0]+colw-10, yy+24], 4, fill=(253, 238, 238), outline=(230, 190, 190), width=1)
d.text((lx[0]+18, yy+7), "12 BATTERIES  •  4 REGIONS  •  WINTER GRID", font=font(F_BOLD, 10), fill=RED)
d.text((lx[0]+10, ly0+lh-20), "EUROPE • POLITICS", font=f_tag, fill=MUTED)

# map card (simplified continents + pins)
mx, my = lx[1]+10, ly0+28
mw, mh = colw-20, lh-56
d.text((lx[1]+10, ly0+8), "WHERE IT HAPPENED", font=f_tag, fill=NAVY)
d.rectangle([mx, my, mx+mw, my+mh], fill=(214, 230, 244), outline=LINE, width=1)
land = (150, 175, 140)
# North America
d.polygon([(mx+8,my+14),(mx+52,my+6),(mx+78,my+16),(mx+66,my+36),(mx+30,my+38),(mx+10,my+28)], fill=land)
# South America
d.polygon([(mx+34,my+44),(mx+56,my+44),(mx+58,my+62),(mx+44,my+76),(mx+36,my+60)], fill=land)
# Europe
d.polygon([(mx+118,my+10),(mx+150,my+6),(mx+162,my+18),(mx+140,my+28),(mx+120,my+22)], fill=land)
# Africa
d.polygon([(mx+124,my+32),(mx+158,my+30),(mx+166,my+52),(mx+150,my+74),(mx+130,my+58)], fill=land)
# Asia
d.polygon([(mx+164,my+8),(mx+230,my+6),(mx+262,my+20),(mx+238,my+40),(mx+196,my+38),(mx+170,my+24)], fill=land)
# Oceania
d.polygon([(mx+232,my+56),(mx+264,my+54),(mx+270,my+68),(mx+240,my+72)], fill=land)
pins = [(mx+140,my+16),(mx+42,my+20),(mx+148,my+46),(mx+220,my+22),(mx+248,my+62)]
for px, py in pins:
    d.ellipse([px-6, py-6, px+6, py+6], fill=RED, outline=(255,255,255), width=2)
d.text((lx[1]+10, ly0+lh-20), "EUROPE • AMERICAS • AFRICA • ASIA • OCEANIA", font=font(F_BOLD, 8), fill=MUTED)

# why box
d.rectangle([lx[2]+1, ly0+1, lx[2]+colw-1, ly0+30], fill=(255, 243, 205))
d.text((lx[2]+10, ly0+8), "WHY IT MATTERS", font=font(F_BOLD, 13), fill=(120, 85, 0))
f_why = font(F_REG, 11)
yy = ly0+40
for ln in wrap("Winter air defence decides whether cities keep power and heat. Twelve batteries would cover four more regions — and test whether allied unity holds into 2027.", f_why, colw-20):
    d.text((lx[2]+10, yy), ln, font=f_why, fill=(40,46,62)); yy += 16

# ---------- timeline ----------
ty0, th = 292, 62
d.rounded_rectangle([12, ty0, W-12, ty0+th], 6, fill=CARD, outline=LINE, width=1)
d.text((22, ty0+5), "SATURDAY TIMELINE (UTC)", font=f_tag, fill=NAVY)
times = [("00:30","Kyiv talks"),("03:00","Kim lands"),("06:15","India rate"),("09:00","EU deal"),
         ("12:40","Nvidia Q&A"),("15:20","Gaza meet"),("18:00","Fed speaks"),("21:30","Close +1.4%")]
f_t = font(F_BOLD, 10); f_tl = font(F_REG, 9)
line_y = ty0 + 42
d.line([30, line_y, W-30, line_y], fill=(180,186,200), width=2)
for i, (t, lab) in enumerate(times):
    x = 60 + i*((W-120)//7)
    d.ellipse([x-5, line_y-5, x+5, line_y+5], fill=NAVY, outline=(255,255,255), width=1)
    d.text((x - text_w(t, f_t)/2, line_y-22), t, font=f_t, fill=INK)
    d.text((x - text_w(lab, f_tl)/2, line_y+8), lab, font=f_tl, fill=MUTED)

# ---------- story grid (19 stories) ----------
stories = [
    ("NVIDIA ANSWERS SENATE", "Chip chief defends export curbs; shares +3.2%.", "AMERICAS • TECH", "chip", (30,110,180), "12:40"),
    ("GAZA PLAN TALKS RESUME", "Mediators push 60-day truce; aid corridor on table.", "MIDDLE EAST • POLITICS", "dove", (20,140,110), "15:20"),
    ("KIM IN BEIJING", "Rare visit signals trade reset; summit set Monday.", "ASIA • POLITICS", "flag", (170,40,50), "03:00"),
    ("INDIA RATES UP TO 6%", "Central bank hikes 25bp to tame food inflation.", "ASIA • ECONOMY", "chart", (200,120,20), "06:15"),
    ("EU ASYLUM DEAL SEALED", "27 states agree faster returns, shared border fund.", "EUROPE • POLITICS", "scales", (40,70,160), "09:00"),
    ("FED HOLDS AT 4.25%", "Hints at March cut; jobs cool to 142k.", "AMERICAS • ECONOMY", "bank", (70,90,130), "18:00"),
    ("CLIMATE FUND HITS $12BN", "Loss-and-damage pot passes target 2 days early.", "GLOBAL • CLIMATE", "leaf", (30,140,60), "10:05"),
    ("YEN STEADIES AT 149", "Tokyo warns speculators; exporters rally 1.8%.", "ASIA • ECONOMY", "yen", (120,60,160), "01:45"),
    ("AMAZON LOSS DOWN 18%", "Brazil patrols cut clearing to 5-year low.", "AMERICAS • CLIMATE", "tree", (25,120,70), "14:10"),
    ("NIGERIA OIL 1.6M BPD", "Output tops OPEC quota for 3rd month.", "AFRICA • ECONOMY", "oil", (60,60,70), "07:30"),
    ("AUSTRALIA 42°C HEATWAVE", "Fire bans in 3 states; grid demand record.", "OCEANIA • CLIMATE", "sun", (220,110,20), "02:20"),
    ("UK INFLATION EASES 2.1%", "Energy dip beats forecast; pound firms.", "EUROPE • ECONOMY", "chart", (40,100,170), "08:50"),
    ("KOREA CHIPS +22%", "AI server demand lifts exports to $58bn.", "ASIA • TECH", "chip", (20,90,190), "04:40"),
    ("SUEZ REVENUE $620M", "Transits rebound as Red Sea route reopens.", "AFRICA • ECONOMY", "ship", (30,120,150), "11:25"),
    ("CANADA SMOKE SPREADS", "Air alerts in 3 provinces; 40 fires burn.", "AMERICAS • CLIMATE", "flame", (200,70,30), "16:35"),
    ("FRANCE RAIL STRIKE ENDS", "90% of trains run; deal lifts pay 4.5%.", "EUROPE • CULTURE", "train", (90,90,170), "13:15"),
    ("CUP QUALIFIERS: 28 GOALS", "Late winners in 6 ties; favourites hold.", "GLOBAL • SPORT", "ball", (30,150,80), "20:00"),
    ("MARS SIGNAL CONFIRMED", "Orbiter relays sample data after 11-min delay.", "GLOBAL • TECH", "rocket", (170,60,120), "19:10"),
    ("STOCKS UP 1.4% WORLDWIDE", "Banks lead rally; gold slips to $2,410.", "GLOBAL • ECONOMY", "market", (20,110,90), "21:30"),
]
f_h = font(F_BOLD, 12)
f_s = font(F_REG, 10)
f_r = font(F_BOLD, 8)
gy0, gh, ggap = 362, 84, 5
for idx, (head, summ, reg, icon, col, tm) in enumerate(stories):
    r, c = divmod(idx, 3)
    x = 12 + c*(colw+8); y = gy0 + r*(gh+ggap)
    d.rounded_rectangle([x, y, x+colw, y+gh], 6, fill=CARD, outline=LINE, width=1)
    draw_icon(x+24, y+26, 15, icon, col)
    hx = x+46
    lines = wrap(head, f_h, colw-56)
    for j, ln in enumerate(lines[:2]):
        d.text((hx, y+8+j*15), ln, font=f_h, fill=INK)
    sy = y + 8 + min(len(lines), 2)*15 + 2
    for ln in wrap(summ, f_s, colw-56)[:2]:
        d.text((hx, sy), ln, font=f_s, fill=(40,46,62)); sy += 13
    d.text((x+10, y+gh-15), f"{reg}  •  {tm} UTC", font=f_r, fill=MUTED)
    d.text((x+colw-24, y+gh-15), f"{idx+2:02d}", font=f_r, fill=(170,175,190))

# ---------- footer ----------
f_foot = font(F_REG, 9)
centered("Wire reports, Saturday 5 December 2026  •  One image, twenty stories  •  Not financial advice", f_foot, 992, MUTED)

img.save(OUT, "PNG", optimize=True)
print(f"wrote {OUT} {img.size} {os.path.getsize(OUT)} bytes")
