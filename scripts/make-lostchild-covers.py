"""Lost kitten case (Case 07) list card and review photo (user request 2026-12-12/13), from two pictures made for it
(nothing drawn anew here):
- worried-gemini-original.jpg (2496x1664): Mrs. Pebble crying in the bookshop, the door open on the snowy street with
  small paw prints. The card is cut close on her face and upper body (user: "엄마한테 포커스", then closer) -> worried-cover.webp
- homeward-gemini-original.jpg (2496x1664): Mrs. Pebble and Poppy walking home hand in hand, Poppy with the flowers.
  Once solved: the card (centre cut to 1.42) -> homeward-cover.webp, the review's photo -> homeward.webp
Run from the project folder: python -I scripts/make-lostchild-covers.py   (Pillow only)"""
from PIL import Image

P = 'assets/places/lostchild/'
CARD = (800, 563)

im = Image.open(P + 'worried-gemini-original.jpg').convert('RGB')
# she stands about x 1230-1855, y 600-1490; the open door with the prints x 1715-2110
w = 1000; h = round(w / 1.42); x0 = 1040; x1 = x0 + w; y0 = 480   # close on her face and upper body (user 2026-12-13: "엄마 얼굴이 많이 나오게", the prints may go)
im.crop((x0, y0, x1, y0 + h)).resize(CARD, Image.LANCZOS).save(P + 'worried-cover.webp', quality=88)
print('worried-cover.webp', (x0, y0, x1, y0 + h))

im = Image.open(P + 'homeward-gemini-original.jpg').convert('RGB')
W, H = im.size; cw = round(H * 1.42)
im.crop(((W - cw) // 2, 0, (W - cw) // 2 + cw, H)).resize(CARD, Image.LANCZOS).save(P + 'homeward-cover.webp', quality=88)
im.resize((1200, 800), Image.LANCZOS).save(P + 'homeward.webp', quality=86)
print('homeward-cover.webp, homeward.webp')
