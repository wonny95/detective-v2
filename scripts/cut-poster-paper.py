# The lost kitten poster's paper (user pick 2026-12-18, Higgsfield nano_banana_3 job 38e751be, third try: a gently
# rough edge with one brown pencil line, bright ivory, even on all four sides for nine-slicing).
# assets/ui/poster-paper-v3-higgsfield-original.png (on magenta) -> assets/ui/poster-paper.webp, cut out and cropped,
# 600 px wide so its edge line is about 2 px on the 600 px poster card.
import numpy as np
from PIL import Image
a = np.asarray(Image.open('assets/ui/poster-paper-v3-higgsfield-original.png').convert('RGB')).astype(float)
r, g, b = a[..., 0], a[..., 1], a[..., 2]
mag = np.clip(((r + b) / 2 - g) / 255, 0, 1)                 # how magenta a pixel is
alpha = np.clip((0.75 - mag) / 0.45, 0, 1)                    # soft edge between paper and background
# take the magenta out of the rim: the seen colour is the paper mixed with magenta by (1 - alpha), so unmix it,
# then keep red and blue no higher than green + the line's own warmth (a brown line, no pink halo)
M = np.array([255., 0, 255.])
al = np.maximum(alpha, 0.2)[..., None]
rgb = np.where(alpha[..., None] < 1, (a - (1 - al) * M) / al, a)
rim = np.zeros_like(alpha, bool)
from scipy import ndimage as nd
rim = nd.binary_dilation(alpha < 1, iterations=6)
rgb[..., 0] = np.where(rim, np.minimum(rgb[..., 0], rgb[..., 1] * 1.25 + 8), rgb[..., 0])
rgb[..., 2] = np.where(rim, np.minimum(rgb[..., 2], rgb[..., 1] * 0.95), rgb[..., 2])
out = np.dstack([rgb, alpha * 255]).clip(0, 255).astype(np.uint8)
ys, xs = np.where(alpha > 0.05)
im = Image.fromarray(out).crop((xs.min(), ys.min(), xs.max() + 1, ys.max() + 1))
W = 600; im = im.resize((W, round(im.height * W / im.width)), Image.LANCZOS)
im.save('assets/ui/poster-paper.webp', quality=92)
print(im.size)
# nine parts for the poster-making screen (.montage.solid .mt-paper): cut from an 800 px wide copy, 60 px corners,
# drawn there at 30 px so the pencil line keeps about the case paper's weight
big = Image.fromarray(out).crop((xs.min(), ys.min(), xs.max() + 1, ys.max() + 1))
big = big.resize((800, round(big.height * 800 / big.width)), Image.LANCZOS)
K, w, h = 60, big.width, big.height
boxes = { 'tl':(0, 0, K, K), 't':(K, 0, w - K, K), 'tr':(w - K, 0, w, K), 'l':(0, K, K, h - K), 'c':(K, K, w - K, h - K),
          'r':(w - K, K, w, h - K), 'bl':(0, h - K, K, h), 'b':(K, h - K, w - K, h), 'br':(w - K, h - K, w, h) }
for n, bx in boxes.items(): big.crop(bx).save(f'assets/ui/parts/b9/poster-paper-{n}.webp', quality=92)
print('b9', big.size)
