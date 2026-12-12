"""Recipe box case: the case list's cover and the review's photo, from the pictures already made (0 credits).

- cover.webp (800x563, as the Valentine cover's 1.42): the kitchen band with the box on the worktable (scene-*.webp at
  their places; no note since 2026-11-30, it is tucked in the recipe book now), cut around the worktable.
- lemon-cake-cover.webp, lemon-cake.webp: once solved, the list card and the review's photo (user request 2026-12-12).
Run from the project folder: python -I scripts/make-recipe-cover.py   (Pillow only)"""
from PIL import Image, ImageDraw, ImageFilter, ImageFont

P = 'assets/places/recipe/'
band = Image.open(P + 'kitchen.webp').convert('RGBA')
for name, xy in {'scene-box': (1010, 534), 'scene-book': (480, 31)}.items():
    band.alpha_composite(Image.open(P + name + '.webp').convert('RGBA'), xy)
# the locked box in the middle (the case card shows the middle of the cover), the same 1.42 ratio; closer on the box
# (user request 2026-12-12, was the whole worktable x 780-1376): the box is at 1010-1209 x 534-703
w = 470; h = round(w / 1.42)
band.crop((875, 436, 875 + w, 436 + h)).resize((800, round(800 / 1.42)), Image.LANCZOS).convert('RGB').save(P + 'cover.webp', quality=86)

# (review-card.webp, the review's photo made from the card and the open box, went 2026-12-13: lemon-cake.webp below)
print('cover.webp', (800, round(800 / 1.42)))

# solved (user request 2026-12-12): Suzy holding up Grandma's lemon cake, the open box beside her, from
# lemon-cake-gemini-original.jpg: the list card (cut to 1.42 from the left, Suzy and the cake) and the review's photo
src = Image.open(P + 'lemon-cake-gemini-original.jpg').convert('RGB')
W, H = src.size; cw = round(H * 1.42)
src.crop((0, 0, cw, H)).resize((800, 563), Image.LANCZOS).save(P + 'lemon-cake-cover.webp', quality=88)
src.resize((1200, 800), Image.LANCZOS).save(P + 'lemon-cake.webp', quality=86)
print('lemon-cake-cover.webp, lemon-cake.webp')
