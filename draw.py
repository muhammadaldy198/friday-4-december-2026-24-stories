#!/usr/bin/env python3
"""Draw a 1024x1024 broadsheet summing up Friday 4 December 2026.

Deterministic PIL drawing: 12 story cards + 12 briefs = 24 stories.
Claims are labelled as claims; sources are shown on the cards.
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
MARGIN = 28
CONTENT_W = W - 2 * MARGIN

NAVY = (15, 35, 64)
NAVY_2 = (22, 48, 84)
RED = (193, 39, 45)
GOLD = (201, 162, 75)
CREAM = (247, 242, 231)
CREAM_2 = (239, 230, 210)
INK = (23, 32, 42)
MUTED = (90, 101, 112)
WHITE = (255, 255, 255)
LINE = (216, 208, 192)

FONT_DIRS = [
    "/usr/share/fonts/truetype/liberation/",
    "/usr/share/fonts/truetype/noto/",
    "/usr/share/fonts/truetype/dejavu/",
]


def font(name, size):
    for directory in FONT_DIRS:
        path = Path(directory) / name
        if path.exists():
            return ImageFont.truetype(str(path), size)
    raise FileNotFoundError(name)


SERIF_B = "LiberationSerif-Bold.ttf"
SERIF = "LiberationSerif-Regular.ttf"
SANS_B = "NotoSans-Bold.ttf"
SANS = "NotoSans-Regular.ttf"
SANS_I = "NotoSans-Italic.ttf"


def text_w(draw, text, fnt):
    box = draw.textbbox((0, 0), text, font=fnt)
    return box[2] - box[0]


def put(draw, xy, text, fnt, fill, max_w=None, anchor="la"):
    if max_w is not None and text_w(draw, text, fnt) > max_w:
        raise ValueError(f"text too wide ({text_w(draw, text, fnt)} > {max_w}): {text!r}")
    draw.text(xy, text, font=fnt, fill=fill, anchor=anchor)


def wrap(draw, text, fnt, max_w):
    lines, current = [], ""
    for word in text.split():
        trial = f"{current} {word}".strip()
        if text_w(draw, trial, fnt) <= max_w:
            current = trial
        else:
            lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


# ---------------------------------------------------------------- illustrations
def illustrate(d, kind, x, y, accent, tint):
    """Simple geometric scene inside the card's top band (x..x+185, y..y+34)."""
    cy = y + 17
    if kind == "flag":  # pole, half-mast flag, rooftops
        d.line([(x + 34, y + 4), (x + 34, y + 30)], fill=NAVY, width=3)
        d.rectangle([x + 34, y + 11, x + 62, y + 20], fill=accent)
        for bx, bh in ((78, 14), (102, 20), (128, 11), (150, 17)):
            d.rectangle([x + bx, y + 30 - bh, x + bx + 18, y + 30], fill=NAVY_2)
    elif kind == "mountain":
        d.polygon([(x + 18, y + 30), (x + 58, y + 6), (x + 98, y + 30)], fill=NAVY_2)
        d.polygon([(x + 48, y + 12), (x + 58, y + 6), (x + 68, y + 12)], fill=WHITE)
        d.polygon([(x + 78, y + 30), (x + 112, y + 12), (x + 146, y + 30)], fill=accent)
        d.rectangle([x + 152, y + 20, x + 172, y + 30], fill=NAVY)
        d.polygon([(x + 149, y + 20), (x + 162, y + 12), (x + 175, y + 20)], fill=RED)
    elif kind == "boat":
        d.line([(x + 70, y + 5), (x + 70, y + 22)], fill=NAVY, width=3)
        d.polygon([(x + 70, y + 6), (x + 70, y + 20), (x + 92, y + 20)], fill=WHITE, outline=NAVY)
        d.polygon([(x + 38, y + 22), (x + 108, y + 22), (x + 96, y + 29), (x + 50, y + 29)], fill=accent)
        for wx in range(18, 168, 26):
            d.arc([x + wx, y + 24, x + wx + 22, y + 34], 180, 360, fill=NAVY_2, width=2)
    elif kind == "tanker":
        d.polygon([(x + 16, y + 23), (x + 118, y + 23), (x + 106, y + 30), (x + 28, y + 30)], fill=NAVY)
        for i, col in enumerate((accent, GOLD, NAVY_2)):
            d.rectangle([x + 34 + i * 24, y + 14, x + 54 + i * 24, y + 23], fill=col)
        d.rectangle([x + 104, y + 9, x + 114, y + 23], fill=WHITE, outline=NAVY)
        mx, my = x + 148, cy + 4  # mine
        for dx, dy in ((0, -11), (0, 11), (-11, 0), (11, 0), (-8, -8), (8, 8), (8, -8), (-8, 8)):
            d.line([(mx, my), (mx + dx, my + dy)], fill=RED, width=2)
        d.ellipse([mx - 7, my - 7, mx + 7, my + 7], fill=RED)
    elif kind == "chart":
        d.line([(x + 22, y + 5), (x + 22, y + 29), (x + 168, y + 29)], fill=NAVY, width=2)
        pts = [(x + 30, y + 9), (x + 66, y + 13), (x + 98, y + 11), (x + 132, y + 21), (x + 162, y + 26)]
        d.line(pts, fill=RED, width=3)
        for px, py in pts:
            d.ellipse([px - 3, py - 3, px + 3, py + 3], fill=RED)
    elif kind == "jobs":
        for i, bh in enumerate((22, 18, 13, 8)):
            bx = x + 34 + i * 34
            d.rectangle([bx, y + 29 - bh, bx + 20, y + 29], fill=accent if i < 3 else RED)
        d.line([(x + 30, y + 6), (x + 162, y + 22)], fill=RED, width=3)
        d.polygon([(x + 162, y + 22), (x + 148, y + 21), (x + 156, y + 13)], fill=RED)
    elif kind == "bank":
        d.polygon([(x + 24, y + 13), (x + 92, y + 4), (x + 160, y + 13)], fill=NAVY)
        d.ellipse([x + 86, y + 7, x + 98, y + 15], fill=GOLD)
        for i in range(5):
            cx = x + 36 + i * 28
            d.rectangle([cx, y + 16, cx + 8, y + 27], fill=accent)
        d.rectangle([x + 24, y + 27, x + 160, y + 30], fill=NAVY)
    elif kind == "train":
        d.rounded_rectangle([x + 24, y + 7, x + 146, y + 25], radius=5, fill=accent)
        for i in range(4):
            d.rectangle([x + 34 + i * 28, y + 11, x + 52 + i * 28, y + 18], fill=WHITE)
        for wx in (46, 82, 124):
            d.ellipse([x + wx - 5, y + 23, x + wx + 5, y + 31], fill=NAVY)
        d.line([(x + 16, y + 31), (x + 168, y + 31)], fill=NAVY, width=2)
        d.line([(x + 152, y + 9), (x + 166, y + 9)], fill=RED, width=3)  # stop bar
        d.line([(x + 152, y + 15), (x + 166, y + 15)], fill=RED, width=3)
    elif kind == "scales":
        d.line([(x + 92, y + 6), (x + 92, y + 28)], fill=NAVY, width=3)
        d.line([(x + 40, y + 9), (x + 144, y + 9)], fill=NAVY, width=3)
        d.ellipse([x + 87, y + 3, x + 97, y + 11], fill=GOLD)
        for px in (x + 46, x + 138):
            d.line([(px, y + 9), (px - 13, y + 21)], fill=NAVY, width=2)
            d.line([(px, y + 9), (px + 13, y + 21)], fill=NAVY, width=2)
            d.arc([px - 15, y + 15, px + 15, y + 29], 0, 180, fill=accent, width=3)
        d.rectangle([x + 76, y + 28, x + 108, y + 31], fill=NAVY)
    elif kind == "sun":
        sx, sy = x + 62, cy
        for dx, dy in ((0, -15), (0, 15), (-15, 0), (15, 0), (-11, -11), (11, 11), (11, -11), (-11, 11)):
            d.line([(sx + dx * 0.72, sy + dy * 0.72), (sx + dx, sy + dy)], fill=RED, width=3)
        d.ellipse([sx - 10, sy - 10, sx + 10, sy + 10], fill=GOLD, outline=RED, width=2)
        d.rounded_rectangle([x + 118, y + 4, x + 128, y + 24], radius=5, outline=NAVY, width=2)
        d.rectangle([x + 121, y + 10, x + 125, y + 26], fill=RED)
        d.ellipse([x + 114, y + 22, x + 132, y + 32], fill=RED)
        d.line([(x + 140, y + 30), (x + 172, y + 30)], fill=accent, width=3)
    elif kind == "summit":
        for px in (x + 52, x + 132):  # two leaders at a table
            d.ellipse([px - 8, y + 5, px + 8, y + 19], fill=NAVY)
            d.pieslice([px - 14, y + 16, px + 14, y + 36], 180, 360, fill=accent)
        d.rectangle([x + 30, y + 26, x + 154, y + 30], fill=NAVY)
        d.line([(x + 92, y + 26), (x + 92, y + 8)], fill=NAVY, width=2)
        d.polygon([(x + 92, y + 8), (x + 110, y + 12), (x + 92, y + 16)], fill=RED)
    elif kind == "chess":
        for r in range(2):
            for c in range(6):
                col = NAVY if (r + c) % 2 else WHITE
                d.rectangle([x + 96 + c * 13, y + 12 + r * 10, x + 109 + c * 13, y + 22 + r * 10],
                            fill=col, outline=LINE)
        px = x + 52  # pawn
        d.ellipse([px - 8, y + 4, px + 8, y + 18], fill=accent)
        d.polygon([(px - 6, y + 18), (px + 6, y + 18), (px + 11, y + 29), (px - 11, y + 29)], fill=accent)
        d.rectangle([px - 13, y + 29, px + 13, y + 32], fill=NAVY)
    else:
        raise ValueError(kind)


