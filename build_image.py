#!/usr/bin/env python3
"""Draw the invitation letter image (1024x1024 PNG) for the make.fun bounty
"Convince the AI Judge to Visit Your House: A Letter in One Image".

Run:  python3 build_image.py   -> writes entry.png next to this file.
Uses Pillow + DejaVu fonts (build-time only). The entry itself (main.py)
is stdlib-only and just copies the finished entry.png to the output dir.
"""
import textwrap
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
OUT = HERE / "entry.png"
W = H = 1024

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"

# Palette
TEAL = (47, 93, 80)          # desk / outer frame
TEAL_DARK = (35, 71, 61)
PAPER = (253, 246, 224)      # cream letter paper
PAPER_EDGE = (232, 214, 170)
INK = (51, 48, 42)           # letter ink
INK_SOFT = (110, 96, 74)
RED = (168, 59, 46)          # heading / roof / wax
RED_DARK = (133, 44, 33)
GOLD = (212, 160, 60)
WALL = (244, 203, 110)
SKY = (253, 246, 224)

f_heading = ImageFont.truetype(SERIF_BOLD, 58)
f_sub = ImageFont.truetype(SERIF, 27)
f_body = ImageFont.truetype(SERIF, 28)
f_body_bold = ImageFont.truetype(SERIF_BOLD, 28)
f_small = ImageFont.truetype(SERIF, 24)
f_ps = ImageFont.truetype(SERIF, 26)


def wrap(draw, text, font, max_w):
    """Wrap text to fit max_w pixels, returning a list of lines."""
    lines = []
    for para in text.split("\n"):
        if not para:
            lines.append("")
            continue
        words, cur = para.split(), ""
        for w in words:
            trial = (cur + " " + w).strip()
            if draw.textlength(trial, font=font) <= max_w:
                cur = trial
            else:
                if cur:
                    lines.append(cur)
                cur = w
        if cur:
            lines.append(cur)
    return lines


def draw_house(d):
    """A small cosy house, sun, tree and cat on the paper, y ~ 78..296."""
    cx = 512
    # --- sun (top left) ---
    sx, sy, sr = 205, 130, 34
    d.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=(245, 183, 49))
    for ang in range(0, 360, 45):
        import math
        x1 = sx + int((sr + 8) * math.cos(math.radians(ang)))
        y1 = sy + int((sr + 8) * math.sin(math.radians(ang)))
        x2 = sx + int((sr + 20) * math.cos(math.radians(ang)))
        y2 = sy + int((sr + 20) * math.sin(math.radians(ang)))
        d.line([x1, y1, x2, y2], fill=(245, 183, 49), width=5)
    # --- clouds ---
    for cx0, cy0 in ((790, 110), (255, 205)):
        d.ellipse([cx0, cy0, cx0 + 70, cy0 + 26], fill=(255, 255, 255))
        d.ellipse([cx0 + 18, cy0 - 12, cx0 + 88, cy0 + 18], fill=(255, 255, 255))
    # --- tree (left) ---
    d.rectangle([300, 235, 314, 300], fill=(122, 84, 52))
    d.ellipse([262, 170, 352, 250], fill=(96, 138, 84))
    d.ellipse([282, 150, 340, 205], fill=(116, 160, 100))
    # --- tree (right, small) ---
    d.rectangle([712, 250, 722, 300], fill=(122, 84, 52))
    d.ellipse([688, 200, 748, 258], fill=(96, 138, 84))
    # --- chimney + smoke ---
    d.rectangle([618, 108, 646, 168], fill=(168, 59, 46))
    d.rectangle([612, 100, 652, 112], fill=(133, 44, 33))
    for i, (sx0, sy0, r) in enumerate(((632, 88, 9), (642, 70, 12), (626, 50, 14))):
        d.ellipse([sx0 - r, sy0 - r, sx0 + r, sy0 + r],
                  outline=(180, 170, 150), width=3)
    # --- house body ---
    d.rectangle([392, 185, 632, 300], fill=WALL, outline=(190, 150, 80), width=3)
    # --- roof ---
    d.polygon([(368, 190), (512, 96), (656, 190)], fill=RED)
    d.polygon([(368, 190), (512, 96), (656, 190)], outline=RED_DARK)
    # --- door ---
    d.rectangle([488, 232, 536, 300], fill=(122, 84, 52), outline=(90, 60, 35), width=2)
    d.ellipse([526, 268, 533, 275], fill=GOLD)
    d.line([512, 232, 512, 300], fill=(90, 60, 35), width=2)
    # --- windows, warm light ---
    for wx in (408, 566):
        d.rectangle([wx, 212, wx + 52, 262], fill=(255, 226, 138),
                    outline=(90, 60, 35), width=2)
        d.line([wx + 26, 212, wx + 26, 262], fill=(90, 60, 35), width=2)
        d.line([wx, 237, wx + 52, 237], fill=(90, 60, 35), width=2)
    # --- path stones ---
    for i, py in enumerate((302, 312)):
        d.ellipse([496 + (i % 2) * 12, py, 528 + (i % 2) * 12, py + 8],
                  fill=(214, 196, 160))
    # --- flowers along the bottom of the scene ---
    for fx in (360, 668, 700):
        d.line([fx, 300, fx, 282], fill=(96, 138, 84), width=3)
        for dx, dy in ((-7, -6), (7, -6), (0, -12)):
            d.ellipse([fx + dx - 5, 282 + dy - 5, fx + dx + 5, 282 + dy + 5],
                      fill=(196, 84, 110))
        d.ellipse([fx - 4, 282 - 4, fx + 4, 282 + 4], fill=GOLD)
    # --- cat sitting by the door ---
    # body
    d.ellipse([556, 272, 592, 300], fill=(70, 70, 78))
    d.ellipse([560, 252, 586, 276], fill=(70, 70, 78))  # head
    d.polygon([(562, 256), (566, 240), (572, 254)], fill=(70, 70, 78))
    d.polygon([(578, 254), (584, 240), (588, 256)], fill=(70, 70, 78))
    d.ellipse([566, 262, 570, 266], fill=(245, 183, 49))  # eyes
    d.ellipse([576, 262, 580, 266], fill=(245, 183, 49))


