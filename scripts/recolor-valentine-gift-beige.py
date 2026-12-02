"""Recolour the brown inside of the gift box (gift-open.webp) to beige, keeping its shading; the pink rim stays.
Only inside the rim (box), any warm hue; shadows go to a warm tan, highlights to cream."""
import colorsys, sys
from PIL import Image

src, out = sys.argv[1], sys.argv[2]
im = Image.open(src).convert('RGBA')
px = im.load()
w, h = im.size
x0, y0, x1, y1 = [int(v) for v in sys.argv[3:7]] if len(sys.argv) > 6 else (22, 22, 298, 290)
base = colorsys.rgb_to_hls(163/255, 105/255, 74/255)[1]   # the plain floor
beige, shadow, cream = (236, 219, 190), (150, 118, 84), (252, 246, 234)
lo = .12   # lightness that maps to the darkest tan
lerp = lambda a, b, t: tuple(round(p + (q - p) * t) for p, q in zip(a, b))
for y in range(y0, y1):
    for x in range(x0, x1):
        r, g, b, a = px[x, y]
        if a == 0:
            continue
        hh, l, s = colorsys.rgb_to_hls(r/255, g/255, b/255)
        deg = hh * 360
        if not (deg <= 50 or deg >= 330):
            continue
        if l <= base:
            c = lerp(shadow, beige, max(0, (l - lo) / (base - lo)))
        else:
            c = lerp(beige, cream, min(1, (l - base) / (1 - base) * 1.4))
        px[x, y] = c + (a,)
im.save(out, 'WEBP', quality=92)
print('saved', out)
