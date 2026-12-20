"""The twins' interview pictures (design/case-twins.md, 2026-11-25), both from one Higgsfield picture so that face, body and
room are the same (interview-evan-v2-higgsfield-original.png, job bde5cff8-efe6-4581-b679-f56ced087be5, 2 credits):
- Evan: the picture as drawn, its own gauze and tape (user request 2026-11-25: use the picture as made)
- Milo: without the dressings (the first picture's forehead, which lies exactly under them), the shirt beige, and
  one finger with a bandage round it (milo-bandage-higgsfield-original.png, job c9523b13-81b4-4389-8192-7c51b1c58396,
  0.75 credits, 2026-12-20: the hands of this picture drawn again with the bandage; only that finger is taken)
- both brothers' open mouth while they speak (interview-mouth-open-higgsfield-original.png, job
  ceea5738-ccf1-4a35-bdda-212f58ffbf8f, 0.75 credits, 2026-12-20): only the mouth and the fur just round it
- the van on the desk photo as bright as in front of the workshop
Writes interview-evan-v2.png, interview-milo-v2.png (1792 x 2400), room-evan.webp, room-milo.webp and room-mouth-open.webp (the game's).
Run from the project folder: python -I scripts/make-twins-rooms.py"""
import colorsys
from PIL import Image, ImageDraw, ImageFilter
D = 'assets/places/twins/'
src = Image.open(D + 'interview-evan-v2-higgsfield-original.png').convert('RGB')
W, H = src.size
first = Image.open(D + 'interview-evan-higgsfield-original.png').convert('RGB').resize((W, H), Image.LANCZOS)

# the forehead of the first picture (the same drawing), between the ears and down to the eyes
m = Image.new('L', (W, H), 0)
ImageDraw.Draw(m).polygon([(700, 1020), (712, 930), (780, 870), (880, 845), (990, 850), (1070, 900), (1085, 1000), (1060, 1012),
                           (1000, 968), (950, 975), (930, 1000), (876, 1000), (866, 985), (800, 990), (780, 1006), (745, 1030)], fill=255)
base = Image.composite(first, src, m.filter(ImageFilter.GaussianBlur(4)))


def recolor(img, box, pick, to):
    out, mask = img.copy(), Image.new('L', img.size, 0)
    p, o, q = img.load(), out.load(), mask.load()
    for y in range(box[1], box[3]):
        for x in range(box[0], box[2]):
            h, s, v = colorsys.rgb_to_hsv(*(c / 255 for c in p[x, y]))
            w = pick(x, y, h, s, v)
            if w > 0:
                q[x, y] = round(255 * min(1, w))
                o[x, y] = tuple(round(min(1, c) * 255) for c in colorsys.hsv_to_rgb(*to(h, s, v)))
    return Image.composite(out, img, mask.filter(ImageFilter.MedianFilter(3)).filter(ImageFilter.GaussianBlur(1)))


# the van on the photo
photo = lambda img: recolor(img, (1225, 1875, 1600, 2125), lambda x, y, h, s, v: (s - .12) / .16 if .5 < h < .74 else 0,
               lambda h, s, v: (.585, min(1, s * 1.18), min(1, v * 1.32 + .05 * min(1, v * 2))))
base = photo(base)

evan = photo(src)
evan.save(D + 'interview-evan-v2.png')

# the shirt: what its outlines close in (flooded from a point in each part), and only the blue there
x0, y0, x1, y1 = 600, 1180, 1230, 1620
wall = base.crop((x0, y0, x1, y1)).convert('L').point(lambda v: 0 if v < 74 else 255)
for at in ((730, 1400), (810, 1260), (1090, 1400), (1000, 1250), (830, 1330), (960, 1330), (700, 1530), (1120, 1530), (880, 1380), (930, 1400)):
    xy = (at[0] - x0, at[1] - y0)
    if wall.getpixel(xy) == 255:
        ImageDraw.floodfill(wall, xy, 128)
area = Image.new('L', (W, H), 0)
area.paste(wall.point(lambda v: 255 if v == 128 else 0).filter(ImageFilter.MaxFilter(9)), (x0, y0))
ImageDraw.Draw(area).ellipse((912, 1332, 946, 1366), fill=255)   # the button
ap = area.load()
milo = recolor(base, (x0, y0, x1, y1), lambda x, y, h, s, v: 1 if ap[x, y] and .5 < h < .72 and s > .08 else 0,
               lambda h, s, v: (.105, min(.36, .20 + s * .16), min(.95, v * 1.42)))
hands = milo.copy()
hands.paste(Image.open(D + 'milo-bandage-higgsfield-original.png').convert('RGB').resize((600, 800), Image.LANCZOS), (600, 1320))
m = Image.new('L', (W, H), 0)
ImageDraw.Draw(m).rectangle((986, 1698, 1041, 1786), fill=255)
milo = Image.composite(hands, milo, m.filter(ImageFilter.GaussianBlur(3)))
milo.save(D + 'interview-milo-v2.png')

# the game's pictures: each room whole (user request 2026-11-25: arrows change the room, no wall between), half as fine
# again as the game's 896 x 1200
for name, im in (('evan', evan), ('milo', milo)):
    im.resize((1344, 1800), Image.LANCZOS).save(D + f'room-{name}.webp', quality=88)

# the open mouth, laid over either room at MOUTH (index.html: roomMouth, half these numbers)
MOUTH = (836, 1090, 996, 1160)
face = Image.open(D + 'interview-mouth-open-higgsfield-original.png').convert('RGB').resize((600, 600), Image.LANCZOS)
m = Image.new('L', (600, 600), 0)
ImageDraw.Draw(m).ellipse((247, 301, 383, 349), fill=255)
face.putalpha(m.filter(ImageFilter.GaussianBlur(2)))
face.crop((MOUTH[0] - 600, MOUTH[1] - 800, MOUTH[2] - 600, MOUTH[3] - 800)).save(D + 'room-mouth-open.webp', quality=92)
