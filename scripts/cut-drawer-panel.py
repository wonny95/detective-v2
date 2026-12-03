"""The drawer's paper (user pick 2026-12-03: the paper panel coming up out of the bottom menu, no dark line at its sides
or bottom): the top of assets/ui/parts/panel-wide.webp with its side and bottom edges cut away -> assets/ui/parts/panel-top.webp
Run: python -I scripts/cut-drawer-panel.py   (Pillow only)
"""
from PIL import Image
im = Image.open('assets/ui/parts/panel-wide.webp')
im.crop((17, 0, im.width - 17, 300)).save('assets/ui/parts/panel-top.webp', quality=92, method=6)
