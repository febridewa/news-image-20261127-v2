#!/usr/bin/env python3
"""Draw the 27 November 2026 world-news front page.

Original PIL artwork only: every shape, chart and letterform below is
drawn from code. No photographs, no copied images, no external assets.

Layout: a newspaper front page, 1024 x 1024 px.
  masthead + dateline
  lead story (Kuwait drone strike) with a drawn illustration
  three middle panels (Bangkok refinery, Gaza, UK migration)
  "Also today" strip with four short items
  source footer
"""

import math
import os
import sys

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024

PAPER = (244, 236, 216)
INK = (18, 18, 18)
RED = (178, 34, 34)
DARK_RED = (139, 0, 0)
BLUE = (47, 84, 150)
SKY = (176, 208, 232)
GROUND = (203, 186, 158)
GREY = (110, 110, 110)
DARK_GREY = (70, 70, 70)
ORANGE = (214, 110, 20)
FLAME = (232, 90, 20)
GOLD = (233, 178, 44)
GREEN = (46, 110, 60)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    """Load a DejaVu font, falling back to the default bitmap font."""
    path = os.path.join(FONT_DIR, name)
    try:
        return ImageFont.truetype(path, size)
    except OSError:
        return ImageFont.load_default()


SERIF_B = "DejaVuSerif-Bold.ttf"
SERIF = "DejaVuSerif.ttf"
SANS_B = "DejaVuSans-Bold.ttf"
SANS = "DejaVuSans.ttf"


def shrink_to_fit(draw, text, fname, size, max_width):
    """Largest font of the given family, at most `size`, fitting max_width."""
    while size > 8:
        f = font(fname, size)
        if draw.textlength(text, font=f) <= max_width:
            return f
        size -= 2
    return font(fname, size)


def wrap(draw, text, f, max_width):
    """Greedy word wrap returning a list of lines."""
    lines, current = [], ""
    for word in text.split():
        trial = f"{current} {word}".strip()
        if draw.textlength(trial, font=f) <= max_width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def para(draw, x, y, text, f, max_width, leading, fill=INK):
    """Draw a wrapped paragraph; return the y just below it."""
    for line in wrap(draw, text, f, max_width):
        draw.text((x, y), line, font=f, fill=fill)
        y += leading
    return y


def hrule(draw, x0, x1, y, width=2, fill=INK):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)


def starburst(draw, cx, cy, r_outer, r_inner, points, fill, outline=None):
    """A jagged explosion star centred on (cx, cy)."""
    pts = []
    for i in range(points * 2):
        angle = math.pi * i / points - math.pi / 2
        r = r_outer if i % 2 == 0 else r_inner
        pts.append((cx + r * math.cos(angle), cy + r * math.sin(angle)))
    draw.polygon(pts, fill=fill, outline=outline)


