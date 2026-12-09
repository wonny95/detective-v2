"""The robbery case's pictures (Case 03, design/case-03-bear-town-montage.md), from the Higgsfield originals in
assets/places/montage/:
- shop-wide-higgsfield-original.png (Nano Banana 3, 16:9 2K, 2720x1530, job 5a43e956, 2026-12-10; the tall
  shop-v2 below as the style reference, so the street was composed anew): drawn WIDE like stage 1's park so the talk
  camera never runs past it. Scaled to 2752 wide, the band is rows 0..BAND (shop.webp, SHOP_W x SHOP_H), the floor the real
  cobblestones under it, then its last rows repeated (faded together), to FLOOR (shop-floor.jpg, ART_FLOOR): the place view and the talk camera
  only reach the real street (user report 2026-12-10: the bottom rows mirrored looked like a reflection).
  Kept on disk, not cut: the narrow street it replaces (shop-v2-higgsfield-original.png, job a9d09de1, tall 3:4) and the
  first wide try (shop-higgsfield-original.png, job 8f600778).
- wanted-higgsfield-original.png (job 709ef60d, the wanted poster on a cork board) -> wanted.jpg, the poster alone
  (the children's drawings round it left out): the case card's cover and the review photo
Run from the project folder: python -I scripts/cut-montage-places.py"""
from PIL import Image, ImageOps
D = 'assets/places/montage/'
BAND, FLOOR = 1288, 560
im = Image.open(D + 'shop-wide-higgsfield-original.png').convert('RGB')
im = im.resize((2752, round(im.height * 2752 / im.width)), Image.LANCZOS)
im.crop((0, 0, im.width, BAND)).save(D + 'shop.webp', quality=88)
ground = im.crop((0, BAND, im.width, im.height))
# past the real street the stones go on as the street's last REP rows again and again, not mirrored (mirrored
# cobblestones in perspective look like a reflection), each copy faded in over FADE rows
REP, FADE = 150, 40
floor = Image.new('RGB', (im.width, FLOOR)); floor.paste(ground, (0, 0))
strip = ground.crop((0, ground.height - REP - FADE, im.width, ground.height))   # FADE rows to fade over, then REP
ramp = Image.linear_gradient('L').resize((im.width, FADE))                       # 0 at the top, 255 at the bottom
y = ground.height
while y < FLOOR:
    # the copy's first FADE rows are laid over the floor's last FADE rows, fading from the floor into the copy
    under = floor.crop((0, y - FADE, im.width, y))
    floor.paste(Image.composite(strip.crop((0, 0, im.width, FADE)), under, ramp), (0, y - FADE))
    floor.paste(strip.crop((0, FADE, im.width, FADE + REP)), (0, y)); y += REP
floor.save(D + 'shop-floor.jpg', quality=85)
w = Image.open(D + 'wanted-higgsfield-original.png').convert('RGB')
k = w.width / 1200   # the box was read on a 1200 px wide copy
w.crop(tuple(round(v * k) for v in (240, 30, 960, 870))).resize((864, 1008), Image.LANCZOS).save(D + 'wanted.jpg', quality=88)
print('shop', im.width, BAND, 'ground', ground.height, 'floor', FLOOR)