# ------------------------------------------------------------------- story data
# kicker, headline (2 lines), summary (2 lines), source, stat, kind, accent, tint
CARDS = [
    ("UKRAINE · WAR", ["Kyiv mourns, then", "missiles return"],
     ["Flags half-mast for 13 killed in 2–3 Dec", "strikes; Friday missiles killed 2 more."],
     "Reuters · Kyiv City", "13 + 2", "flag", (43, 88, 140), (226, 233, 242)),
    ("PAPUA · DISASTER", ["Papua toll rises", "to 62 dead"],
     ["39 deaths in Wamena; 69 injured and", "11,111 people displaced. Friday update."],
     "AP · Polri", "62", "mountain", (46, 110, 84), (228, 239, 232)),
    ("TUNISIA · MIGRATION", ["Boat sinks off Tunisia,", "at least 23 dead"],
     ["Four children among the dead; 14 rescued.", "The boat had left Mahdia for Italy."],
     "Reuters · AFP", "23", "boat", (24, 105, 128), (224, 238, 242)),
    ("HORMUZ · CLAIM", ["Iran claims 3 tankers", "hit mines in Hormuz"],
     ["IRGC says since Thursday night; no ship", "named. Claim is unverified."],
     "Reuters · IRGC", "CLAIM", "tanker", (176, 96, 32), (246, 234, 220)),
    ("MARKETS · AI STOCKS", ["AI-stock rout hits", "Seoul, Tokyo, Nasdaq"],
     ["KOSPI -5.0%, Nikkei -2.7%, Nasdaq -2.4%;", "Nvidia fell more than 7%."],
     "WSJ", "-5.0%", "chart", (150, 44, 52), (244, 228, 228)),
    ("UNITED STATES · JOBS", ["US payrolls shrink", "by 6,000 in November"],
     ["Forecast was +90,000; unemployment", "rate stood at 4.0%."],
     "BLS", "-6,000", "jobs", (88, 72, 140), (233, 230, 244)),
    ("INDIA · CENTRAL BANK", ["India raises repo", "rate to 6.00%"],
     ["Surprise 50bp hike; inflation 6.1%,", "growth forecast 7.5%."],
     "RBI · Reuters", "6.00%", "bank", (166, 110, 24), (246, 238, 218)),
    ("ITALY · STRIKE", ["Italy general strike", "stops travel, schools"],
     ["Trains, flights and schools halted in", "Friday's 24-hour general strike."],
     "Italy · Friday", "24h", "train", (44, 122, 74), (228, 240, 232)),
    ("SOUTH KOREA · COURTS", ["Yoon drone-case term", "cut 30 → 23 years"],
     ["Appeals court reduced ex-president", "Yoon's sentence in the drone case."],
     "Appeals court", "23 yrs", "scales", (70, 84, 120), (230, 234, 242)),
    ("SYDNEY · HEAT", ["Sydney bakes at", "41.7°C in heatwave"],
     ["First big summer heatwave brings", "total fire bans."],
     "Sydney · Friday", "41.7°", "sun", (190, 84, 30), (248, 233, 220)),
    ("MERCOSUR · DIPLOMACY", ["Mercosur chair", "passes to Milei"],
     ["Leaders met in Montevideo for the", "handover of the chair to Milei."],
     "Montevideo", "Milei", "summit", (32, 116, 120), (224, 240, 240)),
    ("CHESS · GENEVA", ["Sindarov leads", "Gukesh 5.5–3.5"],
     ["Game 9 drawn in Geneva; Gukesh", "still winless in the match."],
     "FIDE", "5.5–3.5", "chess", (96, 70, 44), (240, 234, 224)),
]

