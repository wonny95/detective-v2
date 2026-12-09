"""Umbrella case place: the village hall, drawn WIDE like stage 1's park (user request 2026-12-09: the narrow hall made the
talk camera run past its edges into the blur). hall-wide-v2-higgsfield-original.png: Nano Banana 3, 16:9 2K, 2720x1530,
job c7c2d861, the tall hall-v2-a (3:4) as the style reference, so the picture was composed anew (the first try, with the
nearly 16:9 hall band as the reference, copied it: hall-wide-higgsfield-original.png, not used). One straight-on back
wall with plain wall at both ends; from the left the door, the plant in its red pot, the notice board, the clock at four,
the festival poster, the window and the chair; floorboards laid left to right.
Scaled to 2752 wide (as the park and the time capsule places); the band is rows 0..BAND (hall.webp, HALL_W x HALL_H),
the floor the real boards under it, then its last rows repeated (faded together), to FLOOR (hall-floor.jpg, ART_FLOOR): the place view and the
talk camera only reach the real boards (user report 2026-12-10: a floor of the bottom rows mirrored looked reflected).
The narrow hall it replaces (hall-v2-a, 2026-11-18, user pick A) and the first hall (hall-higgsfield-original.jpg, its
stand-front.png and bazaar-photo.webp) stay on disk but are not cut.
Run from the project folder: python -I scripts/cut-umbrella-places.py"""
from PIL import Image, ImageOps
D = 'assets/places/umbrella/'
BAND, FLOOR = 1288, 560
im = Image.open(D + 'hall-wide-v2-higgsfield-original.png').convert('RGB')
im = im.resize((2752, round(im.height * 2752 / im.width)), Image.LANCZOS)
im.crop((0, 0, im.width, BAND)).save(D + 'hall.webp', quality=88)
ground = im.crop((0, BAND, im.width, im.height))
# past the real boards the floor goes on as its last REP rows again and again, not mirrored (as the robbery case's
# street: a mirror shows), each copy faded in over FADE rows
REP, FADE = 150, 40
floor = Image.new('RGB', (im.width, FLOOR)); floor.paste(ground, (0, 0))
strip = ground.crop((0, ground.height - REP - FADE, im.width, ground.height))
ramp = Image.linear_gradient('L').resize((im.width, FADE))   # 0 at the top, 255 at the bottom
y = ground.height
while y < FLOOR:
    under = floor.crop((0, y - FADE, im.width, y))
    floor.paste(Image.composite(strip.crop((0, 0, im.width, FADE)), under, ramp), (0, y - FADE))
    floor.paste(strip.crop((0, FADE, im.width, FADE + REP)), (0, y)); y += REP
floor.save(D + 'hall-floor.jpg', quality=85)
print('hall', im.width, BAND, 'ground', ground.height, 'floor', FLOOR)
