"""The library case's bakery as one wide picture (reference: bakery-higgsfield.webp) (user request 2026-12-10, "네, 넣어줘"; the place background rule: one 3:2 2K
picture, nothing joined by script): bakery-wide-api-original.jpg (Gemini API, Nano Banana 3, 2496x1664) made 2752 wide,
the top 1288 rows are the place's band (bakery-wide.webp), the rest is its own tile floor below
(bakery-wide-floor.jpg, ART_FLOOR.bakery h). Run from the project folder: python -I scripts/cut-bakery-wide.py"""
from PIL import Image
P = 'assets/places/'
BAND = 1288
im = Image.open(P + 'bakery-wide-api-original.jpg').convert('RGB')
im = im.resize((2752, round(im.height * 2752 / im.width)), Image.LANCZOS)
im.crop((0, 0, im.width, BAND)).save(P + 'bakery-wide.webp', quality=88)
im.crop((0, BAND, im.width, im.height)).save(P + 'bakery-wide-floor.jpg', quality=85)
print('bakery-wide', im.width, BAND, 'floor', im.height - BAND)
