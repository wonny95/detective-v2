"""The cheese icon (the game's money since 2026-12-10, was the acorn; user pick C안): cut from its Higgsfield original
(assets/ui/icons-v2-cheese-higgsfield-original.png, nano_banana_3 2K, job 43b25115, the icons-v2 sheet as style
reference) the way the icons-v2 sheet was: alpha by how magenta a pixel is, the magenta taken out of the edge colours,
specks taken off (the box found on the mask opened by 9 px), a square with 4 px margin, 160 x 160.
usage: python -I scripts/cut-cheese-icon.py [out-name]   (default cheese → assets/ui/icons-v2/cheese.png / .webp)
"""
import sys
import numpy as np
from PIL import Image
from PIL import ImageFilter

name = sys.argv[1] if len(sys.argv) > 1 else 'cheese'
im = np.asarray(Image.open('assets/ui/icons-v2-cheese-higgsfield-original.png').convert('RGB')).astype(float)
r, g, b = im[..., 0], im[..., 1], im[..., 2]
# magenta-ness: red and blue high, green low
mag = np.clip((np.minimum(r, b) - g) / 255, 0, 1)
mag = np.clip((mag - .25) / .5, 0, 1)
alpha = 1 - mag
# take the magenta out of the half-covered edge: un-mix from pure magenta (255, 0, 255)
a = np.maximum(alpha, 1e-3)[..., None]
rgb = np.clip((im - (1 - a) * np.array([255, 0, 255])) / a, 0, 255)
# specks off: the box is found on the solid mask opened (min then max) by 9 px, and nothing outside it is kept
solid = Image.fromarray(((alpha > .5) * 255).astype(np.uint8)).filter(ImageFilter.MinFilter(9)).filter(ImageFilter.MaxFilter(9))
bx0, by0, bx1, by1 = solid.getbbox()
keep = np.zeros_like(alpha); keep[max(0, by0 - 12):by1 + 12, max(0, bx0 - 12):bx1 + 12] = 1
alpha = alpha * keep
out = Image.fromarray(np.dstack([rgb, alpha * 255]).astype(np.uint8), 'RGBA')
x0, y0, x1, y1 = out.getbbox()
side = max(x1 - x0, y1 - y0)
sq = Image.new('RGBA', (side, side))
sq.paste(out.crop((x0, y0, x1, y1)), ((side - (x1 - x0)) // 2, (side - (y1 - y0)) // 2))
icon = Image.new('RGBA', (160, 160))
icon.paste(sq.resize((152, 152), Image.LANCZOS), (4, 4))
icon.save(f'assets/ui/icons-v2/{name}.png', optimize=True)
icon.save(f'assets/ui/icons-v2/{name}.webp', quality=90)
print(name, (x0, y0, x1, y1))
