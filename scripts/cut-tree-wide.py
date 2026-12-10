"""The Christmas case's Tree Square as wide pictures (user request 2026-12-10, "네, 넣어줘"; the place background rule: one
3:2 2K picture per state, nothing joined by script): the day square tree-wide-api-original.jpg (Gemini API, Nano Banana 3,
reference tree-higgsfield-original.jpg), the night square made from it and the lit square made from the night one (same
composition, so the spots and people fit all three). Each is made 2752 wide; the top 1288 rows are the place's band
(tree[-night|-lit]-wide.webp), the rest its own snow below (tree[-night|-lit]-wide-floor.jpg, ART_FLOOR.tree h).
Run from the project folder: python -I scripts/cut-tree-wide.py"""
from PIL import Image

P = 'assets/places/christmas/'
BAND = 1288
for state in ('', '-night', '-lit'):
    im = Image.open(P + 'tree' + state + '-wide-api-original.jpg').convert('RGB')
    im = im.resize((2752, round(im.height * 2752 / im.width)), Image.LANCZOS)
    im.crop((0, 0, im.width, BAND)).save(P + 'tree' + state + '-wide.webp', quality=88)
    im.crop((0, BAND, im.width, im.height)).save(P + 'tree' + state + '-wide-floor.jpg', quality=85)
    print('tree' + state + '-wide', im.width, BAND, 'floor', im.height - BAND)
