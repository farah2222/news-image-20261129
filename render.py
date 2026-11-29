#!/usr/bin/env python3
"""Render the 29 November 2026 world-news front page as entry.png (1024x1024).

Draws a newspaper front page with PIL: masthead naming the day, six story
panels with simple vector-style illustrations, and an "also today" strip.
Every text block is sized to fit its panel: headlines at most 2 lines,
decks at most 2 lines (4 for the lead). Run: python3 render.py
(writes entry.png next to this file).
"""
import math
import os

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

NAVY = (16, 36, 62)
NAVY2 = (24, 52, 86)
INK = (24, 24, 24)
PAPER = (246, 241, 231)
CARD = (255, 253, 247)
RED = (178, 34, 34)
GOLD = (201, 138, 30)
BLUE = (31, 78, 121)
TEAL = (14, 110, 105)
GREEN = (46, 125, 50)
GREY = (90, 90, 90)
LINE = (200, 192, 175)


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns list of lines."""
    lines, cur = [], ""
    for word in text.split(" "):
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, lines, fnt, fill, leading=None):
    if leading is None:
        leading = int(fnt.size * 1.22)
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def panel(draw, x, y, w, h, kicker, accent):
    """White card with a coloured kicker bar; returns content box."""
    draw.rounded_rectangle([x, y, x + w, y + h], radius=10, fill=CARD,
                           outline=LINE, width=2)
    draw.rounded_rectangle([x, y, x + w, y + 34], radius=10, fill=accent)
    draw.rectangle([x, y + 20, x + w, y + 34], fill=accent)
    draw.text((x + 14, y + 8), kicker, font=font(SANS_B, 17), fill=(255, 255, 255))
    return x + 16, y + 46, w - 32, h - 58


def headline_deck(draw, cx, cy, cw, head, deck, head_size=30, deck_size=19):
    """Headline (serif bold) then deck (sans) inside the content box."""
    hf = font(SERIF_B, head_size)
    lines = wrap(draw, head, hf, cw)
    y = text_block(draw, cx, cy, lines, hf, INK)
    df = font(SANS, deck_size)
    dlines = wrap(draw, deck, df, cw)
    text_block(draw, cx, y + 8, dlines, df, (58, 58, 58), leading=deck_size + 6)
    return y


# ---------------------------------------------------------------- icons
# Each icon draws strictly inside its (x, y, w, h) box.

def icon_spain(draw, x, y, w, h):
    # Ballot box in Spanish red/yellow with a ballot paper going in.
    bw, bh = 108, 62
    bx, by = x + 8, y + h - bh - 4
    draw.rectangle([bx - 6, by - 12, bx + bw + 6, by + 2], fill=NAVY2)
    draw.rectangle([bx + bw // 2 - 15, by - 15, bx + bw // 2 + 15, by - 10], fill=PAPER)
    draw.rounded_rectangle([bx, by, bx + bw, by + bh], radius=5, fill=RED)
    draw.rectangle([bx, by + 12, bx + bw, by + 34], fill=GOLD)
    draw.rectangle([bx, by + 34, bx + bw, by + 38], fill=(255, 255, 255))
    # Ballot paper rising from the slot, with a tick.
    px, py = bx + bw // 2 - 20, by - 38
    draw.polygon([(px, py), (px + 42, py - 5), (px + 46, py + 24), (px + 4, py + 29)],
                 fill=(255, 255, 255), outline=INK)
    draw.line([(px + 11, py + 12), (px + 19, py + 21), (px + 34, py + 1)],
              fill=GREEN, width=5)


def icon_taiwan(draw, x, y, w, h):
    # A green tick badge and a big 62% YES verdict.
    draw.ellipse([x + 6, y + 4, x + 70, y + 68], fill=GREEN)
    draw.line([(x + 21, y + 38), (x + 34, y + 51), (x + 58, y + 22)],
              fill=(255, 255, 255), width=7)
    draw.text((x + 82, y + 2), "62%", font=font(SANS_B, 44), fill=GREEN)
    draw.text((x + 82, y + 50), "VOTE YES", font=font(SANS_B, 21), fill=INK)


def icon_quake(draw, x, y, w, h):
    # Seismograph trace on a dark strip; magnitude clear of the trace.
    draw.rounded_rectangle([x + 6, y + 2, x + w - 6, y + h - 2], radius=8, fill=NAVY)
    draw.text((x + 16, y + 6), "5.0", font=font(SANS_B, 26), fill=(255, 255, 255))
    top, bot = y + 38, y + h - 8
    pts = []
    n = 24
    for i in range(n + 1):
        px = x + 14 + (w - 28) * i / n
        mid = (top + bot) / 2
        amp = (bot - top) / 2 * (0.3 + 0.7 * abs(math.sin(i * 1.7)))
        py = mid + (amp if i % 2 else -amp)
        pts.append((px, py))
    draw.line(pts, fill=(255, 80, 60), width=3, joint="curve")


def icon_blast(draw, x, y, w, h):
    # Large warning triangle, centred in its box.
    cx = x + w // 2
    ts = h - 6
    ty = y + 2
    draw.polygon([(cx - ts // 2, ty + ts), (cx, ty), (cx + ts // 2, ty + ts)],
                 fill=(255, 200, 0), outline=INK)
    draw.text((cx - 6, ty + ts // 2 + 2), "!", font=font(SANS_B, 26), fill=INK)


def icon_rotation(draw, x, y, w, h):
    # Two curved arrows circling "PM" — a rotation deal.
    cx, cy = x + w // 2, y + h // 2 + 2
    r = 26
    draw.arc([cx - r, cy - r, cx + r, cy + r], 20, 160, fill=BLUE, width=6)
    draw.arc([cx - r, cy - r, cx + r, cy + r], 200, 340, fill=RED, width=6)
    ax, ay = cx + r * math.cos(math.radians(160)), cy - r * math.sin(math.radians(160))
    draw.polygon([(ax - 11, ay + 2), (ax + 4, ay - 9), (ax + 9, ay + 7)], fill=BLUE)
    bx, by = cx + r * math.cos(math.radians(340)), cy - r * math.sin(math.radians(340))
    draw.polygon([(bx + 11, by - 2), (bx - 4, by + 9), (bx - 9, by - 7)], fill=RED)
    draw.text((cx - 15, cy - 11), "PM", font=font(SANS_B, 21), fill=INK)


def icon_tennis(draw, x, y, w, h):
    # Tennis ball with a "2-0" score; seams drawn as explicit curves.
    cx, cy = x + 46, y + h // 2
    r = 36
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(190, 214, 60), outline=INK, width=2)
    for sgn in (1, -1):
        pts = []
        for k in range(21):
            a = math.radians(-55 + 110 * k / 20)
            pts.append((cx + sgn * 14 + sgn * 20 * math.cos(a), cy + 32 * math.sin(a)))
        draw.line(pts, fill=(255, 255, 255), width=5, joint="curve")
    draw.text((x + 96, y + 2), "2–0", font=font(SANS_B, 42), fill=TEAL)
    draw.text((x + 96, y + 50), "SPAIN WIN", font=font(SANS_B, 18), fill=INK)


# ---------------------------------------------------------------- page

def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # Masthead.
    d.rectangle([0, 0, W, 132], fill=NAVY)
    d.rectangle([0, 132, W, 138], fill=GOLD)
    d.text((24, 14), "THE WORLD IN ONE DAY", font=font(SERIF_B, 58), fill=(255, 255, 255))
    d.text((24, 88), "SUNDAY, 29 NOVEMBER 2026", font=font(SANS_B, 26), fill=(232, 184, 74))
    d.text((W - 24 - d.textlength("ONE DAY · ONE IMAGE", font=font(SANS, 20)), 96),
           "ONE DAY · ONE IMAGE", font=font(SANS, 20), fill=(200, 210, 225))

    M = 24  # margin

    # Row 1: lead story + Taiwan.  y 154..426
    cx, cy, cw, ch = panel(d, M, 154, 576, 272, "ELECTION  •  LEAD STORY", RED)
    icon_spain(d, cx, cy, 150, 92)
    headline_deck(d, cx + 160, cy + 4, cw - 160,
                  "SPAIN VOTES",
                  "Snap general election today: 38.7 million voters choose 350 MPs — 176 seats for a majority. Polls open 09:00–20:00 CET.",
                  head_size=38)
    cx, cy, cw, ch = panel(d, 616, 154, 384, 272, "ASIA", BLUE)
    icon_taiwan(d, cx, cy, cw, 76)
    headline_deck(d, cx, cy + 84, cw,
                  "KMT WINS TAIWAN LOCALS",
                  "KMT takes 11 of 22 posts; nuclear vote passes, 62% yes.",
                  head_size=30)

    # Row 2: quake, Afghanistan, Israel.  y 442..706
    cx, cy, cw, ch = panel(d, M, 442, 328, 264, "DISASTER", TEAL)
    icon_quake(d, cx, cy, cw, 62)
    headline_deck(d, cx, cy + 70, cw,
                  "5.0 QUAKE HITS LOS ANGELES",
                  "Aftershock 4.5 follows. Flames at Chevron refinery.",
                  head_size=27)
    cx, cy, cw, ch = panel(d, 368, 442, 296, 264, "TRAGEDY", (122, 54, 54))
    icon_blast(d, cx, cy, cw, 62)
    headline_deck(d, cx, cy + 70, cw,
                  "AFGHAN SCHOOL BLAST KILLS 10",
                  "Depot blast by a school in Kunar; 110 hurt.",
                  head_size=27)
    cx, cy, cw, ch = panel(d, 680, 442, 320, 264, "MIDDLE EAST", NAVY2)
    icon_rotation(d, cx, cy, cw, 62)
    headline_deck(d, cx, cy + 70, cw,
                  "NETANYAHU OFFERS RIVAL TOP JOB",
                  "Eisenkot would serve first in a rotation deal.",
                  head_size=27)

    # Row 3: Davis Cup, full width.  y 722..936
    cx, cy, cw, ch = panel(d, M, 722, 976, 214, "SPORT", GREEN)
    icon_tennis(d, cx, cy, 200, 92)
    headline_deck(d, cx + 210, cy + 6, cw - 210,
                  "ALCARAZ SENDS SPAIN INTO DAVIS CUP FINAL",
                  "Spain beat Great Britain 2–0 in Bologna. Alcaraz beat Fery 6–2, 6–1.",
                  head_size=32, deck_size=20)

    # Also-today strip.  y 950..1000
    d.rectangle([M, 950, W - M, 952], fill=LINE)
    d.text((M, 962), "ALSO TODAY", font=font(SANS_B, 15), fill=RED)
    items = [
        "Macy's 100th parade marches after storm delay",
        "Hackers breach US Air Force Cloud One",
        "Two tankers hit mines near Hormuz",
        "UK net migration lowest since 1997",
    ]
    col_w, gap, x0 = 205, 8, 150
    for i, item in enumerate(items):
        x = x0 + i * (col_w + gap)
        lines = wrap(d, item, font(SANS, 14), col_w)
        text_block(d, x, 960, lines, font(SANS, 14), (48, 48, 48), leading=18)

    img.save(OUT, optimize=True)
    print("wrote", OUT, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()
