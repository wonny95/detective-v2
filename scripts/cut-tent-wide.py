"""The Christmas case's gift tent as one wide picture (user request 2026-12-10, "일단 넣어봐"; the place background rule:
one 3:2 2K picture, nothing joined by script): tent-wide-api-original.jpg (Gemini API, Nano Banana 3, reference
tent-higgsfield-original.jpg) made 2752 wide; the top 1288 rows are the place's band (tent-wide.webp), the rest its own
plank floor below (tent-wide-floor.jpg, ART_FLOOR.tent h). Run from the project folder: python -I scripts/cut-tent-wide.py"""
from PIL import Image

P = 'assets/places/christmas/'
BAND = 1288
for state in ('', '-wrapped'):   # -wrapped: the toy car's box wrapped (tent-wrapped-wide-api-original.jpg, only that box changed; user OK 2026-12-10)
    im = Image.open(P + 'tent' + state + '-wide-api-original.jpg').convert('RGB')
    im = im.resize((2752, round(im.height * 2752 / im.width)), Image.LANCZOS)
    im.crop((0, 0, im.width, BAND)).save(P + 'tent' + state + '-wide.webp', quality=88)
    im.crop((0, BAND, im.width, im.height)).save(P + 'tent' + state + '-wide-floor.jpg', quality=85)
    print('tent' + state + '-wide', im.width, BAND, 'floor', im.height - BAND)
