#!/usr/bin/env python3
"""Sum up 3 December 2026 world news in one image.

Deterministic, no network: draws a 1024x1024 PNG with PIL only.
Writes to /output/entry.png.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(draw, x, y, text, fnt, max_w, fill, spacing=4):
    lines = wrap(draw, text, fnt, max_w)
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += fnt.size + spacing
    return y


def panel(draw, x, y, w, h, tag, tag_col, headline, body, big, big_col):
    # card
    draw.rounded_rectangle([x, y, x + w, y + h], radius=14, fill="white",
                           outline="#C9CDD6", width=2)
    draw.rounded_rectangle([x, y, x + w, y + 34], radius=14, fill=tag_col)
    draw.rectangle([x, y + 20, x + w, y + 34], fill=tag_col)
    draw.text((x + 14, y + 7), tag, font=font(BOLD, 15), fill="white")
    # big symbol / number on the left (shrink long numbers so they fit)
    draw.ellipse([x + 14, y + 52, x + 86, y + 124], fill=big_col)
    if len(big) <= 3:
        big_size = 30
    elif len(big) <= 5:
        big_size = 20
    else:
        big_size = 15
    draw.text((x + 50, y + 88), big, font=font(BOLD, big_size),
              fill="white", anchor="mm")
    tx = x + 102
    tw = w - 118
    ny = draw_wrapped(draw, tx, y + 48, headline, font(BOLD, 23), tw,
                      "#111827", spacing=2)
    draw_wrapped(draw, tx, ny + 4, body, font(REG, 16), tw, "#374151",
                 spacing=3)


def main():
    img = Image.new("RGB", (W, H), "#F2EFE6")
    d = ImageDraw.Draw(img)
    # header
    d.rectangle([0, 0, W, 148], fill="#10233F")
    d.rectangle([0, 148, W, 154], fill="#C8102E")
    d.text((24, 18), "THE WORLD IN ONE DAY", font=font(BOLD, 52),
           fill="white")
    d.text((24, 86), "THURSDAY 3 DECEMBER 2026  •  SIX STORIES THAT DEFINED THE DAY",
           font=font(BOLD, 19), fill="#F2C14E")
    d.text((24, 114), "Every claim below was reported on 3 Dec 2026 by AP / Reuters / Oxford.",
           font=font(REG, 15), fill="#C7D2E0")

    # LEAD - Kim in Beijing
    x, y, w, h = 24, 168, 976, 158
    d.rounded_rectangle([x, y, x + w, y + h], radius=14, fill="#7F1D1D")
    d.text((x + 18, y + 12), "LEAD  •  CHINA — BEIJING",
           font=font(BOLD, 15), fill="#FECACA")
    d.text((x + 18, y + 38), "Kim's red-carpet return",
           font=font(BOLD, 34), fill="white")
    d.text((x + 18, y + 82), "to Beijing after 44 years",
           font=font(BOLD, 34), fill="white")
    d.text((x + 560, y + 38),
           "21-gun salute at the\nGreat Hall of the People.\nTea with Xi, then on\nto Tianjin.",
           font=font(REG, 18), fill="#FEE2E2")
    d.ellipse([x + 880, y + 28, x + 958, y + 106], fill="#F2C14E")
    d.text((x + 919, y + 67), "44", font=font(BOLD, 40), fill="#7F1D1D",
           anchor="mm")
    d.text((x + 919, y + 112), "YEARS", font=font(BOLD, 13),
           fill="white", anchor="mm")

    # Grid 2 x 2 : Oil, India, California, Farewells
    gy, gh, gw = 342, 208, 480
    panel(d, 24, gy, gw, gh, "OIL — HORMUZ",
          "#1D4ED8",
          "Brent tops $96 as tankers hit mines in Hormuz",
          "Iran says 2 more tankers struck mines Tue night, after 3 on Tue. Its claim is unverified.",
          "$96", "#1D4ED8")
    panel(d, 520, gy, gw, gh, "INDIA — VOTE",
          "#0E7490",
          "India votes today on redrawing parliament",
          "Rajya Sabha votes 3 Dec. Lok Sabha passed the bills 1 Dec, 363 votes; max 850 seats, 33% for women.",
          "850", "#0E7490")
    panel(d, 24, gy + 224, gw, gh, "USA — CALIFORNIA",
          "#15803D",
          "LA cleans up after historic storm",
          "Thousand Oaks got 10+ inches of rain. A man, 72, is missing after a debris flow hit his home; dozens rescued.",
          "10in", "#15803D")
    panel(d, 520, gy + 224, gw, gh, "FAREWELLS — 1 DEC",
          "#B45309",
          "Two icons die on the same day",
          "Warren Buffett, 96, the 'Oracle of Omaha', and Michael Caine, 93, two-time Oscar winner, both died 1 Dec. Tributes pour in.",
          "2", "#B45309")

    # Word of the year - wide panel
    x, y, w, h = 24, 790, 976, 96
    d.rounded_rectangle([x, y, x + w, y + h], radius=14, fill="white",
                        outline="#C9CDD6", width=2)
    d.rounded_rectangle([x, y, x + w, y + 34], radius=14, fill="#6D28D9")
    d.rectangle([x, y + 20, x + w, y + 34], fill="#6D28D9")
    d.text((x + 14, y + 7), "WORD OF THE YEAR — OXFORD", font=font(BOLD, 15),
           fill="white")
    d.text((x + 14, y + 46), "Oxford's Word of the Year: 'slopaganda'",
           font=font(BOLD, 24), fill="#111827")
    d.text((x + 14, y + 76),
           "Low-quality propaganda made with generative AI and spread online.",
           font=font(REG, 15), fill="#374151")
    d.ellipse([x + 880, y + 44, x + 962, y + 88], fill="#6D28D9")
    d.text((x + 921, y + 66), "1,300%", font=font(BOLD, 16), fill="white",
           anchor="mm")

    # Footer strip
    d.rounded_rectangle([24, 900, 1000, 1000], radius=12, fill="#10233F")
    d.text((40, 914), "ALSO TODAY",
           font=font(BOLD, 14), fill="#F2C14E")
    d.text((40, 936),
           "UN report says Israel likely committed war crimes in Lebanon  •  Myanmar bus crash kills 24",
           font=font(REG, 14), fill="white")
    d.text((40, 958),
           "Mexico 6.8 quake, no deaths reported  •  India–NZ Test drawn, series 0–0",
           font=font(REG, 14), fill="white")
    d.text((40, 980), "Sources: AP, Reuters, Oxford, 3 December 2026. Figures as reported; claims are labelled as claims.",
           font=font(REG, 12), fill="#C7D2E0")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    img.save(os.path.join(out_dir, "entry.png"), format="PNG",
             compress_level=6)


if __name__ == "__main__":
    main()
