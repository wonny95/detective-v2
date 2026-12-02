"""Kite case: the trees' leaves parting (user request 2026-12-01: the trees as the flower bed, one picture with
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
The left and right trees the same (user request 2026-12-01, after the middle one): tree-lr-higgsfield-original.png
(Nano Banana, 1K 1:1, job e4d4a628), one 2x2 sheet: top the left tree (BOX (0,80,427,507)) as it is and parted, bottom
the right one (BOX (936,80,1363,507), with the lamp post) the same. Made: tree-left-* and tree-right-*, as the middle one.
(A try before, tree-left/right-higgsfield-original.png, asked for one flat green inside the gap and drew a hole; unused.)
Run from the project folder: python -I scripts/cut-kite-tree.py [mid|left|right ...]"""
import sys
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageStat
D = 'assets/places/kite/'
# per tree: its sheet, the panels in it (as it is, parted: boxes as fractions of the sheet), BOX (band px, as the
# reference was cut) and FRONT (band px: round the kite's body; its bottom follows the clump's outline). BOX and FRONT
# are TREE_PICS in index.html. GAP (left and right): the opening, an oval a little inside it (band px), as it was seen
# in the sheet: their openings' inner shade is much like the leaves round it, so the change between the panels misses
# its middle (the leaves over the kite stayed, a green blot across it).
TREES = {
    'mid': ('tree-mid-v3-higgsfield-original.png', (0, 0, .5, 1), (.5, 0, 1, 1), (420, 80, 800, 507), (532, 192, 692, 352)),
    'left': ('tree-lr-higgsfield-original.png', (0, 0, .5, .5), (.5, 0, 1, .5), (0, 80, 427, 507), (142, 134, 302, 294), (156, 168, 284, 316)),
    'right': ('tree-lr-higgsfield-original.png', (0, .5, .5, 1), (.5, .5, 1, 1), (936, 80, 1363, 507), (1079, 154, 1239, 314), (1092, 186, 1222, 318)),
}
hi = Image.open(D + 'park-hi.webp').convert('RGB')
k = hi.width / 1376

def cut(name, sheet_name, lbox, rbox, BOX, FRONT, GAP=None, OUT=D):
  bw, bh = round((BOX[2] - BOX[0]) * k), round((BOX[3] - BOX[1]) * k)
  x0, y0 = round(BOX[0] * k), round(BOX[1] * k)
  crop = hi.crop((x0, y0, x0 + bw, y0 + bh))
  sheet = Image.open(D + sheet_name).convert('RGB')
  frac = lambda b: tuple(round(v * (sheet.width if i % 2 == 0 else sheet.height)) for i, v in enumerate(b))
  L, R = sheet.crop(frac(lbox)), sheet.crop(frac(rbox))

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
  print(name, 'fit', round(s, 3), dx, dy, 'err', round(best[0], 2))

  # what changed between the panels: the parted leaves and the gap
  diff = ImageChops.difference(Lf, Rf).convert('L').point(lambda v: 255 if v > 40 else 0).filter(ImageFilter.MedianFilter(7))
  changed = diff.filter(ImageFilter.MaxFilter(15)).filter(ImageFilter.GaussianBlur(6))
  oval = Image.new('L', (bw, bh), 0)
  if GAP:
      ImageDraw.Draw(oval).ellipse(tuple(round((v - o) * k) for v, o in zip(GAP, (BOX[0], BOX[1], BOX[0], BOX[1]))), fill=255)
      changed = ImageChops.lighter(changed, oval.filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(6)))
  parted = Rf.copy(); parted.putalpha(changed)
  parted.save(OUT + f'tree-{name}-parted.webp', quality=90)
  # the parted tree as it is seen: the park with the parted leaves over it
  seen = crop.copy(); seen.paste(Rf, (0, 0), changed)

  # the gap: in the changed part, where the right panel is darker than the left (the shade between the leaves)
  dark = ImageChops.subtract(Lf.convert('L'), Rf.convert('L')).point(lambda v: 255 if v > 22 else 0)
  gap = ImageChops.multiply(dark, diff.filter(ImageFilter.MaxFilter(5))).filter(ImageFilter.MedianFilter(5)).filter(ImageFilter.MaxFilter(5))
  # the pale sketched leaves inside the opening are not darker: closed over, and every hole inside the opening filled
  # (else the leaves over the kite came back as green blots across it)
  gap = gap.filter(ImageFilter.MaxFilter(21)).filter(ImageFilter.MinFilter(21))
  outside = gap.copy(); ImageDraw.floodfill(outside, (0, 0), 128)
  gap = ImageChops.lighter(outside.point(lambda v: 0 if v == 128 else 255), oval)

  # the front: FRONT, its bottom cut along the clump's lower ink outline (per column the darkest row near the bottom)
  fx0, fy0, fx1, fy1 = (round((v - o) * k) for v, o in zip(FRONT, (BOX[0], BOX[1], BOX[0], BOX[1])))
  g = crop.convert('L'); px = g.load()
  front = Image.new('L', (bw, bh), 0); fp = front.load()
  look = round(30 * k)
  for x in range(fx0, fx1):
      ys = range(fy1 - look, fy1 + round(14 * k))
      edge = min(ys, key=lambda y: px[x, y])
      for y in range(fy0, edge + 2): fp[x, y] = 255
  # its top and sides fade a little into the leaves (the same picture under it, so only the kite behind shows the edge)
  side = Image.new('L', (bw, bh), 0); side.paste(255, (fx0 + 6, fy0 + 6, fx1 - 6, bh))
  front = ImageChops.multiply(front, side.filter(ImageFilter.GaussianBlur(4)))
  f = crop.copy(); f.putalpha(front); f.save(OUT + f'tree-{name}-front.webp', quality=90)
  fpart = seen.copy(); fpart.putalpha(ImageChops.subtract(front, gap.filter(ImageFilter.GaussianBlur(1.5))))
  fpart.save(OUT + f'tree-{name}-front-parted.webp', quality=90)
  print('box', bw, bh, 'gap px', sum(1 for v in gap.get_flattened_data() if v))

for name in sys.argv[1:] or TREES:
  cut(name, *TREES[name])
