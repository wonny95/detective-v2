"""The flowerbed case's second place, the neighbours' yard where Gus and Pablo play ball (user request 2026-11-23:
the suspects playing ball somewhere else; Pablo plays with a puppy, since tennis alone is odd).
- the yard, drawn WIDE like stage 1's park (user request 2026-12-10, the first picture made with the Gemini API:
  scripts/gemini-image.js, Nano Banana 3 16:9 2K, 2720x1530, the tall yard-higgsfield-original.png as the style
  reference so it was composed anew): assets/places/flowerbed/yard-wide-api-original.jpg scaled to 2752 wide (as the
  park and the time capsule places); the band is rows 0..BAND (yard.webp, YARD_W x YARD_H), the floor the real lawn
  under it, then its last rows repeated (faded together, not mirrored: a mirror shows) to FLOOR (yard-floor.jpg).
  yard-wide-api-v2-original.jpg is that picture with the raised flower bed far behind the fence taken out by the API
  (user report 2026-12-10: the garden is next door by the side arrows, so a flowerbed far away looked wrong); the first
  one stays on disk, not cut. The narrow yard it replaces (yard-higgsfield-original.png, Nano Banana 2.1, job 97d6b7b4) stays on disk, not cut;
  so does the Gemini web try yard-wide-gemini-original.png (1344x756, a logo).
- playing: one sheet on flat magenta (assets/characters/flowerbed-play-higgsfield-original.png, Nano Banana 2.1 16:9
  2K, job 39110115-6822-4a4f-a790-30cd601c5f0e, Gus's and Pablo's pictures as reference): Gus kicking his soccer ball,
  Pablo throwing his tennis ball, a puppy. Keyed out as scripts/cut-pablo.py, split at the empty columns, 3% margin,
  700 px tall -> gus-play.png/.webp, pablo-play.png/.webp, puppy.png/.webp (assets/characters/).
Run from the project folder: python -I scripts/cut-flowerbed-yard.py   (add yard to cut only the place)"""
from PIL import Image, ImageFilter
P = 'assets/places/flowerbed/'; C = 'assets/characters/'
BAND, FLOOR = 1288, 560
im = Image.open(P + 'yard-wide-api-v2-original.jpg').convert('RGB')
im = im.resize((2752, round(im.height * 2752 / im.width)), Image.LANCZOS)
im.crop((0, 0, im.width, BAND)).save(P + 'yard.webp', quality=88)
lawn = im.crop((0, BAND, im.width, im.height))
REP, FADE = 150, 40
floor = Image.new('RGB', (im.width, FLOOR)); floor.paste(lawn, (0, 0))
strip = lawn.crop((0, lawn.height - REP - FADE, im.width, lawn.height))
ramp = Image.linear_gradient('L').resize((im.width, FADE))   # 0 at the top, 255 at the bottom
y = lawn.height
while y < FLOOR:
    under = floor.crop((0, y - FADE, im.width, y))
    floor.paste(Image.composite(strip.crop((0, 0, im.width, FADE)), under, ramp), (0, y - FADE))
    floor.paste(strip.crop((0, FADE, im.width, FADE + REP)), (0, y)); y += REP
floor.save(P + 'yard-floor.jpg', quality=85)
print('yard', im.size, 'lawn h', lawn.height)
import sys
if sys.argv[1:] == ['yard']: sys.exit()   # only the place (the playing pictures below are cut already)

src = Image.open(C + 'flowerbed-play-higgsfield-original.png').convert('RGB')
def key_out(img):
    px = img.load(); W0, H0 = img.size
    rgba = img.convert('RGBA'); rp = rgba.load(); alpha = Image.new('L', img.size); ap = alpha.load()
    for y in range(H0):
        for x in range(W0):
            r, g, b = px[x, y]; k = max(0, min(r, b) - g)
            a = 255 if k < 60 else 0 if k > 150 else round(255 * (150 - k) / 90)
            ap[x, y] = a
            if 0 < a < 255 or (a == 255 and k > 25):
                rp[x, y] = (min(r, g + 40) if r > g + 40 else r, g, min(b, g + 40) if b > g + 40 else b, 255)
    rgba.putalpha(alpha.filter(ImageFilter.GaussianBlur(.6)))
    return rgba
for name, (x0, x1) in {'gus-play': (63, 1066), 'pablo-play': (1163, 1990), 'puppy': (2063, 2661)}.items():
    fig = key_out(src.crop((x0, 0, x1, src.height)))
    box = fig.getchannel('A').point(lambda a: 255 if a > 24 else 0).getbbox()
    fig = fig.crop(box); m = round(max(fig.size) * .03)
    out = Image.new('RGBA', (fig.width + 2 * m, fig.height + 2 * m)); out.paste(fig, (m, m))
    s = 700 / out.height; out = out.resize((round(out.width * s), 700), Image.LANCZOS)
    out.save(C + f'{name}.png', optimize=True); out.save(C + f'{name}.webp', quality=90)
    print(name, out.size, 'figure px in sheet', box[3] - box[1])
