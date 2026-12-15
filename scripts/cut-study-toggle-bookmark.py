"""Cut the study tab's toggle (option 1) and bookmark (option 1) from the Higgsfield sheet (job 11cd3c09).

User pick 2026-12-04: toggle 1 and bookmark 1. The bookmark came out too long, so it is shortened here
(user: "짧게 너가 수정해줄 수 있어? 힉스필드 말고"): the top band and the notched bottom are kept and the
straight middle is taken out, so the outline still joins up.
Magenta (#FF00FF) is keyed out with a soft edge and the pink fringe is pulled back toward the ink colour.
"""
from pathlib import Path
import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / 'assets/ui/study/toggle-bookmark-higgsfield-original.png'
OUT = ROOT / 'assets/ui/study'

im = np.array(Image.open(SRC).convert('RGB')).astype(float)


def keyed(box):
    x0, y0, x1, y1 = box
    rgb = im[y0:y1, x0:x1].copy()
    r, g, b = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    # how much magenta is mixed in: red and blue above green (ink, cream and honey have blue at or under green)
    m = np.clip((np.minimum(r, b) - g - 12) / 150, 0, 1)
    m[m > .9] = 1
    alpha = 1 - m
    # unmix: take the magenta share out so the fringe turns back into the ink colour
    mag = np.array([255., 0., 255.])
    keep = alpha > .02
    rgb[keep] = (rgb[keep] - m[keep, None] * mag) / alpha[keep, None]
    return np.dstack([np.clip(rgb, 0, 255), alpha * 255]).astype(np.uint8)


def edges(a, y):
    xs = np.where(a[y, :, 3] > 128)[0]
    return xs.min(), xs.max()


def trim(a):
    ys, xs = np.where(a[..., 3] > 8)
    return a[ys.min():ys.max() + 1, xs.min():xs.max() + 1]


def save(a, name):
    Image.fromarray(a, 'RGBA').save(OUT / name, 'WEBP', quality=92, method=6)
    print(name, a.shape[1], 'x', a.shape[0])




def narrower(a, x0, cut=70, blend=6):
    """A shorter toggle (user request 2026-12-15: 가로로 너무 길어서 좀 줄이고싶어): `cut` columns of the straight track
    from x0 on are taken out, as the bookmark's middle was, and the two sides meet over `blend` px."""
    left, right = a[:, :x0 + blend].astype(float), a[:, x0 + cut:].astype(float)
    w = np.linspace(0, 1, blend)[None, :, None]
    seam = left[:, -blend:] * (1 - w) + right[:, :blend] * w
    return np.concatenate([left[:, :-blend], seam, right[:, blend:]], axis=1).astype(np.uint8)


# the straight track lies between the knob and the round end: x 130-240 when off (knob left), 60-180 when on
save(narrower(trim(keyed((48, 96, 368, 226))), 150), 'toggle-off.webp')


def no_dot(a, cx=158, cy=58, r=20, shift=40):
    """The drawn dot on the ON track (user request 2026-12-05: 점 가려줘): painted over with the track a little to its
    left on the same rows, the edge blended over a few px."""
    a = a.copy()
    ys, xs = np.mgrid[0:a.shape[0], 0:a.shape[1]]
    d = np.hypot(xs - cx, ys - cy)
    w = np.clip((r - d) / 4, 0, 1)[..., None]
    src = np.roll(a, shift, axis=1).astype(float)
    a[..., :3] = (a[..., :3] * (1 - w) + src[..., :3] * w).astype(np.uint8)
    return a


save(narrower(no_dot(trim(keyed((48, 266, 368, 394)))), 80), 'toggle-on.webp')

TARGET = 190   # px tall after shortening (was about 330)
INK = np.array([74., 54., 40.])   # #4A3628


def thicker(a, grow=5):
    """A heavier outline, as heavy as the ▶ disc's beside it (user request 2026-12-07: 재생 원형 라인 두께와 일치): the
    dark ink is spread by a max filter (grow px wide) and laid over the picture, so the line widens both ways."""
    from PIL import ImageFilter
    pad = grow
    a = np.pad(a, ((pad, pad), (pad, pad), (0, 0)))
    f = a.astype(float)
    lum = f[..., :3].mean(2)
    ink = np.clip((140 - lum) / 70, 0, 1) * (f[..., 3] / 255)
    spread = np.array(Image.fromarray((ink * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(grow))).astype(float) / 255
    al = f[..., 3] / 255
    out_a = spread + al * (1 - spread)
    rgb = (INK * spread[..., None] + f[..., :3] * al[..., None] * (1 - spread[..., None])) / np.maximum(out_a, 1e-6)[..., None]
    return np.dstack([np.clip(rgb, 0, 255), out_a * 255]).astype(np.uint8)

for name, box in (('bookmark-off.webp', (46, 524, 198, 862)), ('bookmark-on.webp', (214, 524, 366, 862))):
    a = trim(keyed(box))
    h = a.shape[0]
    # join where the two sides line up: a top row and a lower row (the cut out part between them) with the
    # same left and right outline; of those, the cut nearest to TARGET tall
    best = None
    for top in range(55, 95):
        lt, rt = edges(a, top)
        for low in range(top + 60, h - 110):
            lb, rb = edges(a, low)
            err = abs(lt - lb) + abs(rt - rb) + abs((top + h - low) - TARGET) / 20
            if best is None or err < best[0]:
                best = (err, top, low)
    _, top, low = best
    short = np.concatenate([a[:top], a[low:]])
    print(name, 'join', top, low)
    save(trim(thicker(short)), name)
