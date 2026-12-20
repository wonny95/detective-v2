"""Nico the penguin's open beaks (user report 2026-12-20: the old ones were the lower half cut out as a box and dropped,
with cut edges, a step in the outline and, on the nervous face, a black bar).

The lower beak is bent down instead: every column under the mouth line moves by its own amount (none at the hinge), the
fur under the beak is squeezed to make room, and the gap is the dark inside of the mouth with a tongue. Worked at 8x and
scaled down. No new picture.

Writes mouths/nico-open.webp, nico-nervous-open.webp, nico-sad-open.webp (the same box as the closed ones; prints them).
Run: python scripts/make-nico-open-beaks.py   (Pillow, numpy)
"""
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets', 'characters') + '/'
K = 8
INSIDE, LINE, TONGUE = (112, 38, 34), (62, 28, 30), (236, 128, 118)

def bend(src, box, line, drop, low, floor, names, tongue, left=None):
    """line: the mouth line (x, y), left to right; the cut runs just above it. drop(t): how far the lower beak falls,
    t 0..1 along the line. low: the beak's lowest y; floor: where the squeezed fur ends"""
    im = Image.open(D + src).convert('RGBA')
    x0, y0, w, h = box
    a = np.asarray(im.crop((x0, y0, x0 + w, y0 + h)).resize((w * K, h * K), Image.BICUBIC)).astype(float)
    H, W = a.shape[:2]
    xs = np.arange(W) / K + x0
    px, py = zip(*line)
    cut = (np.interp(xs, px, py) - y0) * K
    cut = np.convolve(np.pad(cut, 12 * K // 2, 'edge'), np.ones(12 * K // 2) / (12 * K // 2), 'same')[12 * K // 2:-(12 * K // 2)]
    t = np.clip((xs - px[0]) / (px[-1] - px[0]), 0, 1)
    d = np.where((xs > px[0]) & (xs < px[-1]), np.array([drop(v) for v in t]), 0) * K
    lo, fl = (low - y0) * K, (floor - y0) * K
    out = a.copy(); gap = np.zeros((H, W), bool)
    ys = np.arange(H)
    for c in range(W):
        if d[c] <= 0: continue
        top, s = cut[c], d[c]
        b = max(lo, top + 1)
        # new y -> old y: the beak moves whole, the fur from its lowest point to the floor is squeezed
        old = np.interp(ys, [0, top, top + s, b + s, fl, H], [0, top, top, b, fl, H])
        col = a[:, c]
        out[:, c] = np.stack([np.interp(old, ys, col[:, k]) for k in range(4)], 1)
        gap[:, c] = (ys >= top) & (ys < top + s)
    art = Image.fromarray(out.clip(0, 255).astype('uint8'), 'RGBA')
    inside = Image.new('RGBA', art.size, INSIDE + (255,)); dr = ImageDraw.Draw(inside)
    tx, ty, tw, th = [v * K for v in (tongue[0] - x0, tongue[1] - y0, tongue[2], tongue[3])]
    dr.ellipse((tx - tw / 2, ty, tx + tw / 2, ty + th), fill=TONGUE + (255,))
    mask = Image.fromarray((gap * 255).astype('uint8'))
    if left:   # the beak's open tip: cheek, not mouth, outside this edge (from under the upper beak to the lower tip)
        (ax, ay), (bx, by) = left
        pt = lambda x, y: ((x - x0) * K, (y - y0) * K)
        side = Image.new('L', art.size, 0)
        ImageDraw.Draw(side).polygon([pt(ax, ay), pt(bx, by), pt(x0 + w, by), pt(x0 + w, ay)], fill=255)
        cheek = np.asarray(side) == 0
        yy, xx = np.mgrid[0:H, 0:W]
        near = (xx < (ax - x0) * K) & (yy > (ay - y0) * K)
        cheek_hole = cheek & near & (yy < np.maximum(cut + d, 0)[None, :])
        art.paste(Image.new('RGBA', art.size, (252, 252, 253, 255)), (0, 0), Image.fromarray((cheek_hole * 255).astype('uint8')))
        mask = Image.fromarray(((gap & ~cheek_hole) * 255).astype('uint8'))
    art.paste(inside, (0, 0), mask)
    if not left:   # the upper beak's own edge, along the cut
        pts = [(c, cut[c]) for c in range(W) if d[c] > 0]
        ImageDraw.Draw(art).line(pts, fill=LINE + (255,), width=int(1.6 * K))
    art = art.resize((w, h), Image.LANCZOS)
    for n in names: art.save(D + f'mouths/{n}-open.webp', lossless=True, method=6)
    print(names, box)

# plain: both corners hold, the middle of the lower beak falls
bend('nico-higgsfield.png', (170, 168, 68, 64),
     [(175, 193.6), (183, 195.6), (192, 196.6), (204, 196.6), (216, 194.9), (226, 192.6), (234, 191)],
     lambda t: 10.5 * (1 - abs(2 * t - 1) ** 2.4), 212, 231, ['nico'], (204, 201.5, 23, 14))
# nervous (his sad face too): the hinge is on the right, the tip on the left falls most
bend('nico-nervous-higgsfield.png', (133, 168, 82, 64),
     [(137, 205.2), (143, 205.2), (150, 203.6), (162, 202.3), (175, 202), (188, 203.3), (200, 205.8), (207, 206.8)],
     lambda t: 8 * (1 - t ** 2.2), 220, 232, ['nico-nervous', 'nico-sad'], (172, 206.5, 28, 12),
     left=((150.5, 202.2), (144.5, 214.5)))