def quadcopter(draw, cx, cy, body_w=92, body_h=26, arm=64):
    """A small four-rotor drone, seen from the side-front."""
    # rotor arms
    draw.line([(cx - arm, cy - 14), (cx + arm, cy - 14)], fill=INK, width=5)
    # spinning rotors (thin ellipses)
    for sx in (-arm, arm):
        draw.ellipse([cx + sx - 34, cy - 22, cx + sx + 34, cy - 6],
                     outline=INK, width=3)
    # body
    draw.rounded_rectangle([cx - body_w // 2, cy - body_h // 2,
                            cx + body_w // 2, cy + body_h // 2],
                           radius=12, fill=DARK_GREY, outline=INK, width=2)
    # camera eye
    draw.ellipse([cx - 12, cy - 7, cx + 12, cy + 7], fill=GOLD, outline=INK)
    # landing legs
    draw.line([(cx - 26, cy + 12), (cx - 34, cy + 30)], fill=INK, width=4)
    draw.line([(cx + 26, cy + 12), (cx + 34, cy + 30)], fill=INK, width=4)


def radar_dish(draw, x, y, w=120, h=90):
    """A radar / air-defence dish on a mast."""
    # mast
    draw.line([(x + w // 2, y + h), (x + w // 2, y + h + 74)],
              fill=INK, width=8)
    draw.line([(x + w // 2 - 26, y + h + 74), (x + w // 2 + 26, y + h + 74)],
              fill=INK, width=8)
    # dish: a wide shallow bowl
    draw.pieslice([x, y, x + w, y + h], start=0, end=180,
                  fill=(226, 226, 226), outline=INK, width=3)
    draw.line([(x + 6, y + h // 2), (x + w - 6, y + h // 2)],
              fill=INK, width=3)
    # feed horn above the dish
    draw.line([(x + w // 2, y + h // 2), (x + w // 2, y - 16)],
              fill=INK, width=3)
    draw.ellipse([x + w // 2 - 7, y - 24, x + w // 2 + 7, y - 10],
                 fill=INK)


def flame(draw, x, base_y, w, h):
    """A stylised flame: two nested triangles with a rounded tip."""
    draw.polygon([(x, base_y), (x + w // 2, base_y - h),
                  (x + w, base_y)], fill=FLAME)
    draw.polygon([(x + w // 4, base_y), (x + w // 2, base_y - int(h * 0.55)),
                  (x + 3 * w // 4, base_y)], fill=GOLD)


def smoke(draw, x, y, r=14):
    """Three overlapping grey puffs."""
    for dx, dy, rr in ((-r, 6, r), (0, -6, r + 4), (r, 6, r)):
        draw.ellipse([x + dx - rr, y + dy - rr, x + dx + rr, y + dy + rr],
                     fill=(168, 168, 168), outline=GREY, width=2)


def draw_lead_art(draw, x0, y0, x1, y1):
    """Illustration for the Kuwait lead: drone over a radar station,
    explosion starburst, red '2 KILLED' badge."""
    draw.rectangle([x0, y0, x1, y1], fill=SKY, outline=INK, width=3)
    ground_y = y1 - 78
    draw.rectangle([x0, ground_y, x1, y1], fill=GROUND)
    draw.line([(x0, ground_y), (x1, ground_y)], fill=INK, width=2)
    # radar dish on the left of the panel
    radar_dish(draw, x0 + 26, y0 + 118, w=110, h=80)
    # low grey station buildings on the right
    draw.rectangle([x1 - 150, ground_y - 52, x1 - 20, ground_y],
                   fill=(150, 150, 150), outline=INK, width=2)
    draw.rectangle([x1 - 150, ground_y - 52, x1 - 20, ground_y - 40],
                   fill=DARK_GREY)
    # drone top-centre, flying in from the right
    quadcopter(draw, (x0 + x1) // 2 + 52, y0 + 62)
    # explosion starburst where the blast hits the station
    starburst(draw, x1 - 92, ground_y - 62, 62, 30, 9,
              fill=ORANGE, outline=DARK_RED)
    starburst(draw, x1 - 92, ground_y - 62, 34, 16, 9, fill=GOLD)
    # red casualty badge overlapping the bottom-left corner
    bx, by, br = x0 + 66, y1 - 66, 62
    draw.ellipse([bx - br, by - br, bx + br, by + br],
                 fill=RED, outline=INK, width=3)
    num = font(SANS_B, 58)
    draw.text((bx, by - 42), "2", font=num, fill=(255, 255, 255),
              anchor="ma")
    killed = font(SANS_B, 21)
    draw.text((bx, by + 16), "KILLED", font=killed, fill=(255, 255, 255),
              anchor="ma")


def draw_bangkok_art(draw, x0, y0, x1, y1):
    """Refinery towers, flames and smoke. Fits inside (x0, y0, x1, y1)."""
    base = y1 - 4
    zone_h = y1 - y0
    # three distillation towers, scaled to the zone
    for tx, tw, th in ((x0 + 12, 40, int(zone_h * 0.78)),
                       (x0 + 60, 48, zone_h - 6),
                       (x0 + 116, 40, int(zone_h * 0.66))):
        draw.rectangle([tx, base - th, tx + tw, base],
                       fill=(150, 150, 150), outline=INK, width=2)
        draw.polygon([(tx, base - th), (tx + tw // 2, base - th - 12),
                      (tx + tw, base - th)], fill=ORANGE, outline=INK)
    # flames between the towers
    flame(draw, x0 + 158, base, 46, int(zone_h * 0.72))
    flame(draw, x0 + 212, base, 36, int(zone_h * 0.5))
    smoke(draw, x0 + 182, y0 + 12, r=10)
    smoke(draw, x0 + 236, y0 + 22, r=9)


def draw_gaza_art(draw, x0, y0, x1, y1):
    """A damaged skyline under smoke: broken rooftops, leaning walls.
    Fits inside (x0, y0, x1, y1)."""
    base = y1 - 4
    zone_h = y1 - y0
    sky = (214, 196, 172)
    draw.rectangle([x0, y0, x1, base], fill=sky)
    # broken buildings, jagged tops, scaled to the zone
    blocks = [(x0 + 10, 62, int(zone_h * 0.72)),
              (x0 + 80, 64, zone_h - 4),
              (x0 + 152, 56, int(zone_h * 0.82)),
              (x0 + 216, 56, int(zone_h * 0.6))]
    for bx, bw, bh in blocks:
        top = base - bh
        draw.polygon([(bx, base), (bx, top + 10), (bx + bw // 3, top),
                      (bx + 2 * bw // 3, top + 12), (bx + bw, top + 4),
                      (bx + bw, base)], fill=(120, 112, 100),
                     outline=INK, width=2)
        # dark windows
        for wy in range(top + 18, base - 10, 20):
            draw.rectangle([bx + 9, wy, bx + 21, wy + 10], fill=INK)
    smoke(draw, x0 + 104, y0 + 12, r=10)
    smoke(draw, x0 + 210, y0 + 10, r=9)
    # a leaning, cracked wall in front
    draw.polygon([(x0 + 30, base), (x0 + 50, base - int(zone_h * 0.62)),
                  (x0 + 92, base - int(zone_h * 0.55)), (x0 + 76, base)],
                 fill=(96, 88, 78), outline=INK, width=2)


def draw_uk_art(draw, x0, y0, x1, y1):
    """Four falling bars and a red down-arrow: migration at a 29-year low.
    Fits inside (x0, y0, x1, y1)."""
    base = y1 - 4
    zone_h = y1 - y0
    heights = [int(zone_h * 0.72), int(zone_h * 0.6),
               int(zone_h * 0.46), int(zone_h * 0.3)]
    bw, gap = 42, 16
    x = x0 + 18
    for i, h in enumerate(heights):
        fill = BLUE if i < 3 else RED
        draw.rectangle([x, base - h, x + bw, base], fill=fill, outline=INK,
                       width=2)
        x += bw + gap
    # red down arrow over the bars
    ax0, ay0 = x0 + 14, y0 + 8
    ax1, ay1 = x1 - 16, y0 + zone_h - 14
    draw.line([(ax0, ay0), (ax1, ay1)], fill=RED, width=5)
    draw.polygon([(ax1, ay1), (ax1 - 24, ay1 - 3), (ax1 - 5, ay1 - 24)],
                 fill=RED)


def draw():
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)

    # double frame
    draw.rectangle([12, 12, W - 13, H - 13], outline=INK, width=3)
    draw.rectangle([22, 22, W - 23, H - 23], outline=INK, width=1)

    # ---- masthead ----
    mast = shrink_to_fit(draw, "THE WORLD IN ONE PICTURE", SERIF_B, 62, 962)
    draw.text((W // 2, 34), "THE WORLD IN ONE PICTURE", font=mast,
              fill=INK, anchor="ma")
    hrule(draw, 34, W - 34, 108)
    date_f = font(SANS_B, 30)
    draw.text((W // 2, 118), "FRIDAY  •  27 NOVEMBER 2026", font=date_f,
              fill=RED, anchor="ma")
    hrule(draw, 34, W - 34, 162, width=3)
    hrule(draw, 34, W - 34, 168, width=1)

    # ---- lead story ----
    lead_top = 184
    kicker = font(SANS_B, 23)
    draw.text((34, lead_top), "MIDDLE EAST  •  KUWAIT", font=kicker, fill=RED)
    head_f = shrink_to_fit(draw, "KILLS 2 ITALIANS", SERIF_B, 62, 566)
    draw.text((34, lead_top + 34), "DRONE STRIKE", font=head_f, fill=INK)
    draw.text((34, lead_top + 100), "KILLS 2 ITALIANS", font=head_f, fill=INK)
    deck = font(SANS, 23)
    y = lead_top + 186
    y = para(draw, 34, y,
             "Italy and Kuwait blame Iran for the attack on an "
             "air-defence station; Tehran denies any role.",
             deck, 560, 31)
    y += 8
    para(draw, 34, y,
         "The two men, technicians for Rheinmetall Italia, died of "
         "their wounds. Two more people were hurt.",
         deck, 560, 31)
    draw_lead_art(draw, 622, 186, 990, 512)

    hrule(draw, 34, W - 34, 530)

    # ---- three middle panels ----
    panels = [
        ("THAILAND  •  BANGKOK", "REFINERY BLAST INJURES NINE",
         "Blast at the Bangchak plant; all units shut — three critical.",
         draw_bangkok_art),
        ("MIDDLE EAST  •  GAZA", "ISRAEL KILLS 10 IN GAZA",
         "Hamas weighs its response as the strikes strain the "
         "ceasefire.", draw_gaza_art),
        ("BRITAIN  •  LONDON", "NET MIGRATION AT 29-YEAR LOW",
         "Falls to 77,000 — lowest since 1997, outside the pandemic.",
         draw_uk_art),
    ]
    px, pw, gap = 34, 304, 12
    for kicker_text, headline, body, art in panels:
        draw.rectangle([px, 546, px + pw, 800], outline=INK, width=2)
        draw.text((px + 12, 556), kicker_text, font=font(SANS_B, 19),
                  fill=RED)
        hf = shrink_to_fit(draw, headline.split()[0], SERIF_B, 30, pw - 24)
        hy = 584
        for line in wrap(draw, headline, hf, pw - 24):
            draw.text((px + 12, hy), line, font=hf, fill=INK)
            hy += 36
        para(draw, px + 12, hy + 4, body, font(SANS, 17), pw - 24, 22)
        # fixed art zone at the bottom of the panel, never overlapping text
        art(draw, px + 12, 736, px + pw - 12, 792)
        px += pw + gap

    hrule(draw, 34, W - 34, 816)

    # ---- also today ----
    draw.text((34, 824), "ALSO TODAY", font=font(SERIF_B, 27), fill=INK)
    hrule(draw, 212, W - 34, 856)
    items = [
        ("■", RED, "NEW ZEALAND VOTES",
         "Final election count due today; coalition clings to 67 of "
         "131 seats."),
        ("■", BLUE, "THANKSGIVING STORM",
         "Macy's 100th parade postponed to Saturday; 500,000+ homes "
         "lose power in the US."),
        ("■", ORANGE, "EUROPE'S BUDGET",
         "EU leaders debate a €1.6 trillion budget and Ukraine "
         "funding."),
        ("■", GREEN, "KOREA'S NUKES",
         "Kim Jong Un inspects nuclear sites and calls for more "
         "tactical weapons."),
    ]
    col_w, cx = 232, 34
    for mark, colour, title, text in items:
        draw.text((cx, 872), mark, font=font(SANS_B, 18), fill=colour)
        draw.text((cx + 22, 872), title, font=font(SANS_B, 17), fill=INK)
        para(draw, cx, 896, text, font(SANS, 16), col_w - 8, 20)
        cx += col_w + 6

    # ---- footer ----
    hrule(draw, 34, W - 34, 960, width=1)
    foot = font(SANS, 15)
    draw.text((W // 2, 970),
              "27 NOVEMBER 2026  •  Drawn from the day's reporting — "
              "Reuters, AP, BBC, NYT  •  Original artwork",
              font=foot, fill=(90, 90, 90), anchor="ma")
    return img


def main():
    out_path = sys.argv[1] if len(sys.argv) > 1 else "entry.png"
    img = draw()
    img.save(out_path, "PNG", optimize=True)
    size = os.path.getsize(out_path)
    print(f"wrote {out_path}: {img.size[0]}x{img.size[1]}, {size} bytes")
    assert img.size == (1024, 1024), "image must be 1024x1024"
    assert size <= 1048576, "image must be at most 1 MiB"


if __name__ == "__main__":
    main()
