"""The twins case's hospital room as one wide picture (reference: hospital-higgsfield-original.png; the floor in the middle is empty for Victor's bed, which is his sprite) (user request 2026-12-10, "네, 넣어줘"; the place background rule: one 3:2 2K
picture, nothing joined by script): hospital-wide-api-original.jpg (Gemini API, Nano Banana 3, 2496x1664) made 2752 wide,
the top 1288 rows are the place's band (hospital-wide.webp), the rest is its own tiled floor below
(hospital-wide-floor.jpg, ART_FLOOR.hospital h). Run from the project folder: python -I scripts/cut-hospital-wide.py"""
from PIL import Image
P = 'assets/places/twins/'
BAND = 1288
im = Image.open(P + 'hospital-wide-api-original.jpg').convert('RGB')
im = im.resize((2752, round(im.height * 2752 / im.width)), Image.LANCZOS)
im.crop((0, 0, im.width, BAND)).save(P + 'hospital-wide.webp', quality=88)
im.crop((0, BAND, im.width, im.height)).save(P + 'hospital-wide-floor.jpg', quality=85)
print('hospital-wide', im.width, BAND, 'floor', im.height - BAND)
