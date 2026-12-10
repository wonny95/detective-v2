"""The Christmas case's storeroom as wide pictures (user request 2026-12-10, "네, 창고 넣어줘"; the place background rule:
one 3:2 2K picture per state, nothing joined by script): storeroom-wide-api-original.jpg (Gemini API, Nano Banana 3,
reference storeroom-higgsfield-original.jpg) and storeroom-noscale-wide-api-original.jpg (made from it with only the scale
taken out, so the spots and people fit both). Each is made 2752 wide; the top 1288 rows are the place's band
(storeroom[-noscale]-wide.webp), the rest its own floor below (storeroom[-noscale]-wide-floor.jpg, ART_FLOOR.storeroom h).
Run from the project folder: python -I scripts/cut-storeroom-wide.py"""
from PIL import Image

P = 'assets/places/christmas/'
BAND = 1288
for state in ('', '-noscale'):
    im = Image.open(P + 'storeroom' + state + '-wide-api-original.jpg').convert('RGB')
    im = im.resize((2752, round(im.height * 2752 / im.width)), Image.LANCZOS)
    im.crop((0, 0, im.width, BAND)).save(P + 'storeroom' + state + '-wide.webp', quality=88)
    im.crop((0, BAND, im.width, im.height)).save(P + 'storeroom' + state + '-wide-floor.jpg', quality=85)
    print('storeroom' + state + '-wide', im.width, BAND, 'floor', im.height - BAND)
