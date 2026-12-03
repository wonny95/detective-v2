# Cut the illustrated UI parts out of the magenta sheet (assets/ui/ui-parts-v2-higgsfield-original.png).
# Boxes are rough areas on the 2752x1536 sheet; each part is trimmed to its own pixels inside the box.
from PIL import Image
import numpy as np
import sys
SRC = 'assets/ui/ui-parts-v2-higgsfield-original.png'
OUT = 'assets/ui/parts/'
K = 1.0683
BOXES = {  # name: (x0, y0, x1, y1) in the 2576-wide preview coordinates
  'back':      (80, 60, 630, 610),
  'panel':     (690, 60, 2500, 610),
  'btn-cream': (80, 655, 850, 1000),
  'btn-green': (900, 655, 1670, 1000),
  'btn-honey': (1725, 655, 2500, 1000),
  'title':     (80, 1095, 1025, 1325),
  'tape':      (1070, 1095, 1690, 1325),
  'sticky':    (1755, 1030, 2120, 1385),
  'streak':    (2170, 1045, 2500, 1370),
}
im = np.array(Image.open(SRC).convert('RGB')).astype(float)
r, g, b = im[..., 0], im[..., 1], im[..., 2]
# magenta-ness: how much red+blue exceed green
m = np.clip(((r + b) / 2 - g - 60) / 90, 0, 1)
alpha = 1 - m
# despill: un-mix the magenta from edge pixels, then pull any remaining purple tint back to brown
M = np.array([255., 0., 255.])
a3 = np.clip(alpha, 0.15, 1)[..., None]
out = np.where(alpha[..., None] < 0.98, (im - (1 - a3) * M) / a3, im)
out = np.clip(out, 0, 255)
R, G, B = out[..., 0], out[..., 1], out[..., 2]
purple = (B > G + 8) & (R > G + 8)
out[..., 2] = np.where(purple, np.minimum(B, G * 0.85), B)
out[..., 0] = np.where(purple, np.minimum(R, G * 1.35 + 12), R)
rgba = np.dstack([np.clip(out, 0, 255), alpha * 255]).astype(np.uint8)
for name, (x0, y0, x1, y1) in BOXES.items():
    X0, Y0, X1, Y1 = [int(v * K) for v in (x0, y0, x1, y1)]
    a = alpha[Y0:Y1, X0:X1] > 0.5
    ys, xs = np.where(a)
    ty0, ty1, tx0, tx1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
    part = Image.fromarray(rgba[Y0 + ty0:Y0 + ty1, X0 + tx0:X0 + tx1])
    # heights picked so the border-image slices in index.html (60/62 for buttons and strips) keep the outline ~2px
    h = {'back': 160, 'streak': 96, 'sticky': 200, 'tape': 90, 'panel': 266}.get(name, 125)
    part = part.resize((round(part.width * h / part.height), h), Image.LANCZOS)
    part.save(OUT + name + '.webp', quality=90)
    print(name, part.size)

# the popup paper: the user's earlier tall paper panel (Higgsfield 68f66e93, one outline), whole picture trimmed
if True:
    im = np.array(Image.open('assets/ui/panel-paper-higgsfield-original.png').convert('RGB')).astype(float)
    r, g, b = im[..., 0], im[..., 1], im[..., 2]
    alpha = 1 - np.clip(((r + b) / 2 - g - 60) / 90, 0, 1)
    a3 = np.clip(alpha, 0.15, 1)[..., None]
    out = np.clip(np.where(alpha[..., None] < 0.98, (im - (1 - a3) * M) / a3, im), 0, 255)
    R, G, B = out[..., 0], out[..., 1], out[..., 2]
    purple = (B > G + 8) & (R > G + 8)
    out[..., 2] = np.where(purple, np.minimum(B, G * 0.85), B)
    out[..., 0] = np.where(purple, np.minimum(R, G * 1.35 + 12), R)
    ys, xs = np.where(alpha > 0.5)
    rgba = np.dstack([out, alpha * 255]).astype(np.uint8)[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    part = Image.fromarray(rgba)
    part = part.resize((480, round(part.height * 480 / part.width)), Image.LANCZOS)
    part.save(OUT + 'panel-paper.webp', quality=90)
    print('panel-paper', part.size)

# an empty round disc for the other round buttons (user decision 2026-12-03: erase the < from the back disc rather
# than drawing a new one): the dark chevron inside the outline is inpainted from the cream around it
if True:
    import cv2
    disc = np.array(Image.open(OUT + 'back.webp').convert('RGBA'))
    h, w = disc.shape[:2]
    rgb = cv2.cvtColor(disc[..., :3], cv2.COLOR_RGB2BGR)
    yy, xx = np.mgrid[:h, :w]
    inside = (xx - w / 2) ** 2 + (yy - h / 2) ** 2 < (w * 0.40) ** 2
    dark = (rgb.mean(axis=2) < 170) & inside
    mask = cv2.dilate(dark.astype(np.uint8) * 255, np.ones((7, 7), np.uint8))
    filled = cv2.inpaint(rgb, mask, 9, cv2.INPAINT_TELEA)
    disc[..., :3] = cv2.cvtColor(filled, cv2.COLOR_BGR2RGB)
    Image.fromarray(disc).save(OUT + 'disc.webp', quality=90)
    print('disc', (w, h))

# the popup paper, take 2 (user request 2026-12-03: the tall panel looked blurry): the wide paper card from the
# user's label sheet (Higgsfield b824d795), kept at full size so the popup only ever draws it smaller
if True:
    im = np.array(Image.open('assets/ui/paper-labels-higgsfield-original.png').convert('RGB')).astype(float)[30:440, 80:1180]
    r, g, b = im[..., 0], im[..., 1], im[..., 2]
    alpha = 1 - np.clip(((r + b) / 2 - g - 60) / 90, 0, 1)
    a3 = np.clip(alpha, 0.15, 1)[..., None]
    out = np.clip(np.where(alpha[..., None] < 0.98, (im - (1 - a3) * M) / a3, im), 0, 255)
    R, G, B = out[..., 0], out[..., 1], out[..., 2]
    purple = (B > G + 8) & (R > G + 8)
    out[..., 2] = np.where(purple, np.minimum(B, G * 0.85), B)
    out[..., 0] = np.where(purple, np.minimum(R, G * 1.35 + 12), R)
    ys, xs = np.where(alpha > 0.5)
    rgba = np.dstack([out, alpha * 255]).astype(np.uint8)[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    Image.fromarray(rgba).save(OUT + 'panel-wide.webp', quality=92)
    print('panel-wide', rgba.shape[1], rgba.shape[0])
