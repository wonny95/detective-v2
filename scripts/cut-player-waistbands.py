"""Take away the back of each bottom's waistband (user request 2026-12-18: 하의들도 입었을 때 허리 뒷부분은 안
보이게): the pictures show the waist as an open ring, its back rim above the front band. Per column the darkest line
just under the top is the front band's top; a curve fitted through the middle 70% of them is the cut, the line itself
kept. Rewrites assets/characters/player/outfit/bottom-*.webp in place (run once on the pictures as cut by
scripts/cut-player-bottoms.py).  python scripts/cut-player-waistbands.py
"""
import numpy as np
from PIL import Image

D = 'assets/characters/player/outfit/'
for n in ['bottom-plaid', 'bottom-jeans', 'bottom-grey', 'bottom-skirt']:
    img = Image.open(D + n + '.webp').convert('RGBA'); im = np.array(img).astype(float); H, W, _ = im.shape
    a = im[..., 3]; L = im[..., 0] * .299 + im[..., 1] * .587 + im[..., 2] * .114
    xs, ys = [], []
    for x in range(W):
        col = np.where(a[:, x] > 128)[0]
        if not len(col): continue
        seg = L[col[0] + 3: col[0] + 22, x]
        if len(seg) < 5: continue
        xs.append(x); ys.append(col[0] + 3 + int(np.argmin(seg)))
    xs, ys = np.array(xs), np.array(ys); mid = (xs > W * .15) & (xs < W * .85)
    c = np.polyfit(xs[mid], ys[mid], 2)
    for _ in range(3):
        keep = mid & (abs(ys - np.polyval(c, xs)) < 3); c = np.polyfit(xs[keep], ys[keep], 2)
    out = np.array(img)
    for x in range(W):
        cut = np.polyval(c, x) - 1.5          # the band's top line stays
        for y in range(0, min(H, int(cut) + 2)):
            f = max(0.0, min(1.0, y + 1 - cut))  # one soft pixel at the edge
            out[y, x, 3] = int(out[y, x, 3] * f)
    Image.fromarray(out).save(D + n + '.webp', 'WEBP', quality=92, alpha_quality=100, method=6)
    print(n, 'cut at middle', round(float(np.polyval(c, W / 2)), 1), 'px of', H)
