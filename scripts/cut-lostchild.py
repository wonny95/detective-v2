"""Lost kitten case (design/case-lost-child.md): the places and the people, from the Gemini originals.
- assets/places/lostchild/<place>-gemini-original.jpg (3:2) -> <place>.webp (2752 x 1288, the band) and <place>-floor.jpg
  (the real floor under it, 547 rows; ART_FLOOR), as the other wide places.
- assets/characters/<id>-sheet*-gemini-original.jpg: the poses, 700 tall, and the round talking-mouth patches
  (mouths/<id>-patch-closed|open.png, for make-lostchild-mouths.py).
Run from the project folder: python scripts/cut-lostchild.py   (Pillow, numpy)"""
from PIL import Image, ImageFilter
import numpy as np
D, C = 'assets/places/lostchild/', 'assets/characters/'
for n in ('bookstore', 'cafe', 'flowershop', 'toyshop', 'bank', 'postoffice'):
    # the bank without the queue of customers (user request 2026-12-14: 줄서 있는 손님들 없게)
    im = Image.open(f'{D}{n}-empty-gemini-original.jpg' if n == 'bank' else f'{D}{n}-gemini-original.jpg').convert('RGB'); im = im.resize((2752, round(im.height * 2752 / im.width)), Image.LANCZOS)
    im.crop((0, 0, 2752, 1288)).save(f'{D}{n}.webp', quality=88); im.crop((0, 1288, 2752, im.height)).save(f'{D}{n}-floor.jpg', quality=85); print(n, im.size)
# sheet, background, the poses left to right (None: not used)
SHEETS = {'pebble': ('pebble-sheet-v3', 'm', ['pebble-work', 'pebble-higgsfield']), 'poppy': ('poppy-sheet-v3', 'g', ['poppy-flower', 'poppy-hush', 'poppy-higgsfield']),
          'gray': ('gray-sheet', 'm', ['gray-work', 'gray-higgsfield']), 'flora': ('flora-sheet', 'g', ['flora-work', 'flora-higgsfield'])}
def keyed(path, bg):
    a = np.array(Image.open(path).convert('RGB')).astype(float); r, g, b = a[..., 0], a[..., 1], a[..., 2]
    k = np.clip(((np.minimum(r, b) - g) if bg == 'm' else (g - np.maximum(r, b))) - 40, 0, 140) / 140; al = 1 - k
    back = np.array([255, 0, 255] if bg == 'm' else [0, 255, 0]); out = (a - back * k[..., None]) / np.maximum(al, .02)[..., None]
    edge = np.array(Image.fromarray(((k > .4) * 255).astype('uint8')).filter(ImageFilter.MaxFilter(7))) > 0   # no coloured rim
    if bg == 'm': lim = out[..., 1] + 14; out[..., 0] = np.where(edge, np.minimum(out[..., 0], lim + 20), out[..., 0]); out[..., 2] = np.where(edge, np.minimum(out[..., 2], lim), out[..., 2])
    else: out[..., 1] = np.where(edge, np.minimum(out[..., 1], np.maximum(out[..., 0], out[..., 2])), out[..., 1])
    return np.dstack([np.clip(out, 0, 255), al * 255]).astype('uint8')
def spans(on, gap):
    i = np.where(on)[0]; cut = np.where(np.diff(i) > gap)[0]; return [(a[0], a[-1] + 1) for a in np.split(i, cut + 1) if len(a) > 120]
for who, (sheet, bg, poses) in SHEETS.items():
    s = keyed(f'{C}{sheet}-gemini-original.jpg', bg); on = s[..., 3] > 40
    parts = spans(on.sum(0) > 2, 14); assert len(parts) == len(poses) + 1, (who, parts)
    for (x0, x1), name in zip(parts, poses):
        ys = np.where(on[:, x0:x1].sum(1) > 2)[0]; p = Image.fromarray(s[ys[0]:ys[-1] + 1, x0:x1]); m = round(p.height * .03)
        f = Image.new('RGBA', (p.width + 2 * m, p.height + 2 * m)); f.paste(p, (m, m)); f = f.resize((round(f.width * 700 / f.height), 700), Image.LANCZOS); f.save(f'{C}{name}.webp', quality=92); print(name, f.size)
    x0, x1 = parts[-1]; rows = spans(on[:, x0:x1].sum(1) > 2, 14); assert len(rows) == 2, rows
    for st, (y0, y1) in zip(('closed', 'open'), rows): Image.fromarray(s[y0:y1, x0:x1]).save(f'{C}mouths/{who}-patch-{st}.png')
