# The interrogation's "모순!" stamp (user pick 2026-12-04: no. 2, the oval CONTRADICTION! seal), cut from the Higgsfield
# white sheet assets/ui/stamp/contra-stamps-v2-higgsfield-original.png (340ff5d0, 3x2). White keyed out by the green
# channel (the ink is red, the paper white); the ink keeps one colour so no white fringe is left.
from PIL import Image
import numpy as np
D = 'assets/ui/stamp/'
im = np.array(Image.open(D + 'contra-stamps-v2-higgsfield-original.png').convert('RGB')).astype(float)
H, W = im.shape[:2]
cell = im[0:H // 2, W // 3:2 * W // 3]
g = cell[..., 1]
a = np.clip((245 - g) / 170, 0, 1)
ink = np.median(cell[g < 70], axis=0)
# inside the oval a soft cream patch (as the old CSS stamp's rgba(255,253,247,.75)), so the word reads on a photo
bg = a < .2; outside = np.zeros_like(bg); outside[0, :] = outside[-1, :] = outside[:, 0] = outside[:, -1] = True; outside &= bg
while True:   # grow from the edges through the paper (the outer ring is solid, so the inside is never reached)
    grown = outside.copy(); grown[1:] |= outside[:-1]; grown[:-1] |= outside[1:]; grown[:, 1:] |= outside[:, :-1]; grown[:, :-1] |= outside[:, 1:]
    grown &= bg
    if (grown == outside).all(): break
    outside = grown
cream = np.array([255., 253., 247.]); ca = np.where(~outside, .75, 0.)
A = a + ca * (1 - a)
rgb = (ink * a[..., None] + cream * (ca * (1 - a))[..., None]) / np.maximum(A, 1e-6)[..., None]
rgba = np.dstack([rgb, A * 255]).astype(np.uint8)
ys, xs = np.where(a > .2)
part = Image.fromarray(rgba[ys.min() - 4:ys.max() + 5, xs.min() - 4:xs.max() + 5])
part = part.resize((480, round(part.height * 480 / part.width)), Image.LANCZOS)
part.save(D + 'contra.webp', quality=92); print(part.size, ink)
