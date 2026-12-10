"""Recipe box case: the kitchen redrawn WIDE (user request 2026-12-10, "배경 작업 안된거 추가로", the recipe kitchen first),
by the one-picture rule (AGENTS.md "장소 배경"): kitchen-wide-api-original.jpg, Gemini API (scripts/gemini-image.js,
Nano Banana 3, 3:2 2K, 2496x1664), the tall Higgsfield kitchen (kitchen-higgsfield-original.png) as the reference. The
shelf keeps a two-book gap and the worktable's left half is clear: the recipe book and the box are put there by code
(scene-book.webp, scene-box.webp, cut from the tall pictures by scripts/cut-recipe-places.py).
Scaled to 2752 wide (about 1835 rows): the band is rows 0..BAND (kitchen-wide.webp, 2752 x 1288), the floor the rest as
it is (kitchen-wide-floor.jpg, no flipping or repeating).
Run from the project folder: python -I scripts/cut-recipe-wide.py   (Pillow only)"""
from PIL import Image
P = 'assets/places/recipe/'
BAND = 1288
im = Image.open(P + 'kitchen-wide-api-original.jpg').convert('RGB')
im = im.resize((2752, round(im.height * 2752 / im.width)), Image.LANCZOS)
im.crop((0, 0, im.width, BAND)).save(P + 'kitchen-wide.webp', quality=88)
im.crop((0, BAND, im.width, im.height)).save(P + 'kitchen-wide-floor.jpg', quality=85)
print('kitchen-wide', im.width, BAND, 'floor', im.height - BAND)

# The box and the book from the tall pictures: their patch still holds some of the old wall and table round them, so
# what touches the patch's edge and looks like that background (flood fill from the edge, near in colour) is taken away,
# then the edge softened: scene-box-wide.webp, scene-book-wide.webp (sizes as placed by ART.kitchen)
from PIL import ImageDraw, ImageFilter, ImageChops
KEY = (0, 255, 0)
for src, out, size, th in (('scene-box.webp', 'scene-box-wide.webp', (239, 203), 34), ('scene-book.webp', 'scene-book-wide.webp', (166, 296), 30)):
    o = Image.open(P + src).convert('RGBA').resize(size, Image.LANCZOS)
    rgb = Image.new('RGB', size, KEY); rgb.paste(o.convert('RGB'), mask=o.getchannel('A').point(lambda v: 255 if v > 40 else 0))
    w, h = size
    for x in range(0, w, 3):
        for y in (0, h - 1):
            if rgb.getpixel((x, y)) != KEY: ImageDraw.floodfill(rgb, (x, y), KEY, thresh=th)
    for y in range(0, h, 3):
        for x in (0, w - 1):
            if rgb.getpixel((x, y)) != KEY: ImageDraw.floodfill(rgb, (x, y), KEY, thresh=th)
    keep = Image.eval(ImageChops.difference(rgb, Image.new('RGB', size, KEY)).convert('L'), lambda v: 255 if v > 0 else 0)
    keep = ImageChops.multiply(keep, o.getchannel('A').point(lambda v: 255 if v > 40 else 0))
    keep = keep.filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1))
    o.putalpha(keep); o.save(P + out, quality=92)
    print(out, size)

# the book's piece also carries a strip of the old white book on its left and the old shelf under it: keep only the book
# and its two ribbons (left of the book's spine line and below the shelf top, but the ribbons, made clear)
o = Image.open(P + 'scene-book-wide.webp').convert('RGBA'); a = o.getchannel('A'); px = a.load()
for y in range(o.height):
    for x in range(o.width):
        spine = 11 + (y - 28) * 41 / 196 + 2
        ribbon = y <= 272 and (78 <= x <= 100 or 104 <= x <= 128)
        if x < spine or (y > 223 and not ribbon): px[x, y] = 0
o.putalpha(a.filter(ImageFilter.GaussianBlur(.8))); o.save(P + 'scene-book-wide.webp', quality=92)
print('scene-book-wide.webp trimmed')
