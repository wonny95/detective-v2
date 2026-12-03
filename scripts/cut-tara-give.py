"""Tara holding her case photo out on both paws (violin case, user request 2026-12-02, as Ella's umbrella): the Higgsfield
picture on flat magenta (assets/characters/tara-give-v2-higgsfield-original.png, job ede5335d) -> assets/characters/tara-give.png,
the magenta keyed out (with despill), cut to the figure + 3% margin, height 700, centred on the head.

Run: python -I scripts/cut-tara-give.py   (Pillow only)
"""
import os
from PIL import Image
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets', 'characters') + '/'
src = Image.open(D + 'tara-give-v2-higgsfield-original.png').convert('RGB')
W, H = src.size
px = src.load()
out = Image.new('RGBA', src.size)
op = out.load()
for y in range(H):
    for x in range(W):
        r, g, b = px[x, y]
        # magenta: red and blue high, green low; how far from it decides the alpha
        mag = min(r, b) - g
        a = 255 if mag < 60 else max(0, 255 - int((mag - 60) * 255 / 70))
        if a < 255 and mag > 0:   # despill: pull the pink fringe back toward neutral
            k = min(r, b) - (g + 25)
            if k > 0: r, b = r - k, b - k
        op[x, y] = (r, g, b, a)
bb = out.getchannel('A').point(lambda v: 255 if v > 40 else 0).getbbox()
m = int((bb[3] - bb[1]) * .03)
bb = (max(bb[0] - m, 0), max(bb[1] - m, 0), min(bb[2] + m, W), min(bb[3] + m, H))
fig = out.crop(bb)
s = 700 / fig.size[1]
fig = fig.resize((round(fig.size[0] * s), 700), Image.LANCZOS)
# the body in the middle of the picture (the umbrella reaches further to the left), so the deer stands where the
# plain sprite stands: pad the shorter side, centred on the head
A = fig.getchannel('A')
head = A.crop((0, 0, fig.size[0], 300)).point(lambda v: 255 if v > 128 else 0).getbbox()
cx = (head[0] + head[2]) / 2
half = max(cx, fig.size[0] - cx)
pad = Image.new('RGBA', (round(half * 2), 700), (0, 0, 0, 0))
pad.alpha_composite(fig, (round(half - cx), 0))
fig = pad
fig.save(D + 'tara-give.png', optimize=True)
print('tara-give.png', fig.size)
