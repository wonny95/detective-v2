"""Time capsule case (design/case-time-capsule-promise.md): cut the classmates out of their character sheets.

Sheets (Higgsfield Nano Banana 2 16:9 2K, flat magenta, one classmate each; user 2026-12-08, option A: usual pose,
front view and two talking-mouth circles on one sheet):
- assets/characters/max-sheet-higgsfield-original.png  job 42091023-563d-423b-8684-007703e95ee1 (hippo Max)
Each sheet: left = the usual pose, middle = the front view, right = two round mouth patches (top closed, bottom open).
Max's usual pose came drawn inside a scene (trees, a brick pillar, the school), so it is left out and the front view
stands for both (user 2026-12-08: "지금 그림으로 우선 적용").

Writes assets/characters/<id>-higgsfield.webp (alpha bbox + 3% margin, 700 tall), <id>-work.webp when the usual pose
cuts cleanly, and assets/characters/mouths/<id>-patch-closed.png, <id>-patch-open.png (for make-capsule-mouths.py).
Run from the project folder: python -I scripts/cut-capsule-characters.py   (Pillow only)"""
import os
from PIL import Image

D = 'assets/characters/'
# id: whether the usual pose (left) is on magenta and can be cut
SHEETS = {'max': False, 'lulu': True, 'bo': True}
H = 700


def unmagenta(px):
    r, g, b = px
    # min(r, b), not their mean: a mean keys red shoes and pink cheeks half away (Lulu's red shoes came out see-through)
    mag = min(1.0, max(0.0, (min(r, b) - g - 40) / 140))
    al = 1 - mag
    if al <= 0.02:
        return (0, 0, 0, 0)
    un = lambda v, m: int(min(255, max(0, (v - m * (1 - al)) / al)))
    return (un(r, 255), un(g, 0), un(b, 255), int(al * 255))


def keyed(path):
    im = Image.open(path).convert('RGB')
    out = Image.new('RGBA', im.size)
    out.putdata([unmagenta(p) for p in im.getdata()])
    return out


def runs(profile, min_gap=12):
    spans, start, gap = [], None, 0
    for i, v in enumerate(profile + [0] * min_gap):
        if v:
            if start is None: start = i
            gap = 0
        elif start is not None:
            gap += 1
            if gap >= min_gap:
                spans.append((start, i - gap + 1)); start, gap = None, 0
    return spans


def solid(a):
    return a.point(lambda v: 255 if v > 40 else 0)


def margin_crop(img):
    piece = img.crop(solid(img.getchannel('A')).getbbox())
    m = round(piece.height * .03)
    out = Image.new('RGBA', (piece.width + 2 * m, piece.height + 2 * m))
    out.paste(piece, (m, m))
    return out


for cid, work_ok in SHEETS.items():
    path = f'{D}{cid}-sheet-higgsfield-original.png'
    if not os.path.exists(path):
        continue
    sheet = keyed(path)
    a = solid(sheet.getchannel('A')); w, h = a.size; px = a.load()
    cols = [sum(1 for y in range(0, h, 4) if px[x, y]) for x in range(w)]
    parts = [s for s in runs(cols, 20) if s[1] - s[0] > 60]
    assert len(parts) == 3, (cid, parts)
    for name, (x0, x1) in zip(('work', 'higgsfield'), parts[:2]):
        if name == 'work' and not work_ok:
            continue
        fig = margin_crop(sheet.crop((x0, 0, x1, h)))
        fig = fig.resize((round(fig.width * H / fig.height), H), Image.LANCZOS)
        fig.save(f'{D}{cid}-{name}.webp', quality=92)
        print(f'{cid}-{name}.webp', fig.size)
    x0, x1 = parts[2]
    col = a.crop((x0, 0, x1, h)); cp = col.load()
    rows = [sum(1 for x in range(0, x1 - x0, 4) if cp[x, y]) for y in range(h)]
    pats = [s for s in runs(rows, 20) if s[1] - s[0] > 60]
    assert len(pats) == 2, (cid, pats)
    for state, (y0, y1) in zip(('closed', 'open'), pats):
        patch = sheet.crop((x0, y0, x1, y1))
        patch = patch.crop(solid(patch.getchannel('A')).getbbox())
        patch.save(f'{D}mouths/{cid}-patch-{state}.png')
        print(f'mouths/{cid}-patch-{state}.png', patch.size)
