# The character choosing screen's drifting pattern (user request 2026-12-11: soft illustrated elements that can still
# move, as the old CSS pattern did). The elements are cut out of one Gemini sheet (Nano Banana 3, 4:3 2K, 4 x 3 cells on
# white: paw prints, stars, cheese, an acorn, dots) and laid on the cream in one square tile; an element that
# crosses an edge is drawn again on the opposite side, so the tile repeats with no seam (the page drifts it diagonally).
# Usage: python scripts/make-pick-pattern.py   ->  assets/ui/pick-pattern.webp
import colorsys, itertools, math, random
from PIL import Image

SHEET = 'assets/ui/pick-elements-gemini-original.jpg'
OUT = 'assets/ui/pick-pattern.webp'
BG = (248, 236, 199)       # #F8ECC7, soft butter cream (user request 2026-12-11: a yellow background; was #CFE2EE blue)
T = 960                    # tile px (shown at 480 css px: sharp on 2x screens)
SOFT = .72                 # element opacity on the cream (quiet behind the characters)
PAPER_DEPTH = .3           # how far the paper's blotches go toward the deeper cream
PAPER_GRAIN = .09          # the fine grain, +- of the brightness

# the sheet's cells, row by row (scripts note: 2 = a second paw, 6 = the faded paw ...)
NAMES = ['paw', 'paw2', 'star', 'star2', 'cheese', 'acorn', 'paw3', 'sparkle', 'dot', 'ring', 'cube', 'dots']
# tile px wide for each (about 30-46 css px)
SIZE = { 'paw':84, 'paw2':80, 'paw3':80, 'star':66, 'star2':56, 'sparkle':46, 'cheese':78, 'acorn':66, 'dot':40, 'ring':40, 'cube':54, 'dots':48 }

def white_to_alpha(cell, soft=SOFT):
    """White becomes see-through, colours keep their hue (the colour-to-alpha of a watercolour on white)."""
    cell = cell.convert('RGB')
    out = Image.new('RGBA', cell.size)
    src, dst = cell.load(), out.load()
    for y in range(cell.size[1]):
        for x in range(cell.size[0]):
            r, g, b = src[x, y]
            a = (255 - min(r, g, b)) / 255
            if a < .035: dst[x, y] = (255, 255, 255, 0); continue
            k = lambda c: max(0, min(255, round((c - (1 - a) * 255) / a)))
            dst[x, y] = (k(r), k(g), k(b), round(a * 255 * soft))
    return out

def warm(cell, hue=32 / 360, more=3.2):
    """A paw print painted in dusty blue on the white sheet turned orange-yellow (user request 2026-12-11, no new picture),
    before the white is taken out: each pixel's hue set to orange, its saturation raised, its lightness and the
    watercolour's unevenness kept; white stays white."""
    cell = cell.convert('RGB'); px = cell.load()
    for y in range(cell.height):
        for x in range(cell.width):
            r, g, b = px[x, y]
            h, sat, v = colorsys.rgb_to_hsv(r / 255, g / 255, b / 255)
            r, g, b = colorsys.hsv_to_rgb(hue, min(1, sat * more), v)
            px[x, y] = (round(r * 255), round(g * 255), round(b * 255))
    return cell

def deepen(cell, more=1.25, darker=1.0):
    """The stars and the cheese a little deeper (user request 2026-12-11: pale yellow all but vanished on the cream): the
    hue kept, the saturation raised, the lightness kept (darker looked muddy, "탁하다"); white stays white."""
    cell = cell.convert('RGB'); px = cell.load()
    for y in range(cell.height):
        for x in range(cell.width):
            r, g, b = px[x, y]
            h, sat, v = colorsys.rgb_to_hsv(r / 255, g / 255, b / 255)
            if sat < .04: continue
            r, g, b = colorsys.hsv_to_rgb(h, min(1, sat * more), v * darker)
            px[x, y] = (round(r * 255), round(g * 255), round(b * 255))
    return cell

def cut(sheet):
    W, H = sheet.size; cw, ch = W / 4, H / 3; parts = {}
    for i, name in enumerate(NAMES):
        c, r = i % 4, i // 4
        cell = sheet.crop((round(c * cw), round(r * ch), round((c + 1) * cw), round((r + 1) * ch)))
        # the drawn thing's box: anything clearly off-white
        grey = cell.convert('L').point(lambda v: 255 if v < 240 else 0)
        box = grey.getbbox()
        x0, y0, x1, y1 = box; pad = 10
        cell = cell.crop((max(0, x0 - pad), max(0, y0 - pad), min(cell.width, x1 + pad), min(cell.height, y1 + pad)))
        w = SIZE[name]; cell = cell.resize((w, round(cell.height * w / cell.width)), Image.LANCZOS)
        if name.startswith('paw'): cell = warm(cell)
        if name in ('star', 'star2', 'cheese'): cell = deepen(cell)
        # the acorn's brown is the darkest; the stars and the cheese a little stronger than the rest
        parts[name] = white_to_alpha(cell, SOFT * (.75 if name == 'acorn' else 1.1 if name in ('star', 'star2', 'cheese') else 1))
    return parts

