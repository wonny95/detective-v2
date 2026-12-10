"""The twins case's van interior close look as one wide 3:2 picture (user request 2026-12-10, "밴 안 다시 만들어줘";
reference: van-inside-higgsfield-original.png). Only made smaller: 2496x1664 -> 2400x1600 webp. No floor (a close look).
Run: python -I scripts/make-van-wide.py"""
from PIL import Image
P = 'assets/places/twins/'
im = Image.open(P + 'van-inside-wide-api-original.jpg').convert('RGB').resize((2400, 1600), Image.LANCZOS)
im.save(P + 'van-inside-wide.webp', quality=88, method=6)
print('van-inside-wide', im.size)
