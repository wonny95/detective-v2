"""The time capsule case's maps with the objects drawn in (user request 2026-12-10: the 지도 menu's school map with the
things on it too, as part of the map, not stickers; the place badges stay on top, they are the page's own).

Reads where each thing goes from index.html (CAP_SPOTS and CAP_DECOR: img, box x, y, w, h in map units 400 wide,
turn), so the menu map, the 소지품 picture and the map Penny hands over always agree. Draws the pieces
(assets/places/capsule/mapobj/, scripts/cut-capsule-map-objects.py) on the bare map (schoolmap-v6-higgsfield-original.png)
toned into it: a little less colour, warmed to the paper, a touch see-through, no rim or shadow.
Writes assets/places/capsule/schoolmap-board.webp (1752 x 1308, CAPSULE_CASE.map) and schoolmap-item.webp (600 x 448).
"""
import re
from pathlib import Path
import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
CAP = ROOT / 'assets/places/capsule'
html = (ROOT / 'index.html').read_text(encoding='utf-8')

def entries(name):
    block = re.search(r'const %s = \[(.*?)\n\];' % name, html, re.S).group(1)
    out = []
    for m in re.finditer(r'\{([^{}]*img:[^{}]*)\}', block):
        t = m.group(1)
        num = lambda k: float(re.search(r'\b%s:(-?[\d.]+)' % k, t).group(1)) if re.search(r'\b%s:(-?[\d.]+)' % k, t) else 0
        out.append(dict(img=re.search(r"img:'([^']+)'", t).group(1), x=num('x'), y=num('y'), w=num('w'), h=num('h'), turn=num('turn')))
    return out

things = entries('CAP_DECOR') + entries('CAP_SPOTS')
base = Image.open(CAP / 'schoolmap-v6-higgsfield-original.png').convert('RGBA').resize((1752, 1308), Image.LANCZOS)
k = 1752 / 400

def toned(p):
    a = np.asarray(p).astype(np.float32)
    rgb, al = a[..., :3], a[..., 3:]
    grey = rgb.mean(axis=2, keepdims=True)
    rgb = grey + (rgb - grey) * .78                     # a little less colour
    rgb = rgb * np.array([1, .97, .9]) + np.array([14, 10, 2])   # warmed to the yellowed paper
    al = al * .93                                       # a touch of the paper through it
    return Image.fromarray(np.clip(np.concatenate([rgb, al], 2), 0, 255).astype(np.uint8))

for o in things:
    piece = Image.open(CAP / 'mapobj' / f"{o['img']}.webp").convert('RGBA')
    w, h = o['w'] * k, o['h'] * k
    cx, cy = (o['x'] + o['w'] / 2) * k, (o['y'] + o['h'] / 2) * k
    if o['turn']:   # as the game draws it: the picture h wide, w high, turned about the box's middle (SVG: clockwise)
        piece = piece.resize((round(h), round(w)), Image.LANCZOS).rotate(-o['turn'], expand=True, resample=Image.BICUBIC)
    else:
        piece = piece.resize((round(w), round(h)), Image.LANCZOS)
    piece = toned(piece)
    base.alpha_composite(piece, (round(cx - piece.width / 2), round(cy - piece.height / 2)))
    print(o['img'], round(cx), round(cy))

base.convert('RGB').save(CAP / 'schoolmap-board.webp', quality=88, method=6)
base.convert('RGB').resize((600, 448), Image.LANCZOS).save(CAP / 'schoolmap-item.webp', quality=88, method=6)
print('ok', len(things))
