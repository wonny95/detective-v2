"""Kite case: the tree and flower-bed pieces for the redrawn wide park (park-v6.webp, scripts/cut-kite-park-v6.py;
park px = band px, so nothing is scaled). Same way as cut-kite-tree.py / the bed part of cut-kite-places.py:
- tree6-higgsfield-original.png (Nano Banana 2 1K 2:3, job 2a982403, user OK 2026-12-04): 3 rows (left, mid, right
  tree; the BOX crops, as TREE_PICS) x 2 columns (as it is, leaves parted). Each row's left panel is fitted onto the
  park; makes tree6-<t>-parted / -front / -front-parted.webp.
- bed6-higgsfield-original.png (1K 1:1, job 2806b4b5, user OK): top the bed full of flowers, bottom parted. The top
  is fitted onto the park's empty bed (BED_BOX = BED_PIC); its flowers are pasted into the band (written as park-v6-bed.webp,
  the band the game draws), bed6-parted / -front / -board.webp as before.
Run from the project folder: python -I scripts/cut-kite-v6-pieces.py"""
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageStat
D = 'assets/places/kite/'
band = Image.open(D + 'park-v6.webp').convert('RGB')

def fit(panel, crop, sx_range, sy_range, d=16, step=4):
    bw, bh = crop.size
    def place(sx, sy, dx, dy):
        w, h = round(bw * sx), round(bh * sy)
        out = crop.copy(); out.paste(panel.resize((w, h), Image.LANCZOS), (round((bw - w) / 2 + dx), round((bh - h) / 2 + dy)))
        return out
    def err(img):
        a, b = img.convert('L').resize((bw // 4, bh // 4)), crop.convert('L').resize((bw // 4, bh // 4))
        return sum(ImageStat.Stat(ImageChops.difference(a, b)).mean)
    best = min((err(place(sx, sy, dx, dy)), sx, sy, dx, dy) for sx in sx_range for sy in sy_range
               for dx in range(-d, d + 1, step) for dy in range(-d, d + 1, step))
    for sx in (best[1] - .01, best[1], best[1] + .01):
        for sy in (best[2] - .01, best[2], best[2] + .01):
            for dx in range(best[3] - 3, best[3] + 4):
                for dy in range(best[4] - 3, best[4] + 4):
                    e = err(place(sx, sy, dx, dy))
                    if e < best[0]: best = (e, sx, sy, dx, dy)
    print(' fit', [round(v, 3) for v in best])
    return lambda p: _place(p, crop.size, best)

def _place(panel, size, best):
    bw, bh = size; _, sx, sy, dx, dy = best
    w, h = round(bw * sx), round(bh * sy)
    out = Image.new('RGB', size); out.paste(panel.resize((w, h), Image.LANCZOS), (round((bw - w) / 2 + dx), round((bh - h) / 2 + dy)))
    return out

# ---- trees (BOX, FRONT as TREE_PICS / its cover, band px) ----
TREES = {'left': ((35, 40, 435, 440), (135, 195, 275, 335)),
         'mid': ((1220, 190, 1620, 590), (1350, 285, 1490, 425)),
         'right': ((2352, 30, 2752, 430), (2507, 160, 2647, 300))}
sheet = Image.open(D + 'tree6-higgsfield-original.png').convert('RGB')
pw, ph = sheet.width // 2, sheet.height // 3
for row, (name, (BOX, FRONT)) in enumerate(TREES.items()):
    print(name)
    crop = band.crop(BOX); bw, bh = crop.size
    L = sheet.crop((0, row * ph, pw, (row + 1) * ph)); R = sheet.crop((pw, row * ph, 2 * pw, (row + 1) * ph))
    sc = [v / 100 for v in range(96, 108, 2)]
    put = fit(L, crop, sc, sc, 12, 3)
    Lf, Rf = put(L), put(R)
    diff = ImageChops.difference(Lf, Rf).convert('L').point(lambda v: 255 if v > 40 else 0).filter(ImageFilter.MedianFilter(7))
    changed = diff.filter(ImageFilter.MaxFilter(15)).filter(ImageFilter.GaussianBlur(6))
    parted = Rf.copy(); parted.putalpha(changed); parted.save(D + f'tree6-{name}-parted.webp', quality=90)
    seen = crop.copy(); seen.paste(Rf, (0, 0), changed)
    dark = ImageChops.subtract(Lf.convert('L'), Rf.convert('L')).point(lambda v: 255 if v > 22 else 0)
    gap = ImageChops.multiply(dark, diff.filter(ImageFilter.MaxFilter(5))).filter(ImageFilter.MedianFilter(5)).filter(ImageFilter.MaxFilter(5))
    gap = gap.filter(ImageFilter.MaxFilter(21)).filter(ImageFilter.MinFilter(21))
    outside = gap.copy(); ImageDraw.floodfill(outside, (0, 0), 128)
    gap = outside.point(lambda v: 0 if v == 128 else 255)
    fx0, fy0, fx1, fy1 = FRONT[0] - BOX[0], FRONT[1] - BOX[1], FRONT[2] - BOX[0], FRONT[3] - BOX[1]
    g = crop.convert('L'); px = g.load()
    front = Image.new('L', (bw, bh), 0); fp = front.load()
    for x in range(fx0, fx1):
        edge = min(range(fy1 - 30, min(bh, fy1 + 14)), key=lambda y: px[x, y])
        for y in range(fy0, edge + 2): fp[x, y] = 255
    side = Image.new('L', (bw, bh), 0); side.paste(255, (fx0 + 6, fy0 + 6, fx1 - 6, bh))
    front = ImageChops.multiply(front, side.filter(ImageFilter.GaussianBlur(4)))
    f = crop.copy(); f.putalpha(front); f.save(D + f'tree6-{name}-front.webp', quality=90)
    fpart = seen.copy(); fpart.putalpha(ImageChops.subtract(front, gap.filter(ImageFilter.GaussianBlur(1.5))))
    fpart.save(D + f'tree6-{name}-front-parted.webp', quality=90)
    print(' gap px', sum(1 for v in gap.get_flattened_data() if v))

# ---- flower bed ----
BED_BOX = (1150, 740, 1640, 960)
BED_IN, FRONT, BOARD = (15, 40, 475, 205), (110, 40, 370, 210), 160
print('bed')
empty = band.crop(BED_BOX); bw, bh = empty.size
sh = Image.open(D + 'bed6-higgsfield-original.png').convert('RGB')
top, bot = sh.crop((0, 0, sh.width, sh.height // 2)), sh.crop((0, sh.height // 2, sh.width, sh.height))
put = fit(top, empty, [v / 100 for v in range(94, 110, 3)], [v / 100 for v in range(94, 116, 3)], 16, 4)
topf, botf = put(top), put(bot)
def soft(box, blur):
    m = Image.new('L', (bw, bh), 0); ImageDraw.Draw(m).rectangle(box, fill=255); return m.filter(ImageFilter.GaussianBlur(blur))
def flowers(panel):
    d = ImageChops.difference(panel, empty).convert('L').point(lambda v: 255 if v > 22 else 0)
    d = d.filter(ImageFilter.MedianFilter(5)).filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.MinFilter(9)).filter(ImageFilter.GaussianBlur(1.5))
    return ImageChops.multiply(d, soft((BED_IN[0], 44, BED_IN[2], bh), 2))
planter = soft((BED_IN[0], 125, BED_IN[2], BED_IN[3]), 4)
top_mask = ImageChops.lighter(flowers(topf), planter)
bot_mask = ImageChops.lighter(flowers(botf), planter)
full = band.copy(); full.paste(topf, BED_BOX[:2], top_mask); full.save(D + 'park-v6-bed.webp', quality=90)
withf = full.crop(BED_BOX)
parted = withf.copy(); parted.paste(botf, (0, 0), bot_mask)
out = parted.convert('RGBA'); out.putalpha(ImageChops.lighter(top_mask, bot_mask)); out.save(D + 'bed6-parted.webp', quality=92)
front = withf.convert('RGBA'); front.putalpha(ImageChops.multiply(top_mask, soft((FRONT[0], 0, FRONT[2], bh), 8))); front.save(D + 'bed6-front.webp', quality=92)
board = parted.convert('RGBA'); board.putalpha(soft((BED_IN[0], BOARD, BED_IN[2], bh), 1)); board.save(D + 'bed6-board.webp', quality=92)
print('done')
