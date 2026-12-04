"""ID card (2026-12-04): the frame for 9 slices and the six backgrounds the player picks.
in : assets/ui/idcard/idcard-frame-filled-user.png (the frame of job 93fa7d71 with its inside filled by the user,
     2026-12-04; was idcard-frame-higgsfield-original.png with a clear inside), idcard-bgs-higgsfield-original.png (job ce98a557)
out: assets/ui/idcard/idcard-frame.webp (magenta outside and inside made clear, cropped to the card),
     assets/ui/idcard/bg-<id>.webp (each tile, inset past its rounded corners)"""
import numpy as np
from PIL import Image
D = 'assets/ui/idcard/'

def magenta(a):
    r, g, b = a[..., 0].astype(int), a[..., 1].astype(int), a[..., 2].astype(int)
    return (r > 150) & (b > 150) & (g < 120) & (abs(r - b) < 90)

# frame
im = np.array(Image.open(D + 'idcard-frame-filled-user.png').convert('RGB'))
m = magenta(im)
# soften: alpha from how magenta a pixel is (anti-aliased edge)
r, g, b = [im[..., i].astype(float) for i in range(3)]
mag = np.clip(((r + b) / 2 - g - 60) / 120, 0, 1)
alpha = (1 - mag) * 255
alpha[m] = 0
ys, xs = np.where(alpha > 128)
y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
rgba = np.dstack([im, alpha]).astype(np.uint8)[y0:y1, x0:x1]
# despill magenta on the edge: pull red/blue toward green where partly clear
a = rgba[..., 3:4] / 255.0
rgb = rgba[..., :3].astype(float)
spill = np.minimum(rgb[..., 0], rgb[..., 2]) - rgb[..., 1]
fix = (a[..., 0] < .98) & (spill > 0)
rgb[fix, 0] -= spill[fix] * .6; rgb[fix, 2] -= spill[fix] * .6
rgba[..., :3] = np.clip(rgb, 0, 255).astype(np.uint8)
Image.fromarray(rgba).save(D + 'idcard-frame.webp', quality=92)
H, W = rgba.shape[:2]
print('frame', W, H)
# the window: the clear area inside, its plain edges (middle row/column)
inside = rgba[..., 3] < 20
mid_r, mid_c = H // 2, W // 2
row = inside[mid_r]; col = inside[:, mid_c]
L = np.argmax(row); R = W - np.argmax(row[::-1]); T = np.argmax(col); B = H - np.argmax(col[::-1])
print('window at middle: left', L, 'right', W - R, 'top', T, 'bottom', H - B)
# the corner pieces: how far the acorn (top-left) and the stamp circle (bottom-right) reach into the window
opaque = ~inside
# acorn: opaque pixels inside the window band near top-left
sub = opaque[T:, L:]
ys, xs = np.where(sub[:H // 2, :W // 2])
print('top-left bulge reaches x', L + xs.max() if len(xs) else None, 'y', T + ys.max() if len(ys) else None)
sub = opaque[:B, :R]
yy, xx = np.where(sub[H // 2:, W // 2:])
print('bottom-right bulge from x', W // 2 + xx.min(), 'y', H // 2 + yy.min())

# backgrounds
im = np.array(Image.open(D + 'idcard-bgs-higgsfield-original.png').convert('RGB'))
tiles = ~magenta(im)
def runs(v, minlen=200):
    out, start = [], None
    for i, x in enumerate(list(v) + [False]):
        if x and start is None: start = i
        if not x and start is not None:
            if i - start >= minlen: out.append((start, i))
            start = None
    return out
rows = runs(tiles.mean(1) > .3)
boxes = []
for ra, rb in rows:
    for ca, cb in runs(tiles[ra:rb].mean(0) > .3):
        boxes.append((slice(ra, rb), slice(ca, cb)))
names = ['paper', 'honey', 'leaves', 'stars', 'park', 'wood']
for name, (sy, sx) in zip(names, boxes):
    h, w = sy.stop - sy.start, sx.stop - sx.start
    k = int(min(h, w) * .05)   # past the rounded corners
    t = Image.fromarray(im[sy.start + k:sy.stop - k, sx.start + k:sx.stop - k])
    t.thumbnail((720, 720), Image.LANCZOS)
    t.save(D + f'bg-{name}.webp', quality=88)
    print(name, w, h, '->', t.size)

# the photo box and the underline from the first card (assets/ui/detective-id-card.webp, user request 2026-12-04: keep
# them), as drawn lines only (alpha from how dark a pixel is): the box is laid as 9 slices, the line stretched
old = np.array(Image.open('assets/ui/detective-id-card.webp').convert('RGB')).astype(float)
def lines_only(a, out, pad=0):
    lum = a.mean(2)
    alpha = np.clip((238 - lum) / (238 - 95), 0, 1) * 255
    rgba = np.zeros(a.shape[:2] + (4,), np.uint8)
    rgba[..., 0], rgba[..., 1], rgba[..., 2] = 74, 52, 38
    rgba[..., 3] = alpha.astype(np.uint8)
    Image.fromarray(rgba).save(D + out)
    Image.fromarray(rgba).save(D + out.replace('.png', '.webp'), lossless=True)
    print(out, a.shape[1], a.shape[0])
lines_only(old[178:574, 120:476], 'photo-box.png')
lines_only(old[266:288, 536:1036], 'underline.png')
