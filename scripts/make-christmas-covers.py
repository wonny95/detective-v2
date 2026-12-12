"""Missing Christmas Star (Case 12) once solved (user request 2026-12-13), nothing drawn anew:
tree-lit-wide-api-original.jpg (2496x1664, the square at night, the gold star lit on top):
- the list card, cut round the whole tree from its star down -> tree-lit-cover.webp
- the review's first photo, the same cut, larger (the whole picture left the tree small) -> tree-lit-photo.webp
The card before it is solved stays tree-cover.jpg.
Run from the project folder: python -I scripts/make-christmas-covers.py   (Pillow only)"""
from PIL import Image

P = 'assets/places/christmas/'
im = Image.open(P + 'tree-lit-wide-api-original.jpg').convert('RGB')
h = 1300; w = round(h * 1.42); x0 = 1250 - w // 2; y0 = 0   # the tree about x 860-1640, its star at the top, its foot about y 1240
im.crop((x0, y0, x0 + w, y0 + h)).resize((800, 563), Image.LANCZOS).save(P + 'tree-lit-cover.webp', quality=88)
im.crop((x0, y0, x0 + w, y0 + h)).resize((1200, 845), Image.LANCZOS).save(P + 'tree-lit-photo.webp', quality=86)
print('tree-lit-cover.webp', (x0, y0, x0 + w, y0 + h), 'tree-lit-photo.webp')
