"""Street plan for the lost-child town map (design/case-lost-child.md, section 4), used as the layout reference when the
map picture is made, and as the source of the walking spots. 4:3, units 1600 x 1200.

python scripts/draw-town-guide.py out.png            # plain guide for the picture request (English signs)
"""
import sys
from PIL import Image, ImageDraw, ImageFont
W, H = 1600, 1200
ROADS = [(0, 790, W, 900), (0, 300, W, 410), (500, 0, 610, H), (1050, 0, 1160, H)]
SHOPS = dict(BOOKS=(30, 620, 200, 145), TOYS=(300, 600, 170, 165), CAFE=(640, 600, 170, 165), FLOWERS=(740, 120, 200, 150),
             POST_OFFICE=(740, 440, 200, 140), BANK=(1190, 600, 180, 165))
CLOSED = dict(SCHOOL=(30, 90, 210, 180), LIBRARY=(1390, 110, 180, 160), BAKERY=(640, 930, 200, 150), HOSPITAL=(1190, 930, 180, 160))
HOUSES = [(265, 130, 205, 140), (265, 20, 200, 90), (640, 130, 80, 140), (640, 20, 150, 85), (810, 15, 220, 85), (955, 120, 75, 150),
          (1190, 120, 180, 150), (1190, 15, 180, 85), (30, 440, 120, 150), (165, 440, 120, 150), (300, 440, 170, 140), (245, 620, 45, 145),
          (640, 440, 85, 140), (955, 440, 75, 140), (830, 600, 200, 165), (1190, 440, 180, 140), (1390, 440, 180, 150), (1390, 610, 180, 155),
          (30, 930, 200, 140), (250, 930, 220, 150), (30, 1085, 200, 100), (250, 1095, 220, 90), (860, 930, 170, 150), (640, 1095, 180, 90),
          (840, 1095, 190, 90), (1390, 930, 180, 150), (1190, 1105, 180, 80), (1390, 1095, 180, 90)]


def draw():
    im = Image.new('RGB', (W, H), (244, 246, 247)); d = ImageDraw.Draw(im); f = ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf', 26)
    for x0, y0, x1, y1 in ROADS: d.rectangle((x0 - 16, y0 - 16, x1 + 16, y1 + 16), fill=(226, 212, 188))
    for r in ROADS: d.rectangle(r, fill=(128, 134, 143))
    for cx in (555, 1105):
        for cy in (355, 845):
            for k in range(5):
                o = -46 + k * 20
                for s in (-1, 1):
                    d.rectangle((cx + s * 78 - 12, cy + o, cx + s * 78 + 12, cy + o + 11), fill='white')
                    d.rectangle((cx + o, cy + s * 78 - 12, cx + o + 11, cy + s * 78 + 12), fill='white')
    def box(b, t, c):
        x, y, w, h = b; d.rectangle((x, y, x + w, y + h), fill=c, outline=(80, 55, 45), width=4)
        if t: d.multiline_text((x + w / 2, y + h / 2), t.replace('_', '\n'), font=f, fill=(60, 40, 30), anchor='mm', align='center')
    for b in HOUSES: box(b, '', (222, 224, 226))
    for t, b in CLOSED.items(): box(b, t, (205, 224, 206))
    for t, b in SHOPS.items(): box(b, t, (250, 222, 170))
    return im


if __name__ == '__main__':
    draw().save(sys.argv[1])
