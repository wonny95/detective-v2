# Cuts the four side walking poses out of a player animal's walk sheet (Higgsfield) for the loading screen after the
# character pick (user request 2026-12-15). All four at one scale on one canvas, the nose tip at the same x and the
# sheet's own heights kept (so the passing poses bob up). Usage: python -I scripts/cut-player-walk.py rabbit
import sys
from collections import deque
from PIL import Image, ImageDraw, ImageFilter
import numpy as np
animal = sys.argv[1]
sheet = Image.open(f'assets/characters/player/player-{animal}-walk-higgsfield-original.png').convert('RGB')
W, H = sheet.size
mark = sheet.copy(); KEY = (0, 255, 0)
for x in range(0, W, 40):
    for y in (2, H - 3):
        if mark.getpixel((x, y)) != KEY: ImageDraw.floodfill(mark, (x, y), KEY, thresh=40)
for y in range(0, H, 40):
    for x in (2, W - 3):
        if mark.getpixel((x, y)) != KEY: ImageDraw.floodfill(mark, (x, y), KEY, thresh=40)
solid = ~(np.array(mark) == KEY).all(2)
rgb = np.array(sheet).astype(int); white = (rgb > 246).all(2) & solid
seen = np.zeros_like(white)
for y0, x0 in zip(*np.where(white)):   # white pockets shut in between an arm or a leg and the body
    if seen[y0, x0]: continue
    q = deque([(y0, x0)]); seen[y0, x0] = True; pts = []
    while q:
        y, x = q.popleft(); pts.append((y, x))
        for dy, dx in ((1,0),(-1,0),(0,1),(0,-1)):
            ny, nx = y + dy, x + dx
            if 0 <= ny < H and 0 <= nx < W and white[ny, nx] and not seen[ny, nx]: seen[ny, nx] = True; q.append((ny, nx))
    if len(pts) > 400: ys, xs = zip(*pts); solid[list(ys), list(xs)] = False
# the four figures: flood each one from its T-shirt (a tail can reach under the next figure's columns)
parts = Image.fromarray((solid * 255).astype('uint8')).copy()   # a copy: an image made straight from an array ignores floodfill
shirt = (rgb[:, :, 0] > 235) & (rgb[:, :, 1] > 220) & (rgb[:, :, 2] > 170) & (rgb[:, :, 2] < 225) & solid
masks = []
for k in range(4):
    x0, x1 = W * k // 4, W * (k + 1) // 4
    ys, xs = np.where(shirt[:, x0:x1]); assert len(ys), k
    i = len(ys) // 2; seed = (int(xs[i]) + x0, int(ys[i]))
    ImageDraw.floodfill(parts, seed, 50 + k)
masks = [np.array(parts) == 50 + k for k in range(4)]
solid = masks[0] | masks[1] | masks[2] | masks[3]
runs = []
for m in masks: c = np.where(m.any(0))[0]; runs.append((c[0], c[-1] + 1))
rows = np.where(solid.any(1))[0]; top, bottom = rows[0], rows[-1] + 1
OUT_H = 520; scale = OUT_H / (bottom - top)
# the nose tip: the rightmost solid column in the face band (a third to a half of the way down)
band = slice(top + int((bottom - top) * .33), top + int((bottom - top) * .5))
noses = [np.where(m[band].any(0))[0][-1] for m in masks]
left = max(n - a for n, (a, b) in zip(noses, runs)); right = max(b - n for n, (a, b) in zip(noses, runs))
CW = round((left + right) * scale) + 4
for k, ((a, b), n) in enumerate(zip(runs, noses)):
    m = masks[k]
    alpha = Image.fromarray((m * 255).astype('uint8')).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1))
    im = sheet.copy(); im.putalpha(alpha); im = im.crop((n - left, top, n + right, bottom))
    im = im.resize((CW - 4, OUT_H), Image.LANCZOS)
    out = Image.new('RGBA', (CW, OUT_H), (0, 0, 0, 0)); out.alpha_composite(im, (2, 0))
    out.save(f'assets/characters/player/turn/{animal}-walk-{k + 1}.webp', quality=90); print(k + 1, out.size)
