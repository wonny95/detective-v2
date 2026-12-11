# Street view (lost kitten case): paints the all-round winter sky and the ground wash. No picture is generated:
# the clouds are cut from two earlier approved pictures, the rest is drawn here. Run from the project folder.
from PIL import Image, ImageDraw, ImageFilter
import numpy as np, math
W, H = 3600, 600; rng = np.random.default_rng(7); OUT = 'design/lost-child-walk/'
def noise(w, h, size, stretch=1):   # soft blotches that join at the edges
    f = np.fft.fft2(rng.standard_normal((h, w))); y, x = np.meshgrid(np.fft.fftfreq(h) * size / stretch, np.fft.fftfreq(w) * size, indexing='ij')
    n = np.fft.ifft2(f * np.exp(-(x * x + y * y) * 3)).real; return n / n.std()
def cloud(path, box):
    im = Image.open(path).convert('RGB').crop(box); a = np.array(im).astype(float)
    sky = (a[:, :6].mean(1) + a[:, -6:].mean(1)) / 2; d = np.abs(a - sky[:, None]).max(2)
    m = Image.fromarray(((d > 13) * 255).astype('uint8')).filter(ImageFilter.MaxFilter(5)); big = Image.new('L', (m.width + 2, m.height + 2)); big.paste(m, (1, 1))
    ImageDraw.floodfill(big, (0, 0), 128); s = np.array(big)[1:-1, 1:-1] != 128
    al = Image.fromarray((s * 255).astype('uint8')).filter(ImageFilter.MinFilter(5)).filter(ImageFilter.GaussianBlur(1.6)); im.putalpha(al); return im
A = cloud('assets/places/twins/road-wide-api-original.jpg', (1470, 160, 2290, 420))
# the wash: blue at the top, pale and a little warm above the roofs, with brush marks
t = np.linspace(0, 1, H)[:, None, None] ** .85; top, low = np.array([150, 192, 217.]), np.array([232, 238, 238.])
a = np.broadcast_to(top + (low - top) * t, (H, W, 3)).copy(); fade = (1 - t * .75)
a += noise(W, H, 320, 2.6)[..., None] * np.array([7, 5, 3]) * fade; a += noise(W, H, 110, 5)[..., None] * np.array([3, 2.2, 1.4]) * fade; a += noise(W, H, 3)[..., None] * 1.3
sky = Image.fromarray(np.clip(a, 0, 255).astype('uint8')).convert('RGBA')
for x, y, w, flip, op in [(60, 150, 640, 0, 1), (820, 300, 420, 1, .9), (1180, 90, 520, 1, 1), (1700, 250, 600, 0, .95), (2290, 110, 430, 1, .9), (2680, 230, 620, 1, 1), (3230, 70, 480, 0, .95), (520, 60, 300, 1, .8), (2080, 400, 330, 0, .75), (3330, 380, 360, 1, .8)]:
    c = A.transpose(Image.FLIP_LEFT_RIGHT) if flip else A; c = c.resize((w, round(w * c.height / c.width)), Image.LANCZOS); c.putalpha(c.getchannel('A').point(lambda v: int(v * op)))
    for dx in (0, -W): 
        if x + dx + w > 0: sky.alpha_composite(c, (max(0, x + dx), y), (max(0, -(x + dx)), 0)) if x + dx < W else None
# far snowy hills with a thin ink line and small fir trees
def hill(base, amp, fill, ink, k, trees):
    g = Image.new('RGBA', (W * 2, 400)); d = ImageDraw.Draw(g); f = lambda x: base + amp * (math.sin(x / W * 2 * math.pi * k + k) * .6 + math.sin(x / W * 2 * math.pi * (k * 2 + 1)) * .4)
    pts = [(x * 2, (f(x) - (H - 200)) * 2) for x in range(0, W + 1, 6)]; d.polygon(pts + [(W * 2, 400), (0, 400)], fill=fill); d.line(pts, fill=ink, width=3)
    x = 20
    while x < W - 20:
        if math.sin(x / 130 * k) > .1:
            s = trees * rng.uniform(.7, 1.25); y = (f(x) - (H - 200)) * 2 + 4
            for j in range(3): d.polygon([(x * 2, y - s * (2.6 - j * .75)), (x * 2 - s * (.45 + j * .17), y - s * (1.55 - j * .72)), (x * 2 + s * (.45 + j * .17), y - s * (1.55 - j * .72))], fill=(142, 168, 166, 255), outline=ink)
            d.line([(x * 2 - s * .3, y - s * 1.6), (x * 2, y - s * 2.5), (x * 2 + s * .12, y - s * 2)], fill=(245, 249, 250, 255), width=3)
        x += rng.uniform(9, 26)
    sky.alpha_composite(g.resize((W, 200), Image.LANCZOS), (0, H - 200))
hill(H - 62, 16, (208, 223, 231, 255), (188, 205, 215, 255), 3, 13); hill(H - 30, 11, (231, 239, 243, 255), (140, 152, 160, 255), 5, 21)
sky.convert('RGB').save(OUT + 'street-sky.webp', quality=84)
# the ground wash, multiplied over road, pavement and snow: paint pools and brush marks
n = noise(512, 512, 110) * .55 + noise(512, 512, 45) * .4 + noise(512, 512, 12) * .16; v = 241 + np.clip(n, -2.2, 2.2) * 10
rim = np.exp(-((noise(512, 512, 120) - .5) / .06) ** 2) * 7            # the darker line where a pool of paint dried
warm = noise(512, 512, 140) * 3.5; grain = noise(512, 512, 2.5) * 2.2; v = v - rim + grain
g = np.stack([v + 3 + warm, v + 1, v + 3 - warm], 2); Image.fromarray(np.clip(g, 0, 255).astype('uint8')).save(OUT + 'ground-wash.webp', quality=90)
