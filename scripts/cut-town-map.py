"""Cut the six shops for the lost-child town map out of the green sheet, and preview them on the base.

python scripts/cut-town-map.py --preview out.jpg          # writes only the preview
python scripts/cut-town-map.py --game                     # writes assets/places/lostchild/townmap.webp and mapobj/*.webp
"""
import argparse, os
import numpy as np
from PIL import Image, ImageFilter

DIR = 'assets/places/lostchild/'
# where each shop stands on the map, % of the map's width and height: left, top, width (the height follows the picture).
# The entrance side (awning) touches the pavement: books and flowers below, toys right, cafe and bank left, post office above
SPOTS = dict(books=(6.6, 50.4, 17.5), toys=(25, 42, 17), cafe=(53, 45.4, 17),
             post=(72.4, 34.2, 16.5), flowers=(70, 1.2, 17), bank=(83, 66.8, 16.4))
ORDER = ['books', 'toys', 'cafe', 'post', 'flowers', 'bank']   # sheet: left to right, top row then bottom row


def cut():
    im = np.asarray(Image.open(DIR + 'townmap-buildings-v2-gemini-original.jpg').convert('RGB')).astype(float)
    r, g, b = im[..., 0], im[..., 1], im[..., 2]
    spill = g - np.maximum(r, b)
    alpha = np.clip((120 - spill) / 90, 0, 1)
    im[..., 1] = np.minimum(g, np.maximum(r, b) + 4)           # take the green tint off the edges
    H, W = alpha.shape
    cols, rows = [0, round(W * .335), round(W * .667), W], [0, round(H * .506), H]   # the green gaps between the shops
    out = {}
    for n, name in enumerate(ORDER):
        cx, cy = cols[n % 3], rows[n // 3]
        cell = alpha[cy:rows[n // 3 + 1], cx:cols[n % 3 + 1]] > .5
        ys, xs = np.where(cell.sum(1) > 3)[0], np.where(cell.sum(0) > 3)[0]
        y0, y1, x0, x1 = cy + ys[0] - 3, cy + ys[-1] + 4, cx + xs[0] - 3, cx + xs[-1] + 4
        a = alpha
        rgba = np.dstack([im, a * 255]).clip(0, 255).astype('uint8')[y0:y1, x0:x1]
        pic = Image.fromarray(rgba)
        pa = pic.getchannel('A').filter(ImageFilter.MinFilter(3))   # one pixel in: no green rim
        pic.putalpha(pa)
        out[name] = pic
    return out


def place(pics, size):
    W, H = size
    return {k: (x * W / 100, y * H / 100, w * W / 100, w * W / 100 * pics[k].height / pics[k].width) for k, (x, y, w) in SPOTS.items()}


ap = argparse.ArgumentParser(); ap.add_argument('--preview'); ap.add_argument('--game', action='store_true')
a = ap.parse_args()
base = Image.open(DIR + 'townmap-base-gemini-original.jpg').convert('RGB')
pics = cut(); spots = place(pics, base.size)
for k, v in spots.items():
    print(k, pics[k].size, 'x %.1f y %.1f w %.1f h %.1f (%%)' % (v[0] * 100 / base.width, v[1] * 100 / base.height, v[2] * 100 / base.width, v[3] * 100 / base.height))
if a.preview:
    m = base.convert('RGBA')
    for k, (x, y, w, h) in spots.items():
        p = pics[k].resize((round(w), round(h)), Image.LANCZOS)
        sh = Image.new('RGBA', m.size, (0, 0, 0, 0)); sh.paste((70, 90, 120, 90), (round(x) + 10, round(y) + 12), p.getchannel('A'))
        m = Image.alpha_composite(m, sh.filter(ImageFilter.GaussianBlur(7)))
        m.alpha_composite(p, (round(x), round(y)))
    m.convert('RGB').save(a.preview, quality=92)
if a.game:
    os.makedirs(DIR + 'mapobj', exist_ok=True)
    base.resize((1752, 1314), Image.LANCZOS).save(DIR + 'townmap.webp', quality=86)
    for k, p in pics.items():
        p.save(DIR + f'mapobj/{k}.webp', quality=88)
