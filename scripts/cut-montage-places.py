"""The robbery case's pictures (Case 03, design/case-03-bear-town-montage.md), from the Higgsfield originals in
assets/places/montage/:
- shop-wide-higgsfield-original.png (Nano Banana 3, 16:9 2K, 2720x1530, job 5a43e956, 2026-12-10; the tall
  shop-v2 below as the style reference, so the street was composed anew): drawn WIDE like stage 1's park so the talk
  camera never runs past it. Scaled to 2752 wide, the band is rows 0..BAND (shop.webp, SHOP_W x SHOP_H), the floor the real
  cobblestones under it drawn taller toward the viewer, to FLOOR (shop-floor.webp, ART_FLOOR): the place view and the talk camera
  only reach the real street (user report 2026-12-10: the bottom rows mirrored looked like a reflection).
  Kept on disk, not cut: the narrow street it replaces (shop-v2-higgsfield-original.png, job a9d09de1, tall 3:4) and the
  first wide try (shop-higgsfield-original.png, job 8f600778).
- wanted-higgsfield-original.png (job 709ef60d, the wanted poster on a cork board) -> wanted.jpg, the poster alone
  (the children's drawings round it left out): the case card's cover and the review photo
Run from the project folder: python -I scripts/cut-montage-places.py"""
from PIL import Image, ImageOps
D = 'assets/places/montage/'
BAND, FLOOR = 1288, 560
im = Image.open(D + 'shop-wide-higgsfield-original.png').convert('RGB')
im = im.resize((2752, round(im.height * 2752 / im.width)), Image.LANCZOS)
im.crop((0, 0, im.width, BAND)).save(D + 'shop.webp', quality=88)
ground = im.crop((0, BAND, im.width, im.height))
# the floor is the picture's own street (260 rows at 2752 wide) drawn taller toward the viewer, as perspective does:
# the rows by the kerb as they are (x1.33), the nearest ones x4. No copies joined on, so no seam (user report
# 2026-12-18: the repeated, faded-together rows showed a join in the middle of the stones)
import numpy as np
g = np.asarray(ground).astype(float); G = g.shape[0]
t = np.arange(FLOOR) / (FLOOR - 1); src = (G - 1) * (t - 0.25 * t * t) / 0.75
i0 = np.floor(src).astype(int); i1 = np.minimum(i0 + 1, G - 1); f = (src - i0)[:, None, None]
Image.fromarray((g[i0] * (1 - f) + g[i1] * f).clip(0, 255).astype(np.uint8)).save(D + 'shop-floor.webp', quality=88)
w = Image.open(D + 'wanted-higgsfield-original.png').convert('RGB')
k = w.width / 1200   # the box was read on a 1200 px wide copy
w.crop(tuple(round(v * k) for v in (240, 30, 960, 870))).resize((864, 1008), Image.LANCZOS).save(D + 'wanted.jpg', quality=88)
print('shop', im.width, BAND, 'ground', ground.height, 'floor', FLOOR)
