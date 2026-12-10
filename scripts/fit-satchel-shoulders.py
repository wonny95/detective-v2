"""The satchel's strap made long enough to reach the shoulder over the school vest and the yellow raincoat (user report
2026-12-11: on those two the strap stopped short of the shoulder line, "어깨선에 가방이 맞지 않는 듯").

The strap is cut where it went over the squirrel's shoulder on the sheet; the trench coat and the sweater meet it there,
the vest (a shirt collar above it) and the raincoat (its hood) reach higher. For each of the two, the strap's top is
grown up along its own slope by repeating the strap a little lower (its stitching and outlines come along), and the new
part is kept only on the garment, so the strap ends on the garment's own top outline, as if it went over the shoulder.
Writes outfit/bag-satchel-<top>.webp and prints the w and at for the bag's `on` in index.html.
Run from the project folder after scripts/cut-player-satchel.py: python scripts/fit-satchel-shoulders.py
"""
from PIL import Image, ImageFilter, ImageChops
P = 'assets/characters/player/outfit/'
W, H = 760, 1380                                   # the shared player canvas
BAG_AT = (257, 721)                                # bag-satchel.png's place on the canvas (cut-player-satchel.py)
TOPS = {'vest': ('top-vest', 66.0, [17.001, 47.464]), 'raincoat': ('top-raincoat', 74.868, [13.026, 47.754])}
KEEP = 752            # the strap from this row down is kept as it is (above it: the cut-off end)
STEP, SLOPE = 24, .44 # the strap repeats every 24 rows, moving .44 px right per row down
INSET = 3             # the strap's end sits this far inside the garment's edge (on its outline, not past it)

def placed(name, w, at):
    p = Image.open(P + name + '.webp').convert('RGBA'); ww = round(W * w / 100)
    c = Image.new('RGBA', (W, H)); c.alpha_composite(p.resize((ww, round(p.height * ww / p.width)), Image.LANCZOS), (round(W * at[0] / 100), round(H * at[1] / 100)))
    return c

bag = Image.new('RGBA', (W, H)); bag.alpha_composite(Image.open(P + 'bag-satchel.png').convert('RGBA'), BAG_AT)
for top, (name, w, at) in TOPS.items():
    on = placed(name, w, at).getchannel('A').point(lambda v: 255 if v > 200 else 0).filter(ImageFilter.MinFilter(2 * INSET + 1))
    grown = bag.copy(); gp = grown.load()
    x0, x1 = 150, 340                             # the strap's columns, with room to lean left as it goes up
    for y in range(BAG_AT[1], KEEP):
        for x in range(x0, x1): gp[x, y] = (0, 0, 0, 0)   # the old cut-off end goes
    dx = round(SLOPE * STEP)
    for y in range(KEEP - 1, 600, -1):            # each row from the one a step lower, shifted along the slope
        for x in range(x0, x1):
            gp[x, y] = gp[x + dx, y + STEP] if x + dx < W else (0, 0, 0, 0)
    # the new part only on the garment: above KEEP, the alpha times the garment's (a pixel softened)
    ext = Image.new('L', (W, H), 0); ext.paste(255, (0, 0, W, KEEP))
    clip = ImageChops.multiply(ext, on.filter(ImageFilter.GaussianBlur(.8)))
    keep = ImageChops.lighter(clip, ImageChops.invert(ext))
    grown.putalpha(ImageChops.multiply(grown.getchannel('A'), keep))
    bb = grown.getchannel('A').point(lambda v: 255 if v > 8 else 0).getbbox()
    grown.crop(bb).save(P + f'bag-satchel-{top}.webp', quality=92, method=6)
    print(top, bb, f"w:{(bb[2] - bb[0]) / W * 100:.3f}, at:[{bb[0] / W * 100:.3f}, {bb[1] / H * 100:.3f}]")
