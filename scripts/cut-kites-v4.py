"""Kite case: the six kites redrawn as made kites (user request 2026-12-01: the feathered birds, the fish and the butterfly
looked like living animals). Two Higgsfield sheets on white, the same six left to right:
  kites-v4-sheet-original.png (job f74d3977): spread flat, sticks through the sail, stitched hem -> kite2-<n> (소지품, the
    give to Toby, the case card photo)
  kites-v4-messy-sheet-original.png (job 85a30e94): a little crumpled, no string -> kite-messy-<n> (the park and its close
    looks, before the kite is taken)
1 red-and-yellow bird, two long tails (Toby's); 2 red-and-yellow diamond, two long tails; 3 red-and-yellow bird, two
short tails; 4 blue-and-green bird, two long tails; 5 purple-and-pink butterfly, two long tails; 6 orange-and-blue star,
two long tails. The white is made transparent (soft edge), each kite cut to itself + 8 px. Prints each size (KITE_PICS,
KITE_MESSY in index.html). Run: python -I scripts/cut-kites-v4.py"""
from PIL import Image, ImageChops, ImageDraw, ImageFilter
D = 'assets/places/kite/'


def cut(sheet, name):
    src = Image.open(D + sheet).convert('RGB')
    W, H = src.size
    # ink: anything clearly darker or more coloured than the white paper
    g = src.convert('L'); sat = src.convert('HSV').getchannel('S')
    ink = ImageChops.lighter(g.point(lambda v: 255 if v < 225 else 0), sat.point(lambda v: 255 if v > 45 else 0))
    ink = ink.filter(ImageFilter.MedianFilter(3))
    # the pieces of ink (grown a little so a kite's lines join): the six biggest are the kites, every smaller piece (a
    # tail end, a stick, a bit of string) goes with the kite whose box it overlaps most, else the nearest one. (The
    # butterfly's wing and the star's point overlap in x, so columns do not part them.)
    blob = ink.filter(ImageFilter.MaxFilter(5)).point(lambda v: 255 if v else 0)
    lab, level, found = blob.copy(), 1, []
    px = lab.load()
    for y in range(H):
        for x in range(W):
            if px[x, y] == 255:
                assert level < 255, 'too many pieces'
                ImageDraw.floodfill(lab, (x, y), level)
                area = lab.point(lambda v, L=level: 255 if v == L else 0)
                found.append((area.histogram()[255], level, area.getbbox())); level += 1
    found.sort(reverse=True)
    kites = sorted(found[:6], key=lambda f: f[2][0])
    groups = [[f] for f in kites]
    for f in found[6:]:
        bb = f[2]; cx, cy = (bb[0] + bb[2]) / 2, (bb[1] + bb[3]) / 2
        def score(g):
            k = g[0][2]; ox = min(bb[2], k[2]) - max(bb[0], k[0]); oy = min(bb[3], k[3]) - max(bb[1], k[1])
            return (max(ox, 0) * max(oy, 0), -abs(cx - (k[0] + k[2]) / 2))
        max(groups, key=score).append(f)
    print(sheet, 'kites', [g[0][2] for g in groups], 'pieces', len(found))
    im = src.convert('RGBA')
    sizes = {}
    for k, g in enumerate(groups, 1):
        levels = {f[1] for f in g}
        mine = lab.point(lambda v: 255 if v in levels else 0)
        alpha = ImageChops.multiply(ink.filter(ImageFilter.MaxFilter(3)), mine).filter(ImageFilter.GaussianBlur(1))
        part = im.copy(); part.putalpha(alpha)
        box = part.getchannel('A').point(lambda v: 255 if v > 30 else 0).getbbox()
        part = part.crop((max(box[0] - 8, 0), max(box[1] - 8, 0), min(box[2] + 8, W), min(box[3] + 8, H)))
        part.save(D + f'{name}-{k}.webp', quality=92); sizes[k] = list(part.size)
    print(name, sizes)


cut('kites-v4-sheet-original.png', 'kite2')
cut('kites-v4-messy-sheet-original.png', 'kite-messy')