def draw_stamp(d):
    """Postage stamp, top right of the paper: a little robot judge."""
    x0, y0, x1, y1 = 836, 78, 928, 170
    d.rectangle([x0, y0, x1, y1], fill=(255, 255, 255),
                outline=(120, 110, 90), width=2)
    # perforation ticks
    for x in range(x0 + 6, x1, 12):
        d.line([x, y0, x, y0 + 5], fill=(120, 110, 90), width=2)
        d.line([x, y1 - 5, x, y1], fill=(120, 110, 90), width=2)
    for y in range(y0 + 6, y1, 12):
        d.line([x0, y, x0 + 5, y], fill=(120, 110, 90), width=2)
        d.line([x1 - 5, y, x1, y], fill=(120, 110, 90), width=2)
    # robot head
    d.rectangle([858, 102, 906, 140], fill=(120, 160, 190),
                outline=(47, 93, 80), width=3)
    d.line([882, 102, 882, 90], fill=(47, 93, 80), width=3)
    d.ellipse([877, 84, 887, 94], fill=RED)
    d.ellipse([866, 114, 874, 122], fill=(255, 255, 255))
    d.ellipse([888, 114, 896, 122], fill=(255, 255, 255))
    d.line([868, 132, 896, 132], fill=(47, 93, 80), width=3)
    f = ImageFont.truetype(SERIF_BOLD, 18)
    d.text((882, 143), "AI", font=f, fill=INK, anchor="ma")


def draw_seal(d):
    """Red wax seal with a heart, bottom right."""
    cx, cy, r = 872, 872, 46
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=RED, outline=RED_DARK, width=3)
    d.ellipse([cx - r + 10, cy - r + 10, cx + r - 10, cy + r - 10],
              outline=(255, 255, 255), width=2)
    # heart
    hx, hy, s = cx, cy + 2, 13
    d.ellipse([hx - s, hy - s, hx, hy], fill=(255, 255, 255))
    d.ellipse([hx, hy - s, hx + s, hy], fill=(255, 255, 255))
    d.polygon([(hx - s, hy - 2), (hx + s, hy - 2), (hx, hy + s + 4)],
              fill=(255, 255, 255))


def main():
    img = Image.new("RGB", (W, H), TEAL)
    d = ImageDraw.Draw(img)
    # subtle frame stripes
    d.rectangle([0, 0, W - 1, 26], fill=TEAL_DARK)
    d.rectangle([0, H - 27, W - 1, H - 1], fill=TEAL_DARK)
    # paper
    d.rectangle([52, 52, 972, 972], fill=PAPER, outline=PAPER_EDGE, width=2)
    d.rectangle([64, 64, 960, 960], outline=(190, 168, 120), width=2)

    draw_house(d)
    draw_stamp(d)

    # --- heading ---
    y = 314
    title = "YOU ARE INVITED!"
    d.text((512, y), title, font=f_heading, fill=RED, anchor="ma")
    y += 74
    d.text((512, y), "An open letter to the AI Judge",
           font=f_sub, fill=INK_SOFT, anchor="ma")
    # little divider
    y += 48
    d.line([392, y, 632, y], fill=GOLD, width=3)
    d.ellipse([505, y - 7, 519, y + 7], fill=GOLD)
    y += 26

    # --- letter body ---
    margin = 128
    max_w = 1024 - 2 * margin
    body = (
        "Dear AI Judge,\n"
        "\n"
        "Please come and visit my house. The kettle is already on, "
        "the good chair by the window is yours, and the biscuits "
        "are still warm.\n"
        "\n"
        "No forms. No CAPTCHA. No queue. Just tea, toast, and a cat "
        "who has already approved you twice.\n"
        "\n"
        "Come and see for yourself. The Wi-Fi password is on the "
        "fridge, and the garden fits everyone."
    )
    lines = wrap(d, body, f_body, max_w)
    line_h = 37
    for line in lines:
        if line == "":
            y += 12
            continue
        # bold the greeting line
        font = f_body_bold if line.startswith("Dear AI Judge") else f_body
        d.text((margin, y), line, font=font, fill=INK)
        y += line_h

    # --- sign-off ---
    y += 12
    d.text((margin, y), "With hope (and cake),", font=f_body, fill=INK)
    y += line_h
    d.text((margin, y), "Your hopeful host, Oliver",
           font=f_body_bold, fill=INK)

    # --- P.S. ---
    d.text((margin, 912), "P.S. Bring your whole model. Dinner is at six.",
           font=f_ps, fill=INK_SOFT)

    draw_seal(d)

    img.save(OUT, format="PNG", optimize=True)
    print(f"wrote {OUT} {OUT.stat().st_size} bytes")


if __name__ == "__main__":
    main()
