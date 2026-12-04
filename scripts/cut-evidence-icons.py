# Candidate icons for the interrogation evidence chip (user ask 2026-12-04), cut from two Higgsfield magenta sheets
# in assets/ui/evidence-icon/: the speech bubbles (3x2) and the UI icon sheet's stamp and folder (4x3).
from PIL import Image
import numpy as np
D = 'assets/ui/evidence-icon/'
def key(src):
    im = np.array(Image.open(D + src).convert('RGB')).astype(float)
    r, g, b = im[..., 0], im[..., 1], im[..., 2]
    a = 1 - np.clip(((r + b) / 2 - g - 60) / 90, 0, 1)
    M = np.array([255., 0., 255.]); a3 = np.clip(a, .15, 1)[..., None]
    out = np.clip(np.where(a[..., None] < .98, (im - (1 - a3) * M) / a3, im), 0, 255)
    return np.dstack([out, a * 255]).astype(np.uint8)
def cut(rgba, cols, rows, c, r, name, h=96):
    H, W = rgba.shape[:2]; cw, ch = W / cols, H / rows
    cell = rgba[int(r * ch):int((r + 1) * ch), int(c * cw):int((c + 1) * cw)]
    ys, xs = np.where(cell[..., 3] > 128)
    part = Image.fromarray(cell[ys.min():ys.max() + 1, xs.min():xs.max() + 1])
    part = part.resize((round(part.width * h / part.height), h), Image.LANCZOS)
    part.save(D + name + '.webp', quality=90); print(name, part.size)
b = key('bubbles-higgsfield-original.png')
for (c, r), n in {(0, 0):'bubble-two', (1, 0):'bubble-dots', (2, 0):'bubble-honey', (2, 1):'bubble-quote'}.items(): cut(b, 3, 2, c, r, n)
s = key('stamps-higgsfield-original.png')
cut(s, 4, 3, 1, 2, 'stamp-check'); cut(s, 4, 3, 3, 0, 'folder')
