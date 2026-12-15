"""Talking mouth for one pose picture (user request 2026-12-14: Mrs. Pebble's relieved face, "입모양 적용"), the way
make-poster-mouths.py does the six poster poses: one Gemini picture redraws the pose with the mouth open
(mouths/<who>-<pose>-mouth-gemini-original.jpg); the figure is found in it by matching the face, the mouth is where the
two differ most, and only that part is laid over the sprite. Writes mouths/<who>-<pose>-closed|open.webp, prints the MOUTHS line.
Run from the project folder: python -I scripts/make-pose-mouth.py pebble:relief   (Pillow, numpy)"""
from PIL import Image, ImageDraw, ImageFilter, ImageChops
import numpy as np, sys
C = 'assets/characters/'; M = C + 'mouths/'
# who:pose -> the face area matched (eyes, nose) and the mouth's search area, as parts of the sprite
P = {'pebble:relief': ((.2, .1, .8, .26), (.35, .2, .65, .33)),
     # Flora holding the poster (user report 2026-12-15: her talking beak from the six-in-one sheet never matched)
     'flora:poster': ((.1, .05, .95, .2), (.35, .14, .95, .34)),
     # her mother with Poppy's bouquet in the ending (user request 2026-12-15), the same pose as relief
     'pebble:bouquet': ((.2, .1, .8, .26), (.35, .2, .65, .33))}
HOLE = {'flora:poster'}   # pictures whose open mouth leaves a gap (see below)
def gray(im, bg=(255, 255, 255)):
    f = Image.new('RGB', im.size, bg); f.paste(im, (0, 0), im if im.mode == 'RGBA' else None); return f.convert('L')
for key in sys.argv[1:] or list(P):
    who, pose = key.split(':'); fb, mb = P[key]
    src = f'{M}{who}-{pose}-mouth-gemini-original'
    SRC = Image.open(src + ('.png' if __import__('os').path.exists(src + '.png') else '.jpg')).convert('RGB')
    # a picture drawn on magenta (cutout rule, 2026-12-15): its background turned white like the sprite's empty parts
    a0 = np.array(SRC).astype(int); mag = (a0[..., 0] > 170) & (a0[..., 2] > 170) & (a0[..., 1] < 110)
    if mag.mean() > .2: a0[mag] = 255; SRC = Image.fromarray(a0.astype(np.uint8))
    area = np.array(gray(SRC)).astype(float)
    sp = Image.open(f'{C}{who}-{pose}.webp').convert('RGBA'); sw, sh = sp.size
    t0 = gray(sp).crop((int(fb[0] * sw), int(fb[1] * sh), int(fb[2] * sw), int(fb[3] * sh)))
    best = None
    def look(scales, ys, xs, step):
        global best
        for s in scales:
            t = np.array(t0.resize((max(1, round(t0.width * s)), max(1, round(t0.height * s))))).astype(float)
            th, tw = t.shape
            for y in ys:
                for x in xs:
                    if y < 0 or x < 0 or y + th > area.shape[0] or x + tw > area.shape[1]: continue
                    v = np.abs(area[y:y + th:step, x:x + tw:step] - t[::step, ::step]).mean()
                    if best is None or v < best[0]: best = (v, s, x, y)
    look(np.arange(2.0, 4.2, .05), range(0, area.shape[0] // 2, 8), range(0, area.shape[1], 8), 6)
    _, s, x, y = best; best = None
    look(np.arange(s - .05, s + .051, .005), range(y - 8, y + 9), range(x - 8, x + 9), 2)
    v, s, x, y = best
    ox, oy = x - fb[0] * sw * s, y - fb[1] * sh * s
    new = SRC.crop((round(ox), round(oy), round(ox + sw * s), round(oy + sh * s))).resize((sw, sh), Image.LANCZOS).convert('RGBA')
    bx = (int(mb[0] * sw), int(mb[1] * sh), int(mb[2] * sw), int(mb[3] * sh))
    d = np.abs(np.array(gray(new).crop(bx)).astype(float) - np.array(gray(sp).crop(bx)).astype(float))
    d = np.array(Image.fromarray(d.astype(np.uint8)).filter(ImageFilter.GaussianBlur(3))).astype(float)
    ys_, xs_ = np.where(d > 40)
    box = [bx[0] + xs_.min() - 10, bx[1] + ys_.min() - 10, bx[0] + xs_.max() + 10, bx[1] + ys_.max() + 10] if len(xs_) > 30 else list(bx)
    box = [max(0, box[0]), max(0, box[1]), min(sw, box[2]), min(sh, box[3])]
    mask = Image.new('L', sp.size); ImageDraw.Draw(mask).rounded_rectangle((box[0] + 4, box[1] + 4, box[2] - 4, box[3] - 4), 12, fill=255)
    mask = ImageChops.multiply(mask.filter(ImageFilter.GaussianBlur(3)), sp.getchannel('A'))
    out = sp.copy(); out.paste(new, (0, 0), mask); out.putalpha(sp.getchannel('A'))
    if key in HOLE:
        # the open beak leaves a gap where the closed one was: there the redrawn picture shows its own background, which
        # must be see-through. The gap's pixels are taken out of the sprite itself (the closed patch always covers them
        # when not talking), so the scene behind shows through while she talks (user report 2026-12-15)
        # her outline in the redrawn picture: its background is what can be reached from the picture's edge without
        # crossing a line (the beak's light colours are close to the background, so colour alone is not enough)
        bg = np.array(SRC.crop((20, 20, 200, 200))).reshape(-1, 3).mean(0)
        nw = np.array(new.convert('RGB')).astype(float); near = np.abs(nw - bg).max(-1) < 22
        reach = Image.fromarray((near * 255).astype(np.uint8))
        for px in [(0, 0), (sw - 1, 0), (sw - 1, sh // 4), (0, sh // 4)]: ImageDraw.floodfill(reach, px, 128)
        # a pocket of background shut in between the two beak tips: background now where the closed beak was dark
        old_dark = np.array(gray(sp)) < 110; m0 = np.array(mask) > 250
        for yy, xx in zip(*np.where(near & old_dark & m0)):
            if reach.getpixel((int(xx), int(yy))) == 255: ImageDraw.floodfill(reach, (int(xx), int(yy)), 128)
        outside = np.array(reach) == 128
        outside = np.array(Image.fromarray((outside * 255).astype(np.uint8)).filter(ImageFilter.MinFilter(3))) > 0   # keep the line's edge
        m = np.array(mask).astype(float) / 255; inner = m > .99
        o = np.array(out).astype(float); o[..., 3][inner & outside] = 0
        out = Image.fromarray(o.astype(np.uint8))
        gap = inner & outside & (np.array(sp.getchannel('A')) > 0)
        gap = np.array(Image.fromarray((gap * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(3))) > 0
        gap &= inner
        s2 = np.array(sp); s2[..., 3][gap] = 0; Image.fromarray(s2).save(f'{C}{who}-{pose}.webp', quality=92, method=6)
    for st, im in (('closed', sp), ('open', out)): im.crop(box).save(f'{M}{who}-{pose}-{st}.webp', quality=92)
    b = [int(box[0]), int(box[1]), int(box[2] - box[0]), int(box[3] - box[1])]
    print(f"  '{key}':{{closed:{b}, open:{b}}},   // scale {s:.2f}, match {v:.1f}, diff px {len(xs_)}".replace(' ', '').replace('//', '   // ').replace(',open', ', open'))
