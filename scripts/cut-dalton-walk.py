# Cuts Dalton's walking poses out of the walk sheet for the town map, to go with the standing ones
# (scripts/cut-dalton-turnaround.py). The sheet drew the front and back heads about 10% smaller than the standing
# pictures, so those two get the standing picture's own head: it stays the same while only the body walks. The side
# poses' heads came out the same size, so they are only scaled.
# All poses share one box (BOX wide, boots' line at the bottom, the standing picture in the middle), so a frame never jumps.
from PIL import Image, ImageDraw, ImageFilter
import numpy as np, sys
OUT = sys.argv[1] if len(sys.argv) > 1 else 'assets/characters'
KEY = (0, 255, 0); K = 2; HEIGHT = 520 * K; BOX = 400 * K

def cut(path, paper, seeds):
    sheet = Image.open(path).convert('RGB'); mark = sheet.copy()
    for p in paper: ImageDraw.floodfill(mark, p, KEY, thresh=40)
    parts = Image.fromarray(((~(np.array(mark) == KEY).all(2)) * 255).astype('uint8')).copy()
    for k, p in enumerate(seeds): ImageDraw.floodfill(parts, p, 50 * (k + 1))
    parts = np.array(parts); out = []
    for k in range(len(seeds)):
        m = parts == 50 * (k + 1); r = np.where(m.any(1))[0]; c = np.where(m.any(0))[0]
        a = Image.fromarray((m * 255).astype('uint8')).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1))
        im = sheet.copy(); im.putalpha(a); out.append((im, (c[0], r[0], c[-1] + 1, r[-1] + 1)))
    return out

still = cut('assets/characters/dalton-turnaround-gemini-original.jpg', [(5, 5), (2490, 5), (5, 1658), (2490, 1658), (930, 800), (1620, 1200)], [(300, 950), (1170, 950), (1990, 950)])
walk = cut('assets/characters/dalton-walk-gemini-original.jpg', [(5, 5), (2714, 5), (5, 1524), (2714, 1524), (700, 1200), (1400, 1200), (1990, 1200)], [(380, 900), (1020, 900), (1560, 800), (2340, 850)])
top = min(b[1] for _, b in still); bottom = max(b[3] for _, b in still); S = HEIGHT / (bottom - top)

def place(im, scale, x, y, at):      # the sheet scaled, its point (x, y) put on `at` of the box
    w, h = im.size; big = im.resize((round(w * scale), round(h * scale)), Image.LANCZOS)
    out = Image.new('RGBA', (BOX, HEIGHT), (0, 0, 0, 0)); out.paste(big, (round(at[0] - x * scale), round(at[1] - y * scale))); return out

# per view: the standing sheet's neck point and head outline (below it nothing of the head is taken), in sheet pixels
def head_mask(size, kind):
    m = Image.new('L', size, 0); d = ImageDraw.Draw(m)
    if kind == 'front':  d.rectangle((0, 0, 960, 770), fill=255); d.ellipse((200, 340, 770, 857), fill=255)
    if kind == 'back':   d.rectangle((1570, 0, 2490, 752), fill=255); d.polygon([(1750, 750), (2270, 750), (2160, 800), (2120, 779), (2060, 765), (2010, 761), (1960, 765), (1900, 779), (1860, 800)], fill=255)
    return m.filter(ImageFilter.GaussianBlur(1.2))

# neck points: (standing sheet), (walk sheet)
POSE = [('side-walk1', 1, 0, 'side', (1320, 829), (437, 750)), ('side-walk2', 1, 1, 'side', (1320, 829), (1079, 750)),
        ('front-walk', 0, 2, 'front', (485, 848), (1668, 753)), ('back-walk', 2, 3, 'back', (2010, 761), (2336, 688))]
for name, s, w, kind, ns, nw in POSE:
    (si, sb), (wi, wb) = still[s], walk[w]
    cx = BOX / 2 - S * (sb[0] + sb[2]) / 2
    neck = (cx + ns[0] * S, (ns[1] - top) * S)                       # where the standing picture has it
    scale = (HEIGHT - neck[1]) / (wb[3] - nw[1])                     # the body from the neck to the boots' line
    if kind == 'side':
        k = HEIGHT / (wb[3] - wb[1]); out = place(wi, k, nw[0], wb[3], (neck[0], HEIGHT)).resize((BOX // K, HEIGHT // K), Image.LANCZOS)
        out.save(f'{OUT}/dalton-map-{name}.webp', quality=90); print(name, out.size, round(k / S, 3)); continue
    body = place(wi, scale, *nw, neck)
    head = si.copy(); a = np.array(head.getchannel('A')).astype(int) * np.array(head_mask(si.size, kind)).astype(int) // 255
    head.putalpha(Image.fromarray(a.astype('uint8'))); head = place(head, S, ns[0], ns[1], neck)
    # the walk sheet's own head goes: everything above the neck line outside the standing head
    b = np.array(body); lim = int(neck[1]) - {'front': 34, 'back': -6}[kind]; b[:lim, :, 3] = 0; body = Image.fromarray(b)
    out = Image.alpha_composite(body, head)
    out = out.resize((BOX // K, HEIGHT // K), Image.LANCZOS); out.save(f'{OUT}/dalton-map-{name}.webp', quality=90); print(name, out.size, round(scale / S, 3))
