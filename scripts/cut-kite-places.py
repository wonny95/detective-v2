"""Kite case (Case 01): the park, one tall Higgsfield picture cut to band + floor.

The park redrawn 2026-12-01 (user request: the leaves over the kites in the trees looked pasted on; "redraw the
background if need be", 9:16): park-v5-higgsfield-original.png (Nano Banana 2, 2K 9:16, 1536x2752, job 5b00929d, drawn
after the park before it, park-v3, as its reference), its crowns low and full and its flower bed drawn empty (soil and
sprouts, no flowers: the drawn bunches stand in it). Scaled to 1376 wide (2465 tall): a 1376x1056 band from TOP is the
place (park.webp; artHeight 1056, sizeRef 768, as the other tall bands), the lawn under it the floor (park-floor.jpg,
ART_FLOOR, not mirrored: it is drawn to the bottom). park-hi.webp is the same band at the original's full size
(1536 wide), drawn in the park and its close looks (KITE_ZOOM) so they stay sharp.

The leaves over the tree kites (user pick B, 2026-12-01): no leaves drawn apart from the park. Each cover is cut out of
the band itself (leafcover-<place>-<i>.webp, two per tree, LEAF_COVERS: the same boxes as KITE_PLACES' tree covers in
index.html), so it sits on the picture exactly as the picture is; a tap sweeps it away and the kite under it shows, on
the same leaves. Its edge: a soft oval, the whole of it (a mask of the leaves alone left holes in the pale leaves and
over the branches, where the kite showed through), the spots chosen in the thick of the leaves.
The old pictures (park-v3/park-higgsfield/park-v2 originals, bed-noflowers-original.png, leafclump-*, leaves-sheet-*)
are kept on disk, not used. The parted-leaves try (job aea6c6f3) is not used (user pick B).
The flower bed (user request 2026-12-01: the separate bunches parting looked foreign; one picture with the flowers
standing and parted, made in one go): bed-flowers-higgsfield-original.png (Nano Banana 2 1K 16:9, job 86bc7ea9), two
panels from a crop of the band (BED_BOX, stacked twice as the reference): top the bed full of flowers, bottom the same
with the flowers in the middle bent apart. Each panel fitted onto the crop (TOP_PANEL / BOT_PANEL: found by matching
the fence). The top one is pasted into the band (the park has its flowers); bed-parted.webp is the bottom one, drawn
over the bed while parted; bed-front.webp the standing flowers round the kite's spot below their tops (over the kite,
so only its top shows); bed-board.webp the planter's front board of the parted one (over the kite's foot).
Run from the project folder: python -I scripts/cut-kite-places.py"""
from PIL import Image, ImageChops, ImageDraw, ImageFilter
D = 'assets/places/kite/'
TOP, BAND = 824, 1056
# KITE_PLACES' tree covers in index.html: [place index, [x, y, w, h] per cover] (park px of the 1376-wide band)
LEAF_COVERS = {
    0: [(105, 165, 110, 175), (185, 165, 110, 175)],
    1: [(515, 213, 110, 175), (595, 213, 110, 175)],
    5: [(1055, 195, 110, 175), (1135, 195, 110, 175)],
}

full = Image.open(D + 'park-v5-higgsfield-original.png').convert('RGB')
k = full.width / 1376
im = full.resize((1376, round(full.height / k)), Image.LANCZOS)
band = full.crop((0, round(TOP * k), full.width, round((TOP + BAND) * k)))

# the flower bed: BED_BOX in band px; the panels' boxes in the sheet; the planter's part of the box (BED_IN), the
# standing flowers over the kite (FRONT: round the kite's spot, under the flowers' tops) and the front board (BOARD)
BED_BOX, TOP_PANEL, BOT_PANEL = (400, 640, 1000, 808), (0, -2, 1378, 374), (0, 392, 1378, 768)
BED_IN, FRONT, BOARD = (32, 40, 572, 166), (150, 62, 460, 168), 136
sheet = Image.open(D + 'bed-flowers-higgsfield-original.png').convert('RGB')
bw, bh = BED_BOX[2] - BED_BOX[0], BED_BOX[3] - BED_BOX[1]
fw, fh = round(bw * k), round(bh * k)
def soft(box, blur, size=(bw, bh)):
    m = Image.new('L', size, 0); ImageDraw.Draw(m).rectangle(box, fill=255); m = m.filter(ImageFilter.GaussianBlur(blur))
    return m.resize((fw, fh), Image.LANCZOS)
