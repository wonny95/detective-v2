"""Cut the 마이 page's Higgsfield sheets (2026-11-30) into pieces on transparency.

assets/ui/rank-badges-higgsfield-original.png (job bed5f49f-fb2e-4a15-bc96-cf1e39852668): six medals in 3x2; the four
ranks use top-left, top-middle, bottom-left, bottom-right -> assets/ui/me/rank-1..4.webp
assets/ui/me-icons-higgsfield-original.png (job ac53bb50-c23a-4619-93d1-93c02d067cec): nine icons in 3x3
-> assets/ui/me/<name>.webp

Magenta is keyed out by how magenta a pixel is, its colour pulled back toward the drawing, as the other icon sheets.
"""
from pathlib import Path
from PIL import Image
import numpy as np

UI = Path(__file__).resolve().parent.parent / 'assets' / 'ui'
OUT = UI / 'me'
OUT.mkdir(exist_ok=True)


def key(im):
    a = np.asarray(im.convert('RGB')).astype(float)
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    m = np.clip((np.minimum(r, b) - g) / 120, 0, 1)        # 1 = pure magenta
    alpha = 1 - m
    # take the magenta back out of the edge colour
    out = a.copy()
    out[..., 0] = np.clip(r - m * 255 * .9, 0, 255)
    out[..., 2] = np.clip(b - m * 255 * .9, 0, 255)
    rgba = np.dstack([out, alpha * 255]).astype(np.uint8)
    rgba[alpha < .08] = 0
    return Image.fromarray(rgba, 'RGBA')


def trim_square(im, size, pad=4):
    bb = im.getchannel('A').point(lambda v: 255 if v > 20 else 0).getbbox()
    im = im.crop(bb)
    side = max(im.size) + pad * 2
    sq = Image.new('RGBA', (side, side))
    sq.paste(im, ((side - im.width) // 2, (side - im.height) // 2))
    return sq.resize((size, size), Image.LANCZOS)


sheet = key(Image.open(UI / 'rank-badges-higgsfield-original.png'))
W, H = sheet.size
cells = {1: (0, 0), 2: (1, 0), 3: (0, 1), 4: (2, 1)}   # rank -> (column, row)
for rank, (c, r) in cells.items():
    cell = sheet.crop((c * W // 3, r * H // 2, (c + 1) * W // 3, (r + 1) * H // 2))
    trim_square(cell, 200).save(OUT / f'rank-{rank}.webp', quality=92)

sheet = key(Image.open(UI / 'me-icons-higgsfield-original.png'))
W, H = sheet.size
names = ['folder', 'bookmark', 'pencil', 'clock', 'music', 'speaker', 'turtle', 'rabbit', 'check']
for i, name in enumerate(names):
    c, r = i % 3, i // 3
    cell = sheet.crop((c * W // 3, r * H // 3, (c + 1) * W // 3, (r + 1) * H // 3))
    trim_square(cell, 128).save(OUT / f'{name}.webp', quality=92)
print('ok', sorted(p.name for p in OUT.iterdir()))
