"""Cut the lost kitten poster's four dressed kittens (assets/poster/poster-furs-v2-gemini-original.jpg, on blue)
into assets/poster/fur-0..3.webp, each scaled and placed so its ears span and top match the first undressed kitten's
(ears 33..375, top 4 in a 467-wide picture), so the hats and scarves keep their places (POSTER_HAT, POSTER_SCARF).
python scripts/cut-poster-furs.py [--preview OUT.png]"""
import sys
import numpy as np
from PIL import Image

SRC = 'assets/poster/poster-furs-v2-gemini-original.jpg'
W, EARS, TOP = 467, (33, 375), 4

def cut():
    a = np.asarray(Image.open(SRC).convert('RGB')).astype(int)
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    fg = ~((b > 150) & (r < 90) & (g < 90))
    cols = np.where(fg.sum(0) > 5)[0]
    groups, start, prev = [], cols[0], cols[0]
    for c in cols[1:]:
        if c - prev > 20: groups.append((start, prev)); start = c
        prev = c
    groups.append((start, prev))
    out = []
    for x0, x1 in groups:
        m = fg[:, x0:x1 + 1]; ys = np.where(m.any(1))[0]; y0, y1 = ys[0], ys[-1]
        alpha = (m[y0:y1 + 1] * 255).astype('uint8')
        k = Image.fromarray(np.dstack([a[y0:y1 + 1, x0:x1 + 1].astype('uint8'), alpha]), 'RGBA')
        xs = np.where(alpha[:60].max(0) > 100)[0]
        s = (EARS[1] - EARS[0]) / (xs[-1] - xs[0])
        k = k.resize((round(k.width * s), round(k.height * s)), Image.LANCZOS)
        dx = round((EARS[0] + EARS[1]) / 2 - (xs[0] + xs[-1]) / 2 * s)
        out.append((k, dx))
    H = TOP + max(k.height for k, _ in out) + 4
    pics = []
    for k, dx in out:
        c = Image.new('RGBA', (W, H)); c.alpha_composite(k, (dx, TOP)); pics.append(c)
    return pics

if __name__ == '__main__':
    pics = cut()
    print('size', pics[0].size)
    if '--preview' in sys.argv:
        hat = Image.open('assets/poster/hat-0.webp').convert('RGBA'); sc = Image.open('assets/poster/scarf-0.webp').convert('RGBA')
        sheet = Image.new('RGBA', (len(pics) * 500, pics[0].height + 60), (246, 240, 228, 255))
        for i, p in enumerate(pics):
            c = p.copy()
            sw, sh = round(sc.width * .85), round(sc.height * .85); c.alpha_composite(sc.resize((sw, sh)), (round(204 - sw / 2), 292))
            hw, hh = round(hat.width * .78), round(hat.height * .78); c.alpha_composite(hat.resize((hw, hh)), (round(208 - hw / 2), 175 - hh))
            sheet.alpha_composite(c, (i * 500 + 16, 30))
        sheet.convert('RGB').save(sys.argv[sys.argv.index('--preview') + 1])
    else:
        for i, p in enumerate(pics): p.save(f'assets/poster/fur-{i}.webp', quality=90)