top = sheet.crop(TOP_PANEL).resize((fw, fh), Image.LANCZOS)
# the bottom panel ends at the sheet's edge: its last rows (grass under the planter) come from the top one
bot = sheet.crop(BOT_PANEL).resize((fw, round(fh * (BOT_PANEL[3] - BOT_PANEL[1]) / 382)), Image.LANCZOS)
bot_full = top.copy(); bot_full.paste(bot, (0, 0))
at = (round(BED_BOX[0] * k), round(BED_BOX[1] * k))
empty = band.crop((at[0], at[1], at[0] + fw, at[1] + fh))   # the bed as drawn, empty: what differs from it is the flowers
# a panel goes in only where its flowers are (where it differs from the empty bed, gaps closed) and over the planter,
# so the fence and the bushes over the flowers stay the park's own (the panels' redrawn fence showed a seam)
def flowers(panel):
    d = ImageChops.difference(panel, empty).convert('L').point(lambda v: 255 if v > 22 else 0)
    d = d.filter(ImageFilter.MedianFilter(5)).filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.MinFilter(9)).filter(ImageFilter.GaussianBlur(1.5))
    return ImageChops.multiply(d, soft((BED_IN[0], 44, BED_IN[2], bh), 2))
planter = soft((BED_IN[0], 96, BED_IN[2], BED_IN[3]), 4)
top_mask = ImageChops.lighter(flowers(top), planter)
bot_mask = ImageChops.lighter(flowers(bot_full), planter)
band.paste(top, at, top_mask)
parted = band.crop((at[0], at[1], at[0] + fw, at[1] + fh)); parted.paste(bot_full, (0, 0), bot_mask)
# the parted piece over the flowered bed: where either has flowers (the standing ones go where the parted ones are not)
out = parted.convert('RGBA'); out.putalpha(ImageChops.lighter(top_mask, bot_mask)); out.save(D + 'bed-parted.webp', quality=92)
# the front flowers: the standing ones round the kite's spot, along their own outline (over the kite, so only its top
# shows, and the glow in the close look follows the flowers)
front = band.crop((at[0], at[1], at[0] + fw, at[1] + fh)).convert('RGBA')
front.putalpha(ImageChops.multiply(top_mask, soft((FRONT[0], 0, FRONT[2], bh), 8))); front.save(D + 'bed-front.webp', quality=92)
board = parted.convert('RGBA'); board.putalpha(soft((BED_IN[0], BOARD, BED_IN[2], bh), 1)); board.save(D + 'bed-board.webp', quality=92)
print('bed', (fw, fh))

band.save(D + 'park-hi.webp', quality=90)
band.resize((1376, BAND), Image.LANCZOS).save(D + 'park.webp', quality=88)
floor = im.crop((0, TOP + BAND, 1376, im.height))
floor.save(D + 'park-floor.jpg', quality=85)
print('park', im.size, 'band', band.size, 'floor h', floor.height)

for place, covers in LEAF_COVERS.items():
    for i, (x, y, w, h) in enumerate(covers):
        box = tuple(round(v * k) for v in (x, y, x + w, y + h))
        piece = band.crop(box)
        oval = Image.new('L', piece.size, 0)
        ImageDraw.Draw(oval).ellipse((piece.width * .08, piece.height * .06, piece.width * .92, piece.height * .94), fill=255)
        oval = oval.filter(ImageFilter.GaussianBlur(piece.width * .07))
        out = piece.convert('RGBA'); out.putalpha(oval)
        out.save(D + f'leafcover-{place}-{i}.webp', quality=92)
        print(f'leafcover-{place}-{i}', out.size)
