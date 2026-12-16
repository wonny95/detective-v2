"""Violin case: cut the three sleeve pairs and Tara's photo out of one sheet.

Sheet (Higgsfield Nano Banana 3 2K 16:9, flat magenta, job f598e58b-2b9f-41d8-93b2-9e91ef228ffb; user 2026-12-16:
the old sleeves cut from the cream sheet had flat-cut tops and ragged edges, and the photo that flies from Tara's paws
was cut out of her picture with her paws as holes; "한장만 만드는데 안에서 다 해결" — one picture for all four):
  assets/places/violin/sleeves-photo-sheet-higgsfield-original.png
Quarters: top left Owen's sleeves, top right Ivo's, bottom left Momo's, bottom right the photo alone.

Writes assets/places/violin/sleeves-owen.webp, sleeves-ivo.webp, sleeves-momo.webp (300 tall, as before) and
assets/characters/tara-photo-clean.webp (the photo flying to 소지품).
Run from the project folder: python -I scripts/cut-violin-sleeves-photo.py   (Pillow only)"""
from PIL import Image

SRC = 'assets/places/violin/sleeves-photo-sheet-higgsfield-original.png'


def unmagenta(px):
    r, g, b = px[:3]
    # min(r, b): pink paws and red stripes keep their colour (see cut-capsule-characters.py)
    mag = min(1.0, max(0.0, (min(r, b) - g - 40) / 140))
    al = 1 - mag
    if al <= 0.02:
        return (0, 0, 0, 0)
    un = lambda v, m: int(min(255, max(0, (v - m * (1 - al)) / al)))
    return (un(r, 255), un(g, 0), un(b, 255), int(al * 255))


def biggest_parts(img, keep_min=400):
    """Drop specks: alpha kept only in pieces of at least keep_min solid pixels (4-connected flood fill)."""
    a = img.getchannel('A'); w, h = img.size; px = a.load()
    seen = bytearray(w * h); keep = bytearray(w * h)
    for y0 in range(h):
        for x0 in range(w):
            i0 = y0 * w + x0
            if seen[i0] or px[x0, y0] <= 40: continue
            stack, part = [(x0, y0)], []
            seen[i0] = 1
            while stack:
                x, y = stack.pop(); part.append(y * w + x)
                for nx, ny in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
                    if 0 <= nx < w and 0 <= ny < h:
                        j = ny * w + nx
                        if not seen[j] and px[nx, ny] > 40: seen[j] = 1; stack.append((nx, ny))
            if len(part) >= keep_min:
                for j in part: keep[j] = 1
    out = img.copy(); op = out.load()
    for y in range(h):
        for x in range(w):
            if not keep[y * w + x] and op[x, y][3] <= 200:
                # faint edge pixels next to kept ones stay (anti-aliasing): kept if a neighbour is kept
                if not any(0 <= x + dx < w and 0 <= y + dy < h and keep[(y + dy) * w + x + dx] for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))):
                    op[x, y] = (0, 0, 0, 0)
            elif not keep[y * w + x]:
                op[x, y] = (0, 0, 0, 0)
    return out


def cut(box):
    piece = Image.open(SRC).convert('RGB').crop(box)
    k = Image.new('RGBA', piece.size); k.putdata([unmagenta(p) for p in piece.getdata()])
    k = biggest_parts(k)
    return k.crop(k.getchannel('A').point(lambda v: 255 if v > 40 else 0).getbbox())


W, H = Image.open(SRC).size
mx, my = W // 2, H // 2
for name, box in (('owen', (0, 0, mx, my)), ('ivo', (mx, 0, W, my)), ('momo', (0, my, mx, H))):
    p = cut(box)
    p = p.resize((round(p.width * 300 / p.height), 300), Image.LANCZOS)
    p.save(f'assets/places/violin/sleeves-{name}.webp', quality=92)
    print(name, p.size)
ph = cut((mx, my, W, H))
ph = ph.resize((360, round(ph.height * 360 / ph.width)), Image.LANCZOS)
ph.save('assets/characters/tara-photo-clean.webp', quality=92)
print('photo', ph.size)
