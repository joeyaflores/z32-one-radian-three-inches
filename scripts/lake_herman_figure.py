"""Draw magnetic north and the 1-radian angle onto the labeled Lake Herman map.

The base image is images/source/lake-herman-map-base.png, which already has
the summit dot, the reading line and its labels. The summit center and the
line's direction were measured from that image's pixels. Magnetic north is
drawn 57.3° clockwise of the reading line, so the arc between them is exactly
one radian. The result is written to images/lake-herman-map.png.
"""
import math
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
BASE_IMAGE = ROOT / "images" / "source" / "lake-herman-map-base.png"
OUTPUT_IMAGE = ROOT / "images" / "lake-herman-map.png"

SUMMIT_PX = (556.0, 484.0)     # center of the red summit dot
READING_CCW_DEG = 35.71        # reading line, counterclockwise from map-up
MAG_NORTH_CW_DEG = math.degrees(1.0) - READING_CCW_DEG
INK = (20, 20, 20)

# Arial Bold matches the existing labels. Other systems fall back to DejaVu or
# Pillow's built-in font, which changes the label pixels slightly.
FONT_CANDIDATES = ["/System/Library/Fonts/Supplemental/Arial Bold.ttf",
                   "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"]


def load_font(size):
    for path in FONT_CANDIDATES:
        if Path(path).exists():
            return ImageFont.truetype(path, size)
    return ImageFont.load_default(size=size)


def point(angle_cw_from_up, radius_px):
    a = math.radians(angle_cw_from_up)
    return SUMMIT_PX[0] + radius_px * math.sin(a), SUMMIT_PX[1] - radius_px * math.cos(a)


image = Image.open(BASE_IMAGE).convert("RGB")
draw = ImageDraw.Draw(image)
font = load_font(17)

line_len, dash, gap = 215, 9, 6
start = 14  # leave the summit dot clear
while start < line_len:
    end = min(start + dash, line_len)
    draw.line([point(MAG_NORTH_CW_DEG, start), point(MAG_NORTH_CW_DEG, end)], fill=INK, width=3)
    start = end + gap
tip = point(MAG_NORTH_CW_DEG, line_len + 10)
draw.polygon([tip, point(MAG_NORTH_CW_DEG - 4.5, line_len - 4),
              point(MAG_NORTH_CW_DEG + 4.5, line_len - 4)], fill=INK)

# Pillow measures arc angles clockwise from east, so map-up is -90.
arc_radius = 110
draw.arc([SUMMIT_PX[0] - arc_radius, SUMMIT_PX[1] - arc_radius,
          SUMMIT_PX[0] + arc_radius, SUMMIT_PX[1] + arc_radius],
         start=-90 - READING_CCW_DEG, end=-90 + MAG_NORTH_CW_DEG, fill=INK, width=3)


def label(text, xy, anchor):
    x0, y0, x1, y1 = draw.textbbox(xy, text, font=font, anchor=anchor)
    draw.rectangle([x0 - 4, y0 - 3, x1 + 4, y1 + 3], fill=(255, 255, 255))
    draw.text(xy, text, font=font, fill=INK, anchor=anchor)


label("magnetic north", (min(tip[0] + 8, 634), tip[1] - 8), "rb")
label("1 radian (57.3°)", point(6, arc_radius + 12), "mb")
image.save(OUTPUT_IMAGE)
print(f"Magnetic north is drawn {MAG_NORTH_CW_DEG:.1f} deg clockwise of map-up, "
      f"57.3 deg from the reading line. Wrote {OUTPUT_IMAGE.relative_to(ROOT)}.")
