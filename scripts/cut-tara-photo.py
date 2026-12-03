"""Tara's case photo in her paws (violin case, user request 2026-12-02, as Ella's umbrella): from
assets/characters/tara-give.webp, the photo's box (hold.artBox in index.html) as its own layer that glows and grows,
and her paws over it in a layer of the same size, so they stay put and keep holding it.
Writes assets/characters/tara-give-photo.webp and tara-give-paws.webp.

Run: python -I scripts/cut-tara-photo.py   (Pillow only)
"""
from PIL import Image, ImageFilter
D = 'assets/characters/'
T = Image.open(D + 'tara-give.webp').convert('RGBA')
BOX = (188, 358, 368, 525)   # the photo, its white border, px in the sprite
src = T.crop(BOX); p = src.load(); W, H = src.size
def photo_px(c):
    r, g, b, a = c
    white = r > 215 and g > 205 and b > 190
    beige = r > 195 and g > 160 and b > 120 and r - b < 90
    return white or beige
# the paws: what is not the photo in the strips at either side, where they reach over it
m = Image.new('L', src.size, 0); mp = m.load()
for y in range(12, 100):
    for x in list(range(0, 28)) + list(range(W - 30, W)):
        if p[x, y][3] > 100 and not photo_px(p[x, y]): mp[x, y] = 255
# the photo's own inner frame line and the silhouette are not paw: only what is joined to the box's side
keep = Image.new('L', src.size, 0); kp = keep.load()
todo = [(0, y) for y in range(H) if mp[0, y]] + [(W - 1, y) for y in range(H) if mp[W - 1, y]]
while todo:
    x, y = todo.pop()
    if not (0 <= x < W and 0 <= y < H) or kp[x, y] or not mp[x, y]: continue
    kp[x, y] = 255; todo += [(x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)]
# only each paw's own round shape: the photo's edge and frame lines above and below it stay with the photo
from PIL import ImageDraw, ImageChops
oval = Image.new('L', src.size, 0); d = ImageDraw.Draw(oval)
for cx in (6, W - 7):
    d.ellipse((cx - 22, 62 - 27, cx + 22, 62 + 27), fill=255)
keep = ImageChops.multiply(keep, oval)
keep = keep.filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(.6))
out = Image.new('RGBA', src.size); out.paste(src, (0, 0), keep)
out.save(D + 'tara-give-paws.webp', quality=92, method=6)
# the photo with holes where the paws are (as the umbrella's cut): the paws layer and the sprite show there
photo = src.copy(); photo.putalpha(ImageChops.subtract(src.getchannel('A'), keep))
photo.save(D + 'tara-give-photo.webp', quality=92, method=6)
print('photo', src.size, 'paws', out.getchannel('A').getbbox())
