# The notebook's memo pin button in two layers (user request 2026-12-04: shorter needle, bigger handle, a grey handle
# when off, and the pin turns when tapped): discs and pins cut from the Higgsfield sheet
# assets/ui/pin/pin-parts-v2-higgsfield-original.png (10e62b24; honey disc, cream disc, grey pin, terracotta pin on a
# flat pink background). The background is keyed by its distance from the sampled background colour.
from PIL import Image
import numpy as np
D = 'assets/ui/pin/'
im = np.array(Image.open(D + 'pin-parts-v2-higgsfield-original.png').convert('RGB')).astype(float)
bg = np.median(im[:40].reshape(-1, 3), axis=0)
d = np.sqrt(((im - bg) ** 2).sum(-1))
a = np.clip((d - 40) / 60, 0, 1)
a3 = np.clip(a, .15, 1)[..., None]
out = np.clip(np.where(a[..., None] < .98, (im - (1 - a3) * bg) / a3, im), 0, 255)
rgba = np.dstack([out, a * 255]).astype(np.uint8)
H, W = a.shape
cols = [(0, 380), (380, 700), (700, 1000), (1000, W)]
def piece(c):
    x0, x1 = cols[c]; cell = rgba[:, x0:x1]
    ys, xs = np.where(cell[..., 3] > 128)
    return Image.fromarray(cell[ys.min():ys.max() + 1, xs.min():xs.max() + 1])
for c, name in [(0, 'disc-on'), (1, 'disc-off')]:
    p = piece(c).resize((96, 96), Image.LANCZOS); p.save(D + name + '.webp', quality=90); print(name, p.size)
for c, name in [(2, 'tack-off'), (3, 'tack-on')]:
    p = piece(c); p = p.resize((round(p.width * 96 / p.height), 96), Image.LANCZOS); p.save(D + name + '.webp', quality=90); print(name, p.size)
# the terracotta handle was close to the honey disc at 30px (user: make ON darker): deepen its orange pixels toward
# #BE3E1C, leaving the brown outline and the grey needle as drawn
t = np.array(Image.open(D + 'tack-on.webp').convert('RGBA')).astype(float)
r, g, b = t[..., 0], t[..., 1], t[..., 2]
orange = (r - b > 60) & (r > 150)
deep = np.array([190., 62., 28.])
light = (t[..., :3].mean(-1) / np.median(t[orange][:, :3].mean(-1)))[..., None]
t[..., :3] = np.where(orange[..., None], np.clip(deep * light, 0, 255), t[..., :3])
Image.fromarray(t.astype(np.uint8)).save(D + 'tack-on.webp', quality=90); print('tack-on deepened', orange.sum())
