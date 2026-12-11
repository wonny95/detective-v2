# Street view (lost kitten case): the hand-drawn tiles of the sloping roofs. Joins left and right; the top of the
# picture is the ridge (snow on it), the bottom the eaves. No picture is generated. Run from the project folder.
from PIL import Image, ImageDraw, ImageFilter
import numpy as np, math
S = 4; N = 256 * S; INK = (92, 62, 50); rng = np.random.default_rng(5)
def soft(size):
    f = np.fft.fft2(rng.standard_normal((256, 256))); q = np.fft.fftfreq(256) * size; n = np.fft.ifft2(f * np.exp(-(q[None] ** 2 + q[:, None] ** 2) * 3)).real; return n / n.std()
def roof(name, base, rows, cols):
    im = Image.new('RGB', (N, N), base); d = ImageDraw.Draw(im); rh, cw = N / rows, N / cols
    for r in range(rows - 1, -1, -1):
        off = (r % 2) * cw / 2; y = r * rh
        for c in range(-1, cols + 1):
            st = np.random.default_rng(r * 100 + c % cols); k = st.uniform(.86, 1.1); x = c * cw + off; j = lambda a: st.uniform(-a, a) * S
            col = tuple(int(min(255, v * k)) for v in base); y2 = y + rh * 1.16 + j(1.2)
            p = [(x, y - 4), (x + cw, y - 4), (x + cw + j(.5), y2 - 5), (x + cw - 10, y2), (x + 10 + j(1), y2 + j(.8)), (x + j(.5), y2 - 5)]
            d.polygon(p, fill=col); d.line([p[1], p[2], p[3], p[4], p[5], p[0]], fill=INK, width=int(S * 1.15), joint='curve')
    a = np.array(im.resize((256, 256), Image.LANCZOS)).astype(float); a *= (1 + soft(34) * .045 + soft(7) * .02)[..., None]
    out = Image.fromarray(np.clip(a, 0, 255).astype('uint8')).resize((N, N), Image.LANCZOS); d = ImageDraw.Draw(out)
    w = lambda x, p, q, r: math.sin(x / N * 2 * math.pi * p + r) * .6 + math.sin(x / N * 2 * math.pi * q + r * 2) * .4
    top = [(x, (25 + 9 * w(x, 2, 5, 1)) * S) for x in range(0, N + 1, 8)]; low = [(x, (247 - max(0, 15 * w(x, 1, 3, 2.2)) * 1.5) * S) for x in range(0, N + 1, 8)]
    for pts, e, s in [(top, 0, 1), (low, N, -1)]:
        d.polygon(pts + [(N, e), (0, e)], fill=(247, 250, 251)); d.line(pts, fill=(168, 190, 206), width=S * 4); d.line([(x, y + s * 2.4 * S) for x, y in pts], fill=INK, width=int(S * 1.1))
    out.resize((256, 256), Image.LANCZOS).save(f'design/lost-child-walk/roof-{name}.webp', quality=90); return out.resize((256, 256), Image.LANCZOS)
R = [roof('toys', (184, 84, 62), 9, 9), roof('bakery', (196, 120, 66), 9, 9), roof('house1', (134, 98, 76), 10, 8), roof('bank', (150, 152, 152), 7, 6)]
import sys
if len(sys.argv) > 1:
    sh = Image.new('RGB', (1024, 512)); [sh.paste(r.resize((256, 256)), (i * 256, y)) for i, r in enumerate(R) for y in (0, 256)]; sh.save(sys.argv[1])
