"""Where each worn piece hides what is under it (user request 2026-12-18), as CSS clip-path polygons in the doll's %
(the body picture's box, 760:1380). Reads the shoes / bottom / top items from index.html's WARDROBE and prints the
CLOTH_CLIP lines to paste in:
  span  - for the drawn base piece under it (T-shirt under a top, shorts under a bottom, sneakers under shoes): in the
          rows the piece covers, only what lies inside the piece's left and right edge stays; above and below, all
  hem   - for tops only: what is under a top (a bottom, the drawn shorts) shows only below its hem, so a skirt is not
          seen beside a coat (beside the sleeves, below the body's hem)
  python scripts/fit-player-clips.py
"""
import re, json
from PIL import Image

W, H = 380, 690          # the body pictures' size (doll box)
STEP = 4                 # px between polygon points

html = open('index.html', encoding='utf-8').read()
start = html.index('const WARDROBE = [')
block = html[start:html.index("{ part:'bag'", start)]
items = re.findall(r"\{ id:'(\w+)', ko:'[^']*', src:'([^']+)',(?: card:'[^']+',)? w:([\d.]+), at:\[([\d.]+), ([\d.]+)\] \}", block)

def placed(src, w, l, t):
    im = Image.open(src).convert('RGBA'); pw = W * w / 100; ph = im.height * pw / im.width
    a = im.resize((max(1, round(pw)), max(1, round(ph))), Image.LANCZOS).split()[3]
    return a, W * l / 100, H * t / 100

f = lambda v: f'{v:.1f}'.rstrip('0').rstrip('.')
pt = lambda x, y: f'{f(x / W * 100)}% {f(y / H * 100)}%'

def span(a, ox, oy):
    aw, ah = a.size; px = a.load(); rows = []
    for y in range(0, ah, STEP):
        xs = [x for x in range(aw) if px[x, y] > 100]
        if xs: rows.append((oy + y, ox + xs[0] + 1, ox + xs[-1] - 1))
    top, bot = rows[0][0], rows[-1][0]
    P = ['0% 0%', '100% 0%', pt(W, top)] + [pt(r, y) for y, l, r in rows] + [pt(W, bot), '100% 100%', '0% 100%', pt(0, bot)] + [pt(l, y) for y, l, r in reversed(rows)] + [pt(0, top)]
    return 'polygon(' + ','.join(P) + ')'

def hem(a, ox, oy, tuck=4):
    aw, ah = a.size; px = a.load(); cols = []
    for x in range(0, aw, STEP):
        ys = [y for y in range(ah) if px[x, y] > 100]
        if ys: cols.append((ox + x, oy + ys[-1] - tuck))
    # sleeves end above the hem: beside the body the cut stays at the body's hem (the highest point of its middle 60%)
    n = len(cols); floor = min(y for x, y in cols[n // 5: n - n // 5])
    cols = [(x, max(y, floor)) for x, y in cols]
    P = [pt(0, cols[0][1])] + [pt(x, y) for x, y in cols] + [pt(W, cols[-1][1]), '100% 100%', '0% 100%']
    return 'polygon(' + ','.join(P) + ')'

out = {}
for id_, src, w, l, t in items:
    a, ox, oy = placed(src, float(w), float(l), float(t))
    out[id_] = {'span': span(a, ox, oy)}
for id_, src, w, l, t in items:
    if 'outfit/coat' in src or 'outfit/top' in src:
        a, ox, oy = placed(src, float(w), float(l), float(t))
        out[id_]['hem'] = hem(a, ox, oy)
for k, v in out.items():
    print(f"  {k}:{json.dumps(v, separators=(',', ':')).replace(chr(34) + 'span' + chr(34), 'span').replace(chr(34) + 'hem' + chr(34), 'hem')},")
