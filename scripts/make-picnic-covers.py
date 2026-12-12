"""Mixed-Up Bags (Case 08) list card and review photo (user request 2026-12-13), nothing drawn anew for the card:
- picnic-documents.webp (1679x937, the table by the lake with the basket and the blue bag): the card before it is solved,
  cut to 1.42 round the basket and the bag -> picnic-cover.webp
- rosie-lunch-gemini-original.jpg (once made and OK'd): Rosie at the table with her bag back, her lunch box open. Once
  solved: the card (centre cut to 1.42) -> rosie-lunch-cover.webp, the review's photo -> rosie-lunch.webp
Run from the project folder: python -I scripts/make-picnic-covers.py   (Pillow only)"""
import os
from PIL import Image

P = 'assets/places/picnic-storyboard/'
CARD = (800, 563)

im = Image.open(P + 'picnic-documents.webp').convert('RGB')
W, H = im.size; cw = round(H * 1.42); x0 = (W - cw) // 2 + 60
im.crop((x0, 0, x0 + cw, H)).resize(CARD, Image.LANCZOS).save(P + 'picnic-cover.webp', quality=88)
print('picnic-cover.webp', (x0, 0, x0 + cw, H))

if os.path.exists(P + 'rosie-lunch-gemini-original.jpg'):
    im = Image.open(P + 'rosie-lunch-gemini-original.jpg').convert('RGB')
    W, H = im.size; cw = round(H * 1.42)
    im.crop(((W - cw) // 2, 0, (W - cw) // 2 + cw, H)).resize(CARD, Image.LANCZOS).save(P + 'rosie-lunch-cover.webp', quality=88)
    im.resize((1200, 800), Image.LANCZOS).save(P + 'rosie-lunch.webp', quality=86)
    print('rosie-lunch-cover.webp, rosie-lunch.webp')
