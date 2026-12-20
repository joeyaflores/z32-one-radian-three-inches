"""Write the plaintext candidate under each symbol of the Z32 cipher.

The source is a crop of the June 26, 1970 letter from Wikimedia Commons
(public domain), saved as images/source/z32-cipher-1970-06-26.jpg. Symbol
columns are found from the dark pixels in each of the two rows. Letters at the
three repeated symbols get matching colors. The result is written to
images/z32-plaintext.png.
"""
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

from common import CANDIDATE, Z32, Z32_REPEATS

ROOT = Path(__file__).resolve().parent.parent
SOURCE_IMAGE = ROOT / "images" / "source" / "z32-cipher-1970-06-26.jpg"
OUTPUT_IMAGE = ROOT / "images" / "z32-plaintext.png"

SCALE = 2
INK_THRESHOLD = 110   # gray level below which a pixel counts as pen
GAP_PX = 4            # wider blank runs than this separate two symbols
LETTER_BAND_PX = 34   # height of the band added under each cipher row, before scaling
# Okabe-Ito colors, readable with common color-vision deficiencies.
PAIR_COLORS = [(0, 114, 178), (213, 94, 0), (0, 158, 115)]
PLAIN_COLOR = (40, 40, 40)
FONT_CANDIDATES = ["/System/Library/Fonts/Supplemental/Arial Bold.ttf",
                   "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"]


def load_font(size):
    for path in FONT_CANDIDATES:
        if Path(path).exists():
            return ImageFont.truetype(path, size)
    return ImageFont.load_default(size=size)


def runs(mask, gap):
    """Start and end indices of the True runs in a 1-D mask, merging gaps up to `gap`."""
    idx = np.nonzero(mask)[0]
    spans, start, prev = [], idx[0], idx[0]
    for i in idx[1:]:
        if i - prev > gap:
            spans.append((start, prev))
            start = i
        prev = i
    spans.append((start, prev))
    return spans


scan = Image.open(SOURCE_IMAGE).convert("L")
gray = np.asarray(scan).astype(float)
pen = gray < INK_THRESHOLD
row_bands = runs(pen.sum(axis=1) > 3, 3)
symbol_columns = [runs(pen[top:bottom + 1].sum(axis=0) > 0, GAP_PX) for top, bottom in row_bands]
counts = [len(c) for c in symbol_columns]
assert counts == [17, 15], f"expected 17 and 15 symbols, found {counts}"

paper = int(np.median(gray))
color_at = {}
for color, positions in zip(PAIR_COLORS, Z32_REPEATS.values()):
    for p in positions:
        color_at[p] = color

pad = 8
pieces = []
for top, bottom in row_bands:
    pieces.append(scan.crop((0, max(top - pad, 0), scan.width, min(bottom + pad, scan.height - 1))))
height = sum(p.height for p in pieces) + LETTER_BAND_PX * len(pieces) + pad
figure = Image.new("RGB", (scan.width, height), (paper, paper, paper))
draw = ImageDraw.Draw(figure)

y = pad // 2
letter_centers = []
for piece, columns in zip(pieces, symbol_columns):
    figure.paste(piece.convert("RGB"), (0, y))
    y += piece.height
    letter_centers.append([((a + b) / 2, y + LETTER_BAND_PX / 2) for a, b in columns])
    y += LETTER_BAND_PX

figure = figure.resize((figure.width * SCALE, figure.height * SCALE), Image.LANCZOS)
draw = ImageDraw.Draw(figure)
font = load_font(22 * SCALE)
position = 0
for row in letter_centers:
    for cx, cy in row:
        draw.text((cx * SCALE, cy * SCALE), CANDIDATE[position], font=font,
                  fill=color_at.get(position, PLAIN_COLOR), anchor="mm")
        position += 1
assert position == len(Z32) == len(CANDIDATE)
figure.save(OUTPUT_IMAGE)
print(f"Placed {position} letters under {sum(counts)} symbols ({counts[0]} + {counts[1]}). "
      f"Wrote {OUTPUT_IMAGE.relative_to(ROOT)}.")
