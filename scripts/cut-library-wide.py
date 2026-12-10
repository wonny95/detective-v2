"""The library case's old library as one wide picture (reference: library-higgsfield-v2.webp; the clock dial is covered in the game by the SVG dial reading 8:40) (user request 2026-12-10, "네, 넣어줘"; the place background rule: one 3:2 2K
picture, nothing joined by script): library-wide-api-original.jpg (Gemini API, Nano Banana 3, 2496x1664) made 2752 wide,
the top 1288 rows are the place's band (library-wide.webp), the rest is its own plank floor below
(library-wide-floor.jpg, ART_FLOOR.library h). Run from the project folder: python -I scripts/cut-library-wide.py"""
from PIL import Image
P = 'assets/places/'
BAND = 1288
im = Image.open(P + 'library-wide-api-original.jpg').convert('RGB')
im = im.resize((2752, round(im.height * 2752 / im.width)), Image.LANCZOS)
im.crop((0, 0, im.width, BAND)).save(P + 'library-wide.webp', quality=88)
im.crop((0, BAND, im.width, im.height)).save(P + 'library-wide-floor.jpg', quality=85)
print('library-wide', im.width, BAND, 'floor', im.height - BAND)
