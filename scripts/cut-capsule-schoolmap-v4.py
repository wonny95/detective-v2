# The time capsule case's school map v4 (Higgsfield job a92884a0-afba-4ee8-8627-482fdd33cbeb, eleven spots, 2026-12-09):
# the picture came with the numbers 1-11 written by the spots although the prompt said no numbers; the user chose to have
# them taken out by script ("스크립트로 지워 줘"). Each number's dark ink, only inside a small box around it, is masked and
# filled from the paint around it (OpenCV inpaint), then the game copy is saved at the old map's size.
#   python scripts/cut-capsule-schoolmap-v4.py
import cv2, numpy as np
from PIL import Image

SRC = 'assets/places/capsule/schoolmap-v4-higgsfield-original.png'
OUT = 'assets/places/capsule/schoolmap.webp'
# the numbers' centres in the 2400 x 1792 original and their half width, half height
NUMS = {1:(430, 1534, 30), 2:(985, 1526, 34), 3:(1572, 1531, 34), 4:(2111, 1529, 34), 5:(919, 670, 34), 6:(700, 896, 34),
        7:(1582, 454, 30), 8:(1731, 1293, 34), 9:(1637, 890, 34), 10:(2190, 1264, 58), 11:(2071, 497, 56)}
HH = 44

img = cv2.imread(SRC)
hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
mask = np.zeros(img.shape[:2], np.uint8)
for n, (cx, cy, hw) in NUMS.items():
    x0, x1, y0, y1 = cx - hw, cx + hw, cy - HH, cy + HH
    v = hsv[y0:y1, x0:x1, 2]
    mask[y0:y1, x0:x1] = (v < 95).astype(np.uint8) * 255   # the ink: near black (the paint around is light)
mask = cv2.dilate(mask, np.ones((7, 7), np.uint8))
out = cv2.inpaint(img, mask, 9, cv2.INPAINT_TELEA)
# the 9 sat across the gym path's top edge: the gap filled with the stretch of edge just left of it (grass, line and
# sand together), moved down the line's slope, its sides faded in
src = out[862:892, 1508:1596].astype(np.float32)
fade = np.ones(src.shape[1], np.float32); fade[:10] = np.linspace(0, 1, 10); fade[-10:] = np.linspace(1, 0, 10)
dst = out[866:896, 1596:1684].astype(np.float32)
out[866:896, 1596:1684] = (dst * (1 - fade[None, :, None]) + src * fade[None, :, None]).astype(np.uint8)
cv2.imwrite('assets/places/capsule/schoolmap-v4-clean.png', out)
import sys
if '--game' in sys.argv:   # once the user has seen the clean map
    Image.open('assets/places/capsule/schoolmap-v4-clean.png').resize((1168, 872), Image.LANCZOS).save(OUT, quality=90)
print('masked px', int((mask > 0).sum()))
