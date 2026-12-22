# SPDX-License-Identifier: MIT
"""Render screenshots/preview.png: the excuse on an office-door card."""

import os
import textwrap

from PIL import Image, ImageDraw, ImageFont

from main import LINE

W, H = 1200, 675
BG = (24, 28, 44)
CARD = (250, 247, 238)
INK = (32, 34, 48)
ACCENT = (214, 90, 49)
MUTED = (110, 112, 128)


def font(size, bold=False):
    names = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold
        else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    ]
    for name in names:
        if os.path.exists(name):
            return ImageFont.truetype(name, size)
    return ImageFont.load_default()


def main():
    img = Image.new("RGB", (W, H), BG)
    draw = ImageDraw.Draw(img)
    # clock ticks in the background corners
    for cx, cy in [(90, 90), (W - 90, H - 90)]:
        draw.ellipse([cx - 52, cy - 52, cx + 52, cy + 52], outline=(70, 78, 110), width=4)
        draw.line([cx, cy, cx, cy - 36], fill=(150, 158, 190), width=5)
        draw.line([cx, cy, cx + 26, cy + 14], fill=(150, 158, 190), width=5)
    # door card
    draw.rounded_rectangle([130, 110, W - 130, H - 110], radius=28, fill=CARD)
    draw.rounded_rectangle([130, 110, W - 130, 196], radius=28, fill=ACCENT)
    draw.rectangle([130, 168, W - 130, 196], fill=ACCENT)
    draw.text((W // 2, 153), "SORRY I'M LATE", font=font(40, bold=True),
              fill=(255, 255, 255), anchor="mm")
    y = 258
    for chunk in textwrap.wrap(LINE, width=42):
        draw.text((W // 2, y), chunk, font=font(38), fill=INK, anchor="mm")
        y += 54
    draw.text((W // 2, H - 158), "dream commute: on time  ·  real commute: 8:40",
              font=font(24), fill=MUTED, anchor="mm")
    os.makedirs("screenshots", exist_ok=True)
    img.save(os.path.join("screenshots", "preview.png"))
    print("wrote screenshots/preview.png")


if __name__ == "__main__":
    main()
