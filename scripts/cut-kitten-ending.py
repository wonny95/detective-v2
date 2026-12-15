"""Lost kitten case ending (user request 2026-12-15: Poppy hands her mother the bouquet she held in the flower shop,
then the camera goes to her mother, overjoyed with it): one Gemini picture a pose, cut out the way cut-lostchild.py
cuts the sheets (Poppy on green: her hat is pink; her mother on magenta), 700 tall with a 3% margin.
  assets/characters/poppy-give-gemini-original.png  -> poppy-give.webp
  assets/characters/pebble-bouquet-gemini-original.png -> pebble-bouquet.webp
Run from the project folder: python -I scripts/cut-kitten-ending.py [name ...]   (Pillow, numpy)"""
from PIL import Image, ImageFilter
import numpy as np, sys, os
C = 'assets/characters/'
POSES = {'poppy-give': 'g', 'poppy-glad': 'g', 'pebble-bouquet': 'm'}   # poppy-glad: her paws empty once it is given
def keyed(path, bg):
    a = np.array(Image.open(path).convert('RGB')).astype(float); r, g, b = a[..., 0], a[..., 1], a[..., 2]
    k = np.clip(((np.minimum(r, b) - g) if bg == 'm' else (g - np.maximum(r, b))) - 40, 0, 140) / 140; al = 1 - k
    back = np.array([255, 0, 255] if bg == 'm' else [0, 255, 0]); out = (a - back * k[..., None]) / np.maximum(al, .02)[..., None]
    edge = np.array(Image.fromarray(((k > .4) * 255).astype('uint8')).filter(ImageFilter.MaxFilter(7))) > 0   # no coloured rim
    if bg == 'm': lim = out[..., 1] + 14; out[..., 0] = np.where(edge, np.minimum(out[..., 0], lim + 20), out[..., 0]); out[..., 2] = np.where(edge, np.minimum(out[..., 2], lim), out[..., 2])
    else: out[..., 1] = np.where(edge, np.minimum(out[..., 1], np.maximum(out[..., 0], out[..., 2])), out[..., 1])
    return np.dstack([np.clip(out, 0, 255), al * 255]).astype('uint8')
for name in sys.argv[1:] or [n for n in POSES if os.path.exists(f'{C}{n}-gemini-original.png')]:
    s = keyed(f'{C}{name}-gemini-original.png', POSES[name]); on = s[..., 3] > 40
    ys, xs = np.where(on); p = Image.fromarray(s[ys.min():ys.max() + 1, xs.min():xs.max() + 1]); m = round(p.height * .03)
    f = Image.new('RGBA', (p.width + 2 * m, p.height + 2 * m)); f.paste(p, (m, m))
    f = f.resize((round(f.width * 700 / f.height), 700), Image.LANCZOS); f.save(f'{C}{name}.webp', quality=92); print(name, f.size)
