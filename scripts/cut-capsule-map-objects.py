"""Cut the school map objects out of the Higgsfield sticker sheet (time capsule case, 2026-12-09).

Input: assets/places/capsule/schoolmap-v6-objects-top-higgsfield-original.png (2400x1792, job 75d79747): seen from
straight above (user decision: "차라리 사물은 탑뷰", the map itself is the v6 slightly tilted one); rows 1-2 four long
green hedges (two a row), rows 3-4 four objects each, on white. Earlier sheets, not used: schoolmap-v5-objects (job
f1e2b17a, 45 degrees), schoolmap-v5-objects-top (job c1e73eee, round bush clumps), schoolmap-v6-objects (job
d99a7c09, too much from the front).
Output: assets/places/capsule/mapobj/<name>.webp (the game's, CAP_SPOTS / CAP_DECOR), trimmed, the sheet made transparent (also the holes of the net).
With --game it also writes the game's map, assets/places/capsule/schoolmap.webp (the v6 map, 1752 x 1308, no objects:
the game draws them), and the 소지품 picture schoolmap-item.webp (map and objects, 600 wide).
With --preview PATH it also writes the objects placed on the v6 map, to show the user.
"""
import sys
from pathlib import Path
import numpy as np
from PIL import Image
import cv2

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / 'assets/places/capsule/schoolmap-v6-objects-top-higgsfield-original.png'
OUT = ROOT / 'assets/places/capsule/mapobj'
NAMES = [['bush-1', 'bush-2'], ['bush-3', 'bush-4'],
         ['flowerbed', 'bench', 'flagpole', 'board'],
         ['goal', 'sunshade', 'bikerack', 'tree']]
ROWS = [0, 350, 620, 1130, 1792]   # row edges on the sheet (px)

im = np.asarray(Image.open(SRC).convert('RGB')).astype(np.int16)
# the sheet's paper is a slightly textured off-white: alpha from the distance to its colour (median of the edges)
edge = np.concatenate([im[:20].reshape(-1, 3), im[-20:].reshape(-1, 3), im[:, :20].reshape(-1, 3), im[:, -20:].reshape(-1, 3)])
paper = np.median(edge, 0)
dist = np.abs(im - paper).max(2)
lo = im.min(2)
alpha = np.clip((dist - 10) / 16, 0, 1)
# near-white, unsaturated: the sheet itself and the holes of the net
white = (lo > 232) & (im.max(2) - lo < 16)
alpha[white] = 0
rgba = np.dstack([im.astype(np.uint8), (alpha * 255).astype(np.uint8)])

H, W = lo.shape
OUT.mkdir(parents=True, exist_ok=True)
# find the objects on the whole sheet (a tall one can reach into the row above), then name each by the grid cell of
# its centre; specks smaller than 2% of the biggest object are dropped
solid = (rgba[..., 3] > 40).astype(np.uint8)
n, lab, stats, cent = cv2.connectedComponentsWithStats(cv2.dilate(solid, np.ones((13, 13), np.uint8)))
big = stats[1:, cv2.CC_STAT_AREA].max()
groups = {}
for i in range(1, n):
    if stats[i, cv2.CC_STAT_AREA] < big * .02: continue
    cx, cy = cent[i]
    r = next(k for k in range(4) if cy < ROWS[k + 1])
    groups.setdefault(NAMES[r][min(len(NAMES[r]) - 1, int(cx * len(NAMES[r]) // W))], []).append(i)
pieces = {}
for row in NAMES:
    for name in row:
        if name == 'sunshade': continue   # the sheet's sunshade is not used (a tree stands there instead)
        mask = np.isin(lab, groups[name])
        cell = rgba.copy(); cell[~mask, 3] = 0
        ys, xs = np.nonzero(cell[..., 3] > 10)
        piece = Image.fromarray(cell[ys.min():ys.max() + 1, xs.min():xs.max() + 1])
        piece.save(OUT / f'{name}.webp', quality=90, method=6)
        pieces[name] = piece
        print(name, piece.size)

if '--game' in sys.argv:
    v6 = Image.open(ROOT / 'assets/places/capsule/schoolmap-v6-higgsfield-original.png').convert('RGB')
    v6.resize((1752, 1308), Image.LANCZOS).save(ROOT / 'assets/places/capsule/schoolmap.webp', quality=88, method=6)

if '--preview' in sys.argv or '--game' in sys.argv:
    base = Image.open(ROOT / 'assets/places/capsule/schoolmap-v6-higgsfield-original.png').convert('RGBA')
    # rough spots on the v6 map (job 6d30d8b0): piece, centre x, bottom y, width, turn. User request 2026-12-09: a goal at
    # each end of the field (the one picture turned), a tree instead of the sunshade, the flower bed and the bench off the
    # paved path (into the open yard left of the gate path)
    SPOTS = [('bush-1', 410, 1645, 430, 0), ('bush-2', 870, 1645, 420, 0), ('bush-3', 1530, 1645, 420, 0), ('bush-4', 1990, 1645, 430, 0),
             ('flowerbed', 640, 1470, 150, 0), ('bench', 330, 1440, 140, 0), ('board', 960, 1440, 130, 0), ('flagpole', 1400, 1540, 110, 0),
             ('goal', 215, 560, 120, 90), ('goal', 1385, 560, 120, -90), ('tree', 260, 900, 150, 0), ('bikerack', 1780, 730, 180, 0),
             ('tree', 1560, 790, 150, 0)]
    for name, cx, by, w, turn in SPOTS:
        p = pieces[name].rotate(turn, expand=True) if turn else pieces[name]
        p = p.resize((w, round(p.height * w / p.width)), Image.LANCZOS)
        base.alpha_composite(p, (cx - w // 2, by - p.height))
    if '--preview' in sys.argv:
        base.convert('RGB').resize((1200, 896), Image.LANCZOS).save(sys.argv[sys.argv.index('--preview') + 1], quality=88)
    if '--game' in sys.argv:
        base.convert('RGB').resize((600, 448), Image.LANCZOS).save(ROOT / 'assets/places/capsule/schoolmap-item.webp', quality=88, method=6)
