# Flame only for the streak chip (user ask 2026-12-04: no round frame). Takes the streak disc from the UI sheet
# (assets/ui/ui-parts-v2-higgsfield-original.png, same box as cut-ui-parts.py) and keeps just the flame:
# the cream disc is flood-filled from a circle inside its ring; the flame's dark outline stops the fill.
from PIL import Image, ImageFilter
import numpy as np
from collections import deque
SRC = 'assets/ui/ui-parts-v2-higgsfield-original.png'
OUT = 'assets/ui/parts/streak-flame.webp'
K = 1.0683
x0, y0, x1, y1 = [int(v * K) for v in (2170, 1045, 2500, 1370)]
im = np.array(Image.open(SRC).convert('RGB'))[y0:y1, x0:x1].astype(int)
H, W = im.shape[:2]
r, g, b = im[..., 0], im[..., 1], im[..., 2]
flame = ((r + g + b) < 420) | ((r - b) > 90)          # dark outline or orange/yellow fill
cy, cx, R = H / 2, W / 2, min(H, W) * 0.40            # inside the ring
yy, xx = np.mgrid[0:H, 0:W]
inside = (yy - cy) ** 2 + (xx - cx) ** 2 < R * R
gone = ~inside
q = deque(zip(*np.where(inside & ((yy - cy) ** 2 + (xx - cx) ** 2 > (R - 2) ** 2) & ~flame)))
for y, x in q: gone[y, x] = True
while q:
    y, x = q.popleft()
    for ny, nx in ((y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1)):
        if 0 <= ny < H and 0 <= nx < W and not gone[ny, nx] and not flame[ny, nx]:
            gone[ny, nx] = True; q.append((ny, nx))
alpha = Image.fromarray(np.where(gone, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.8))
part = Image.fromarray(im.astype(np.uint8)).convert('RGBA'); part.putalpha(alpha)
part = part.crop(part.getbbox())
h = 96
part = part.resize((round(part.width * h / part.height), h), Image.LANCZOS)
part.save(OUT, quality=90)
print(OUT, part.size)
