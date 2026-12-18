"""Where each worn piece hides what is under it (user request 2026-12-18), as CSS clip-path polygons in the doll's %
(the body picture's box, 760:1380). Reads the shoes / bottom / top items from index.html's WARDROBE and prints the
CLOTH_CLIP lines to paste in:
  span  - for the drawn base piece under it (T-shirt under a top, shorts under a bottom, sneakers under shoes): in the
          rows the piece covers, only what lies inside the piece's left and right edge stays; above and below, all
  hem   - for tops only: what is under a top (a bottom, the drawn shorts) shows only below its hem, so a skirt is not
          seen beside a coat (beside the sleeves, below the body's hem)
  fit   - per top: c, the middle of its hem (%), and for each bottom wider than the hem where it comes out under
          it, the factor that narrows it to exactly the hem's width (user requests 2026-12-18: skirt, then trousers)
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

def fit(a, ox, oy):
    # every top: how wide its body is just above its hem, [left %, right %]; a bottom wider than that is narrowed into
    # it (user requests 2026-12-18: the skirt under the trench coat, then under the vest and sweater, cut flat at its
    # sides). Per row only the run of opaque pixels through the middle column counts, so sleeves and cuffs beside the
    # hem are left out.
    aw, ah = a.size; px = a.load(); m = aw // 2
    bot = max(y for y in range(ah) for x in range(0, aw, 3) if px[x, y] > 100)
    def run(y):
        if px[m, y] <= 100: return None
        l = m; r = m
        while l > 0 and px[l - 1, y] > 100: l -= 1
        while r < aw - 1 and px[r + 1, y] > 100: r += 1
        return l, r
    rows = [r for y in range(bot - 14, bot - 3) for r in [run(y)] if r]
    best = max(rows, key=lambda r: r[1] - r[0])
    return ox + best[0] + 2, ox + best[1] - 2, oy + bot   # doll px: left, right, hem row

def width_at(a, ox, oy, y):
    # a bottom's widest opaque run, doll px, a few rows under the given doll row (where it comes out below the hem)
    aw, ah = a.size; px = a.load(); best = None
    for yy in range(int(y - oy) + 2, int(y - oy) + 8):
        if not 0 <= yy < ah: continue
        xs = [x for x in range(aw) if px[x, yy] > 100]
        if xs and (best is None or xs[-1] - xs[0] > best[1] - best[0]): best = (xs[0], xs[-1])
    return best and (ox + best[0], ox + best[1])

out = {}
for id_, src, w, l, t in items:
    a, ox, oy = placed(src, float(w), float(l), float(t))
    out[id_] = {'span': span(a, ox, oy)}
bottoms = [(id_, placed(src, float(w), float(l), float(t))) for id_, src, w, l, t in items if 'outfit/bottom' in src]
for id_, src, w, l, t in items:
    if 'outfit/coat' in src or 'outfit/top' in src:
        a, ox, oy = placed(src, float(w), float(l), float(t))
        out[id_]['hem'] = hem(a, ox, oy)
        hl, hr, hy = fit(a, ox, oy)
        # per bottom: how much narrower it must be where it comes out under the hem, and the middle to narrow about
        ks = {}
        for b, (ba, bx, by) in bottoms:
            r = width_at(ba, bx, by, hy)
            if r and r[1] - r[0] > hr - hl: ks[b] = round((hr - hl) / (r[1] - r[0]), 3)
        if ks: out[id_]['fit'] = {'c': round((hl + hr) / 2 / W * 100, 2), **ks}
for k, v in out.items():
    j = json.dumps(v, separators=(',', ':'))
    for key in ('span', 'hem', 'fit'): j = j.replace(f'"{key}"', key)
    print(f"  {k}:{j},")