BRIEFS = [
    "CANADA jobs +24,000; jobless rate 6.4%",
    "TSMC $100bn US investment announced",
    "MADAGASCAR warrant for ex-president",
    "PAKISTAN offers to host Iran–US talks",
    "GAZA Board of Peace demands supplies",
    "KAZAKHSTAN holds rate at 15.75%",
    "WOOLWORTHS hack exposes 14m records",
    "BITCOIN trades at about $50,000",
    "PARIS: 40 nations vs Russia shadow fleet",
    "UN urges human control of nuclear weapons",
    "SAUDI intercept reported at 01:04 UTC",
    "OECD lifts 2026 world growth view to 3.2%",
]

NUMBERS = ["62 dead in Papua", "23 dead off Tunisia", "KOSPI -5.0%",
           "US jobs -6,000", "India 6.00%", "Sydney 41.7°C"]


def draw_card(d, card, x, y, w, h):
    kicker, headline, summary, source, stat, kind, accent, tint = card
    d.rounded_rectangle([x, y, x + w, y + h], radius=8, fill=WHITE, outline=LINE, width=1)
    # illustration band (clipped look via inset rounded rect + square bottom)
    d.rounded_rectangle([x + 1, y + 1, x + w - 1, y + 35], radius=7, fill=tint)
    d.rectangle([x + 1, y + 24, x + w - 1, y + 35], fill=tint)
    d.rectangle([x + 1, y + 33, x + w - 1, y + 35], fill=accent)
    illustrate(d, kind, x + 8, y + 1, accent, tint)
    put(d, (x + w - 12, y + 18), stat, font(SANS_B, 20), NAVY, anchor="rm")
    inner_x, inner_w = x + 12, w - 24
    kicker_f, source_f = font(SANS_B, 11), font(SANS, 11)
    if text_w(d, kicker, kicker_f) + text_w(d, source, source_f) > inner_w - 12:
        raise ValueError(f"kicker/source overlap: {kicker}")
    put(d, (inner_x, y + 41), kicker, kicker_f, accent)
    put(d, (x + w - 12, y + 41), source, source_f, MUTED, anchor="ra")
    hy = y + 55
    for line in headline:
        put(d, (inner_x, hy), line, font(SERIF_B, 22), INK, max_w=inner_w)
        hy += 25
    sy = hy + 3
    for line in summary:
        put(d, (inner_x, sy), line, font(SANS, 13), (52, 62, 72), max_w=inner_w)
        sy += 16


