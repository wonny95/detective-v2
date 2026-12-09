"""Valentine case (design/case-valentine-chocolate.md, "그림 제작 계획" 1·2): the classroom and the chocolate shop as places,
drawn WIDE like stage 1's park (user request 2026-12-10). The Gemini API (scripts/gemini-image.js, Nano Banana 3 16:9
2K, 2720x1530), each with its tall 3:4 Higgsfield picture as the style reference so it was composed anew:
- classroom-wide-api-original.jpg        the chalkboard with the paper hearts, the windows (flowers on the right sill),
  the bookshelf and globe, the notice board, the teacher's desk with the chocolate box and three small gift boxes
- classroom-wide-api-empty-original.jpg  the same with the boxes taken off the desk by the API (it changed nothing else,
  the difference stays in the desk's box): classroom-empty.webp, shown once the chocolates are handed (ART.classroom)
- shop-wide-api-original.jpg             the acorn sign, the gift box shelves, the kitchen door, the counter with the four
  trays in the design's order (pink hearts, flowers, brown hearts, squares; the pink hearts and the flowers side by side)
Each scaled to 2752 wide (as the park); the band is rows 0..BAND (<place>.webp, VAL_W x VAL_H), the floor the real floor
under it, then its last rows repeated (faded together, not mirrored: a mirror shows) to FLOOR (<place>-floor.jpg).
The tall pictures (classroom-v2*, shop-v2*) and the old desk patch desk-boxes.webp stay on disk, not cut.
Run from the project folder: python -I scripts/cut-valentine-places.py   (Pillow only)"""
import math
from PIL import Image
XV_SHOP = 1376

P = 'assets/places/valentine/'
BAND, FLOOR, FADE = 1288, 560, 40

def wide(src):
    im = Image.open(P + src).convert('RGB')
    return im.resize((2752, round(im.height * 2752 / im.width)), Image.LANCZOS)

def cut(im, name, REP=150):
    im.crop((0, 0, im.width, BAND)).save(P + name + '.webp', quality=88)
    ground = im.crop((0, BAND, im.width, im.height))
    floor = Image.new('RGB', (im.width, FLOOR)); floor.paste(ground, (0, 0))
    strip = ground.crop((0, ground.height - REP - FADE, im.width, ground.height))
    ramp = Image.linear_gradient('L').resize((im.width, FADE))   # 0 at the top, 255 at the bottom
    y = ground.height
    while y < FLOOR:
        under = floor.crop((0, y - FADE, im.width, y))
        floor.paste(Image.composite(strip.crop((0, 0, im.width, FADE)), under, ramp), (0, y - FADE))
        floor.paste(strip.crop((0, FADE, im.width, FADE + REP)), (0, y)); y += REP
    floor.save(P + name + '-floor.jpg', quality=85)
    print(name, im.size, 'band', BAND, 'ground', ground.height, 'floor', FLOOR)

def cut_perspective(im, name, xv, yv, lo):
    """The classroom's boards run to a point far back (user report 2026-12-10: repeated rows brought the pupils' chair
    legs and a crack in the boards back again and again down the floor). Past the real floor each new row is one of the
    clean rows lo..bottom (under the legs, below the crack), widened about the vanishing point (xv, yv) by how much
    nearer it is: a line running to that point goes on straight whichever row it is taken from."""
    im.crop((0, 0, im.width, BAND)).save(P + name + '.webp', quality=88)
    floor = Image.new('RGB', (im.width, FLOOR)); floor.paste(im.crop((0, BAND, im.width, im.height)), (0, 0))
    for y in range(im.height, BAND + FLOOR):
        ys = round(im.height - 1 - (y - im.height) * (im.height - 1 - lo) / (BAND + FLOOR - im.height))
        k = (y - yv) / (ys - yv)
        row = im.crop((0, ys, im.width, ys + 1)).resize((round(im.width * k), 1), Image.BICUBIC)
        left = round(xv * k - xv)
        floor.paste(row.crop((left, 0, left + im.width, 1)), (0, y - BAND))
    floor.save(P + name + '-floor.jpg', quality=85)
    print(name, im.size, 'band', BAND, 'floor', FLOOR, 'perspective from', (xv, yv))

def cut_tiles(im, name, xv, yv, rows):
    """The shop's checked tiles (user report 2026-12-10: repeated rows put the tile edges out of line). The floor plane
    in perspective: a row y is at depth 1 / (y - yv), and the tile edges seen (rows) are evenly spaced in it, which gives
    yv. Past the picture each new row is the row two tiles (one light, one pink) farther back, widened about (xv, yv) by
    how much nearer it is, so the edges and the colours go on as the floor would. The real floor is kept only down to
    the last grout row (rows[-1]): joined in the middle of a tile, the painted light of the tile two rows back showed
    as a line across it (user report 2026-12-10)."""
    im.crop((0, 0, im.width, BAND)).save(P + name + '.webp', quality=88)
    start = rows[-1] + 1
    floor = Image.new('RGB', (im.width, FLOOR)); floor.paste(im.crop((0, BAND, im.width, start)), (0, 0))
    d = (1 / (rows[0] - yv) - 1 / (rows[-1] - yv)) / (len(rows) - 1)   # one tile row, in depth
    ub = 1 / (start - 1 - yv)
    for y in range(start, BAND + FLOOR):
        u = 1 / (y - yv); n = math.ceil((ub - u) / (2 * d)); ys = round(yv + 1 / (u + n * 2 * d))
        k = (y - yv) / (ys - yv)
        row = im.crop((0, ys, im.width, ys + 1)).resize((round(im.width * k), 1), Image.BICUBIC)
        left = round(xv * k - xv)
        floor.paste(row.crop((left, 0, left + im.width, 1)), (0, y - BAND))
    floor.save(P + name + '-floor.jpg', quality=85)
    print(name, im.size, 'band', BAND, 'floor', FLOOR, 'tiles from', (xv, yv))

cut_perspective(wide('classroom-wide-api-original.jpg'), 'classroom', 1376, 700, 1468)
wide('classroom-wide-api-empty-original.jpg').crop((0, 0, 2752, BAND)).save(P + 'classroom-empty.webp', quality=88)   # the floor is the same
cut_tiles(wide('shop-wide-api-original.jpg'), 'shop', XV_SHOP, 563, [1313, 1386, 1477])   # yv from the tile column spacing (203, 226, 250 px at rows 1340, 1430, 1520), the grout rows found in the picture
