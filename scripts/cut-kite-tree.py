"""Kite case: the middle tree's leaves parting (user request 2026-12-01: the trees as the flower bed, one picture with
the leaves as they are and one with them parted, instead of the drawn leaf clumps swept away).

tree-mid-v3-higgsfield-original.png (Nano Banana, 1K 16:9, job 731ee102): two panels from a crop of the park band
(BOX, the crop twice side by side as the reference): left the tree as it is, right the same with the leaves in the
middle of the crown bent aside like a curtain, a rounded opening about the kite's size. (Tries before: job 46c1f9f4
tore the leaves open; job 6be98cd2, v2, only a narrow gap; user: more natural, and the kite must show more.)
The left panel is fitted onto the park (scale and shift found by matching), and the right one goes through the same fit.
Made, all at park-hi.webp's scale (1536 wide), each covering BOX:
- tree-mid-parted.webp: the right panel where it differs from the left (soft edge), drawn over the park while parted
- tree-mid-front.webp: the park's own leaves over the kite's body (FRONT, cut along the clump's lower outline), drawn
  over the kite so only its tails show under the crown
- tree-mid-front-parted.webp: the same over the parted tree, with the gap between the leaves left open
Run from the project folder: python -I scripts/cut-kite-tree.py"""
import sys
from PIL import Image, ImageChops, ImageFilter, ImageStat
D = 'assets/places/kite/'
# (python -I scripts/cut-kite-tree.py <sheet> <out folder>: a try, written elsewhere to look at first)
SHEET = sys.argv[1] if len(sys.argv) > 1 else D + 'tree-mid-v3-higgsfield-original.png'
OUT = sys.argv[2] if len(sys.argv) > 2 else D
BOX = (420, 80, 800, 507)            # band px, as the reference was cut
FRONT = (532, 192, 692, 352)         # band px: round the kite's body; its bottom follows the clump's outline
hi = Image.open(D + 'park-hi.webp').convert('RGB')
k = hi.width / 1376
bw, bh = round((BOX[2] - BOX[0]) * k), round((BOX[3] - BOX[1]) * k)
crop = hi.crop(tuple(round(v * k) for v in BOX))
sheet = Image.open(SHEET).convert('RGB')
pw = sheet.width // 2
L, R = sheet.crop((0, 0, pw, sheet.height)), sheet.crop((pw, 0, sheet.width, sheet.height))

# the fit: the panel scaled to s * the box and shifted (dx, dy), the one closest to the park
def place(panel, s, dx, dy):
    w, h = round(bw * s), round(bh * s)
    out = Image.new('RGB', (bw, bh)); out.paste(panel.resize((w, h), Image.LANCZOS), (round((bw - w) / 2 + dx), round((bh - h) / 2 + dy)))
    return out
def err(img):
    a, b = img.convert('L').resize((bw // 4, bh // 4)), crop.convert('L').resize((bw // 4, bh // 4))
    return sum(ImageStat.Stat(ImageChops.difference(a, b)).mean)
best = min(((err(place(L, s / 100, dx, dy)), s / 100, dx, dy) for s in range(96, 106) for dx in range(-12, 13, 3) for dy in range(-12, 13, 3)))
for s in (best[1] - .005, best[1], best[1] + .005):
    for dx in range(best[2] - 2, best[2] + 3):
        for dy in range(best[3] - 2, best[3] + 3):
            e = err(place(L, s, dx, dy))
            if e < best[0]: best = (e, s, dx, dy)
_, s, dx, dy = best
Lf, Rf = place(L, s, dx, dy), place(R, s, dx, dy)
print('fit', round(s, 3), dx, dy, 'err', round(best[0], 2))

# what changed between the panels: the parted leaves and the gap
diff = ImageChops.difference(Lf, Rf).convert('L').point(lambda v: 255 if v > 40 else 0).filter(ImageFilter.MedianFilter(7))
changed = diff.filter(ImageFilter.MaxFilter(15)).filter(ImageFilter.GaussianBlur(6))
parted = Rf.copy(); parted.putalpha(changed)
parted.save(OUT + 'tree-mid-parted.webp', quality=90)
# the parted tree as it is seen: the park with the parted leaves over it
seen = crop.copy(); seen.paste(Rf, (0, 0), changed)

# the gap: in the changed part, where the right panel is darker than the left (the shade between the leaves)
dark = ImageChops.subtract(Lf.convert('L'), Rf.convert('L')).point(lambda v: 255 if v > 22 else 0)
gap = ImageChops.multiply(dark, diff.filter(ImageFilter.MaxFilter(5))).filter(ImageFilter.MedianFilter(5)).filter(ImageFilter.MaxFilter(5))
# the pale sketched leaves inside the opening are not darker: closed over, and every hole inside the opening filled
# (else the leaves over the kite came back as green blots across it)
gap = gap.filter(ImageFilter.MaxFilter(21)).filter(ImageFilter.MinFilter(21))
from PIL import ImageDraw
outside = gap.copy(); ImageDraw.floodfill(outside, (0, 0), 128)
gap = outside.point(lambda v: 0 if v == 128 else 255)

# the front: FRONT, its bottom cut along the clump's lower ink outline (per column the darkest row near the bottom)
fx0, fy0, fx1, fy1 = (round((v - o) * k) for v, o in zip(FRONT, (BOX[0], BOX[1], BOX[0], BOX[1])))
g = crop.convert('L'); px = g.load()
front = Image.new('L', (bw, bh), 0); fp = front.load()
look = round(30 * k)
for x in range(fx0, fx1):
    ys = range(fy1 - look, fy1 + round(14 * k))
    cut = min(ys, key=lambda y: px[x, y])
    for y in range(fy0, cut + 2): fp[x, y] = 255
# its top and sides fade a little into the leaves (the same picture under it, so only the kite behind shows the edge)
side = Image.new('L', (bw, bh), 0); side.paste(255, (fx0 + 6, fy0 + 6, fx1 - 6, bh))
front = ImageChops.multiply(front, side.filter(ImageFilter.GaussianBlur(4)))
f = crop.copy(); f.putalpha(front); f.save(OUT + 'tree-mid-front.webp', quality=90)
fpart = seen.copy(); fpart.putalpha(ImageChops.subtract(front, gap.filter(ImageFilter.GaussianBlur(1.5))))
fpart.save(OUT + 'tree-mid-front-parted.webp', quality=90)
print('box', bw, bh, 'gap px', sum(1 for v in gap.get_flattened_data() if v))
