"""Kite case (Case 01): the park redrawn wide (user request 2026-12-04: the widened park showed seams and looked
smeared; "make it new with Gemini 2K, not by extending", the 2026-12-01 park as the style). park-v6-wide-higgsfield-
original.png (Nano Banana 2, 2K 16:9, 2752x1536, job b5548faf, park-v5 job 5b00929d as the reference), user: "이 그림 그대로".
The park px are the picture's own px (KITE_W 2752). The band is rows Y0..Y0+BAND (KITE_H): 2752 / (1.3 x BAND) = 16:9,
so a 16:9 screen is filled (the place view shows the band and up to 30% of it in floor). The floor is the lawn under
the band, then the same lawn mirrored and again (plain grass), to FLOOR px.
Writes park-v6.webp (the band), park-v6-floor.jpg. Run from the project folder: python -I scripts/cut-kite-park-v6.py"""
from PIL import Image, ImageOps
D = 'assets/places/kite/'
Y0, BAND, FLOOR = 150, 1190, 560
im = Image.open(D + 'park-v6-wide-higgsfield-original.png').convert('RGB')
im.crop((0, Y0, im.width, Y0 + BAND)).save(D + 'park-v6.webp', quality=90)
lawn = im.crop((0, Y0 + BAND, im.width, im.height))
floor = Image.new('RGB', (im.width, FLOOR)); y, flip = 0, False
while y < FLOOR:
    floor.paste(ImageOps.flip(lawn) if flip else lawn, (0, y)); y += lawn.height; flip = not flip
floor.save(D + 'park-v6-floor.jpg', quality=85)
print('band', im.width, BAND, 'lawn', lawn.height, 'floor', FLOOR)
