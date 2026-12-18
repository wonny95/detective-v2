"""Split each player body (assets/characters/player/player-<id>.webp) into the bare part and the three drawn base
clothes, so a worn piece can hide the one under it (user request 2026-12-18: the T-shirt's shoulder showed past the
trench coat, the skirt beside a long coat).

Writes assets/characters/player/base/<id>-rest|tee|shorts|shoes.webp, all the body's size, and
<scratch>/base-check.png (layers tinted) when a folder is given:  python scripts/cut-player-base-clothes.py [scratch]
"""
import sys
from collections import deque
from PIL import Image, ImageChops, ImageFilter

ANIMALS = ['rabbit', 'fox', 'raccoon', 'squirrel']
D = 'assets/characters/player/'
lum = lambda p: (p[0] * 299 + p[1] * 587 + p[2] * 114) / 1000

def tee(p):     # cream cotton and its pencil shading
    r, g, b, a = p
    return a > 200 and lum(p) > 150 and 15 <= r - b <= 85 and r - g < 45
def shorts(p):  # navy
    r, g, b, a = p
    return a > 200 and b > r + 12
def shoe(p):    # white canvas, grey shading
    r, g, b, a = p
    return a > 200 and lum(p) > 150 and max(r, g, b) - min(r, g, b) < 40

def flood(im, seeds, ok, box):
    W, H = im.size; px = im.load(); m = Image.new('L', (W, H), 0); mp = m.load()
    x0, y0, x1, y1 = box; q = deque()
    for s in seeds:
        if ok(px[s]): mp[s] = 255; q.append(s)
    while q:
        x, y = q.popleft()
        for X, Y in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
            if x0 <= X < x1 and y0 <= Y < y1 and not mp[X, Y] and ok(px[X, Y]):
                mp[X, Y] = 255; q.append((X, Y))
    # close the pencil specks inside, then take in the outline around it (dark pixels only)
    m = m.filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.MinFilter(3))
    ring = m.filter(ImageFilter.MaxFilter(7))
    dark = im.convert('L').point(lambda v: 255 if v < 150 else 0)
    return ImageChops.lighter(m, ImageChops.multiply(ring, dark))

def cut(a, scratch=None):
    im = Image.open(f'{D}player-{a}.webp').convert('RGBA'); W, H = im.size
    T = flood(im, [(190, 400), (150, 380), (230, 380), (110, 370), (270, 370)], tee, (0, 300, W, 560))
    S = flood(im, [(160, 550), (220, 550), (190, 520)], shorts, (0, 480, W, 640))
    S = ImageChops.subtract(S, T)
    F = flood(im, [(x, y) for x in range(100, 290, 6) for y in range(640, 685, 5)], shoe, (0, 615, W, H))
    F = ImageChops.subtract(ImageChops.subtract(F, S), T)
    a0 = im.split()[3]; layers = {}
    for k, m in (('tee', T), ('shorts', S), ('shoes', F)):
        L = im.copy(); L.putalpha(ImageChops.multiply(a0, m)); layers[k] = L
        L.save(f'{D}base/{a}-{k}.webp', 'WEBP', quality=90, alpha_quality=100, method=6)
    rest = im.copy(); rest.putalpha(ImageChops.subtract(a0, ImageChops.lighter(ImageChops.lighter(T, S), F)))
    rest.save(f'{D}base/{a}-rest.webp', 'WEBP', quality=90, alpha_quality=100, method=6)
    if scratch:
        v = Image.new('RGBA', (W, H), (90, 90, 100, 255)); v.alpha_composite(rest)
        for k, c in (('tee', (255, 60, 60)), ('shorts', (60, 220, 60)), ('shoes', (60, 120, 255))):
            tint = Image.new('RGBA', (W, H), c + (255,)); tint.putalpha(layers[k].split()[3].point(lambda v: v * 6 // 10))
            v.alpha_composite(tint)
        return v

if __name__ == '__main__':
    scratch = sys.argv[1] if len(sys.argv) > 1 else None
    views = [cut(a, scratch) for a in ANIMALS]
    if scratch:
        W, H = views[0].size; out = Image.new('RGBA', (W * 4, H))
        for i, v in enumerate(views): out.paste(v, (i * W, 0))
        out.convert('RGB').save(scratch + '/base-check.png')
    print('ok')
