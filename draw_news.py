#!/usr/bin/env python3
"""Draw the 5 December 2026 world-news front page (1024x1024 PNG).

Layout, top to bottom: navy masthead with the date; one lead story in a
tinted panel; six more stories in a two-column grid; an "also" strip with
four shorter items; a sources footer. Every headline below was checked
against reporting dated 5 December 2026 (AP, Reuters, Al Jazeera, CCTV).
Run:  python3 draw_news.py   (writes entry.png next to this file)
"""
import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

PAGE = 1024
PAPER = (250, 246, 236)
NAVY = (16, 32, 61)
GOLD = (198, 154, 60)
INK = (26, 26, 26)
GREY = (96, 93, 86)
RULE = (214, 208, 194)
LEAD_BG = (246, 232, 228)
ALSO_BG = (233, 227, 211)

FONT_DIR = "/usr/share/fonts/truetype/noto"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


F_KICK = font("NotoSans-Bold.ttf", 25)
F_DATE = font("NotoSans-Bold.ttf", 58)
F_SUB = font("NotoSans-Regular.ttf", 23)
F_LEAD_TAG = font("NotoSans-Bold.ttf", 21)
F_LEAD_HEAD = font("NotoSans-Bold.ttf", 40)
F_LEAD_SUM = font("NotoSans-Regular.ttf", 24)
F_TAG = font("NotoSans-Bold.ttf", 20)
F_HEAD = font("NotoSans-Bold.ttf", 27)
F_SUM = font("NotoSans-Regular.ttf", 21)
F_ALSO_HEAD = font("NotoSans-Bold.ttf", 21)
F_ALSO_ITEM = font("NotoSans-Regular.ttf", 19)
F_FOOT = font("NotoSans-Regular.ttf", 18)

LEAD = (
    "UNITED STATES",
    (178, 34, 34),
    "Fort Hood shooter executed by firing squad",
    "Nidal Hasan, who killed 13 in the 2009 attack, is put to death at Fort "
    "Hood \u2014 the first U.S. military firing-squad execution since World War II.",
)

GRID = [
    (
        "CHINA",
        (176, 110, 0),
        "Tunnel fire kills 26 in Fujian",
        "A truck catches fire in the Jikeng tunnel; smoke traps a bus behind it.",
    ),
    (
        "PAKISTAN",
        (27, 84, 150),
        "Gunmen storm Reko Diq mine camp",
        "Five killed, about two dozen taken hostage at the mine in Balochistan.",
    ),
    (
        "UNITED STATES",
        (0, 102, 153),
        "Trump names Mike Waltz press secretary",
        "The UN ambassador \u2014 who left his last post after the Signal leak "
        "\u2014 starts on 1 January.",
    ),
    (
        "UKRAINE",
        (103, 58, 140),
        "Russia hits Kyiv and the Kaniv dam",
        "Strikes kill two in Kyiv and wound 11; power cuts spread as the grid is hit.",
    ),
    (
        "THE GULF",
        (0, 128, 96),
        "Three tankers attacked off UAE coast",
        "Crews hurt as vessels are hit near Fujairah; Iran warns the war could spiral.",
    ),
    (
        "THE GAMBIA",
        (140, 90, 20),
        "Gambians vote for a president",
        "Adama Barrow seeks a third term; voters drop marbles into drums to choose.",
    ),
]

ALSO = [
    "UK spy chief: 600,000+ Russian troops killed",
    "AI finds flaws in web encryption, firms confirm",
    "At least 23 migrants dead off Tunisia\u2019s coast",
    "Nepal flood survivors seethe as aid lags on",
]


def wrap_lines(draw, text, fnt, max_width):
    """Greedy word wrap; returns a list of lines that fit max_width."""
    words = text.split()
    lines, current = [], ""
    for word in words:
        trial = (current + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_width:
            current = trial
        else:
            lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def draw_masthead(draw):
    draw.rectangle([0, 0, PAGE, 150], fill=NAVY)
    draw.text((48, 16), "THE WORLD IN ONE DAY", font=F_KICK, fill=GOLD)
    draw.text((48, 44), "SATURDAY, 5 DECEMBER 2026", font=F_DATE, fill="white")
    draw.text(
        (48, 114),
        "Seven stories that defined the day, as reported on 5 December 2026",
        font=F_SUB,
        fill=(198, 203, 214),
    )
    draw.rectangle([0, 150, PAGE, 156], fill=GOLD)


def draw_lead(draw):
    tag, colour, head, summ = LEAD
    draw.rectangle([48, 170, 976, 306], fill=LEAD_BG)
    draw.rectangle([48, 170, 58, 306], fill=colour)
    draw.text((76, 180), tag, font=F_LEAD_TAG, fill=colour)
    y = 206
    for line in wrap_lines(draw, head, F_LEAD_HEAD, 880)[:2]:
        draw.text((76, y), line, font=F_LEAD_HEAD, fill=INK)
        y += 46
    for line in wrap_lines(draw, summ, F_LEAD_SUM, 880)[:2]:
        draw.text((76, y + 2), line, font=F_LEAD_SUM, fill=GREY)
        y += 30


def draw_grid(draw):
    # Two columns (x 48 and 528), three rows; each cell ~168 tall.
    col_x = (48, 528)
    col_w = 448
    row_y = (322, 492, 662)
    for i, (tag, colour, head, summ) in enumerate(GRID):
        x = col_x[i % 2]
        y = row_y[i // 2]
        draw.rectangle([x, y + 4, x + 8, y + 150], fill=colour)
        draw.text((x + 22, y), tag, font=F_TAG, fill=colour)
        hy = y + 26
        for line in wrap_lines(draw, head, F_HEAD, col_w - 22)[:2]:
            draw.text((x + 22, hy), line, font=F_HEAD, fill=INK)
            hy += 33
        for line in wrap_lines(draw, summ, F_SUM, col_w - 22)[:2]:
            draw.text((x + 22, hy + 2), line, font=F_SUM, fill=GREY)
            hy += 27
        if i % 2 == 0:
            draw.line([x, y + 160, x + col_w + 424, y + 160], fill=RULE, width=2)


def draw_also(draw):
    draw.rectangle([0, 846, PAGE, 962], fill=ALSO_BG)
    draw.text((48, 856), "ALSO ON 5 DECEMBER", font=F_ALSO_HEAD, fill=NAVY)
    for i, item in enumerate(ALSO):
        x = 48 + (i % 2) * 480
        y = 888 + (i // 2) * 30
        draw.text((x, y), "\u2022  " + item, font=F_ALSO_ITEM, fill=INK)


def main():
    img = Image.new("RGB", (PAGE, PAGE), PAPER)
    draw = ImageDraw.Draw(img)
    draw_masthead(draw)
    draw_lead(draw)
    draw_grid(draw)
    draw_also(draw)
    draw.text(
        (48, 978),
        "Headlines as reported 5 Dec 2026  \u00b7  Sources: AP, Reuters, Al Jazeera, CCTV",
        font=F_FOOT,
        fill=GREY,
    )
    img.save(OUT)
    print("saved", OUT, img.size, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()
