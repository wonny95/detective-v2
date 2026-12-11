# Cuts the painted snow, plants and street lamp (lost kitten case, street view) out of the magenta sheet. Run from the project folder.
from PIL import Image, ImageFilter
import numpy as np
src = Image.open('assets/places/lostchild/streetsnow-gemini-original.jpg').convert('RGB'); W, H = src.size
a = np.array(src).astype(float); r, g, b = a[..., 0], a[..., 1], a[..., 2]
key = np.clip((np.minimum(r, b) - g - 40) / 130, 0, 1)
alpha = Image.fromarray(((1 - key) * 255).astype('uint8')).filter(ImageFilter.MinFilter(3))
edge = np.array(Image.fromarray(((key > .5) * 255).astype('uint8')).filter(ImageFilter.MaxFilter(9))) > 0
lim = g + 12; spill = edge & (r > lim) & (b > lim)                 # no magenta rim
a[..., 0] = np.where(spill, np.minimum(r, lim), r); a[..., 2] = np.where(spill, np.minimum(b, lim + 8), b)
full = Image.fromarray(a.astype('uint8')); full.putalpha(alpha)
# name: the box it stands in (parts of the sheet), the longest side it is saved with
BOX = {'bank': ((.05, .10, .75, .24), 1024), 'heap1': ((.03, .28, .293, .485), 360), 'heap2': ((.30, .32, .585, .485), 360), 'heap3': ((.59, .35, .77, .485), 300),
       'bush': ((.06, .53, .26, .78), 320), 'hedge': ((.29, .57, .59, .78), 360), 'tree': ((.61, .49, .75, .79), 360),
       'patch1': ((.03, .83, .293, .95), 320), 'patch2': ((.30, .81, .585, .97), 320), 'patch3': ((.59, .83, .77, .95), 256), 'lamp': ((.78, .03, .97, .98), 960)}
for n, ((x0, y0, x1, y1), big) in BOX.items():
    im = full.crop((int(x0 * W), int(y0 * H), int(x1 * W), int(y1 * H))); m = np.array(im)[..., 3] > 128
    cs, rs = np.where(m.sum(0) > 3)[0], np.where(m.sum(1) > 3)[0]; im = im.crop((cs[0], rs[0], cs[-1] + 1, rs[-1] + 1))
    if n == 'bank':                                                 # joined end to end: no outline below, and the ends run into each other
        im = im.crop((6, 0, im.width - 6, im.height - 22)); p = np.array(im).astype(float); p[..., :3] *= p[..., 3:] / 255; f = 170; k = np.linspace(0, 1, f)[None, :, None]
        head = p[:, :f] * k + p[:, -f:] * (1 - k); p = np.concatenate([head, p[:, f:-f]], 1); p[..., :3] /= np.maximum(p[..., 3:], 1) / 255; im = Image.fromarray(np.clip(p, 0, 255).astype('uint8'))
    k = big / max(im.size); im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS) if k < 1 else im
    im.save(f'design/lost-child-walk/snow-{n}.webp', quality=90); print(n, im.size, np.array(im)[im.height // 2, im.width // 2])
