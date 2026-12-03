#!/usr/bin/env python3
"""One-day front page: Thursday 3 December 2026 world news.

Draws a 1024x1024 PNG with Pillow only. No network, no randomness,
no timestamps in the output, so two runs write byte-identical files.
Writes to /output/entry.png.
"""
import os
from PIL import Image, ImageDraw, ImageFont

PAGE_W, PAGE_H = 1024, 1024
_HERE = os.path.dirname(os.path.abspath(__file__))
# Fonts ship in the repository (fonts/): the grader's pinned image does
# not guarantee any system font, and RULES.txt requires everything the
# entry runs to be in the repository. Fall back to the system DejaVu
# install, then to Pillow's built-in bitmap font, so a missing font
# file can never crash the run.
BOLD_FILES = ["DejaVuSans-Bold.ttf"]
PLAIN_FILES = ["DejaVuSans.ttf"]
BOLD_PATHS = [os.path.join(_HERE, "fonts", n) for n in BOLD_FILES] + \
    ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"]
PLAIN_PATHS = [os.path.join(_HERE, "fonts", n) for n in PLAIN_FILES] + \
    ["/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]
INK = "#171A21"
MUTED = "#3D4452"
PAPER = "#FBF8F1"
NAVY = "#14213D"
GOLD = "#E8B84B"
RED = "#9B2226"


def load(paths, size):
    """Load a truetype font at size from the first path that works."""
    if isinstance(paths, str):
        paths = [paths]
    for path in paths:
        try:
            return ImageFont.truetype(path, size)
        except (OSError, IOError):
            continue
    return ImageFont.load_default(size)


BOLD_PATH = BOLD_PATHS
PLAIN_PATH = PLAIN_PATHS


def flow(canvas, text, face, limit):
    """Split text into lines no wider than limit pixels."""
    out, current = [], ""
    for word in text.split():
        trial = (current + " " + word).strip()
        if canvas.textlength(trial, font=face) <= limit:
            current = trial
        elif current:
            out.append(current)
            current = word
        else:
            out.append(word)
            current = ""
    if current:
        out.append(current)
    return out


def block(canvas, x, y, text, face, limit, colour, gap=3):
    """Draw wrapped text, return the y just below it."""
    for row in flow(canvas, text, face, limit):
        canvas.text((x, y), row, font=face, fill=colour)
        y += face.size + gap
    return y


def badge(canvas, cx, cy, radius, colour, label, size=30):
    face = load(BOLD_PATH, size)
    while canvas.textlength(label, font=face) > (radius * 2 - 12) and size > 10:
        size -= 2
        face = load(BOLD_PATH, size)
    canvas.ellipse([cx - radius, cy - radius, cx + radius, cy + radius],
                   fill=colour)
    canvas.text((cx, cy), label, font=face,
                fill="white", anchor="mm")


def story_card(canvas, x, y, w, h, kicker, tint, mark, head, body):
    canvas.rounded_rectangle([x, y, x + w, y + h], radius=16,
                             fill="white", outline="#D4D0C4", width=2)
    canvas.rounded_rectangle([x, y, x + w, y + 36], radius=16, fill=tint)
    canvas.rectangle([x, y + 18, x + w, y + 36], fill=tint)
    canvas.text((x + 16, y + 8), kicker, font=load(BOLD_PATH, 15),
                fill="white")
    badge(canvas, x + 52, y + 92, 38, tint, mark, 26 if len(mark) > 2 else 32)
    top = block(canvas, x + 106, y + 50, head, load(BOLD_PATH, 22),
                w - 122, INK, gap=2)
    block(canvas, x + 106, top + 6, body, load(PLAIN_PATH, 16),
          w - 122, MUTED, gap=3)


def build():
    sheet = Image.new("RGB", (PAGE_W, PAGE_H), PAPER)
    pen = ImageDraw.Draw(sheet)

    # Masthead
    pen.rectangle([0, 0, PAGE_W, 150], fill=NAVY)
    pen.rectangle([0, 150, PAGE_W, 156], fill=RED)
    pen.text((26, 16), "THE WORLD IN ONE DAY",
             font=load(BOLD_PATH, 54), fill="white")
    pen.text((26, 88), "THURSDAY 3 DECEMBER 2026  •  SIX STORIES THAT "
             "DEFINED THE DAY", font=load(BOLD_PATH, 19), fill=GOLD)
    pen.text((26, 118), "Every claim below was reported on 3 Dec 2026.",
             font=load(PLAIN_PATH, 15), fill="#B9C4D6")

    # Lead story: Kim in Beijing
    lx, ly, lw, lh = 26, 170, 972, 160
    pen.rounded_rectangle([lx, ly, lx + lw, ly + lh], radius=16, fill=RED)
    pen.text((lx + 20, ly + 12), "LEAD  •  CHINA — BEIJING",
             font=load(BOLD_PATH, 15), fill="#F8CFCF")
    pen.text((lx + 20, ly + 40), "Kim's red-carpet return",
             font=load(BOLD_PATH, 35), fill="white")
    pen.text((lx + 20, ly + 84), "to Beijing after 44 years",
             font=load(BOLD_PATH, 35), fill="white")
    pen.text((lx + 560, ly + 40),
             "21-gun salute at the Great\nHall of the People. Tea\nwith Xi, then on to Tianjin.",
             font=load(PLAIN_PATH, 18), fill="#FDECEC")
    badge(pen, lx + 912, ly + 66, 40, GOLD, "44", 38)
    pen.text((lx + 912, ly + 112), "YEARS", font=load(BOLD_PATH, 13),
             fill="white", anchor="mm")

    # Middle grid: four stories, two rows
    row_y, card_h, card_w = 346, 196, 478
    story_card(pen, 26, row_y, card_w, card_h, "OIL — HORMUZ", "#1D4ED8",
               "$96", "Brent tops $96 as tankers hit mines in Hormuz",
               "Iran says 2 more tankers struck mines Tue night, "
               "after 3 on Tue. Its claim is unverified.")
    story_card(pen, 520, row_y, card_w, card_h, "INDIA — VOTE", "#0E7490",
               "850", "India votes today on redrawing parliament",
               "Rajya Sabha votes 3 Dec. Lok Sabha passed the bills "
               "1 Dec, 363 votes; max 850 seats, 33% for women.")
    story_card(pen, 26, row_y + 212, card_w, card_h, "USA — CALIFORNIA",
               "#15803D", "10in", "LA cleans up after historic storm",
               "Thousand Oaks got 10+ inches of rain. A man, 72, "
               "is missing after a debris flow hit his home; "
               "dozens rescued.")
    story_card(pen, 520, row_y + 212, card_w, card_h, "FAREWELLS — 1 DEC",
               "#B45309", "2", "Two icons die on the same day",
               "Warren Buffett, 96, the 'Oracle of Omaha', and "
               "Michael Caine, 93, two-time Oscar winner, both "
               "died 1 Dec. Tributes pour in.")

    # Word of the year band
    wy = 770
    pen.rounded_rectangle([26, wy, 998, wy + 104], radius=16, fill="#6D28D9")
    pen.text((44, wy + 12), "WORD OF THE YEAR — OXFORD",
             font=load(BOLD_PATH, 15), fill="#DDD6FE")
    pen.text((44, wy + 38), "Oxford's Word of the Year: 'slopaganda'",
             font=load(BOLD_PATH, 28), fill="white")
    pen.text((44, wy + 74),
             "Low-quality propaganda made with generative AI and spread online.",
             font=load(PLAIN_PATH, 16), fill="#EDE9FE")
    badge(pen, 922, wy + 52, 44, "#F59E0B", "1,300%", 21)

    # Footer strip
    fy = 890
    pen.rounded_rectangle([26, fy, 998, fy + 108], radius=16, fill=NAVY)
    pen.text((44, fy + 12), "ALSO TODAY", font=load(BOLD_PATH, 15),
             fill=GOLD)
    block(pen, 44, fy + 36,
          "UN report says Israel likely committed war crimes in Lebanon  •  "
          "Myanmar bus crash kills 24  •  Mexico 6.8 quake, no deaths "
          "reported  •  India–NZ Test drawn, series 0–0",
          load(PLAIN_PATH, 16), 936, "#E5E7EB", gap=4)
    pen.text((44, fy + 82),
             "Sources: AP, Reuters, Oxford, 3 December 2026. Figures as "
             "reported; claims are labelled as claims.",
             font=load(PLAIN_PATH, 13), fill="#9AA7BD")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if not os.path.isdir(out_dir):
        os.makedirs(out_dir, exist_ok=True)
    sheet.save(os.path.join(out_dir, "entry.png"), format="PNG")


if __name__ == "__main__":
    build()
