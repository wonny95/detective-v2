"""The board maps of cases 05, 07, 10 and 11 (user decision 2026-12-03, design/map-art-todo.md), made like the twins case's
(scripts/cut-twins-map-buildings.py):
- three Higgsfield building sheets on flat magenta (assets/places/world/map-buildings-sheet{1,2,3}-higgsfield-original.png)
  -> one keyed-out building per place, trimmed, with the same white sticker rim -> assets/places/world/map-<name>.webp
- four Higgsfield boards (board-<case>-higgsfield-original.png) -> the thin white paper margin cut off -> board-<case>.webp

Run: python -I scripts/cut-world-map-art.py   (Pillow only)
"""
from collections import deque
from PIL import Image, ImageFilter

D = 'assets/places/world/'
# each sheet's buildings, left to right, and where one column ends (a piece goes to the column its middle is in)
SHEETS = {
    1: (['school', 'chocshop', 'lakecafe', 'benhome'], [380, 705, 1005]),
    2: (['library', 'bakery', 'bettyhome'], [380, 705]),
    3: (['tree', 'storeroom', 'tent', 'sleigh'], [360, 715, 1040]),
}
RIM = 6   # the twins stickers' 8 px rim at their ~415 px width; these are drawn ~320 px wide


def key(src):
    W, H = src.size; px = src.load()
    out = Image.new('RGBA', src.size); op = out.load()
    for y in range(H):
        for x in range(W):
            r, g, b = px[x, y]
            mag = min(r, b) - g
            a = 255 if mag < 60 else max(0, 255 - int((mag - 60) * 255 / 70))
            if a < 255 and mag > 0:
                k = min(r, b) - (g + 25)
                if k > 0: r, b = r - k, b - k
            op[x, y] = (r, g, b, a)
    return out


def pieces(out):
    W, H = out.size
    m = out.getchannel('A').point(lambda v: 255 if v > 40 else 0).load()
    lab = [[0] * W for _ in range(H)]; found = []
    for y in range(H):
        for x in range(W):
            if m[x, y] < 128 or lab[y][x]: continue
            n = len(found) + 1; q = deque([(x, y)]); lab[y][x] = n; xs = []
            while q:
                cx, cy = q.popleft(); xs.append(cx)
                for nx, ny in ((cx + 1, cy), (cx - 1, cy), (cx, cy + 1), (cx, cy - 1)):
                    if 0 <= nx < W and 0 <= ny < H and not lab[ny][nx] and m[nx, ny] >= 128:
                        lab[ny][nx] = n; q.append((nx, ny))
            found.append(((min(xs) + max(xs)) / 2, len(xs)))
    return lab, found


for s, (names, cuts) in SHEETS.items():
    out = key(Image.open(D + f'map-buildings-sheet{s}-higgsfield-original.png').convert('RGB'))
    W, H = out.size
    lab, found = pieces(out)
    col = lambda cx: sum(cx >= c for c in cuts)
    masks = {n: Image.new('L', (W, H)) for n in names}; mp = {n: masks[n].load() for n in names}
    own = [names[col(cx)] if size >= 40 else None for cx, size in found]   # under 40 px: specks of paper texture
    for y in range(H):
        for x in range(W):
            if lab[y][x] and own[lab[y][x] - 1]: mp[own[lab[y][x] - 1]][x, y] = 255
    for name in names:
        keep = masks[name].filter(ImageFilter.MaxFilter(5))
        part = out.copy(); part.putalpha(Image.composite(out.getchannel('A'), Image.new('L', (W, H)), keep))
        part = part.crop(part.getchannel('A').point(lambda v: 255 if v > 40 else 0).getbbox())
        pad = Image.new('RGBA', (part.width + 2 * (RIM + 4), part.height + 2 * (RIM + 4)))
        pad.alpha_composite(part, (RIM + 4, RIM + 4))
        a = pad.getchannel('A').point(lambda v: 255 if v > 60 else 0)
        rim = a.filter(ImageFilter.MaxFilter(2 * RIM + 1)).filter(ImageFilter.GaussianBlur(1))
        white = Image.new('RGBA', pad.size, (255, 255, 255, 255)); white.putalpha(rim)
        white.alpha_composite(pad)
        white.save(D + f'map-{name}.webp', quality=92, method=6)
        print(name, white.size)

# the boards: walk in from each edge while the row / column is still the near-white paper margin, then a few px more
for case in ('valentine', 'picnic', 'library', 'christmas'):
    im = Image.open(D + f'board-{case}-higgsfield-original.png').convert('RGB')
    W, H = im.size; g = im.convert('L').load()
    def white(line): return sum(v > 236 for v in line) > len(line) * 0.6
    l = 0
    while l < W // 8 and white([g[l, y] for y in range(H)]): l += 1
    r = W - 1
    while r > W - W // 8 and white([g[r, y] for y in range(H)]): r -= 1
    t = 0
    while t < H // 8 and white([g[x, t] for x in range(W)]): t += 1
    b = H - 1
    while b > H - H // 8 and white([g[x, b] for x in range(W)]): b -= 1
    box = (l + 4, t + 4, r - 3, b - 3)
    im.crop(box).save(D + f'board-{case}.webp', quality=90, method=6)
    print(case, box, (box[2] - box[0], box[3] - box[1]))
