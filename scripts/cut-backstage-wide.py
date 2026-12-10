"""The violin case's backstage room as two wide pictures (user request 2026-12-10, "네, 넣어줘"; the place background
rule: one 3:2 2K picture per state, nothing joined by script): backstage-wide-api-original.jpg (curtain closed,
reference backstage-restyle-higgsfield-original.png) and backstage-open-wide-api-original.jpg (made from the closed one:
only the curtain drawn aside, a shelf with spare bulbs and a toolbox behind it). Each made 2752 wide, the top 1288 rows
are the band (backstage-wide.webp, backstage-open-wide.webp); the rest of the closed picture is the floor
(backstage-wide-floor.jpg, ART_FLOOR.backstage h) -- the open picture's floor is the same.
Run from the project folder: python -I scripts/cut-backstage-wide.py"""
from PIL import Image
P = 'assets/places/violin/'
BAND = 1288
for name in ['backstage-wide', 'backstage-open-wide']:
    im = Image.open(P + name + '-api-original.jpg').convert('RGB')
    im = im.resize((2752, round(im.height * 2752 / im.width)), Image.LANCZOS)
    im.crop((0, 0, im.width, BAND)).save(P + name + '.webp', quality=88)
    if name == 'backstage-wide':
        im.crop((0, BAND, im.width, im.height)).save(P + name + '-floor.jpg', quality=85)
    print(name, im.width, BAND, 'floor', im.height - BAND)
