"""Ben's house as one wide picture (made again from words only, no reference picture: user request 2026-12-10) (user request 2026-12-10, "네, 넣어줘"; the place background rule: one 3:2 2K
picture, nothing joined by script): benhome-wide-v2-api-original.jpg (Gemini API, Nano Banana 3, 2496x1664) made 2752 wide,
the top 1288 rows are the place's band (benhome-wide.webp), the rest is its own floor below
(benhome-wide-floor.jpg, ART_FLOOR.benhome h). Run from the project folder: python -I scripts/cut-benhome-wide.py"""
from PIL import Image
P = 'assets/places/picnic-storyboard/'
BAND = 1288
im = Image.open(P + 'benhome-wide-v2-api-original.jpg').convert('RGB')
im = im.resize((2752, round(im.height * 2752 / im.width)), Image.LANCZOS)
im.crop((0, 0, im.width, BAND)).save(P + 'benhome-wide.webp', quality=88)
im.crop((0, BAND, im.width, im.height)).save(P + 'benhome-wide-floor.jpg', quality=85)
print('benhome-wide', im.width, BAND, 'floor', im.height - BAND)
