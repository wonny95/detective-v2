"""The Ten-Year Promise (Case 13) once solved (user request 2026-12-13): Mrs. Penny, Max, Lulu and Bo round the stump
with the opened capsule and the old class photo, cut to the list card from the middle -> reunion-cover.webp.
The review's first photo stays review-photo.webp (the opened capsule, user decision 2026-12-10).
Run from the project folder: python -I scripts/make-capsule-covers.py   (Pillow only)"""
from PIL import Image

P = 'assets/places/capsule/'
im = Image.open(P + 'reunion-gemini-original.jpg').convert('RGB')
W, H = im.size; w = round(H * 1.42); x0 = (W - w) // 2
im.crop((x0, 0, x0 + w, H)).resize((800, 563), Image.LANCZOS).save(P + 'reunion-cover.webp', quality=88)
print('reunion-cover.webp')
