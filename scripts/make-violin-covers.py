"""Missing Violin (Case 10) list card and review photo (user request 2026-12-13):
- tara-photo.jpg (1024x765, the photo Tara shows of her case with the yellow moon on a chair, redrawn 2026-12-13): the card before it is
  solved, cut to 1.42 (nothing drawn anew) -> cover-photo.webp
- tara-stage-gemini-original.jpg (once made and OK'd): Tara playing her violin on the contest stage. Once solved: the
  card (centre cut to 1.42) -> tara-stage-cover.webp, the review's photo -> tara-stage.webp
Run from the project folder: python -I scripts/make-violin-covers.py   (Pillow only)"""
import os
from PIL import Image

P = 'assets/places/violin/'
CARD = (800, 563)

im = Image.open(P + 'tara-photo.jpg').convert('RGB')
W, H = im.size; h = round(W / 1.42); y0 = 30
im.crop((0, y0, W, y0 + h)).resize(CARD, Image.LANCZOS).save(P + 'cover-photo.webp', quality=88)
print('cover-photo.webp', (0, y0, W, y0 + h))

if os.path.exists(P + 'tara-stage-gemini-original.jpg'):
    im = Image.open(P + 'tara-stage-gemini-original.jpg').convert('RGB')
    W, H = im.size; cw = round(H * 1.42)
    im.crop(((W - cw) // 2, 0, (W - cw) // 2 + cw, H)).resize(CARD, Image.LANCZOS).save(P + 'tara-stage-cover.webp', quality=88)
    im.resize((1200, 800), Image.LANCZOS).save(P + 'tara-stage.webp', quality=86)
    print('tara-stage-cover.webp, tara-stage.webp')
