# Cut the 8 hand-drawn arrows (all pointing right) out of the magenta sheet assets/ui/arrows-v1-higgsfield-original.png
from PIL import Image
import numpy as np
SRC, OUT, K = 'assets/ui/arrows-v1-higgsfield-original.png', 'assets/ui/arrows/', 1.0683
BOXES = {  # name: box in the 2576-wide preview; only the tailed arrow is used (user pick 2026-12-03, the other 7 removed)
  'arrow-tail': (1970, 190, 2490, 545),
}
im = np.array(Image.open(SRC).convert('RGB')).astype(float)
r, g, b = im[..., 0], im[..., 1], im[..., 2]
alpha = 1 - np.clip(((r + b) / 2 - g - 60) / 90, 0, 1)
M = np.array([255., 0., 255.]); a3 = np.clip(alpha, 0.15, 1)[..., None]
out = np.clip(np.where(alpha[..., None] < 0.98, (im - (1 - a3) * M) / a3, im), 0, 255)
R, G, B = out[..., 0], out[..., 1], out[..., 2]
purple = (B > G + 8) & (R > G + 8)
out[..., 2] = np.where(purple, np.minimum(B, G * 0.85), B); out[..., 0] = np.where(purple, np.minimum(R, G * 1.35 + 12), R)
rgba = np.dstack([out, alpha * 255]).astype(np.uint8)
for name, box in BOXES.items():
    X0, Y0, X1, Y1 = [int(v * K) for v in box]
    ys, xs = np.where(alpha[Y0:Y1, X0:X1] > 0.5)
    part = Image.fromarray(rgba[Y0 + ys.min():Y0 + ys.max() + 1, X0 + xs.min():X0 + xs.max() + 1])
    part = part.resize((round(part.width * 160 / part.height), 160), Image.LANCZOS)   # 160px tall, shown at ~24px
    part.save(OUT + name + '.webp', quality=90); print(name, part.size)
