"""Cut the six sunglasses (user request 2026-12-10: 선글라스 instead of the round glasses, which fitted only the rabbit's
face) out of player-sunglasses-v3-higgsfield-original.png (Nano Banana 3, 16:9 2K, job 8fcc283f, plain cream
background, front frames only, no temple arms).

Same background removal as cut-player-bottoms.py: the cream reached from the border, plus closed cream pockets (inside
a bridge), faded over a few colour steps, then defringe-cutout.py. The pieces: two rows found by empty row bands, three
in each by empty columns; cropped with a 4px margin.

    python -I scripts/cut-player-sunglasses.py
"""
import os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
from importlib import import_module
defringe = import_module('defringe-cutout').defringe

SRC = os.path.join(ROOT, 'assets/characters/player/player-sunglasses-v3-higgsfield-original.png')
OUT = os.path.join(ROOT, 'assets/characters/player/outfit')
NAMES = [['sun-round', 'sun-black', 'sun-heart'], ['sun-star', 'sun-aviator', 'sun-cateye']]
NEAR, FAR = 10, 34

im = Image.open(SRC).convert('RGB')
a = np.array(im).astype(np.int32)
h, w = a.shape[:2]
border = np.concatenate([a[0], a[-1], a[:, 0], a[:, -1]])
bg = np.median(border, axis=0)
d = np.abs(a - bg).max(axis=2)

pale = d < FAR
fill = Image.fromarray((pale * 255).astype(np.uint8))
for seed in [(0, 0), (w - 1, 0), (0, h - 1), (w - 1, h - 1)]:
    if fill.getpixel(seed) == 255:
        ImageDraw.floodfill(fill, seed, 128)
outside = np.array(fill) == 128
pocket = (np.array(fill) == 255) & (d < NEAR + 4)
seed = np.array(Image.fromarray((pocket * 255).astype(np.uint8)).filter(ImageFilter.MinFilter(5))) == 255
for _ in range(6):
    seed = (np.array(Image.fromarray((seed * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(3))) == 255) & pocket
outside |= seed

alpha = np.full((h, w), 255.0)
ramp = np.clip((d - NEAR) / (FAR - NEAR), 0, 1) * 255
alpha[outside] = ramp[outside]
rgba = np.dstack([a, alpha.round()]).astype(np.uint8)
solid = alpha > 128

def runs(mask_1d, min_len=40):
    out, i, n = [], 0, len(mask_1d)
    while i < n:
        if mask_1d[i]:
            s = i
            while i < n and mask_1d[i]: i += 1
            if i - s > min_len: out.append((s, i))
        i += 1
    return out

rows = runs(solid.sum(axis=1) > 3)
assert len(rows) == 2, rows
for names, (y0, y1) in zip(NAMES, rows):
    cols = runs(solid[y0:y1].sum(axis=0) > 3)
    assert len(cols) == 3, cols
    for name, (x0, x1) in zip(names, cols):
        sub = solid[y0:y1, x0:x1]
        ys = np.where(sub.any(axis=1))[0]
        box = (x0 - 4, y0 + ys.min() - 4, x1 + 4, y0 + ys.max() + 5)
        png = os.path.join(OUT, name + '.png')
        Image.fromarray(rgba).crop(box).save(png)
        defringe(png, png)
        print(name, box)

# Fitted for the four animals (the player canvas is 760x1380): their eyes sit in the same place (x 288 and 472,
# y about 520) but their faces are not as wide (the squirrel's narrowest), so each pair is the same width on the
# rabbit, fox and raccoon and narrower on the squirrel, its middle on the eyes' middle, its lenses' middle (the mean
# height of its drawn pixels) at the eyes' height. The .webp is cut at the widest size; prints w and at per animal.
CANVAS_W, CANVAS_H, EYE_Y = 760, 1380, 520
FACE = { 'rabbit':(380, 380), 'fox':(380, 380), 'raccoon':(380, 380), 'squirrel':(330, 388) }   # width, middle x
WIDEST = max(w for w, _ in FACE.values())
for name in [n for row in NAMES for n in row]:
    im = Image.open(os.path.join(OUT, name + '.png'))
    al = np.array(im)[..., 3] > 128
    ys, xs = np.where(al)
    x0, x1, cy = xs.min(), xs.max() + 1, ys.mean()
    scale = WIDEST / (x1 - x0)
    im.resize((round(im.width * scale), round(im.height * scale)), Image.LANCZOS).save(os.path.join(OUT, name + '.webp'), quality=92, method=6)
    ws, ats = [], []
    for animal, (width, mid) in FACE.items():
        s = width / (x1 - x0)
        ws.append(f"{animal}:{im.width * s / CANVAS_W * 100:.3f}")
        ats.append(f"{animal}:[{(mid - (x0 + (x1 - x0) / 2) * s) / CANVAS_W * 100:.3f}, {(EYE_Y - cy * s) / CANVAS_H * 100:.3f}]")
    print(f"{name}: w:{{ {', '.join(ws)} }}, at:{{ {', '.join(ats)} }}")
