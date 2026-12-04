"""Put the user's own rabbit cutout (2026-12-04, "토끼 누끼 땄어 이걸로 넣어줘") on the shared player canvas.

It is the same drawing as before, cut more cleanly. It is scaled and placed where it lines up best with the
earlier player-rabbit (found by search: 279 x 677 at 51, 7 on the 380 x 690 canvas), so the outfit pieces still fit.
The .png copies are twice that size (760 x 1380), where the cutout goes in at its own size (558 x 1354 at 102, 14).
The head layer (drawn again over clothes) is the new picture inside the earlier head layer's outline, grown 4 px.
Run it once: it reads the earlier head .png from git (it writes over it).
"""
from pathlib import Path
import numpy as np
from PIL import Image

D = Path(__file__).resolve().parent.parent / 'assets/characters/player'
src = Image.open(D / 'src/player-rabbit-user-cut.webp').convert('RGBA')
body = Image.new('RGBA', (760, 1380), (0, 0, 0, 0))
body.alpha_composite(src, (102, 14))

# the earlier outline, grown by a few pixels: the new cut's cheeks reach a little past it
from PIL import ImageFilter
old_head = Image.open(D / 'player-rabbit-head.png').getchannel('A').filter(ImageFilter.MaxFilter(9))
old_head = np.array(old_head).astype(float) / 255
h = np.array(body).astype(float)
h[..., 3] *= old_head
head = Image.fromarray(h.astype(np.uint8), 'RGBA')

for im, name in ((body, 'player-rabbit'), (head, 'player-rabbit-head')):
    im.save(D / f'{name}.png')
    im.resize((380, 690), Image.LANCZOS).save(D / f'{name}.webp', 'WEBP', quality=92, method=6)
    print(name, im.size)
