# Cuts the flat building fronts (lost kitten case, street view) out of the two magenta sheets. Run from the project folder.
from PIL import Image, ImageFilter
import numpy as np
DIR = 'assets/places/lostchild/'
# sheet, where the columns are split, where the second row starts (part of the height), names row by row
SHEETS = [(DIR + 'shopfronts-gemini-original.jpg', [0, 1/3, 2/3, 1], .498, ['books', 'toys', 'cafe', 'flowers', 'post', 'bank']),
          (DIR + 'housefronts-gemini-original.jpg', [0, .2627, .5003, .7398, 1], .535, ['school', 'library', 'bakery', 'hospital', 'house1', 'house2', 'house3', 'house4'])]
for sheet, cuts, mid, names in SHEETS:
    src = Image.open(sheet).convert('RGB'); W, H = src.size
    a = np.array(src).astype(float); r, g, b = a[..., 0], a[..., 1], a[..., 2]
    key = np.clip((np.minimum(r, b) - g - 40) / 130, 0, 1)             # 1 = background, 0 = building, between = edge
    key[(np.abs(r - b) > 70) & (key < .9)] = 0                         # pink-ish flowers, red paint
    alpha = Image.fromarray(((1 - key) * 255).astype('uint8')).filter(ImageFilter.MinFilter(3))
    edge = np.array(Image.fromarray(((key > .5) * 255).astype('uint8')).filter(ImageFilter.MaxFilter(9))) > 0
    lim = g + 12; spill = edge & (r > lim) & (b > lim)                 # no magenta rim
    a[..., 0] = np.where(spill, np.minimum(r, lim), r); a[..., 2] = np.where(spill, np.minimum(b, lim), b)
    full = Image.fromarray(a.astype('uint8')); full.putalpha(alpha); rows2 = [0, int(H * mid), H]
    for i, n in enumerate(names):
        cols = len(cuts) - 1; y = i // cols; x, x2 = int(cuts[i % cols] * W), int(cuts[i % cols + 1] * W)
        im = full.crop((x, rows2[y], x2, rows2[y + 1])); m = np.array(im)[..., 3] > 128
        cs, rs = np.where(m.sum(0) > 12)[0], np.where(m.sum(1) > 3)[0]; im = im.crop((cs[0], rs[0], cs[-1] + 1, rs[-1] + 1))
        w = min(600, im.width); im = im.resize((w, round(w * im.height / im.width)), Image.LANCZOS)
        im.save(f'design/lost-child-walk/front-{n}.webp', quality=90); print(n, im.size)
