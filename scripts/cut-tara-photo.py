"""Tara's case photo in her paws (violin case, user request 2026-12-02, as Ella's umbrella), from
assets/characters/tara-give.webp: the photo alone, cut along its own drawn edge (hold.artBox in index.html), which the glow
goes round, and her two whole paws as a layer over it and over its glow (hold.pawsBox).
(Until 2026-12-20 the photo was cut as a plain box with bits of her dress in its corners, and the paws were cut off at that
box: the glow followed the box and lay over the rest of the paws; user report "빛나는 모양이 이상해".)
Writes assets/characters/tara-give-photo.webp and tara-give-paws.webp.

Run: python -I scripts/cut-tara-photo.py   (Pillow only)
"""
from PIL import Image, ImageChops, ImageDraw, ImageFilter
D = 'assets/characters/'
T = Image.open(D + 'tara-give.webp').convert('RGBA')
BOX = (188, 358, 368, 525)    # the photo with its white border, px in the sprite
PAWS = (158, 384, 400, 456)   # both paws
S = 8


def shape(draw):   # a smooth mask the size of the sprite; draw gets points in sprite px
    m = Image.new('L', (T.width * S, T.height * S), 0)
    draw(ImageDraw.Draw(m), lambda pts: [(x * S, y * S) for x, y in pts])
    return m.resize(T.size, Image.LANCZOS)


photo = shape(lambda d, k: d.polygon(k([(190.4, 362.6), (363.4, 359.6), (367.6, 519.6), (195.4, 523.2)]), fill=255))
# the dark fur of each paw, its fingers along their outline over the photo
LEFT = [(187, 395.5), (193, 396), (200, 399), (207, 403.5), (211.4, 410), (211.6, 415), (209.8, 418.5), (211.8, 425),
        (210.6, 431), (205.8, 436), (204, 441), (199, 446), (190, 448.5), (180, 447), (172, 441), (166, 430), (166, 415), (172, 403), (180, 396)]
RIGHT = [(369, 395.5), (362, 397), (354, 399.5), (348, 404), (344.2, 410), (344.2, 415), (345.6, 419), (344, 425),
         (345.6, 431), (351, 436), (353, 441), (358, 446), (366, 448.5), (376, 447), (385, 441), (391, 430), (391, 415), (385, 403), (377, 396)]
paws = shape(lambda d, k: [d.polygon(k(p), fill=255) for p in (LEFT, RIGHT)])
# over the photo a clean edge; on the arms a soft one, where the glow fades into the fur
soft = paws.filter(ImageFilter.GaussianBlur(3))
inside = shape(lambda d, k: d.rectangle(k([(191, 340), (365, 540)]), fill=255))
paws = Image.composite(paws, soft, inside)
for mask, box, name in ((photo, BOX, 'photo'), (paws, PAWS, 'paws')):
    out = T.copy()
    out.putalpha(ImageChops.multiply(T.getchannel('A'), mask))
    out.crop(box).save(D + f'tara-give-{name}.webp', quality=92, method=6)
