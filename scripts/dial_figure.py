"""Crop Zodiac's "0 is to be set to Mag. N." note from the June 26, 1970 letter.

The source is the full Wikimedia Commons scan of the letter and the map that
came with Z32 (public domain), saved as
images/source/june-26-1970-letter.jpg. The crop covers the dial he drew
around Mt. Diablo and is written, enlarged 2x, to images/mag-north-note.png.
"""
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
SOURCE_IMAGE = ROOT / "images" / "source" / "june-26-1970-letter.jpg"
OUTPUT_IMAGE = ROOT / "images" / "mag-north-note.png"

# Pixel box (left, top, right, bottom) around the dial and the note, in the 1746 x 1082 scan.
DIAL_BOX = (1370, 210, 1700, 470)
SCALE = 2

scan = Image.open(SOURCE_IMAGE)
assert scan.size == (1746, 1082), f"unexpected scan size {scan.size}"
crop = scan.crop(DIAL_BOX)
crop = crop.resize((crop.width * SCALE, crop.height * SCALE), Image.LANCZOS)
crop.save(OUTPUT_IMAGE)
print(f"Cropped {DIAL_BOX} and wrote {OUTPUT_IMAGE.relative_to(ROOT)} ({crop.width} x {crop.height} px).")
