# Cuts Dalton's front, side and back views out of the turnaround sheet for the town map (all at one scale, boots on one line).
from PIL import Image, ImageDraw, ImageFilter
import numpy as np
sheet = Image.open('assets/characters/dalton-turnaround-gemini-original.jpg').convert('RGB')
mark = sheet.copy(); KEY = (0, 255, 0)
for p in [(5, 5), (2490, 5), (5, 1658), (2490, 1658), (930, 800), (1620, 1200)]:
    ImageDraw.floodfill(mark, p, KEY, thresh=40)
solid = ~(np.array(mark) == KEY).all(2)
# the side view's nose and the back view's ear share a few columns, so each figure is picked up by flooding from its jacket
parts = Image.fromarray((solid * 255).astype('uint8')).copy()
for k, p in enumerate([(300, 950), (1170, 950), (1990, 950)]): ImageDraw.floodfill(parts, p, 60 * (k + 1))
parts = np.array(parts); masks = [parts == 60 * (k + 1) for k in range(3)]
rows = np.where((masks[0] | masks[1] | masks[2]).any(1))[0]; top, bottom = rows[0], rows[-1] + 1
H = 520
for name, m in zip(['front', 'side', 'back'], masks):
    cols = np.where(m.any(0))[0]; a, b = cols[0], cols[-1] + 1
    alpha = Image.fromarray((m * 255).astype('uint8')).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1))
    im = sheet.copy(); im.putalpha(alpha); im = im.crop((a, top, b, bottom)); im = im.resize((round(im.width * H / im.height), H), Image.LANCZOS)
    im.save(f'assets/characters/dalton-map-{name}.webp', quality=90); print(name, im.size)
