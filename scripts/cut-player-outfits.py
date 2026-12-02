"""Cut the outfit pieces out of the outfit sheet (user request 2026-12-02: 옷장).

The outfit sheet (player-outfits-v1-higgsfield-original.png) is the base sheet with clothes drawn on, pixel-aligned, so a
piece is what changed from the base sheet inside its box. Each piece is saved on the shared player canvas (760x1380,
the same as player-<animal>.png, every animal's body in the same place), so a body piece sits on any animal at 0,0.
Run from the project folder: python scripts/cut-player-outfits.py
"""
from PIL import Image, ImageFilter, ImageDraw
import numpy as np, os
D = 'assets/characters/player/'
A = Image.open(D + 'player-base-v1-higgsfield-original.png').convert('RGB')
B = Image.open(D + 'player-outfits-v1-higgsfield-original.png').convert('RGBA')
d = np.abs(np.array(A).astype(int) - np.array(B)[..., :3].astype(int)).sum(2)
CENTERS = [386, 1039, 1701, 2351]          # each animal's middle on the sheet (as cut for player-<animal>.png)
HALF, TOP, W, H = 380, 80, 760, 1380
# id, animal index (whose drawing), box on the sheet, threshold, fill holes
PIECES = [
    ('coat-trench',   0, (110, 740, 680, 1270), 70, True),
    ('glasses-round', 0, (140, 530, 640, 630), 60, False),
    ('top-sweater',   1, (750, 770, 1330, 1140), 70, True),
    ('shoes-rainboots', 1, (830, 1240, 1250, 1460), 70, True),
    ('top-raincoat',  2, (1410, 740, 1990, 1240), 70, True),
    ('shoes-boots',   2, (1490, 1260, 1910, 1460), 70, True),
    ('shoes-brown',   3, (2150, 1320, 2560, 1460), 70, True),
]
def mask_for(box, th, fill, seeds=()):
    x0, y0, x1, y1 = box
    m = np.zeros(d.shape, 'uint8'); m[y0:y1, x0:x1] = (d[y0:y1, x0:x1] > th) * 255
    im = Image.fromarray(m).filter(ImageFilter.MedianFilter(3))
    if fill:
        im = im.filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.MinFilter(9))
        c = im.copy(); ImageDraw.floodfill(c, (0, 0), 100); im = Image.fromarray(np.where(np.array(c) == 100, 0, 255).astype('uint8'))
        im = im.filter(ImageFilter.MinFilter(3))
        if seeds:   # only what is joined to the piece itself (bits of a tail next to the shoes changed a little too)
            c = im.point(lambda v: 255 if v > 127 else 0)
            for sx, sy in seeds: ImageDraw.floodfill(c, (sx, sy), 128)
            im = Image.fromarray(np.where(np.array(c) == 128, 255, 0).astype('uint8'))
            # the legs' outlines going into the shoes (thin strokes over them) go: only parts wider than 13px stay
            im = im.filter(ImageFilter.MinFilter(13)).filter(ImageFilter.MaxFilter(13))
    else:
        im = im.filter(ImageFilter.MaxFilter(5))
    return im.filter(ImageFilter.GaussianBlur(1))
os.makedirs(D + 'outfit', exist_ok=True)
# what is cleared on the canvas after the cut (x0, y0, x1, y1): above the boots' tops (the leg inside a boot is fur of
# the animal it was drawn on) and the tail beside them
CLEAR = {
    'shoes-rainboots': [(0, 0, 760, 1188), (520, 0, 760, 1290)],
    'shoes-boots': [(0, 0, 760, 1210), (522, 0, 760, 1262)],
    'shoes-brown': [(336, 0, 362, 1280)],
}
# the two shoes' middles on the canvas: the seeds that keep only the shoes
SHOE_SEEDS = [(290, 1330), (470, 1330)]
for pid, i, box, th, fill in PIECES:
    seeds = [(x + CENTERS[i] - HALF, y + TOP) for x, y in SHOE_SEEDS] if pid.startswith('shoes') else ()
    al = mask_for(box, th, fill, seeds)
    c = CENTERS[i]
    if pid in CLEAR:
        a = np.array(al)
        for x0, y0, x1, y1 in CLEAR[pid]: a[y0 + TOP:y1 + TOP, x0 + c - HALF:x1 + c - HALF] = 0
        al = Image.fromarray(a)
    piece = B.copy(); piece.putalpha(al)
    c = CENTERS[i]
    canvas = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    canvas.alpha_composite(piece.crop((c - HALF, TOP, c + HALF, TOP + H)))
    bb = canvas.getchannel('A').point(lambda v: 255 if v > 8 else 0).getbbox()
    canvas.crop(bb).save(D + f'outfit/{pid}.png')
    print(pid, 'box on canvas', bb)

# the satchel (the squirrel's, over its vest): what changed and is the bag's leather brown, joined to the bag itself,
# holes in it filled; the shirt collar's strokes by the neck (brown too) cleared
D_ = d
Bn = np.array(B)[..., :3].astype(int); r, g, b = Bn[..., 0], Bn[..., 1], Bn[..., 2]
brown = (r > 55) & (r < 175) & (g > 35) & (g < 125) & (b < 100) & (r > g + 12) & (g >= b - 5)
x0, y0, x1, y1 = 2200, 780, 2600, 1230
m = np.zeros(d.shape, bool); m[y0:y1, x0:x1] = (d[y0:y1, x0:x1] > 60) & brown[y0:y1, x0:x1]
c3 = CENTERS[3] - HALF
m[700 + TOP:812 + TOP, 300 + c3:440 + c3] = False
im = Image.fromarray((m * 255).astype('uint8')).filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.MinFilter(5))
c = im.copy(); ImageDraw.floodfill(c, (2490, 1130), 128); im = Image.fromarray(np.where(np.array(c) == 128, 255, 0).astype('uint8'))
c = im.copy(); ImageDraw.floodfill(c, (0, 0), 100); im = Image.fromarray(np.where(np.array(c) == 100, 0, 255).astype('uint8'))
piece = B.copy(); piece.putalpha(im.filter(ImageFilter.GaussianBlur(.8)))
canvas = Image.new('RGBA', (W, H)); canvas.alpha_composite(piece.crop((c3, TOP, c3 + W, TOP + H)))
bb = canvas.getchannel('A').point(lambda v: 255 if v > 8 else 0).getbbox()
canvas.crop(bb).save(D + 'outfit/bag-satchel.png'); print('bag-satchel box on canvas', bb)
