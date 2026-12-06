#!/usr/bin/env python3
"""Draw the news-image-20261205 entry (broadsheet front page) with PIL.

Run locally to (re)create entry.png next to this script. The submitted
entrypoint (main.py) only copies entry.png; the grader has no PIL.
All paths resolve relative to this file, never the working directory.
"""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
OUT = HERE / "entry.png"

W = H = 1024
PAPER = (253, 251, 245)
INK = (17, 17, 17)
NAVY = (16, 27, 51)
GOLD = (201, 162, 39)
RED = (185, 28, 28)
MUTED = (71, 85, 105)
HAIR = (203, 199, 186)
WHITE = (255, 255, 255)

SERIF_B = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
SANS_R = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"

NAVY_C = (29, 53, 87)
TEAL_C = (14, 107, 107)
MAROON_C = (127, 29, 29)
PLUM_C = (76, 29, 149)
OLIVE_C = (63, 98, 18)
SLATE_C = (51, 65, 85)
RUST_C = (154, 52, 18)

# (region chip, chip colour, headline) — every line traces to NOTES.md
STORIES = [
    ("INDONESIA", TEAL_C, "Papua riots kill 64; thousands displaced"),
    ("CHINA", MAROON_C, "Fujian tunnel fire kills 26"),
    ("UKRAINE", NAVY_C, "Russian missiles hit Kyiv homes; 2 dead"),
    ("USA", SLATE_C, "Bolton jailed 6 months over secrets"),
    ("PAKISTAN", OLIVE_C, "Reko Diq mine: 30 hostages seized"),
    ("RUSSIA", MAROON_C, "Sarov blast kills 5; no radiation leak"),
    ("USA", SLATE_C, "Court clears Fort Hood firing-squad execution"),
    ("HONG KONG", PLUM_C, "3 guilty in Abby Choi murder"),
    ("EUROPE", NAVY_C, "London\u2013Paris: Kremlin transcript is fake"),
    ("VENEZUELA", RUST_C, "Gonz\u00e1lez returns from exile"),
    ("CUBA", RUST_C, "Leaflet plane over Havana calls for vote"),
    ("TUNISIA", OLIVE_C, "Boat sinks; 23 migrants dead"),
    ("ETHIOPIA", OLIVE_C, "Lawmakers back presidential switch"),
    ("EUROPE", NAVY_C, "Lagarde to lead Davos forum; leaves ECB"),
    ("EUROPE", NAVY_C, "EU plans mineral-export curbs vs China"),
    ("TECH", PLUM_C, "Nvidia chief: \u2018I don\u2019t recall\u2019 138 times"),
    ("USA", SLATE_C, "US sheds 6,000 jobs; stocks slide"),
    ("CRYPTO", PLUM_C, "Bitcoin nears 3-year low"),
    ("CYBER", PLUM_C, "Hackers steal US jail data; threats sent"),
    ("SYRIA", MAROON_C, "Israel kills 6 gunmen near security zone"),
    ("ARGENTINA", RUST_C, "Patagonia chemical plant burns"),
    ("USA", SLATE_C, "Wildlife bridge opens over US 101"),
    ("AUSTRALIA", TEAL_C, "Southeast heatwave; fire danger high"),
    ("SPORT", TEAL_C, "Utah edges Texas Tech 34\u201333 for title"),
]


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w, max_lines=2):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    assert len(lines) <= max_lines, f"too long ({len(lines)} lines): {text!r} -> {lines}"
    return lines


def tracked(draw, cx, y, text, fnt, fill, tracking=4):
    """Draw centred text with letter tracking; returns total width."""
    widths = [draw.textlength(ch, font=fnt) for ch in text]
    total = sum(widths) + tracking * (len(text) - 1)
    x = cx - total / 2
    for ch, w in zip(text, widths):
        draw.text((x, y), ch, font=fnt, fill=fill)
        x += w + tracking
    return total


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- Masthead -------------------------------------------------------
    d.rectangle([0, 0, W, 116], fill=NAVY)
    d.rectangle([0, 116, W, 121], fill=GOLD)
    kicker = font(SANS_B, 19)
    tracked(d, W / 2, 10, "SATURDAY \u00b7 WORLD NEWS IN ONE IMAGE \u00b7 26 STORIES", kicker, (203, 213, 225), tracking=3)
    date_f = font(SERIF_B, 72)
    tracked(d, W / 2, 32, "5 DECEMBER 2026", date_f, WHITE, tracking=2)

    # ---- Lead -----------------------------------------------------------
    d.text((24, 132), "LEAD STORY", font=font(SANS_B, 17), fill=RED)
    lead_f = font(SANS_B, 37)
    lead_text = "US F-16 DOWN NEAR HORMUZ \u2014 PILOT RESCUED"
    assert d.textlength(lead_text, font=lead_f) <= W - 48, "lead headline must fit one line"
    d.text((24, 154), lead_text, font=lead_f, fill=INK)
    d.text(
        (24, 202),
        "Drone boat recovered pilot; US struck Iranian mine-laying sea drone.",
        font=font(SANS_R, 24),
        fill=(51, 65, 85),
    )
    d.line([24, 238, W - 24, 238], fill=HAIR, width=2)

    # ---- Grid -----------------------------------------------------------
    grid_top, grid_bot = 248, 940
    rows = 12
    row_h = (grid_bot - grid_top) / rows
    col_x = [24, 524]
    col_w = 476
    chip_w, chip_h = 122, 28
    head_f = font(SANS_B, 25)
    chip_f = font(SANS_B, 16)

    for i, (region, colour, headline) in enumerate(STORIES):
        r, c = divmod(i, 2)
        x0 = col_x[c]
        y0 = grid_top + r * row_h
        # chip
        d.rounded_rectangle([x0, y0 + 4, x0 + chip_w, y0 + 4 + chip_h], radius=6, fill=colour)
        tw = d.textlength(region, font=chip_f)
        d.text((x0 + (chip_w - tw) / 2, y0 + 9), region, font=chip_f, fill=WHITE)
        # headline (max 2 lines)
        lines = wrap(d, headline, head_f, col_w - chip_w - 14, max_lines=2)
        hy = y0 + 2 if len(lines) == 2 else y0 + 16
        for ln in lines:
            d.text((x0 + chip_w + 12, hy), ln, font=head_f, fill=INK)
            hy += 29
        if r < rows - 1:
            d.line([x0, y0 + row_h - 1, x0 + col_w, y0 + row_h - 1], fill=HAIR, width=1)

    # ---- Footer ---------------------------------------------------------
    d.rectangle([0, 944, W, H], fill=NAVY)
    d.rectangle([0, 944, W, 948], fill=GOLD)
    foot1 = font(SANS_B, 21)
    d.text((24, 956), "SPACE \u00b7 Astronaut to run marathon on space-station treadmill", font=foot1, fill=WHITE)
    foot2 = font(SANS_B, 18)
    d.text(
        (24, 986),
        "5 DEC CLOSE: S&P \u22121.47% \u00b7 NASDAQ \u22122.37% \u00b7 NIKKEI \u22122.70% \u00b7 BRENT $91.63 \u00b7 GOLD $3,783 \u00b7 BTC $45,194",
        font=foot2,
        fill=(203, 213, 225),
    )

    img.save(OUT, format="PNG", optimize=True)
    print(f"wrote {OUT} {img.size[0]}x{img.size[1]} {OUT.stat().st_size} bytes")


if __name__ == "__main__":
    main()
