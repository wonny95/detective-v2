"""Talking mouths for the lost kitten case's poster poses (user request 2026-12-14: "전단지를 보는 캐릭터들은 입모양 변화가
없다 ... 한장의 이미지만 제작해서"). One Gemini picture redrew all six poster poses with the mouth open
(mouths/poster-mouths-gemini-original.jpg, reference design/poster-mouths-reference.png, prompt design/poster-mouths-prompt.txt).
Each figure is found in that picture by matching the sprite's face (scale and place), the mouth area is where the two differ
most, and only that area is laid over the sprite. Writes mouths/<id>-poster-closed|open.webp and prints the MOUTHS lines.
Run from the project folder: python -I scripts/make-poster-mouths.py   (Pillow, numpy)"""
from PIL import Image, ImageDraw, ImageFilter, ImageChops
import numpy as np, sys
C = 'assets/characters/'; M = C + 'mouths/'
SRC = Image.open(M + 'poster-mouths-gemini-original.jpg').convert('RGB')
# id: the cell of the 3x2 grid it stands in, and the face area matched (eyes, nose; parts of the sprite)
P = {'betty': (0, (.15, .2, .85, .38)), 'gray': (1, (.25, .15, .75, .36)), 'flora': (2, (.3, .05, .95, .2)),
     'nora': (3, (.2, .28, .8, .44)), 'tess': (4, (.25, .25, .8, .42)), 'pip': (5, (.2, .2, .8, .4))}
# the mouth's search area on the sprite (parts) and a fixed box when the difference is too small to find (the beaks)
MB = {'betty': (.3, .33, .7, .47), 'gray': (.3, .28, .75, .4), 'flora': (.45, .1, .95, .3),
      'nora': (.3, .4, .7, .52), 'tess': (.3, .36, .75, .5), 'pip': (.35, .3, .65, .44)}
def gray(im, bg=(255, 255, 255)):
    f = Image.new('RGB', im.size, bg); f.paste(im, (0, 0), im if im.mode == 'RGBA' else None); return f.convert('L')
W, H = SRC.size; cw, ch = W / 3, H / 2
for who, (cell, fb) in P.items():
    if sys.argv[1:] and who not in sys.argv[1:]: continue   # only the ones named (python -I scripts/make-poster-mouths.py flora)
    sp = Image.open(f'{C}{who}-poster.webp').convert('RGBA'); sw, sh = sp.size
    cx, cy = (cell % 3) * cw, (cell // 3) * ch
    area = np.array(gray(SRC.crop((int(cx), int(cy), int(cx + cw), int(cy + ch))))).astype(float)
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
    look(np.arange(1.0, 2.0, .03), range(0, int(ch), 6), range(0, int(cw), 6), 4)
    _, s, x, y = best; best = None
    look(np.arange(s - .03, s + .031, .005), range(y - 6, y + 7), range(x - 6, x + 7), 2)
    v, s, x, y = best
    ox, oy = cx + x - fb[0] * sw * s, cy + y - fb[1] * sh * s       # the sprite's corner in the new picture
    new = SRC.crop((round(ox), round(oy), round(ox + sw * s), round(oy + sh * s))).resize((sw, sh), Image.LANCZOS).convert('RGBA')
    # the mouth: where the redrawn face differs most inside the search area
    mb = MB[who]; bx = (int(mb[0] * sw), int(mb[1] * sh), int(mb[2] * sw), int(mb[3] * sh))
    d = np.abs(np.array(gray(new).crop(bx)).astype(float) - np.array(gray(sp).crop(bx)).astype(float))
    d = np.array(Image.fromarray(d.astype(np.uint8)).filter(ImageFilter.GaussianBlur(3))).astype(float)
    ys_, xs_ = np.where(d > 40)
    if len(xs_) > 30:
        box = [bx[0] + xs_.min() - 10, bx[1] + ys_.min() - 10, bx[0] + xs_.max() + 10, bx[1] + ys_.max() + 10]
    else:
        box = list(bx)
    box = [max(0, box[0]), max(0, box[1]), min(sw, box[2]), min(sh, box[3])]
    mask = Image.new('L', sp.size); ImageDraw.Draw(mask).rounded_rectangle((box[0] + 4, box[1] + 4, box[2] - 4, box[3] - 4), 12, fill=255)
    if who == 'flora': ImageDraw.Draw(mask).rectangle((0, 0, sw, box[1] + 6), fill=0)   # nothing from above the beak (the eye)
    mask = ImageChops.multiply(mask.filter(ImageFilter.GaussianBlur(3)), sp.getchannel('A'))
    if who == 'flora':
        # the parted beak shows the picture's white background: the inside of the beak there, but only between the two
        # halves (right of the neck); white elsewhere is the sprite's own (it had turned the sweater red), and the eye
        # above the beak is left as drawn (user report 2026-12-14 "플로라 ... 어색함": the eye changed and red by the neck)
        a = np.array(new); spa = np.array(sp); wht = a[..., :3].min(axis=2) > 232
        yy, xx = np.mgrid[0:sh, 0:sw]; inside = wht & (xx > 158) & (yy > 140) & (spa[..., 3] > 40)
        a[inside, :3] = (150, 82, 78); a[wht & ~inside] = spa[wht & ~inside]; new = Image.fromarray(a)
        box[1] = max(box[1], 138)
    out = sp.copy(); out.paste(new, (0, 0), mask); out.putalpha(sp.getchannel('A'))
    for st, im in (('closed', sp), ('open', out)): im.crop(box).save(f'{M}{who}-poster-{st}.webp', quality=92)
    out.save(f'C:/Users/Clius/AppData/Local/Temp/claude/s/326744831098/scratchpad/{who}-poster-open-full.png')
    b = [int(box[0]), int(box[1]), int(box[2] - box[0]), int(box[3] - box[1])]
    print(f"  '{who}:poster':{{closed:{b}, open:{b}}},   // scale {s:.2f}, match {v:.1f}, diff px {len(xs_)}".replace(' ', '').replace('//', '   // ').replace(',open', ', open'))
