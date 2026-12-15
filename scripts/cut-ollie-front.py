"""Ollie Otter facing the player, for his conversation (user request 2026-12-15: "올리가 플레이어랑 대화할 땐 앞을 보게").
Higgsfield nano_banana_3 2K 3:4, job 7cbf71f7-b63c-4bc5-80f5-2d4f141b083a, assets/characters/ollie-higgsfield.png as
reference, on flat magenta (prompt: design/ollie-front-prompt.txt) -> assets/characters/ollie-front-higgsfield-original.png.
Magenta keyed out as scripts/cut-pablo.py (soft edge, despill), 3% margin, 700 px tall -> assets/characters/ollie-front.png/.webp.
Prints the sprite size and the face viewBox for SPRITES. Run from the project folder: python -I scripts/cut-ollie-front.py"""
from PIL import Image, ImageFilter
D = 'assets/characters/'
src = Image.open(D + 'ollie-front-higgsfield-original.png').convert('RGB')
W0, H0 = src.size
def keyness(p):
    r, g, b = p
    return max(0, min(r, b) - g)
px = src.load()
alpha = Image.new('L', src.size); ap = alpha.load()
rgba = src.convert('RGBA'); rp = rgba.load()
for y in range(H0):
    for x in range(W0):
        k = keyness(px[x, y])
        a = 255 if k < 60 else 0 if k > 150 else round(255 * (150 - k) / 90)
        ap[x, y] = a
        if 0 < a < 255 or (a == 255 and k > 25):
            r, g, b = px[x, y]
            rp[x, y] = (min(r, g + 40) if r > g + 40 else r, g, min(b, g + 40) if b > g + 40 else b, 255)
alpha = alpha.filter(ImageFilter.GaussianBlur(.6))
rgba.putalpha(alpha)
box = alpha.point(lambda a: 255 if a > 24 else 0).getbbox()
im = rgba.crop(box); m = round(max(im.size) * .03)
out = Image.new('RGBA', (im.width + 2 * m, im.height + 2 * m)); out.paste(im, (m, m)); im = out
s = 700 / im.height
im = im.resize((round(im.width * s), 700), Image.LANCZOS)
im.save(D + 'ollie-front.png', optimize=True); im.save(D + 'ollie-front.webp', quality=90)
W, H = im.size
head = im.crop((0, 0, W, round(H * .45))).getchannel('A').point(lambda v: 255 if v > 40 else 0).getbbox()
side = round(.46 * H); cx = (head[0] + head[2]) // 2; y0 = round(.02 * H)
print('ollie-front', im.size, 'head', head, f"face:'{cx - side // 2} {y0} {side} {side}'")
