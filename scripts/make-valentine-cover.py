"""Case 05 list cover (user request 2026-12-12): closer on the boxes on the teacher's desk, cut again from the
classroom picture it came from (classroom-v2-boxes-higgsfield-original.png, 1792x2400), not drawn anew.
The card's 1.42, saved as cover.webp (800x563). Run from the project folder: python scripts/make-valentine-cover.py"""
from PIL import Image

im = Image.open('assets/places/valentine/classroom-v2-boxes-higgsfield-original.png').convert('RGB')
w = 800; h = round(w / 1.42)               # the big box and the gift stack sit about 610-1180 across, 1040-1250 down
cx, cy = 900, 1130                          # the desk's top in the middle, a strip of chalkboard above
box = (cx - w // 2, cy - h // 2, cx + w // 2, cy + h // 2)
im.crop(box).resize((800, 563), Image.LANCZOS).save('assets/places/valentine/cover.webp', quality=88)
print('cover.webp', box)

# solved (user request 2026-12-12): Mrs. Penny handing out the gift boxes, the pupils' paws only, from
# handout-gemini-original.jpg: the list card (cut to 1.42, kept a little left so her face stays in) and the review's photo
src = Image.open('assets/places/valentine/handout-gemini-original.jpg').convert('RGB')
W, H = src.size; cw = round(H * 1.42)
src.crop((W - cw, 0, W, H)).resize((800, 563), Image.LANCZOS).save('assets/places/valentine/handout-cover.webp', quality=88)
src.resize((1200, 800), Image.LANCZOS).save('assets/places/valentine/handout.webp', quality=86)
print('handout-cover.webp, handout.webp')
