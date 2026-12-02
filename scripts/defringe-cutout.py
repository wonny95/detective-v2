"""Edge clean-up for a cutout: every half-transparent pixel takes the colour of the nearby fully opaque pixels (the
drawing's own outline), its transparency kept; so the background the cutout was taken from (light) no longer shows as
a thin light line around it. The drawing's opaque pixels are not touched."""
import sys
import numpy as np
from PIL import Image

def defringe(src, dst):
    a = np.array(Image.open(src).convert('RGBA')).astype(np.float64)
    al = a[..., 3]
    known = al == 255
    rgb = a[..., :3].copy()
    semi = (al > 0) & (al < 255)
    todo = semi.copy()
    # grow the opaque colours outward one ring at a time (average of the known neighbours)
    for _ in range(12):
        if not todo.any(): break
        acc = np.zeros_like(rgb); cnt = np.zeros(al.shape)
        for dy in (-1, 0, 1):
            for dx in (-1, 0, 1):
                if dy == dx == 0: continue
                k = np.roll(np.roll(known, dy, 0), dx, 1)
                c = np.roll(np.roll(rgb, dy, 0), dx, 1)
                acc += c * k[..., None]; cnt += k
        grow = todo & (cnt > 0)
        rgb[grow] = acc[grow] / cnt[grow][:, None]
        known = known | grow
        todo = todo & ~grow
    out = a.copy()
    out[semi, :3] = rgb[semi]
    # the faint ring left apart from the drawing (alpha under 32, or never reached from the outline): gone
    stray = semi & (todo | (al < 32))
    out[stray, 3] = 0
    Image.fromarray(out.round().clip(0, 255).astype(np.uint8)).save(dst)
    return int(semi.sum())

if __name__ == '__main__':
    for path in sys.argv[1:]:
        print(path, 'edge pixels recoloured:', defringe(path, path))
