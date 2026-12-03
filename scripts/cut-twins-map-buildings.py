"""The twins case's map buildings, clean (user request 2026-12-02: the GrabCut stickers looked nibbled): one Higgsfield
sheet on flat magenta (assets/places/twins/map-buildings-higgsfield-original.png, job aa312b53) -> map-hospital.webp,
map-police.webp (with its flag), map-repair.webp (with the van and the tape), each keyed out, trimmed, scaled to the
old sticker's width and given the same white sticker rim (8 px). The old stickers are kept as map-<id>-v1.webp.

Run: python -I scripts/cut-twins-map-buildings.py   (Pillow only)
"""
from PIL import Image, ImageFilter
D = 'assets/places/twins/'
src = Image.open(D + 'map-buildings-higgsfield-original.png').convert('RGB')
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
# each building is what is joined together (the flag's pole stands on its own, near the van's tape): the pieces of the
# keyed picture are labelled and each goes to the building whose column its middle is in; the flag (its piece ends above
# the tape, left of x 1860) goes with the police station
from collections import deque
A = out.getchannel('A').point(lambda v: 255 if v > 40 else 0)
sw, sh = W // 2, H // 2
m = A.resize((sw, sh)).load()
lab = [[0] * sw for _ in range(sh)]; pieces = []
for y in range(sh):
    for x in range(sw):
        if m[x, y] < 128 or lab[y][x]: continue
        n = len(pieces) + 1; q = deque([(x, y)]); lab[y][x] = n; xs = []; ys = []
        while q:
            cx, cy = q.popleft(); xs.append(cx); ys.append(cy)
            for nx, ny in ((cx + 1, cy), (cx - 1, cy), (cx, cy + 1), (cx, cy - 1)):
                if 0 <= nx < sw and 0 <= ny < sh and not lab[ny][nx] and m[nx, ny] >= 128:
                    lab[ny][nx] = n; q.append((nx, ny))
        pieces.append((min(xs) * 2, min(ys) * 2, max(xs) * 2 + 2, max(ys) * 2 + 2, len(xs)))
def owner(x0, y0, x1, y1, n):
    if n < 40: return None   # specks of the paper texture
    cx = (x0 + x1) / 2
    if cx < 950: return 'hospital'
    if x1 < 1880 and y1 < 1150: return 'police'   # the station (bottom ~1090) and its flag; the tape posts reach ~1200
    return 'repair'
mask = {k: Image.new('L', (sw, sh)) for k in ('hospital', 'police', 'repair')}
mp = {k: v.load() for k, v in mask.items()}
own = [owner(*pc) for pc in pieces]
for y in range(sh):
    for x in range(sw):
        if lab[y][x] and own[lab[y][x] - 1]: mp[own[lab[y][x] - 1]][x, y] = 255
WIDTH = {'hospital': 415, 'police': 339, 'repair': 431}   # the old stickers' drawn width
RIM = 8
for name in WIDTH:
    keep = mask[name].resize((W, H)).filter(ImageFilter.MaxFilter(5))
    part = out.copy(); part.putalpha(Image.composite(out.getchannel('A'), Image.new('L', (W, H)), keep))
    part = part.crop(part.getchannel('A').point(lambda v: 255 if v > 40 else 0).getbbox())
    s = WIDTH[name] / part.width
    part = part.resize((round(part.width * s), round(part.height * s)), Image.LANCZOS)
    pad = Image.new('RGBA', (part.width + 2 * (RIM + 4), part.height + 2 * (RIM + 4)))
    pad.alpha_composite(part, (RIM + 4, RIM + 4))
    a = pad.getchannel('A').point(lambda v: 255 if v > 60 else 0)
    rim = a.filter(ImageFilter.MaxFilter(2 * RIM + 1)).filter(ImageFilter.GaussianBlur(1))
    sticker = Image.new('RGBA', pad.size, (255, 255, 255, 0)); sticker.putalpha(rim)
    white = Image.new('RGBA', pad.size, (255, 255, 255, 255)); white.putalpha(rim)
    white.alpha_composite(pad)
    white.save(D + f'map-{name}.webp', quality=92, method=6)
    print(name, white.size)
