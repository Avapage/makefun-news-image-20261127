#!/usr/bin/env python3
"""Draw the 27 November 2026 world-news front page (1024x1024 PNG).

One image that sums up Friday 27 November 2026: a newspaper front page
with a lead story (EU leaders fail to agree the EUR 45bn Ukraine loan)
and six further stories across regions and fields. Drawn with Pillow at
2x supersampling, then downscaled for crisp text. Deterministic: no
randomness, no network, no clock reads; the same run always writes the
same bytes.
"""

import math
import os
import sys

from PIL import Image, ImageDraw, ImageFont

S = 2                      # supersample factor
W, H = 1024 * S, 1024 * S
PAPER = (247, 243, 234)    # warm newsprint
INK = (20, 20, 24)
NAVY = (20, 33, 61)
GOLD = (201, 162, 39)
RED = (178, 34, 34)
GREY = (90, 88, 82)
LIGHT = (233, 228, 216)
BLUE = (0, 51, 153)
GREEN = (31, 122, 60)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, int(size * S))


def wrap(draw, text, fnt, width):
    """Greedy word wrap; returns list of lines that fit `width` px."""
    words, lines, cur = text.split(), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= width or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, width, lines, fnt, fill=INK, leading=None):
    lh = leading or int(fnt.size * 1.22)
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += lh
    return y


def eu_stars(draw, cx, cy, r):
    """Circle of 12 gold stars on a blue disc (EU flag motif)."""
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=BLUE,
                 outline=(255, 255, 255), width=3 * S)
    for i in range(12):
        a = -math.pi / 2 + i * math.pi / 6
        sx, sy = cx + 0.68 * r * math.cos(a), cy + 0.68 * r * math.sin(a)
        star(draw, sx, sy, 0.085 * r, GOLD)


def star(draw, cx, cy, r, fill):
    pts = []
    for i in range(10):
        a = -math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * 0.45
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    draw.polygon(pts, fill=fill)


def flame(draw, cx, cy, h):
    """Simple flame pictogram in orange/red."""
    w = h * 0.62
    pts = [(cx, cy - h / 2), (cx + w * 0.42, cy - h * 0.05),
           (cx + w * 0.30, cy + h * 0.28), (cx + w * 0.50, cy + h * 0.5),
           (cx - w * 0.50, cy + h * 0.5), (cx - w * 0.30, cy + h * 0.28),
           (cx - w * 0.42, cy - h * 0.05)]
    draw.polygon(pts, fill=(232, 90, 20))
    draw.ellipse([cx - w * 0.22, cy + h * 0.05, cx + w * 0.22, cy + h * 0.42],
                 fill=(255, 196, 0))


def drone(draw, cx, cy, s):
    """Quadcopter pictogram: dark body, four rotor discs, thin arms."""
    arm = s * 0.42
    for dx, dy in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
        draw.line([cx, cy, cx + dx * arm, cy + dy * arm],
                  fill=INK, width=4 * S)
        draw.ellipse([cx + dx * arm - s * 0.22, cy + dy * arm - s * 0.07,
                      cx + dx * arm + s * 0.22, cy + dy * arm + s * 0.07],
                     fill=GREY)
    draw.rounded_rectangle([cx - s * 0.30, cy - s * 0.16,
                            cx + s * 0.30, cy + s * 0.16],
                           radius=s * 0.12, fill=INK)
    draw.ellipse([cx - s * 0.10, cy - s * 0.05, cx + s * 0.10, cy + s * 0.05],
                 fill=GOLD)


def storm(draw, cx, cy, s):
    """Grey cloud with a gold lightning bolt."""
    draw.ellipse([cx - s * 0.48, cy - s * 0.30, cx - s * 0.02, cy + s * 0.18],
                 fill=(96, 104, 116))
    draw.ellipse([cx - s * 0.18, cy - s * 0.42, cx + s * 0.34, cy + s * 0.14],
                 fill=(120, 128, 140))
    draw.ellipse([cx + s * 0.08, cy - s * 0.22, cx + s * 0.50, cy + s * 0.18],
                 fill=(96, 104, 116))
    bolt = [(cx - s * 0.02, cy + s * 0.10), (cx + s * 0.18, cy + s * 0.10),
            (cx + s * 0.02, cy + s * 0.30), (cx + s * 0.20, cy + s * 0.30),
            (cx - s * 0.14, cy + s * 0.62), (cx - s * 0.02, cy + s * 0.34),
            (cx - s * 0.18, cy + s * 0.34)]
    draw.polygon(bolt, fill=(255, 196, 0))


