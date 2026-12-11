"""Talking mouths for the lost kitten case's people: the open-mouth patch (scripts/cut-lostchild.py) is matched on the front
view by its eyes and nose, and only its mouth is laid over the drawn one. Writes mouths/<id>-closed|open.webp, the 160 px
face icons (assets/ui/icons-v2/<id>.webp) and prints the MOUTHS lines. Run from the project folder (Pillow, numpy)."""
from PIL import Image, ImageDraw, ImageFilter, ImageChops
import numpy as np
C = 'assets/characters/'; M = C + 'mouths/'
# id: the mouth's box in the patch, the box matched (eyes, nose), the face icon's square on the sprite (all but the last in parts of the patch)
P = {'pebble': ((.37, .585, .63, .755), (.2, .42, .8, .6), (50, 0, 330)), 'poppy': ((.37, .61, .63, .78), (.2, .48, .8, .64), (0, 0, 300)),
     'gray': ((.35, .6, .66, .74), (.2, .44, .8, .6), (51, 0, 340)), 'flora': ((.355, .39, .645, .72), (.24, .2, .76, .39), (0, 0, 220))}
def flat(im): f = Image.new('RGB', im.size, (250, 235, 225)); f.paste(im, (0, 0), im); return f.convert('L')
for who, (mb, eb, (fx, fy, fs)) in P.items():
    sp = Image.open(f'{C}{who}-higgsfield.webp').convert('RGBA'); op = Image.open(f'{M}{who}-patch-open.png').convert('RGBA'); w, h = op.size
    t0 = flat(op).crop((int(eb[0] * w), int(eb[1] * h), int(eb[2] * w), int(eb[3] * h))); area = np.array(flat(sp).crop((0, 0, sp.width, 380))).astype(float); best = None
    def look(scales, ys, xs, step):
        global best
        for s in scales:
            t = np.array(t0.resize((round(t0.width * s), round(t0.height * s)))).astype(float)[::step, ::step]; th, tw = round(t0.height * s), round(t0.width * s)
            for y in ys:
                for x in xs:
                    if y < 0 or x < 0 or y + th > area.shape[0] or x + tw > area.shape[1]: continue
                    a = area[y:y + th, x:x + tw][::step, ::step]; n = (min(a.shape[0], t.shape[0]), min(a.shape[1], t.shape[1])); v = np.abs(a[:n[0], :n[1]] - t[:n[0], :n[1]]).mean()
                    if best is None or v < best[0]: best = (v, s, x, y)
    look(np.arange(.34, .72, .02), range(0, 330, 4), range(0, sp.width, 4), 4)
    _, s, x, y = best; best = None; look(np.arange(s - .02, s + .021, .004), range(y - 5, y + 6), range(x - 5, x + 6), 2)
    v, s, x, y = best; px, py = x - int(eb[0] * w) * s, y - int(eb[1] * h) * s
    box = [round(px + mb[0] * w * s), round(py + mb[1] * h * s), round(px + mb[2] * w * s), round(py + mb[3] * h * s)]
    lay = Image.new('RGBA', sp.size); lay.paste(op.resize((round(w * s), round(h * s)), Image.LANCZOS), (round(px), round(py)))
    mask = Image.new('L', sp.size); ImageDraw.Draw(mask).rounded_rectangle((box[0] + 4, box[1] + 4, box[2] - 4, box[3] - 4), 14, fill=255); mask = ImageChops.multiply(mask.filter(ImageFilter.GaussianBlur(2.2)), sp.getchannel('A'))
    out = sp.copy(); out.paste(lay, (0, 0), mask); out.putalpha(sp.getchannel('A'))
    for st, im in (('closed', sp), ('open', out)): im.crop(box).save(f'{M}{who}-{st}.webp', quality=92)
    b = [box[0], box[1], box[2] - box[0], box[3] - box[1]]; print(f'  {who}:{{closed:{b}, open:{b}}},   // scale {s:.2f}, match {v:.1f}'.replace(', ', ',').replace(',open', ', open'))
    face = Image.new('RGBA', (fs, fs)); face.paste(sp.crop((fx, fy, fx + fs, fy + fs)), (0, 0)); icon = Image.new('RGBA', (160, 160)); icon.paste(face.resize((148, 148), Image.LANCZOS), (6, 6))
    rim = icon.getchannel('A').point(lambda v: 255 if v > 40 else 0).filter(ImageFilter.MaxFilter(7)).filter(ImageFilter.GaussianBlur(.8)); white = Image.new('RGBA', (160, 160), (255, 255, 255, 255)); white.putalpha(rim); white.alpha_composite(icon); white.save(f'assets/ui/icons-v2/{who}.webp', quality=90)

