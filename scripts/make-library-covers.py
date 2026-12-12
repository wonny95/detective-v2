"""Library Mystery (Case 11) list card (user request 2026-12-13):
- library-wide-api-original.jpg (2496x1664): the card before it is solved, cut close on the big clock and the broken
  glass at its foot, the orange fur on the door and the jam on the window left out (nothing drawn anew) -> library-cover-clock.webp
- fiona-jail-gemini-original.jpg (once made and OK'd): Fiona in a police cell. Once solved: the card (centre cut to 1.42)
  -> fiona-jail-cover.webp (assets/places/; the review keeps her mugshot, user decision)
Run from the project folder: python -I scripts/make-library-covers.py   (Pillow only)"""
import os
from PIL import Image

P = 'assets/places/'
CARD = (800, 563)

im = Image.open(P + 'library-wide-api-original.jpg').convert('RGB')
w = 1240; h = round(w / 1.42); x0 = 1040; y0 = 300   # the clock about x 1640-1880, y 340-1090, the glass below it
im.crop((x0, y0, x0 + w, y0 + h)).resize(CARD, Image.LANCZOS).save(P + 'library-cover-clock.webp', quality=88)
print('library-cover-clock.webp', (x0, y0, x0 + w, y0 + h))

if os.path.exists(P + 'fiona-jail-gemini-original.jpg'):
    im = Image.open(P + 'fiona-jail-gemini-original.jpg').convert('RGB')
    W, H = im.size; cw = round(H * 1.42)
    im.crop(((W - cw) // 2, 0, (W - cw) // 2 + cw, H)).resize(CARD, Image.LANCZOS).save(P + 'fiona-jail-cover.webp', quality=88)
    print('fiona-jail-cover.webp')