def flags(draw, cx, cy, s):
    """Two small crossed flags: US stripes and a red banner."""
    draw.polygon([(cx - s * 0.52, cy - s * 0.42), (cx - s * 0.02, cy - s * 0.42),
                  (cx - s * 0.02, cy + s * 0.10), (cx - s * 0.52, cy + s * 0.10)],
                 fill=(178, 34, 34))
    for i in range(3):
        y0 = cy - s * 0.42 + i * s * 0.173
        draw.rectangle([cx - s * 0.52, y0, cx - s * 0.02, y0 + s * 0.086],
                       fill=(255, 255, 255))
    draw.rectangle([cx - s * 0.52, cy - s * 0.42, cx - s * 0.30, cy - s * 0.16],
                   fill=NAVY)
    draw.polygon([(cx + s * 0.02, cy - s * 0.42), (cx + s * 0.52, cy - s * 0.42),
                  (cx + s * 0.52, cy + s * 0.10), (cx + s * 0.02, cy + s * 0.10)],
                 fill=(204, 0, 0))
    draw.rectangle([cx + s * 0.02, cy - s * 0.42, cx + s * 0.52, cy - s * 0.30],
                   fill=(255, 255, 255))
    draw.rectangle([cx + s * 0.02, cy - s * 0.02, cx + s * 0.52, cy + s * 0.10],
                   fill=(0, 51, 153))


def virus(draw, cx, cy, s):
    """Spiked round virus pictogram, deep red."""
    for i in range(10):
        a = i * math.pi / 5
        x1, y1 = cx + s * 0.30 * math.cos(a), cy + s * 0.30 * math.sin(a)
        x2, y2 = cx + s * 0.52 * math.cos(a), cy + s * 0.52 * math.sin(a)
        draw.line([x1, y1, x2, y2], fill=RED, width=5 * S)
        draw.ellipse([x2 - s * 0.07, y2 - s * 0.07, x2 + s * 0.07, y2 + s * 0.07],
                     fill=RED)
    draw.ellipse([cx - s * 0.32, cy - s * 0.32, cx + s * 0.32, cy + s * 0.32],
                 fill=RED)
    draw.ellipse([cx - s * 0.14, cy - s * 0.18, cx - s * 0.02, cy - s * 0.06],
                 fill=(255, 255, 255))
    draw.ellipse([cx + s * 0.04, cy + s * 0.02, cx + s * 0.14, cy + s * 0.12],
                 fill=(255, 255, 255))


def chart_up(draw, cx, cy, s):
    """Rising market line with arrowhead, green on a light panel."""
    pts = [(cx - s * 0.5, cy + s * 0.32), (cx - s * 0.22, cy + s * 0.10),
           (cx + s * 0.02, cy + s * 0.22), (cx + s * 0.28, cy - s * 0.18),
           (cx + s * 0.5, cy - s * 0.34)]
    draw.line(pts, fill=GREEN, width=6 * S, joint="curve")
    draw.polygon([(cx + s * 0.5, cy - s * 0.34), (cx + s * 0.28, cy - s * 0.38),
                  (cx + s * 0.34, cy - s * 0.14)], fill=GREEN)
    for x, y in pts:
        draw.ellipse([x - s * 0.06, y - s * 0.06, x + s * 0.06, y + s * 0.06],
                     fill=GREEN)


TILES = [
    ("MIDDLE EAST", "HOUTHI STRIKE HITS SAUDI OIL",
     "Aramco refinery hit; missiles over Riyadh; Brent nears $98.",
     flame, (232, 90, 20)),
    ("UKRAINE", "RUSSIA LAUNCHES 155 DRONES",
     "Overnight attack; air defences down 110, one killed.",
     drone, INK),
    ("UNITED STATES", "THANKSGIVING STORMS CUT POWER",
     "More than 800,000 homes dark across both coasts.",
     storm, (96, 104, 116)),
    ("WASHINGTON", "TRUMP TELLS PUTIN: PULL BACK",
     "President says he pressed Moscow to end aggression in Europe.",
     flags, NAVY),
    ("HEALTH", "EBOLA IN CONGO PASSES 12,000 CASES",
     "5,904 dead as fighting in Ituri forces responders out.",
     virus, RED),
    ("MARKETS", "CHINA STOCKS LEAP MOST IN TWO YEARS",
     "Shanghai jumps 3.7% as Beijing pledges support.",
     chart_up, GREEN),
]


