# The review rows' save button (user pick 2026-12-18: ＋ → －, design/review-save-options.html 1-a).
# Drawn to match the ▶ icon (assets/ui/icons/play.webp): its honey fill with its texture, its dark brown outline.
#   assets/ui/icons/plus.webp      honey ＋ on the cream round button (not saved)
#   assets/ui/icons/minus.webp     cream － on the honey round button (saved)
#   assets/ui/buttons/round-honey.webp  round-cream.webp recoloured honey
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
play = np.asarray(Image.open('assets/ui/icons/play.webp').convert('RGBA')).astype(float)
inner = (play[..., 3] > 250) & (play[..., :3].mean(2) > 140)
ys, xs = np.where(inner)
tex = play[ys.min() + 40:ys.min() + 100, xs.min() + 30:xs.min() + 90, :3]          # a patch of the honey fill
line = np.array([66, 44, 32.])
S = 200
def shape(arms):
    m = Image.new('L', (S * 4, S * 4), 0); d = ImageDraw.Draw(m); r = 26 * 4
    for (x0, y0, x1, y1) in arms: d.rounded_rectangle((x0 * 4, y0 * 4, x1 * 4, y1 * 4), r, fill=255)
    return m.resize((S, S), Image.LANCZOS)
def icon(arms, fill_rgb, out):
    outer = np.asarray(shape([(a - 9, b - 9, c + 9, e + 9) for a, b, c, e in arms])).astype(float) / 255
    core = np.asarray(shape(arms)).astype(float) / 255
    reps = (S // tex.shape[0] + 1, S // tex.shape[1] + 1, 1)
    t = np.tile(tex, reps)[:S, :S]
    fill = t if fill_rgb is None else t / t.mean((0, 1)) * np.array(fill_rgb)
    rgb = line * (1 - core[..., None]) + fill * core[..., None]
    a = np.dstack([rgb.clip(0, 255), outer * 255]).astype(np.uint8)
    Image.fromarray(a).save(out, quality=95)
plus = [(76, 22, 124, 178), (22, 76, 178, 124)]
minus = [(22, 76, 178, 124)]
icon(plus, None, 'assets/ui/icons/plus.webp')
icon(minus, (250, 242, 226), 'assets/ui/icons/minus.webp')
# honey round button: keep the cream button's light and shade, move its colour to the ▶'s honey
rc = np.asarray(Image.open('assets/ui/buttons/round-cream.webp').convert('RGBA')).astype(float)
lum = rc[..., :3].mean(2, keepdims=True)
cream = (lum > 150)
honey = np.array([236, 190, 96.])
out = rc.copy()
out[..., :3] = np.where(cream, honey * (lum / 225.0), rc[..., :3])
Image.fromarray(out.clip(0, 255).astype(np.uint8)).save('assets/ui/buttons/round-honey.webp', quality=95)
