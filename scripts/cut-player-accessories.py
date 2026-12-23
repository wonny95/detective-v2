"""꾸미기's 소품 (user request 2026-12-23): eight pieces cut from player-accessories-v1-higgsfield-original.png (flat magenta).

The character's pose never changes (arms hanging down), so a piece is worn on the body (two bags, a camera), or held:
- 'hand' (magnifier, basket, lantern, umbrella): the game draws it behind the body, and once more in front but only below
  the fingertips (HAND_LINE), so the hand and any sleeve cover the grip;
- 'back' (balloon): behind the body only, its string drawn out longer so that the balloon floats beside the ears.
A bag on the body loses the back half of its strap (it would be behind the body); its card in the shop keeps the whole one.
Writes outfit/acc-<id>.webp (and acc-<id>-card.webp) and prints w and at (% of the shared 760x1380 canvas) for index.html.
Run from the project folder: python scripts/cut-player-accessories.py
"""
from PIL import Image, ImageDraw, ImageFilter
import numpy as np
P = 'assets/characters/player/'
W, H = 760, 1380
K = 2496 / 2352                      # the boxes below were read on a 2352-wide view of the sheet
a = np.asarray(Image.open(P + 'player-accessories-v1-higgsfield-original.png').convert('RGB')).astype(float)
m = np.clip((np.clip(np.minimum(a[..., 0], a[..., 2]) - a[..., 1], 0, 255) / 255 - .04) / .9, 0, 1)   # how much magenta
al = 1 - m
rgb = np.clip((a - np.array([255, 0, 255]) * m[..., None]) / np.maximum(al, .05)[..., None], 0, 255)
sheet = Image.fromarray(np.dstack([rgb, al * 255]).astype('uint8'), 'RGBA')

def cut(box, erase=None):
    x0, y0, x1, y1 = [round(v * K) for v in box]; c = sheet.crop((x0, y0, x1, y1))
    if erase:
        k = Image.new('L', c.size, 255); ImageDraw.Draw(k).polygon([(x * K - x0, y * K - y0) for x, y in erase], fill=0)
        k = np.asarray(k.filter(ImageFilter.GaussianBlur(.8))).astype(float) / 255
        c.putalpha(Image.fromarray((np.asarray(c.getchannel('A')) * k).astype('uint8')))
    return c
def trim(c):
    bb = c.getchannel('A').point(lambda v: 255 if v > 8 else 0).getbbox(); return c.crop(bb), bb
def save(c, name): c.save(P + f'outfit/acc-{name}.webp', quality=92, method=6)
def card(c, name):
    c = trim(c)[0]; k = 300 / max(c.size); save(c.resize((round(c.width * k), round(c.height * k)), Image.LANCZOS), name + '-card')

# worn: the box on the sheet, the strap's back half to erase, the width on the canvas, the top left on the canvas
# (the erased part runs through the empty gap between the two halves of the strap and along the bag's top outline: cut
# straight, it took the front strap's edge and the ring too, user report 2026-12-23)
WORN = {
  'satchel': ((120, 155, 582, 715), [(168, 158), (176, 206), (250, 333), (285, 345), (340, 400), (410, 480), (470, 493), (485, 497), (495, 494), (504, 492.5), (516, 492), (527, 492.5), (536, 485), (560, 470), (560, 150)], 345, (262, 690)),
  'check': ((700, 162, 1132, 725), [(743, 163), (750, 212), (870, 458), (900, 480), (1000, 480), (1025, 479), (1038, 475.5), (1050, 474), (1065, 475), (1075, 468), (1095, 455), (1095, 150)], 325, (268, 690)),
  'camera': ((1345, 160, 1610, 690), None, 189, (284, 579)),   # high on the chest, the strap's top under the head (user report 2026-12-23: the strap was too long)
}
# held: the box, the width on the canvas, the point of the piece (on the sheet) that is in the hand
HELD = {
  'magnifier': ((210, 928, 450, 1392), 180, (330, 990)),
  'basket': ((705, 958, 1105, 1390), 285, (905, 978)),
  'lantern': ((1355, 930, 1595, 1392), 180, (1475, 948)),
  'umbrella': ((1955, 850, 2118, 1466), 104, (2023, 950)),
}
HAND = (146, 1040)
def out(name, c, x, y):
    c, bb = trim(c); x += bb[0]; y += bb[1]; save(c, name)
    print(f"{name}: w:{c.width / W * 100:.3f}, at:[{x / W * 100:.3f}, {y / H * 100:.3f}]  bottom {y + c.height}")
for name, (box, erase, w, (x, y)) in WORN.items():
    c = cut(box, erase); out(name, c.resize((w, round(c.height * w / c.width)), Image.LANCZOS), x, y)
    if erase: card(cut(box), name)
for name, (box, w, (gx, gy)) in HELD.items():
    c = cut(box); k = w / c.width
    out(name, c.resize((w, round(c.height * k)), Image.LANCZOS), round(HAND[0] - (gx - box[0]) * K * k), round(HAND[1] - (gy - box[1]) * K * k))
# the balloon: the ball at one scale, its own string stretched down to the hand
box = (1885, 98, 2150, 738); c = cut(box); knot = round((428 - box[1]) * K); w = 212; k = w / c.width
ball = c.crop((0, 0, c.width, knot)).resize((w, round(knot * k)), Image.LANCZOS)
string = c.crop((0, knot, c.width, c.height)).resize((w, 640), Image.LANCZOS)
b = Image.new('RGBA', (w, ball.height + 640)); b.paste(ball, (0, 0)); b.paste(string, (0, ball.height))
out('balloon', b, round(130 - (2016 - box[0]) * K * k), 1025 - b.height)
card(cut(box), 'balloon')
