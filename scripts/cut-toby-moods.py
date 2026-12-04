"""Toby's two extra poses (kite case, user request 2026-12-04): sad holding the reel with the broken string (left half
of toby-moods-higgsfield-original.png, job 4692cf03; its right pose was redrawn) and happy hugging his kite
(toby-happy-higgsfield-original.png, job 6c889f51). Both on flat light grey: the grey is flooded in from the edges,
the figure trimmed (the sad one's string is cut at the feet: it lies on the ground below them), padded and sized like
toby-higgsfield.png (700 px high) -> toby-sad.png / toby-happy.png.
Run from the project folder: python -I scripts/cut-toby-moods.py"""
from PIL import Image, ImageDraw, ImageFilter
D = 'assets/characters/'
def cut(src, out_name, floor=None):
    src = src.convert('RGB'); W, H = src.size
    work = src.copy(); bgc = src.getpixel((4, 4))
    for x, y in [(x, 0) for x in range(0, W, 8)] + [(x, H - 1) for x in range(0, W, 8)] + [(0, y) for y in range(0, H, 8)] + [(W - 1, y) for y in range(0, H, 8)]:
        p = work.getpixel((x, y))
        if p != (255, 0, 255) and sum(abs(a - b) for a, b in zip(p, bgc)) < 40:
            ImageDraw.floodfill(work, (x, y), (255, 0, 255), thresh=34)
    a = Image.new('L', (W, H), 255); ap = a.load(); wp = work.load()
    for y in range(H):
        for x in range(W):
            if wp[x, y] == (255, 0, 255) or (floor and y > floor): ap[x, y] = 0
    a = a.filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(.7))
    out = src.convert('RGBA'); out.putalpha(a)
    out = out.crop(a.point(lambda v: 255 if v > 40 else 0).getbbox())
    # as toby-higgsfield.png: the figure 665 px high, 17 px over it, 18 under and at the sides (same size, same feet)
    out = out.resize((round(out.width * 665 / out.height), 665), Image.LANCZOS)
    pad = Image.new('RGBA', (out.width + 36, 700), (0, 0, 0, 0)); pad.paste(out, (18, 17))
    pad.save(D + out_name + '.png', optimize=True); pad.save(D + out_name + '.webp', quality=92)
    print(out_name, pad.size)
sheet = Image.open(D + 'toby-moods-higgsfield-original.png')
cut(sheet.crop((0, 0, 512, sheet.height)), 'toby-sad', floor=912)
cut(Image.open(D + 'toby-happy-higgsfield-original.png'), 'toby-happy')