def draw_page():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    m = 34 * S  # margin

    # ---- masthead ----
    d.rectangle([0, 0, W, 118 * S], fill=NAVY)
    d.text((W / 2, 30 * S), "THE WORLD IN ONE IMAGE",
           font=font(SERIF, 44), fill=(255, 255, 255), anchor="ma")
    d.text((W / 2, 82 * S), "FRIDAY, 27 NOVEMBER 2026",
           font=font(SANS_B, 24), fill=GOLD, anchor="ma")
    d.line([m, 126 * S, W - m, 126 * S], fill=INK, width=3 * S)
    d.text((m, 134 * S), "THE DAY'S NEWS  •  FROM BRUSSELS TO BEIJING",
           font=font(SANS_B, 15), fill=GREY)
    d.text((W - m, 134 * S), "27 NOV 2026", font=font(SANS_B, 15),
           fill=GREY, anchor="ra")

    # ---- lead story ----
    ly = 168 * S
    d.text((m, ly), "EUROPE", font=font(SANS_B, 17), fill=RED)
    head = font(SERIF, 42)
    y = text_block(d, m, ly + 28 * S, 620 * S,
                   ["EU leaders fail to agree", "€45bn Ukraine loan"],
                   head)
    deck = font(SERIF_R, 19)
    y = text_block(d, m, y + 8 * S, 620 * S,
                   wrap(d, "Brussels summit ends after 12 hours with no deal "
                           "on the 2028–34 budget; 24 states back the loan, "
                           "but the decision is pushed to December.",
                        deck, 620 * S), deck)
    # EU flag disc + cracked coin illustration, right of the lead
    ix, iy = 700 * S, 178 * S
    eu_stars(d, ix + 110 * S, iy + 82 * S, 72 * S)
    d.ellipse([ix + 196 * S, iy + 126 * S, ix + 260 * S, iy + 190 * S],
              fill=GOLD, outline=(150, 110, 10), width=3 * S)
    d.text((ix + 228 * S, iy + 140 * S), "€45bn", font=font(SANS_B, 17),
           fill=INK, anchor="ma")
    d.line([ix + 203 * S, iy + 130 * S, ix + 253 * S, iy + 186 * S],
           fill=RED, width=5 * S)
    d.text((ix + 100 * S, iy + 168 * S), "NO DEAL IN BRUSSELS",
           font=font(SANS_B, 15), fill=RED, anchor="ma")
    d.line([m, 378 * S, W - m, 378 * S], fill=INK, width=2 * S)

    # ---- six tiles, 3 cols x 2 rows ----
    cols, rows = 3, 2
    gx, gy = m, 392 * S
    gw = (W - 2 * m - 2 * 18 * S) / cols
    gh = 272 * S
    for i, (tag, headline, deckline, pic, _c) in enumerate(TILES):
        cx = gx + (i % cols) * (gw + 18 * S)
        cy = gy + (i // cols) * (gh + 18 * S)
        d.rectangle([cx, cy, cx + gw, cy + gh], outline=(190, 184, 170),
                    width=2 * S)
        d.rectangle([cx, cy, cx + gw, cy + 30 * S], fill=LIGHT)
        d.text((cx + 12 * S, cy + 7 * S), tag, font=font(SANS_B, 14),
               fill=RED)
        pic(d, cx + gw / 2, cy + 88 * S, 48 * S)
        hf = font(SERIF, 21)
        text_block(d, cx + 14 * S, cy + 138 * S, gw - 28 * S,
                   wrap(d, headline, hf, gw - 28 * S), hf)
        df = font(SANS, 15)
        text_block(d, cx + 14 * S, cy + 206 * S, gw - 28 * S,
                   wrap(d, deckline, df, gw - 28 * S), df)

    # ---- footer strip ----
    fy = 392 * S + 2 * gh + 18 * S + 12 * S
    d.line([m, fy, W - m, fy], fill=INK, width=2 * S)
    ff = font(SANS, 16)
    d.text((W / 2, fy + 12 * S),
           "Also today: Gaza strikes kill 10  •  New Zealand parliament deadlocked  •  "
           "Cairo tanker fire kills 31  •  Spain heads to the polls",
           font=ff, fill=GREY, anchor="ma")
    d.text((W / 2, fy + 38 * S), "27 NOVEMBER 2026 — THE DAY IN ONE IMAGE",
           font=font(SANS_B, 15), fill=NAVY, anchor="ma")
    return img


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else "entry.png"
    page = draw_page().resize((1024, 1024), Image.LANCZOS)
    page.save(out, "PNG", optimize=True)
    print(f"wrote {out} ({os.path.getsize(out)} bytes)")


if __name__ == "__main__":
    main()
