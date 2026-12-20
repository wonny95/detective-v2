"""Mrs. Mole cut out of her picture again (user report 2026-12-20: bits of the white sticker edge showed between her hands
and skirt, by her shoulder and under the skirt, and her white collar had holes): everything light and colourless joined to
the outside goes, the pencil edge next to it is unmixed from the white, and what is inside her outline stays whole.
Writes assets/characters/mole-higgsfield.png and .webp (same size and place as before).

Run: python scripts/cut-mole.py   (Pillow, numpy)
"""
import sys
import numpy as np
from PIL import Image, ImageFilter
D = 'assets/characters/'
OX, OY, W, H = 488, 102, 408, 620   # her box in the original; checked against the old cut below
GAPS = ((530, 524, 549, 590), (836, 524, 856, 590))
src = np.asarray(Image.open(D + 'mole-higgsfield-original.png').convert('RGB')).astype(float)
if len(sys.argv) > 1:   # find the box: python scripts/cut-mole.py box
    old = np.asarray(Image.open(D + 'mole-higgsfield.png').convert('RGBA')).astype(float)
    m = old[..., 3] > 250
    print(min((np.abs(src[y:y + H, x:x + W] - old[..., :3])[m].mean(), x, y) for x in range(475, 502) for y in range(88, 114)))
    raise SystemExit
lo, hi = src.min(2), src.max(2)
light = (lo > 176) & (hi - lo < 42)


def grow(m):
    p = np.pad(m, 1)
    return p[1:-1, 1:-1] | p[:-2, 1:-1] | p[2:, 1:-1] | p[1:-1, :-2] | p[1:-1, 2:]


def joined(seed, within):   # all of within that touches seed
    m = seed & within
    while True:
        g = grow(m) & within
        if (g == m).all(): return m
        m = g


def steps(m, most=8):   # how many pixels from m, up to most
    d = np.where(m, 0, most + 1)
    for i in range(1, most + 1):
        m = grow(m); d[(d > most) & m] = i
    return d


seed = np.zeros(light.shape, bool); seed[0] = seed[-1] = True
out = joined(seed, light)
# the gaps between her hands and the skirt, closed off by the pencil lines (px in the original)
gaps = np.zeros(light.shape, bool)
for x0, y0, x1, y1 in GAPS: gaps[y0:y1, x0:x1] = True
out |= joined(gaps & (lo > 225), light & gaps)
# loose pencil dots away from her go too
middle = np.zeros(light.shape, bool); middle[400, 690] = True
out = ~joined(middle, ~out)
# the edge: a pixel or so next to the outside is part white; how much, from how dark the pencil is right beside it
near = steps(out)
alpha = (~out).astype(float)
ink = np.where(out, 255, src.mean(2))
dark = np.asarray(Image.fromarray(ink.astype('uint8')).filter(ImageFilter.MinFilter(5))).astype(float)
edge = (near > 0) & (near <= 2)
cover = np.clip((250 - src.mean(2)) / np.maximum(250 - dark, 1), 0, 1)
alpha[edge] = cover[edge]
# light specks left in the pencil edge itself, just inside
speck = (near > 2) & (near <= 6) & (lo > 168) & (hi - lo < 26)
alpha[speck] = np.minimum(cover, 1)[speck]
rgb = src.copy()
part = (alpha < .995) & (alpha > 0)
a = alpha[..., None]
rgb[part] = np.clip((src - 250 * (1 - a)) / np.maximum(a, .05), 0, 255)[part]
# pinholes in the pencil edge: filled as their neighbours, in the pencil's own dark
al = Image.fromarray((alpha * 255).round().astype('uint8'))
mid = np.asarray(al.filter(ImageFilter.MedianFilter(3))) / 255
hole = mid - alpha > .25
solid = np.where((alpha > .8)[..., None], rgb, 255).astype('uint8')
ink3 = np.dstack([np.asarray(Image.fromarray(solid[..., i]).filter(ImageFilter.MinFilter(3))) for i in range(3)])
rgb[hole] = ink3[hole]; alpha[hole] = mid[hole]
img = Image.fromarray(np.dstack([rgb, alpha * 255]).round().astype('uint8'), 'RGBA').crop((OX, OY, OX + W, OY + H))
img.save(D + 'mole-higgsfield.png', optimize=True)
img.save(D + 'mole-higgsfield.webp', quality=92, method=6)
