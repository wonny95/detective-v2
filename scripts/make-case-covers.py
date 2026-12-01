"""Case card covers made from the game's own pictures (no Higgsfield; user request 2026-11-19):
- assets/places/kite/kite-cover.jpg: the kite case's park as it is now (park.webp) with its kites where the case hides
  them (KITE_SLOTS in index.html: three in the trees under their leaves, one behind the bed's flowers, one under the
  ball, one on the path)
- assets/places/montage/cover.jpg: the robbery case's wanted poster with the bear's face kept secret (user sketch: the
  bear's outline hatched over, a question mark on the face), so the card does not give the answer away. The bear's
  outline is the montage's blank bear (assets/montage/src/base2-higgsfield-original.png).
Run from the project folder: python -I scripts/make-case-covers.py"""
import math
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

# ---------- the kite case ----------
# the redrawn park (2026-12-01, 1376x1056 band, scripts/cut-kite-places.py): the drawn leaf clumps over the tree kites
# (leafclump-*, KITE_CLUMPS / coverBox in index.html), the bed's kite stands behind its flowers (bed-front), and the
# crumpled kites of the park (kite-messy-<n>, scripts/cut-kites-v4.py), as the game draws them
K = 'assets/places/kite/'
park = Image.open(K + 'park.webp').convert('RGBA')
KITE_K = 110 / 238
KITE_MESSY = {1: (231, 561), 2: (186, 561), 3: (211, 363), 4: (272, 559), 5: (238, 558), 6: (201, 524)}
KITE_CLUMPS = {'leafclump-1': (422, 262), 'leafclump-2': (267, 289), 'leafclump-3': (304, 337), 'leafclump-4': (227, 411)}

def put(img, src, x, y, w, h):
    img.alpha_composite(Image.open(src).convert('RGBA').resize((round(w), round(h)), Image.LANCZOS), (round(x), round(y)))

def kite(img, n, x, y, r, s=1):
    """kite n, its top middle at (x, y), turned r degrees (clockwise) round (x, y + 20), as the game draws it"""
    w, h = KITE_MESSY[n]; k = KITE_K * s
    # a margin round the picture, so a kite hanging past its edge before it is turned (the big one on the path) is not
    # cut off there
    P = 800
    layer = Image.new('RGBA', (img.width + 2 * P, img.height + 2 * P), (0, 0, 0, 0))
    put(layer, f'{K}kite-messy-{n}.webp', P + x - w * k / 2, P + y, w * k, h * k)
    layer = layer.rotate(-r, center=(P + x, P + y + 20), resample=Image.BICUBIC)
    img.alpha_composite(layer.crop((P, P, P + img.width, P + img.height)))

for n, x, y, r, s in ((4, 200, 190, -8, 1), (2, 610, 238, 6, 1), (1, 640, 684, -68, .6), (5, 1150, 220, -6, 1), (6, 780, 860, -80, 1.5), (3, 700, 1050, 84, 1.8)):
    kite(park, n, x, y, r, s)
# a clump is drawn in its own shape, about 1.3 times the area of its box and on the same middle (coverBox)
for img, x, y, w, h in (('leafclump-2', 102, 168, 136, 137), ('leafclump-3', 162, 178, 136, 133),
                        ('leafclump-3', 1052, 198, 136, 137), ('leafclump-4', 1112, 208, 136, 133)):
    pw, ph = KITE_CLUMPS[img]; sc = (w * h * 1.3 / (pw * ph)) ** .5
    put(park, f'{K}{img}.webp', x + w / 2 - pw * sc / 2, y + h / 2 - ph * sc / 2, pw * sc, ph * sc)
put(park, K + 'bed-front.webp', 400, 640, 600, 168)
# the middle tree's kite under the park's own leaves (TREE_PIC, scripts/cut-kite-tree.py)
put(park, K + 'tree-mid-front.webp', 420, 80, 380, 427)
put(park, 'assets/props/ball-soccer.png', 650 - 42, 1048 - 42, 84, 84)
# the card's 16:9: from the tree kites' tails to the ball on the lawn
park.crop((0, 280, 1376, 1048)).convert('RGB').resize((688, 384), Image.LANCZOS).save(K + 'kite-cover.jpg', quality=88)

# ---------- the robbery case ----------
M = 'assets/places/montage/'
poster = Image.open(M + 'wanted.jpg').convert('RGB')
# the bear off the poster: each row the colour of the paper in its left margin, with a little grain, fading into the
# paper round it (tiled paper showed stripes)
import random
random.seed(3)
strip = poster.crop((28, 232, 108, 1008)).resize((1, 776), Image.BOX).resize((700, 776))
grain = Image.effect_noise((700, 776), 6).convert('RGB')
paper = ImageChops.add(strip, grain, 1, -128)
fade = Image.new('L', (700, 776), 0); ImageDraw.Draw(fade).rectangle((14, 6, 686, 776), fill=255)
poster.paste(paper, (100, 232), fade.filter(ImageFilter.GaussianBlur(8)))
# the bear's outline: the blank bear, its paper away (followed in from the top and the sides, not from the bottom
# where the shirt meets the edge)
b = Image.open('assets/montage/src/base2-higgsfield-original.png').convert('RGB')
bg = b.getpixel((8, 8))
d = ImageChops.difference(b, Image.new('RGB', b.size, bg)).convert('L').point(lambda v: 255 if v * 3 > 26 else 0)
W, H = b.size
for x in range(0, W, 16):
    if d.getpixel((x, 0)) == 0: ImageDraw.floodfill(d, (x, 0), 128)
for y in range(0, H - 40, 16):
    for x in (0, W - 1):
        if d.getpixel((x, y)) == 0: ImageDraw.floodfill(d, (x, y), 128)
shape = d.point(lambda v: 0 if v == 128 else 255).filter(ImageFilter.MedianFilter(9))
k = .38; shape = shape.resize((round(W * k), round(H * k)), Image.LANCZOS)
ox, oy = 432 - round(900 * k), 330 - round(495 * k)
mask = Image.new('L', poster.size, 0); mask.paste(shape, (ox, oy))
# hatched over in pen, as the user's sketch: a dark outline, diagonal strokes inside
ink = (74, 54, 40)
hatch = Image.new('RGB', poster.size, (196, 160, 122)); hd = ImageDraw.Draw(hatch)
for i in range(-poster.height, poster.width, 16): hd.line([(i, poster.height), (i + poster.height * .9, 0)], fill=ink, width=5)
poster.paste(hatch, (0, 0), mask)
edge = ImageChops.subtract(mask.filter(ImageFilter.MaxFilter(9)), mask)
poster.paste(Image.new('RGB', poster.size, ink), (0, 0), edge)
# the question mark on the face, paper-coloured with a dark rim
font = ImageFont.truetype('C:/Windows/Fonts/NanumSquareEB.ttf', 300)
qd = ImageDraw.Draw(poster)
qd.text((432, 610), '?', font=font, anchor='mm', fill=(246, 236, 214), stroke_width=12, stroke_fill=ink)
poster.save(M + 'cover.jpg', quality=88)
print('kite-cover', park.size, '-> 688x384; montage cover', poster.size)
