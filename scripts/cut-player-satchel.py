"""The 옷장's leather satchel, cut again (user report 2026-12-11: the cutout was a mess, "누끼가 엉망").

Why the first cut (cut-player-outfits.py) failed: it kept only pixels that had changed from the base sheet AND were a
mid brown. The bag's near-black outlines and its pale shine are not mid brown, so the strap came out in pieces and the
flap had holes; and the squirrel's tail and paw, orange-brown and changed too, came along as stray spikes.

This cut goes by shape instead: two outlines drawn by hand on the sheet (the strap's band from the shoulder down to the
bag, and the bag's body), and inside them everything except what is plainly not the bag (the vest's blue, the shirt's
white, the cream background, the squirrel's orange fur); then the holes inside are filled, so the outlines and the
shine stay. Saved on the shared player canvas (760x1380) like the other pieces; prints the w and at for index.html.
Run from the project folder: python scripts/cut-player-satchel.py
"""
from PIL import Image, ImageDraw, ImageFilter, ImageChops
D = 'assets/characters/player/'
B = Image.open(D + 'player-outfits-v1-higgsfield-original.png').convert('RGBA')
W, H, HALF, TOP, CX = 760, 1380, 380, 80, 2351      # the canvas, and the squirrel's middle on the sheet
OX, OY = 2220, 780                                   # the outlines below are in half-pixels from here (a 2x view)
STRAP = [(14, 70), (58, 36), (90, 48), (100, 100), (136, 200), (166, 290), (258, 302), (268, 392), (452, 588), (420, 652),
         (378, 632), (150, 402), (92, 300), (56, 200), (28, 104), (16, 84)]   # its right edge along the strap, not the collar's outline
BODY = [(393, 588), (428, 556), (560, 538), (628, 532), (652, 552), (668, 600), (676, 740), (674, 800), (664, 836),
        (560, 850), (448, 856), (402, 840), (393, 700)]
def poly(points): return [(OX + x / 2, OY + y / 2) for x, y in points]
area = Image.new('L', B.size, 0); dr = ImageDraw.Draw(area)
dr.polygon(poly(STRAP), fill=255); dr.polygon(poly(BODY), fill=255)
def not_bag(r, g, b):
    mx, mn = max(r, g, b), min(r, g, b)
    return (b > r + 8                                      # the vest and the shorts, their dark lines too
            or (mn > 200 and mx - mn < 28)                 # the shirt
            or (r > 230 and g > 215 and b > 180 and r - b < 60)   # the cream background
            or (r > 170 and r - b > 95 and g > 90))        # orange fur (the bag's leather is darker)
x0b, y0b, x1b, y1b = area.getbbox()
m = Image.new('L', B.size, 0); mp, ap, sp = m.load(), area.load(), B.load()
for y in range(y0b, y1b):
    for x in range(x0b, x1b):
        if ap[x, y] and not not_bag(*sp[x, y][:3]): mp[x, y] = 255
im = m.filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.MinFilter(3))
# the holes inside the bag (its shine, a speck of blue through the strap's stitching) filled: what the outside can't reach
c = im.copy(); ImageDraw.floodfill(c, (0, 0), 100)
im = c.point(lambda v: 0 if v == 100 else 255)
im = ImageChops.multiply(im, area)
alpha = im.filter(ImageFilter.GaussianBlur(.7))
piece = B.copy(); piece.putalpha(alpha)
x0 = CX - HALF
canvas = Image.new('RGBA', (W, H)); canvas.alpha_composite(piece.crop((x0, TOP, x0 + W, TOP + H)))
bb = canvas.getchannel('A').point(lambda v: 255 if v > 8 else 0).getbbox()
out = canvas.crop(bb)
out.save(D + 'outfit/bag-satchel.png'); out.save(D + 'outfit/bag-satchel.webp', quality=92, method=6)
print('bag-satchel box on canvas', bb, f"w:{(bb[2] - bb[0]) / W * 100:.3f}, at:[{bb[0] / W * 100:.3f}, {bb[1] / H * 100:.3f}]")