def main():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)

    # Masthead
    d.rectangle([0, 0, W, 112], fill=NAVY)
    put(d, (MARGIN, 15), "T H E   W O R L D   I N   O N E   D A Y", font(SANS_B, 13), GOLD)
    put(d, (MARGIN, 36), "Friday 4 December 2026", font(SERIF_B, 52), WHITE, max_w=700)
    box_x = 764
    d.rounded_rectangle([box_x, 16, W - MARGIN, 96], radius=8, outline=GOLD, width=2)
    cx = (box_x + W - MARGIN) / 2
    put(d, (cx, 24), "24 STORIES", font(SANS_B, 22), WHITE, anchor="ma")
    put(d, (cx, 52), "6 CONTINENTS", font(SANS_B, 13), GOLD, anchor="ma")
    put(d, (cx, 72), "12 cards + 12 briefs", font(SANS, 11), (205, 214, 226), anchor="ma")
    d.rectangle([0, 112, W, 117], fill=RED)

    # Numbers strip
    d.rectangle([0, 117, W, 151], fill=CREAM_2)
    strip_f = font(SANS_B, 14)
    widths = [text_w(d, s, strip_f) for s in NUMBERS]
    total = sum(widths) + 26 * (len(NUMBERS) - 1)
    sx = (W - total) / 2
    for seg, seg_w in zip(NUMBERS, widths):
        put(d, (sx, 134), seg, strip_f, NAVY, anchor="lm")
        sx += seg_w
        if seg is not NUMBERS[-1]:
            d.ellipse([sx + 10, 131, sx + 16, 137], fill=RED)
            sx += 26

    # 12 cards, 4 rows x 3
    card_w = (CONTENT_W - 2 * 10) // 3
    card_h, gap = 148, 9
    top = 159
    for i, card in enumerate(CARDS):
        row, col = divmod(i, 3)
        draw_card(d, card, MARGIN + col * (card_w + 10), top + row * (card_h + gap), card_w, card_h)

    # Briefs band
    panel_y = top + 4 * card_h + 3 * gap + 9
    panel_h = H - MARGIN - panel_y
    d.rounded_rectangle([MARGIN, panel_y, W - MARGIN, panel_y + panel_h], radius=10, fill=NAVY)
    put(d, (MARGIN + 16, panel_y + 13), "ALSO ON FRIDAY — 12 BRIEFS", font(SANS_B, 14), GOLD)
    put(d, (W - MARGIN - 16, panel_y + 13), "claims labelled as claims",
        font(SANS_I, 11), (205, 214, 226), anchor="ra")
    brief_f = font(SANS, 13)
    col_w = (CONTENT_W - 32 - 2 * 18) // 3
    rows_y = panel_y + 40
    for i, brief in enumerate(BRIEFS):
        row, col = divmod(i, 3)
        bx = MARGIN + 16 + col * (col_w + 18)
        by = rows_y + row * 37
        d.rectangle([bx, by + 4, bx + 6, by + 10], fill=RED)
        lines = wrap(d, brief, brief_f, col_w - 14)
        if len(lines) > 2:
            raise ValueError(f"brief needs >2 lines: {brief}")
        for j, line in enumerate(lines):
            put(d, (bx + 14, by + j * 15), line, brief_f, (238, 241, 246), max_w=col_w - 14)
    d.line([(MARGIN + 16, panel_y + panel_h - 34), (W - MARGIN - 16, panel_y + panel_h - 34)],
           fill=(70, 92, 124), width=1)
    put(d, (MARGIN + 16, panel_y + panel_h - 27),
        "Date check: Kim return, Sarov blast and the Papua toll concern earlier events "
        "first reported or updated on Friday.",
        font(SANS_I, 11), (205, 214, 226), max_w=CONTENT_W - 32)

    out = Path(__file__).resolve().parent / "entry.png"
    img.save(out, "PNG", optimize=True)
    print(out, img.size, out.stat().st_size)


if __name__ == "__main__":
    main()
