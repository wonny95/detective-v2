# Cuts the four turned views (three-quarter front, side, three-quarter back, back) out of a player animal's turnaround sheet,
# at the scale and place of its front picture (380x690, same head top and feet line, shorts centred on the front's shorts),
# for the character picker's turn (user request 2026-12-15). Usage: python -I scripts/cut-player-turnaround.py rabbit
import sys
from PIL import Image, ImageDraw, ImageFilter
import numpy as np
animal = sys.argv[1]
sheet = Image.open(f'assets/characters/player/player-{animal}-turnaround-gemini-original.jpg').convert('RGB')
W, H = sheet.size
mark = sheet.copy(); KEY = (0, 255, 0)
for x in range(0, W, 40):   # flood the white from every point along the edges
    for y in (2, H - 3):
        if mark.getpixel((x, y)) != KEY: ImageDraw.floodfill(mark, (x, y), KEY, thresh=40)
for y in range(0, H, 40):
    for x in (2, W - 3):
        if mark.getpixel((x, y)) != KEY: ImageDraw.floodfill(mark, (x, y), KEY, thresh=40)
arr = np.array(mark); solid = ~(arr == KEY).all(2)
# white pockets shut in between an arm and the body: pure white areas left inside, bigger than a speck
rgb = np.array(sheet).astype(int); white = (rgb > 246).all(2) & solid
from collections import deque
seen = np.zeros_like(white); holes = 0
for y0, x0 in zip(*np.where(white)):
    if seen[y0, x0]: continue
    q = deque([(y0, x0)]); seen[y0, x0] = True; pts = []
    while q:
        y, x = q.popleft(); pts.append((y, x))
        for dy, dx in ((1,0),(-1,0),(0,1),(0,-1)):
            ny, nx = y + dy, x + dx
            if 0 <= ny < H and 0 <= nx < W and white[ny, nx] and not seen[ny, nx]: seen[ny, nx] = True; q.append((ny, nx))
    if len(pts) > 400:
        ys, xs = zip(*pts); solid[list(ys), list(xs)] = False; holes += 1
print('white pockets cleared', holes)
# the four figures, left to right, by the columns they fill
cols = solid.any(0); runs = []; inside = False
for x, v in enumerate(cols):
    if v and not inside: start = x; inside = True
    if not v and inside: runs.append((start, x)); inside = False
runs = [r for r in runs if r[1] - r[0] > 100]
assert len(runs) == 4, runs
rows = np.where(solid.any(1))[0]; top, bottom = rows[0], rows[-1] + 1
front = np.array(Image.open(f'assets/characters/player/player-{animal}.webp'))
fa = front[:, :, 3] > 20; fr = np.where(fa.any(1))[0]; ftop, fbot = fr[0], fr[-1] + 1
navy = lambda im, m: (im[:, :, 2] > 90) & (im[:, :, 0] < 80) & m
fc = np.where(navy(front, fa).any(0))[0]; fmid = (fc[0] + fc[-1] + 1) / 2
scale = (fbot - ftop) / (bottom - top)
for name, (a, b) in zip(['q1', 'side', 'q3', 'back'], runs):
    m = solid.copy(); m[:, :a] = False; m[:, b:] = False
    alpha = Image.fromarray((m * 255).astype('uint8')).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1))
    im = sheet.copy(); im.putalpha(alpha); im = im.crop((a, top, b, bottom))
    im = im.resize((round(im.width * scale), round(im.height * scale)), Image.LANCZOS)
    px = np.array(im); sc = np.where(navy(px, px[:, :, 3] > 20).any(0))[0]; mid = (sc[0] + sc[-1] + 1) / 2
    out = Image.new('RGBA', front.shape[1::-1], (0, 0, 0, 0)); out.alpha_composite(im, (round(fmid - mid), int(ftop)))
    out.save(f'assets/characters/player/turn/{animal}-{name}.webp', quality=90); print(name, im.size, 'x', round(fmid - mid))
