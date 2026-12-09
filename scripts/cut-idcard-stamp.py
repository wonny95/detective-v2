"""The ID card's stamp (user pick 2026-12-10, "생쥐 발자국으로": the cheese inside a CSS ring looked odd): a red ink ring
with a mouse paw, drawn whole (assets/ui/idcard/stamp-paw-higgsfield-original.png, nano_banana_3 2K 1:1, job 231ab57e,
the ID card ff14130a as style reference). Cut like the cheese icon: alpha by how magenta a pixel is, the magenta taken
out of the edge colours, specks outside the stamp dropped, a tight square, 240 x 240.
usage: python -I scripts/cut-idcard-stamp.py   → assets/ui/idcard/stamp-paw.png / .webp
"""
import numpy as np
from PIL import Image, ImageFilter

im = np.asarray(Image.open('assets/ui/idcard/stamp-paw-higgsfield-original.png').convert('RGB')).astype(float)
r, g, b = im[..., 0], im[..., 1], im[..., 2]
mag = np.clip((np.minimum(r, b) - g) / 255, 0, 1)
mag = np.clip((mag - .25) / .5, 0, 1)
alpha = 1 - mag
a = np.maximum(alpha, 1e-3)[..., None]
rgb = np.clip((im - (1 - a) * np.array([255, 0, 255])) / a, 0, 255)
solid = Image.fromarray(((alpha > .5) * 255).astype(np.uint8)).filter(ImageFilter.MinFilter(9)).filter(ImageFilter.MaxFilter(9))
bx0, by0, bx1, by1 = solid.getbbox()
keep = np.zeros_like(alpha); keep[max(0, by0 - 12):by1 + 12, max(0, bx0 - 12):bx1 + 12] = 1
alpha = alpha * keep
out = Image.fromarray(np.dstack([rgb, alpha * 255]).astype(np.uint8), 'RGBA')
x0, y0, x1, y1 = out.getbbox()
side = max(x1 - x0, y1 - y0)
sq = Image.new('RGBA', (side, side))
sq.paste(out.crop((x0, y0, x1, y1)), ((side - (x1 - x0)) // 2, (side - (y1 - y0)) // 2))
st = sq.resize((240, 240), Image.LANCZOS)
st.save('assets/ui/idcard/stamp-paw.png', optimize=True)
st.save('assets/ui/idcard/stamp-paw.webp', quality=90)
print('stamp', (x0, y0, x1, y1))
