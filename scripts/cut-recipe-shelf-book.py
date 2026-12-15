# The recipe book on the kitchen shelf (scene-book-wide.webp), cut again from the two Higgsfield kitchens
# (user request 2026-12-15: the old cutout had a box of the old shelf round the ribbons and a pink rim).
# kitchen-props-higgsfield-original.png is the empty kitchen kitchen-higgsfield-original.png with the book drawn in:
# the book is the pixels that differ, the piece joined to the book's middle, holes filled, a 1px soft edge. Scaled to the wide kitchen
# (0.9214 = 1376/1792 x 1.2, as cut-recipe-wide.py) and placed where the old piece was (its top-left 625,340 in the
# original = 945,226 in kitchen-wide.webp); prints the new x, y, width, height for ART.kitchen.
import numpy as np
from PIL import Image, ImageFilter, ImageDraw

R = 'assets/places/recipe/'
a = np.asarray(Image.open(R + 'kitchen-props-higgsfield-original.png').convert('RGB')).astype(int)
o = np.asarray(Image.open(R + 'kitchen-higgsfield-original.png').convert('RGB')).astype(int)
X0, Y0, X1, Y1 = 600, 300, 860, 720          # round the book and its ribbons, in the original
d = np.abs(a[Y0:Y1, X0:X1] - o[Y0:Y1, X0:X1]).sum(2)
m = Image.fromarray(((d > 60) * 255).astype('uint8'))
m = m.filter(ImageFilter.MinFilter(3)).filter(ImageFilter.MaxFilter(3))     # specks away
m = m.filter(ImageFilter.MaxFilter(7)).filter(ImageFilter.MinFilter(7))     # gaps along the ink closed
ImageDraw.floodfill(m, (130, 200), 200)                                      # only the piece joined to the book's middle
m = Image.fromarray(((np.asarray(m) == 200) * 255).astype('uint8'))           # (the white book's edge and specks go)
f = m.copy(); ImageDraw.floodfill(f, (0, 0), 128)                           # holes filled: all not reached from outside
keep = np.asarray(f) != 128
ys, xs = np.where(keep)
bx0, by0, bx1, by1 = xs.min(), ys.min(), xs.max() + 1, ys.max() + 1
alpha = Image.fromarray((keep[by0:by1, bx0:bx1] * 255).astype('uint8')).filter(ImageFilter.GaussianBlur(0.7))
rgb = Image.fromarray(a[Y0 + by0:Y0 + by1, X0 + bx0:X0 + bx1].astype('uint8'))
piece = rgb.convert('RGBA'); piece.putalpha(alpha)
K = 1376 / 1792 * 1.2
w, h = round(piece.width * K), round(piece.height * K)
piece = piece.resize((w, h), Image.LANCZOS)
piece.save(R + 'scene-book-wide.webp', quality=92)
x = round(945 + (X0 + bx0 - 625) * K); y = round(226 + (Y0 + by0 - 340) * K)
print('x', x, 'y', y, 'width', w, 'height', h)
