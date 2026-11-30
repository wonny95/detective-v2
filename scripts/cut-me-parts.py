"""Cut the 마이 page's hand-drawn UI parts (Higgsfield 2026-11-30) out of one sheet, on transparency.

assets/ui/me-parts-higgsfield-original.png (job 7a549fbe-96c6-4dc2-a742-890ad65da8d8, Nano Banana 2.1 1:1, 1.5 credits):
row 1 an empty groove, row 2 a honey fill bar, row 3 two raised chips (honey, amber), row 4 three chart bars (light,
amber, pale) and a brown speech label, row 5 a pencil baseline -> assets/ui/me/<name>.webp at half size.
Unused on the sheet: the amber chip and the pale bar.

Magenta is keyed out as in cut-me-icons.py; each box is trimmed to what is left.
"""
from pathlib import Path
from PIL import Image
import numpy as np

UI = Path(__file__).resolve().parent.parent / 'assets' / 'ui'
OUT = UI / 'me'


def key(im):
    a = np.asarray(im.convert('RGB')).astype(float)
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    m = np.clip((np.minimum(r, b) - g) / 120, 0, 1)        # 1 = pure magenta
    out = a.copy()
    out[..., 0] = np.clip(r - m * 255 * .9, 0, 255)
    out[..., 2] = np.clip(b - m * 255 * .9, 0, 255)
    rgba = np.dstack([out, (1 - m) * 255]).astype(np.uint8)
    rgba[(1 - m) < .08] = 0
    return Image.fromarray(rgba, 'RGBA')


sheet = key(Image.open(UI / 'me-parts-higgsfield-original.png'))
BOXES = {   # name -> rough box on the 1024 sheet, trimmed below
    'groove': (40, 35, 990, 245),
    'fill': (40, 255, 990, 455),
    'chip': (50, 465, 505, 615),
    'bar': (55, 620, 230, 925),
    'bar-today': (262, 620, 435, 925),
    'tip': (685, 670, 970, 885),
    'baseline': (40, 930, 990, 985),
}
for name, box in BOXES.items():
    part = sheet.crop(box)
    part = part.crop(part.getchannel('A').point(lambda v: 255 if v > 24 else 0).getbbox())
    part = part.resize((round(part.width / 2), round(part.height / 2)), Image.LANCZOS)
    part.save(OUT / f'{name}.webp', quality=92)
    print(name, part.size)