def periodic(n, seed):
    """A soft random field that repeats every tile: n x n random values, laid 3 x 3 and smoothed up, the middle kept."""
    r = random.Random(seed); small = Image.new('L', (n, n)); small.putdata([r.randrange(256) for _ in range(n * n)])
    big = Image.new('L', (3 * n, 3 * n))
    for i in range(3):
        for j in range(3): big.paste(small, (i * n, j * n))
    return big.resize((3 * T, 3 * T), Image.BICUBIC).crop((T, T, 2 * T, 2 * T))

def paper():
    """The cream as watercolour paper (user 2026-12-11: idea 1; the first try was too faint, "어디 적용된거람"): the
    paper's tooth (small bumps, lit from the top left, so they read as a surface) and wide blotches of a deeper cream
    where the wash pooled, all repeating every tile so the drifting pattern still has no seam. Made here, no picture."""
    from PIL import ImageChops
    # the tooth: a bumpy height field, shaded by its slope (the field less itself moved 2 px down-right, wrapped)
    bumps = Image.blend(periodic(150, 5), periodic(60, 6), .45)
    shade = ImageChops.add(bumps, ImageChops.invert(ImageChops.offset(bumps, 2, 2)), scale=2).load()   # 128 = flat
    wide, mid = periodic(5, 3).load(), periodic(13, 4).load()
    deep = (232, 204, 146)                           # where the paint pooled
    tile = Image.new('RGB', (T, T)); px = tile.load()
    for y in range(T):
        for x in range(T):
            w = (wide[x, y] - 128) / 128 * .6 + (mid[x, y] - 128) / 128 * .4      # -1 .. 1
            k = min(1, max(0, w) * PAPER_DEPTH)                                    # pools only, no lighter patches
            g = (shade[x, y] - 127.5) / 127.5 * PAPER_GRAIN
            px[x, y] = tuple(max(0, min(255, round((BG[c] * (1 - k) + deep[c] * k) * (1 + g)))) for c in range(3))
    return tile.convert('RGBA')

def main(out=OUT):
    parts = cut(Image.open(SHEET))
    rnd = random.Random(11)
    tile = paper()   # on watercolour paper (user pick 2026-12-11, mockup C: paper + the edges a little deeper, in CSS)
    # an even half-drop lattice, 2 across x 4 down: every spot the same distance from its four nearest (user 2026-12-11:
    # 16 a tile looked busy, "정신없어"; then "골고루": the paw prints sat in a clump). Only paw prints, acorns, stars and
    # cheese (the dot, ring, cube, sparkle and dot cluster left out: user 2026-12-11, "원형 빼주고"). The brown things (two
    # paw prints, two acorns: alike in colour) and the yellow things (three stars, the cheese) each take the four spots
    # farthest from one another, the repeat counted, and in each row a paw print sits beside an acorn, a star beside a
    # star or the cheese (user 2026-12-11: two paw prints side by side did not look even, "도토리를 섞어서")
    sx, sy = T / 2, T / 4
    sites = [((col + .5 + (.5 if row % 2 else 0)) * sx % T, (row + .5) * sy) for row in range(4) for col in range(2)]
    def far(a, b):
        dx = abs(sites[a][0] - sites[b][0]); dy = abs(sites[a][1] - sites[b][1])
        return math.hypot(min(dx, T - dx), min(dy, T - dy))
    def spread(group): return min((far(a, b) for a in group for b in group if a < b), default=T)
    brown = max(itertools.combinations(range(8), 4), key=lambda g: (spread(g), spread([i for i in range(8) if i not in g])))
    yellow = [i for i in range(8) if i not in brown]
    kind = {}
    # sites run row by row, two a row: paw / acorn in one row, acorn / paw in the next (a checker), the two paw kinds
    for i, n in zip(sorted(brown), ['paw', 'acorn', 'acorn', 'paw2']): kind[i] = n
    for i, n in zip(sorted(yellow), ['star', 'cheese', 'star2', 'star']): kind[i] = n
    for k, (x, y) in enumerate(sites):
            name = kind[k]
            x += rnd.uniform(-.05, .05) * sx; y += rnd.uniform(-.08, .08) * sy   # a hand-placed look, not a clump
            im = parts[name].rotate(rnd.uniform(-22, 22), resample=Image.BICUBIC, expand=True)
            px, py = round(x - im.width / 2), round(y - im.height / 2)
            # drawn again one tile over wherever it crosses an edge: the repeat has no seam
            for dx in (-T, 0, T):
                for dy in (-T, 0, T):
                    if -im.width < px + dx < T and -im.height < py + dy < T:
                        tile.paste(im, (px + dx, py + dy), im)   # the cream is opaque: pasting through the alpha blends onto it
    tile.convert('RGB').save(out, quality=90, method=6)
    print('saved', out, tile.size)

if __name__ == '__main__':
    main()
