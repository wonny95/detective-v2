# (only enter-icon-orange is kept: the user picked it on the arrows' beige plate, 2026-12-14; the other two removed)
# Cut the enter button's pieces out of the magenta sheet (enter-icon-gemini-original.jpg, 2026-12-14): the rust-orange
# plate and the "enter" icon (arrow into a doorway) in rust orange and in cream; left to right, found by the gaps
from PIL import Image
import numpy as np
D = 'assets/places/lostchild/street/'
im = np.array(Image.open(D + 'enter-icon-gemini-original.jpg').convert('RGB')).astype(float)
r, g, b = im[..., 0], im[..., 1], im[..., 2]
alpha = 1 - np.clip(((r + b) / 2 - g - 60) / 90, 0, 1)
M = np.array([255., 0., 255.]); a3 = np.clip(alpha, 0.15, 1)[..., None]
out = np.clip(np.where(alpha[..., None] < 0.98, (im - (1 - a3) * M) / a3, im), 0, 255)
R, G, B = out[..., 0], out[..., 1], out[..., 2]
purple = (B > G + 8) & (R > G + 8)
out[..., 2] = np.where(purple, np.minimum(B, G * 0.85), B); out[..., 0] = np.where(purple, np.minimum(R, G * 1.35 + 12), R)
rgba = np.dstack([out, alpha * 255]).astype(np.uint8)
cols = (alpha > .5).sum(axis=0) > 3
runs, x = [], 0
while x < len(cols):
    if cols[x]:
        s = x
        while x < len(cols) and cols[x]: x += 1
        if x - s > 60: runs.append((s, x))
    x += 1
assert len(runs) == 3, runs
for name, (x0, x1) in zip(['enter-plate', 'enter-icon-orange', 'enter-icon-cream'], runs):
    ys = np.where((alpha[:, x0:x1] > .5).any(axis=1))[0]
    part = Image.fromarray(rgba[ys.min():ys.max() + 1, x0:x1])
    part = part.resize((round(part.width * 240 / part.height), 240), Image.LANCZOS)
    part.save(D + name + '.webp', quality=90); print(name, part.size)
