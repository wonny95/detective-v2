"""Talking mouths for the flowerbed case (user request 2026-11-23): Ollie (otter), Gus (raccoon, also his sorry face) and
Pablo (panda). Sheet: mouths/flowerbed-sheet-higgsfield-original.png (Nano Banana 2.1 16:9 1K, job
7ef8bc68-a4af-4916-a4ba-7d17b4aa7f5f, the Ollie/Gus and Pablo pictures as reference, flat green): three columns
otter / raccoon / panda, top row closed, bottom row open, each on a round patch of that fur.

closed = the picture as drawn (a crop of the sprite). open = the drawn mouth painted over with the fur around it
(cover()) and the sheet's open mouth on top (Gus's sorry face takes the otter's worried open
mouth, which fits a sad face). As scripts/make-dalton-terry-mouths.py. Writes mouths/<name>-closed|open.webp
and prints the MOUTHS boxes.
Run: python -I scripts/cut-gus-moods.py ; python -I scripts/make-flowerbed-mouths.py   (Pillow only)"""
from PIL import Image, ImageChops, ImageDraw, ImageFilter
import statistics, math
D = 'assets/characters/'; M = D + 'mouths/'
sheet = Image.open(M + 'flowerbed-sheet-higgsfield-original.png').convert('RGB')
COL = {'otter': 268, 'raccoon': 672, 'panda': 1075}; ROW = {'closed': 200, 'open': 555}; R = 150
def mouth_art(kind, state):
    """the mouth alone (fur keyed out) from one sheet cell, cropped to it"""
    cx, cy = COL[kind], ROW[state]
    cell = sheet.crop((cx - R, cy - R, cx + R, cy + R)); px = cell.load()
    ring = [px[round(R + .75 * R * math.cos(a)), round(R + .75 * R * math.sin(a))] for a in [i * math.pi / 18 for i in range(18, 36)]]  # upper half
    fur = tuple(statistics.median(c[i] for c in ring) for i in range(3))
    a = Image.new('L', cell.size); ap = a.load()
    for y in range(cell.height):
        for x in range(cell.width):
            if (x - R) ** 2 + (y - R) ** 2 > (R - 14) ** 2: continue
            d = sum(abs(px[x, y][i] - fur[i]) for i in range(3))
            ap[x, y] = int(max(0, min(255, (d - 70) * 3)))
    out = cell.convert('RGBA'); out.putalpha(a)
    return out.crop(a.point(lambda v: 255 if v > 200 else 0).filter(ImageFilter.MinFilter(5)).getbbox())
def cover(sprite, area, keep=None):
    """paint the drawn mouth over with the fur around it: every mark darker than the fur inside the area (a polygon round
    the whole mouth, its ends too), a few px wider, filled with the fur next to it. keep: a box left as drawn (the line
    from the nose down to the open mouth). (Was one ellipse: the ends of the closed mouth stood out of it as dots and
    strokes beside the open one, user report 2026-12-20.)"""
    m = Image.new('L', sprite.size); d = ImageDraw.Draw(m); d.polygon(area, fill=255)
    if keep: d.rectangle(keep, fill=0)
    g = sprite.convert('L'); box = m.getbbox(); x0, y0, x1, y1 = box; gp, mp = g.load(), m.load()
    fur = statistics.median(gp[x, y] for x in range(x0, x1) for y in range(y0, y1) if mp[x, y])
    marks = Image.new('L', sprite.size); kp = marks.load()
    for x in range(x0, x1):
        for y in range(y0, y1):
            if mp[x, y] and gp[x, y] < fur - 7: kp[x, y] = 255
    wide = ImageChops.multiply(marks.filter(ImageFilter.MaxFilter(5)), m); wp = wide.load(); px = sprite.load()
    fill = sprite.copy(); fp = fill.load(); R2 = 14
    for x in range(x0, x1):
        for y in range(y0, y1):
            if not wp[x, y]: continue
            near = [(1 / (1 + (a * a + b * b)), px[x + a, y + b]) for a in range(-R2, R2 + 1, 2) for b in range(-R2, R2 + 1, 2)
                    if not wp[x + a, y + b] and gp[x + a, y + b] >= fur - 7 and px[x + a, y + b][3] > 250]
            t = sum(w for w, _ in near)
            fp[x, y] = tuple(round(sum(w * c[k] for w, c in near) / t) for k in range(3)) + (255,)
    sprite.paste(fill, (0, 0), wide)
box = lambda a, b, c, d: [(a, b), (c, b), (c, d), (a, d)]
# name: (sprite file, open mouth kind, area round the drawn mouth (sprite px), open mouth centre x, top y, width, line kept)
P = {'ollie': ('ollie-higgsfield', 'otter', box(286, 217, 362, 247), 324, 222, 58, (321, 210, 329, 222)),
     'gus': ('gus-higgsfield', 'raccoon', [(166, 267), (174, 264), (181, 260), (191, 259), (200, 256), (211, 249), (256, 249), (256, 287), (166, 287)], 206, 256, 58, None),
     'gus-sorry': ('gus-sorry', 'otter', box(158, 256, 256, 291), 206, 262, 56, None),
     'pablo': ('pablo-higgsfield', 'panda', box(152, 216, 247, 245), 200, 218, 66, (197, 200, 206, 223)),
     # Ollie facing the player (scripts/cut-ollie-front.py, 2026-12-15): the drawn Y mouth under the nose, its stem kept
     'ollie-front': ('ollie-front', 'otter', box(284, 210, 348, 238), 315, 211, 56, (311, 200, 319, 211))}
for name, (src, kind, area, cx, top, ow, keep) in P.items():
    xs, ys = [p[0] for p in area], [p[1] for p in area]; cbox = (min(xs), min(ys), max(xs), max(ys))
    spr = Image.open(D + f'{src}.png').convert('RGBA')
    op = mouth_art(kind, 'open'); op = op.resize((ow, round(op.height * ow / op.width)), Image.LANCZOS)
    x0 = min(cbox[0], cx - ow // 2) - 4; y0 = min(cbox[1], top) - 4
    x1 = max(cbox[2], cx + ow // 2) + 4; y1 = max(cbox[3], top + op.height) + 4
    closed = spr.crop((x0, y0, x1, y1))
    o = spr.copy(); cover(o, area, keep); o.alpha_composite(op, (cx - ow // 2, top)); opened = o.crop((x0, y0, x1, y1))
    for st, im in (('closed', closed), ('open', opened)):
        im.save(M + f'{name}-{st}.webp', quality=92, method=6)
    w, h = x1 - x0, y1 - y0
    print(f"  '{name.replace('-', ':', 1)}':{{closed:[{x0},{y0},{w},{h}], open:[{x0},{y0},{w},{h}]}},")
