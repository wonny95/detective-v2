"""Cut the tutorial's pointer, Dalton's (the mouse detective's) right hand seen from the back (user request 2026-12-14:
생쥐 손으로), from the Gemini picture assets/ui/tutorial-paw-mouse-gemini-original.jpg (one hand on magenta): alpha by how
magenta a pixel is (as cut-tutorial-paw.py), cropped to the drawing, room added on the left so the fingertip stands at
25% of the width as the squirrel paw's did (the guides line the paw up by that: left = spot - 11px of a 44px paw), the
longer side 200px -> assets/ui/tutorial-paw.webp."""
from PIL import Image

def key(im):
    out = Image.new('RGBA', im.size)
    src, dst = im.load(), out.load()
    W, H = im.size
    for y in range(H):
        for x in range(W):
            r, g, b = src[x, y]
            k = min(r, b) - g                      # about 255 on magenta, below 0 on the drawing
            a = 1.0 if k < 60 else 0.0 if k > 170 else (170 - k) / 110
            if a <= 0: dst[x, y] = (0, 0, 0, 0); continue
            if a < 1:
                r = (r - (1 - a) * 255) / a; b = (b - (1 - a) * 255) / a
            dst[x, y] = (max(0, min(255, round(r))), g, max(0, min(255, round(b))), round(a * 255))
    return out

src = Image.open('assets/ui/tutorial-paw-mouse-gemini-original.jpg').convert('RGB')
src = src.resize((src.width // 4, src.height // 4), Image.LANCZOS)   # 416 x 624 is plenty for a 200px pointer
out = key(src)
a = out.getchannel('A').point(lambda v: 255 if v > 64 else 0)
l, t, r, b = a.getbbox()
part = out.crop((l, t, r, b))
pa = part.getchannel('A')
row = 8                                          # just under the very top of the finger
xs = [x for x in range(part.width) if pa.getpixel((x, row)) > 128]
tip = (xs[0] + xs[-1]) / 2
# pad the left (or the right) so that tip / width = 0.25
pad_l = max(0, round((0.25 * part.width - tip) / 0.75))
pad_r = max(0, round(tip / 0.25 - part.width)) if pad_l == 0 else 0
canvas = Image.new('RGBA', (part.width + pad_l + pad_r + 4, part.height + 4), (0, 0, 0, 0))
canvas.alpha_composite(part, (pad_l + 2, 2))
s = 200 / max(canvas.size)
canvas = canvas.resize((round(canvas.width * s), round(canvas.height * s)), Image.LANCZOS)
canvas.save('assets/ui/tutorial-paw.webp', quality=92)
ca = canvas.getchannel('A')
xs = [x for x in range(canvas.width) if ca.getpixel((x, 4)) > 128]
print('tutorial-paw', canvas.size, 'tip x', round((xs[0] + xs[-1]) / 2 / canvas.width, 3))
