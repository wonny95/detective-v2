"""The library case's Betty's House as one wide picture (reference: betty-home-higgsfield.webp) (user request 2026-12-10, "네, 넣어줘"; the place background rule: one 3:2 2K
picture, nothing joined by script): betty-home-wide-api-original.jpg (Gemini API, Nano Banana 3, 2496x1664) made 2752 wide,
the top 1288 rows are the place's band (betty-home-wide.webp), the rest is its own plank floor below
(betty-home-wide-floor.jpg, ART_FLOOR.bettyhome h). Run from the project folder: python -I scripts/cut-betty-home-wide.py"""
from PIL import Image
P = 'assets/places/'
BAND = 1288
im = Image.open(P + 'betty-home-wide-api-original.jpg').convert('RGB')
im = im.resize((2752, round(im.height * 2752 / im.width)), Image.LANCZOS)
im.crop((0, 0, im.width, BAND)).save(P + 'betty-home-wide.webp', quality=88)
im.crop((0, BAND, im.width, im.height)).save(P + 'betty-home-wide-floor.jpg', quality=85)
print('betty-home-wide', im.width, BAND, 'floor', im.height - BAND)
