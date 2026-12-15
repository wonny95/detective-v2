# The recipe box on the kitchen worktable (scene-box-wide.webp), cut from the Gemini picture of the same wide kitchen
# with the box drawn on the table at the table's own angle (user request 2026-12-15: the old box, cut from the tall
# kitchen, was turned the wrong way and had a stray wall line at its corner; prompt design/recipe-box-table-prompt.txt).
# kitchen-wide-box-gemini-original.jpg is kitchen-wide-api-original.jpg with the box added: the box is the pixels that
# differ, the piece joined to the box's middle, holes filled; its soft shadow on the table kept as a faded edge.
# Scaled to kitchen-wide.webp (2752 wide: x 1.1026) and printed: x, y, width, height for ART.kitchen.
import numpy as np
from PIL import Image, ImageFilter, ImageDraw

R = 'assets/places/recipe/'
a = np.asarray(Image.open(R + 'kitchen-wide-box-gemini-original.jpg').convert('RGB')).astype(int)
o = np.asarray(Image.open(R + 'kitchen-wide-api-original.jpg').convert('RGB')).astype(int)
X0, Y0, X1, Y1 = 1500, 650, 2050, 1050            # round the box and its shadow, in the 2496-wide pictures
d = np.abs(a[Y0:Y1, X0:X1] - o[Y0:Y1, X0:X1]).sum(2)
m = Image.fromarray(((d > 60) * 255).astype('uint8'))
m = m.filter(ImageFilter.MinFilter(3)).filter(ImageFilter.MaxFilter(3))
m = m.filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.MinFilter(9))
ys, xs = np.where(np.asarray(m) > 0)
cx, cy = int(np.median(xs)), int(np.median(ys))
ImageDraw.floodfill(m, (cx, cy), 200)
m = Image.fromarray(((np.asarray(m) == 200) * 255).astype('uint8'))
f = m.copy(); ImageDraw.floodfill(f, (0, 0), 128)
hard = np.asarray(f) != 128
# the shadow: a little round the box, as strong as it differs (soft), so it fades into the table
near = np.asarray(Image.fromarray((hard * 255).astype('uint8')).filter(ImageFilter.MaxFilter(25))) > 0
soft = np.clip((d - 10) / 50, 0, 1) * near
alpha = np.maximum(hard.astype(float), soft)
ys, xs = np.where(alpha > .02)
bx0, by0, bx1, by1 = xs.min(), ys.min(), xs.max() + 1, ys.max() + 1
A = Image.fromarray((alpha[by0:by1, bx0:bx1] * 255).astype('uint8')).filter(ImageFilter.GaussianBlur(0.7))
piece = Image.fromarray(a[Y0 + by0:Y0 + by1, X0 + bx0:X0 + bx1].astype('uint8')).convert('RGBA'); piece.putalpha(A)
K = 2752 / 2496
w, h = round(piece.width * K), round(piece.height * K)
piece.resize((w, h), Image.LANCZOS).save(R + 'scene-box-wide.webp', quality=92)
print('x', round((X0 + bx0) * K), 'y', round((Y0 + by0) * K), 'width', w, 'height', h)
