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
    # cropped round every faint edge pixel with a clear margin (was alpha > 0.5 and no margin: the soft rim was cut flat
    # at the picture's edges, and the white outline drawn round it showed the cut, user report 2026-12-18)
    ys, xs = np.where(alpha[Y0:Y1, X0:X1] > 0.03); P = 10
    part = Image.fromarray(rgba[Y0 + ys.min() - P:Y0 + ys.max() + 1 + P, X0 + xs.min() - P:X0 + xs.max() + 1 + P])
    part = part.resize((round(part.width * 160 / part.height), 160), Image.LANCZOS)   # 160px tall
    # the white cut edge drawn into the picture (round, 6px at 160 tall, about 1.5px on screen) on a 10px clear border:
    # done in CSS as four drop-shadows it was cut off at the picture's edges while the arrow nudged (the animated layer
    # clips its filter, user report 2026-12-18 "아직도 잘려있음")
    from PIL import ImageFilter
    W = Image.new('RGBA', (part.width + 20, part.height + 20), (0, 0, 0, 0)); W.paste(part, (10, 10))
    # a round spread (a square MaxFilter made the white flat at the arrow's tip, as if cut, user report 2026-12-18)
    A = np.asarray(W.split()[3]) > 40; D = np.zeros_like(A); R = 6
    for dy in range(-R, R + 1):
        for dx in range(-R, R + 1):
            if dx * dx + dy * dy <= R * R + 1: D |= np.roll(np.roll(A, dy, 0), dx, 1)
    edge = Image.fromarray((D * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.8))
    white = Image.new('RGBA', W.size, (255, 255, 255, 0)); white.putalpha(edge)
    white.alpha_composite(W); part = white
    part.save(OUT + name + '.webp', quality=90); print(name, part.size)
