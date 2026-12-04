# The notebook's memo pin button, off and on (user OK 2026-12-04: flat pin on the hand-drawn disc), cut from the
# Higgsfield magenta sheet assets/ui/pin/pin-flat-higgsfield-original.png (edd8fd9a; left = off, right = on).
from PIL import Image
import numpy as np
D = 'assets/ui/pin/'
im = np.array(Image.open(D + 'pin-flat-higgsfield-original.png').convert('RGB')).astype(float)
r, g, b = im[..., 0], im[..., 1], im[..., 2]
a = 1 - np.clip(((r + b) / 2 - g - 60) / 90, 0, 1)
M = np.array([255., 0., 255.]); a3 = np.clip(a, .15, 1)[..., None]
out = np.clip(np.where(a[..., None] < .98, (im - (1 - a3) * M) / a3, im), 0, 255)
rgba = np.dstack([out, a * 255]).astype(np.uint8)
W = rgba.shape[1]
for i, name in enumerate(['pin-off', 'pin-on']):
    cell = rgba[:, i * W // 2:(i + 1) * W // 2]
    ys, xs = np.where(cell[..., 3] > 128)
    part = Image.fromarray(cell[ys.min():ys.max() + 1, xs.min():xs.max() + 1]).resize((96, 96), Image.LANCZOS)
    part.save(D + name + '.webp', quality=90); print(name, part.size)
