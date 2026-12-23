"""The heads drawn again over the clothes (player-<id>-head.webp) end at the chin line (user report 2026-12-23: bits of the
drawn T-shirt under the rabbit's chin lay over the collar and the camera's strap; the squirrel had a little of it).

The chin line's lower edge is read in the columns beside the neck, a smooth curve is fitted through it, and everything
under that curve is made clear. Run from the project folder (safe to run again): python scripts/trim-player-heads.py
"""
from PIL import Image
import numpy as np
from io import BytesIO
P = 'assets/characters/player/'
MID, NEAR = 190, 18                  # px on the 380-wide picture: the line is read from NEAR to FAR beside the middle
# FAR: the squirrel's stops before its tail and ear lines come near

for who, FAR in (('rabbit', 100), ('squirrel', 84)):
    f = P + f'player-{who}-head.webp'
    a = np.array(Image.open(f).convert('RGBA')); h = a.shape[0]
    dark = (a[..., :3].astype(int).sum(2) < 330) & (a[..., 3] > 200)
    xs, ys = [], []
    for x in list(range(MID - FAR, MID - NEAR)) + list(range(MID + NEAR, MID + FAR)):
        col = np.where(dark[300:, x])[0] + 300
        if not len(col): continue
        y = col[0]                    # the first dark run going down from the cheek is the outline
        while y + 1 < h and dark[y + 1, x]: y += 1
        xs.append(x - MID); ys.append(y + 1)
    xs, ys = np.array(xs, float), np.array(ys, float)
    keep = np.ones(len(xs), bool)
    for _ in range(12):               # drop the columns where a line of the shirt runs into the outline (they are too low)
        c = np.polyfit(xs[keep] / FAR, ys[keep], 4); d = ys - np.polyval(c, xs / FAR); keep = (d < .8) & (d > -2)
    x = np.arange(a.shape[1]); edge = np.polyval(c, (x - MID) / FAR)
    for v, y in zip(xs, ys):          # where the outline itself ends a little higher, stop there
        i = int(v) + MID
        if edge[i] - 3 < y < edge[i]: edge[i] = y   # (only near the curve: the first dark run can be the mouth)
    yy = np.arange(h)[:, None]; k = np.clip(edge[None] + .5 - yy, 0, 1)
    k[:, np.abs(x - MID) > FAR] = 1; k[:300] = 1
    before = int((a[..., 3] > 0).sum())
    a[..., 3] = (a[..., 3] * k).astype('uint8')
    Image.fromarray(a, 'RGBA').save(f, quality=95, method=6)
    print(who, 'columns', int(keep.sum()), 'of', len(xs), 'chin at the middle', round(float(edge[MID]), 1), 'cleared', before - int((a[..., 3] > 0).sum()))
