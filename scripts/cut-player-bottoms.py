"""Cut the four bottoms (user request 2026-12-10: 꾸미기 하의) out of player-bottoms-v1-higgsfield-original.png
(Nano Banana 3, 16:9 2K, job 3e47d53a, plain cream background).

The background is the cream around the pieces, reached from the picture's border (a flood fill stopped by the drawn
outline, so the pale inside of a piece stays), plus any closed cream pocket bigger than a few pixels (between a belt
loop and the waistband). Its edge fades over a few colour steps, then defringe-cutout.py takes the light ring off.
Pieces are told apart by the empty columns between them, cropped with a 4px margin.

    python -I scripts/cut-player-bottoms.py
"""
import os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
from importlib import import_module
defringe = import_module('defringe-cutout').defringe

SRC = os.path.join(ROOT, 'assets/characters/player/player-bottoms-v1-higgsfield-original.png')
OUT = os.path.join(ROOT, 'assets/characters/player/outfit')
NAMES = ['bottom-plaid', 'bottom-jeans', 'bottom-grey', 'bottom-skirt']   # left to right on the sheet
NEAR, FAR = 10, 34   # colour distance from the cream: under NEAR clear, over FAR solid

im = Image.open(SRC).convert('RGB')
a = np.array(im).astype(np.int32)
h, w = a.shape[:2]
border = np.concatenate([a[0], a[-1], a[:, 0], a[:, -1]])
bg = np.median(border, axis=0)
d = np.abs(a - bg).max(axis=2)

# the background: pale pixels reached from the border
pale = d < FAR
fill = Image.fromarray((pale * 255).astype(np.uint8))
for seed in [(0, 0), (w - 1, 0), (0, h - 1), (w - 1, h - 1)]:
    if fill.getpixel(seed) == 255:
        ImageDraw.floodfill(fill, seed, 128)
outside = np.array(fill) == 128
# closed pale pockets: the very pale ones (nearly the cream itself) holding a 5x5 block, grown back to their edge
pocket = (np.array(fill) == 255) & (d < NEAR + 4)
pm = Image.fromarray((pocket * 255).astype(np.uint8))
seed = np.array(pm.filter(ImageFilter.MinFilter(5))) == 255
for _ in range(6):
    seed = (np.array(Image.fromarray((seed * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(3))) == 255) & pocket
outside |= seed

alpha = np.full((h, w), 255.0)
ramp = np.clip((d - NEAR) / (FAR - NEAR), 0, 1) * 255
alpha[outside] = ramp[outside]
rgba = np.dstack([a, alpha.round()]).astype(np.uint8)

# the pieces: runs of columns holding solid pixels
cols = (alpha > 128).sum(axis=0) > 3
runs, x = [], 0
while x < w:
    if cols[x]:
        s = x
        while x < w and cols[x]: x += 1
        if x - s > 40: runs.append((s, x))
    x += 1
assert len(runs) == len(NAMES), runs
for name, (x0, x1) in zip(NAMES, runs):
    sub = alpha[:, x0:x1] > 8
    rows = np.where(sub.any(axis=1))[0]
    y0, y1 = rows.min(), rows.max() + 1
    box = (max(0, x0 - 4), max(0, y0 - 4), min(w, x1 + 4), min(h, y1 + 4))
    piece = Image.fromarray(rgba).crop(box)
    png = os.path.join(OUT, name + '.png')
    piece.save(png)
    defringe(png, png)
    print(name, box, piece.size)

# Fitted for the game (the player canvas is 760x1380, all four animals share the body): the sheet drew the bottoms
# for longer legs, so each is narrowed to the shorts' width at the waist (282px at y 1000, over the T-shirt hem) and
# pressed down to end over the sneakers' top (trousers 1300) or below the knee (skirt 1235); the .webp is that fitted
# size, and its place goes in index.html WARDROBE (w, at in % of the canvas), printed here.
CANVAS_W, CANVAS_H, CX, TOP, WAIST = 760, 1380, 381, 1000, 282
FIT = {'bottom-plaid':1300, 'bottom-jeans':1300, 'bottom-grey':1300, 'bottom-skirt':1235}
for name, hem in FIT.items():
    im = Image.open(os.path.join(OUT, name + '.png'))
    al = np.array(im)[..., 3] > 128
    ys = np.where(al.any(axis=1))[0]
    row = np.where(al[int(ys.min() + 0.03 * (ys.max() - ys.min()))])[0]
    sx = WAIST / (row.max() - row.min())
    sy = (hem - TOP) / (ys.max() - ys.min())
    fit = im.resize((round(im.width * sx), round(im.height * sy)), Image.LANCZOS)
    fit.save(os.path.join(OUT, name + '.webp'), quality=92, method=6)
    left, top = CX - fit.width / 2, TOP - ys.min() * sy
    print(f"{name}: w:{fit.width / CANVAS_W * 100:.3f}, at:[{left / CANVAS_W * 100:.3f}, {top / CANVAS_H * 100:.3f}]  (x{sx:.3f} y{sy:.3f})")
