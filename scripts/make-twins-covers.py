"""Which Twin Was Driving? (Case 09) list card and review photo (user request 2026-12-13):
- outside-higgsfield-original.png (1792x2400, the repair shop, the blue van behind the yellow tape): the card before it
  is solved, cut close on the van (nothing drawn anew) -> cover-van.webp
- evan-jail-gemini-original.jpg (once made and OK'd): Evan in a police cell. Once solved: the card (centre cut to 1.42)
  -> evan-jail-cover.webp, the review's photo -> evan-jail.webp
Run from the project folder: python -I scripts/make-twins-covers.py   (Pillow only)"""
import os
from PIL import Image

P = 'assets/places/twins/'
CARD = (800, 563)

im = Image.open(P + 'outside-higgsfield-original.png').convert('RGB')
w = 860; h = round(w / 1.42); x0 = im.width - w; y0 = 1060   # the van (about x 1200-1760, y 1200-1600) and the shop window
im.crop((x0, y0, x0 + w, y0 + h)).resize(CARD, Image.LANCZOS).save(P + 'cover-van.webp', quality=88)
print('cover-van.webp', (x0, y0, x0 + w, y0 + h))

if os.path.exists(P + 'evan-jail-gemini-original.jpg'):
    im = Image.open(P + 'evan-jail-gemini-original.jpg').convert('RGB')
    W, H = im.size; cw = round(H * 1.42)
    im.crop(((W - cw) // 2, 0, (W - cw) // 2 + cw, H)).resize(CARD, Image.LANCZOS).save(P + 'evan-jail-cover.webp', quality=88)
    im.resize((1200, 800), Image.LANCZOS).save(P + 'evan-jail.webp', quality=86)
    print('evan-jail-cover.webp, evan-jail.webp')
