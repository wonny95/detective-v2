"""Lost kitten case: the people holding the poster (assets/characters/<id>-poster-gemini-original.jpg, Gemini 2:3,
plain cream background) -> assets/characters/<id>-poster.webp, the same height and margins as their standing picture
(<id>-higgsfield.webp), so the pose swaps in place. The cream background is taken away from the edges inwards (the
paper is almost the same cream, but their outline closes it off); a faint smudge on the ground under the feet is left
out (only the biggest piece is kept); then defringe-cutout.py cleans the rim.
Run from the project folder: python scripts/cut-poster-poses.py [betty gray flora nora tess pip]   (Pillow, numpy)
Another pose: who:pose (pebble:relief -> pebble-relief-gemini-original.jpg -> pebble-relief.webp)."""
from PIL import Image, ImageFilter
import numpy as np, subprocess, sys
from collections import deque
C = 'assets/characters/'
def cut(arg):
    who, pose = (arg.split(':') + ['poster'])[:2]
    base = np.array(Image.open(f'{C}{who}-higgsfield.webp'))[..., 3] > 40
    ys = np.where(base.any(1))[0]; H, top = base.shape[0], ys[0]; fig_h = ys[-1] + 1 - top
    a = np.array(Image.open(f'{C}{who}-{pose}-gemini-original.jpg').convert('RGB')).astype(int); h, w = a.shape[:2]
    bg = np.median(np.concatenate([a[:20].reshape(-1, 3), a[-20:].reshape(-1, 3)]), 0)
    d = np.sqrt(((a - bg) ** 2).sum(2)); near = d < 34
    # the ground smudge Gemini sometimes draws under the feet (Gray): pale, so near the bottom a looser background
    # (the shoes and their outline are far darker)
    near[int(h * .87):] |= d[int(h * .87):] < 110
    back = np.zeros((h, w), bool); q = deque()
    for y, x in [(y, x) for y in range(h) for x in (0, w - 1)] + [(y, x) for x in range(w) for y in (0, h - 1)]:
        if near[y, x] and not back[y, x]: back[y, x] = True; q.append((y, x))
    while q:
        y, x = q.popleft()
        for ny, nx in ((y - 1, x), (y + 1, x), (y, x - 1), (y, x + 1)):
            if 0 <= ny < h and 0 <= nx < w and near[ny, nx] and not back[ny, nx]: back[ny, nx] = True; q.append((ny, nx))
    # background shut in between the legs by that smudge: near the bottom, the plain cream goes wherever it is
    back[int(h * .8):] |= d[int(h * .8):] < 16
    # keep the biggest piece only (the figure), so specks and a ground smudge go
    lab = np.zeros((h, w), int); best, best_n, k = 0, 0, 0
    for sy, sx in zip(*np.where(~back)):
        if lab[sy, sx]: continue
        k += 1; lab[sy, sx] = k; q = deque([(sy, sx)]); n = 0
        while q:
            y, x = q.popleft(); n += 1
            for ny, nx in ((y - 1, x), (y + 1, x), (y, x - 1), (y, x + 1)):
                if 0 <= ny < h and 0 <= nx < w and not back[ny, nx] and not lab[ny, nx]: lab[ny, nx] = k; q.append((ny, nx))
        if n > best_n: best, best_n = k, n
    body = lab == best
    grow = np.array(Image.fromarray((body * 255).astype('uint8')).filter(ImageFilter.MaxFilter(3))) > 0
    al = np.where(body, 255, np.where(grow & back, np.clip((d - 10) / 40 * 255, 0, 255), 0)).astype('uint8')
    im = np.dstack([a.astype('uint8'), al])
    ys, xs = np.where(al > 40); y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
    fig = Image.fromarray(im[y0:y1, x0:x1]); fig = fig.resize((round(fig.width * fig_h / fig.height), fig_h), Image.LANCZOS)
    f = Image.new('RGBA', (fig.width + 2 * top, H)); f.paste(fig, (top, top)); tmp = f'{C}{who}-{pose}.png'; f.save(tmp)
    subprocess.run([sys.executable, 'scripts/defringe-cutout.py', tmp], check=True)
    Image.open(tmp).save(f'{C}{who}-{pose}.webp', quality=92); print(who, pose, f.size)
for who in sys.argv[1:] or ['betty', 'gray', 'flora', 'nora', 'tess', 'pip']: cut(who)
