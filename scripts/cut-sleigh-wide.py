"""The Christmas case's delivery sleigh as one wide picture (user request 2026-12-10, "이 그림으로 정해"; the place background rule:
one 3:2 2K picture, nothing joined by script): sleigh-wide-api-original.jpg (Gemini API, Nano Banana 3, reference sleigh.jpg,
a Higgsfield picture) made 2752 wide; the top 1288 rows are the place's band (sleigh-wide.webp), the rest its own
snow below (sleigh-wide-floor.jpg, ART_FLOOR.sleigh h). Run from the project folder: python -I scripts/cut-sleigh-wide.py"""
from PIL import Image

P = 'assets/places/christmas/'
BAND = 1288
for state in ('',):
    im = Image.open(P + 'sleigh' + state + '-wide-api-original.jpg').convert('RGB')
    im = im.resize((2752, round(im.height * 2752 / im.width)), Image.LANCZOS)
    im.crop((0, 0, im.width, BAND)).save(P + 'sleigh' + state + '-wide.webp', quality=88)
    im.crop((0, BAND, im.width, im.height)).save(P + 'sleigh' + state + '-wide-floor.jpg', quality=85)
    print('sleigh' + state + '-wide', im.width, BAND, 'floor', im.height - BAND)
