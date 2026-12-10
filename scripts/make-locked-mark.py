"""Locked case folder picture (the drawn "?", user request 2026-12-11) from the Gemini original.
- the "?" a little smaller (SHRINK): the picture is drawn smaller in the middle and the paper around it is the same
  picture at full size (only plain paper shows there), the seam feathered so it does not show;
- colour toned down like the locked folder (SAT, a little darker: DIM).
Run: python -I scripts/make-locked-mark.py"""
from PIL import Image, ImageFilter, ImageEnhance, ImageDraw
SRC = 'assets/ui/case-locked-mark-gemini-original.jpg'
OUT = 'assets/ui/case-locked-mark.webp'
W, H = 480, 320
SHRINK, SAT, DIM, FEATHER = .8, .55, .96, 12   # a narrow seam: the full-size "?" behind starts 18% in

def main():
    im = Image.open(SRC).convert('RGB')
    base = im.resize((W, H), Image.LANCZOS)   # the outer paper as drawn (its "?" is inside the part covered)
    w, h = round(W * SHRINK), round(H * SHRINK)
    inner = im.resize((w, h), Image.LANCZOS)
    mask = Image.new('L', (w, h), 0)
    ImageDraw.Draw(mask).rectangle([FEATHER, FEATHER, w - FEATHER, h - FEATHER], fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(FEATHER / 2))
    base.paste(inner, ((W - w) // 2, (H - h) // 2), mask)
    out = ImageEnhance.Brightness(ImageEnhance.Color(base).enhance(SAT)).enhance(DIM)
    out.save(OUT, quality=86)
    print(OUT, out.size)

if __name__ == '__main__':
    main()
