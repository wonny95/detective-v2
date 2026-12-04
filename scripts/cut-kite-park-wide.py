"""Kite case (Case 01): the park widened for wide screens (user request 2026-12-04, stage 1 only for now).

The Higgsfield outpaint of the 9:16 park (park-wide-outpaint-4k-higgsfield-original.png), at park-hi's scale
(2207 wide; 1536 = the old band's width). At 1376 scale the old band sat at x 301 and the new one is 1977 wide.
Writes park-wide-hi.webp (2207x1179), park-wide.webp (1977x1056) and park-wide-floor.jpg (1977 wide). The old park.webp / park-hi.webp / park-floor.jpg stay.
Run from the project folder: python -I scripts/cut-kite-park-wide.py"""
from PIL import Image
D = 'assets/places/kite/'
# 2026-12-04, user: the old band pasted in showed seams (the bench cut, colour and sharpness changing): the park is
# now the outpaint alone, one picture. The old band matched it best at x 338, y 924 (at this scale), so the band is
# cut from y 924 and everything moves by KITE_X = 301 (+2 px at most). The pieces drawn over it (bed, trees) are cut
# again from this picture (cut-kite-places.py bed part, cut-kite-tree.py with WIDE).
Y = 924
comp = Image.open(D + 'park-wide-outpaint-4k-higgsfield-original.png').convert('RGB')
comp = comp.resize((2207, round(comp.height * 2207 / comp.width)), Image.LANCZOS)
band = comp.crop((0, Y, comp.width, Y + 1179))
band.save(D + 'park-wide-hi.webp', quality=90)
W = round(comp.width * 1376 / 1536)
band.resize((W, 1056), Image.LANCZOS).save(D + 'park-wide.webp', quality=88)
floor = comp.crop((0, Y + 1179, comp.width, comp.height))
fh = round(floor.height * 1376 / 1536)
floor.resize((W, fh), Image.LANCZOS).save(D + 'park-wide-floor.jpg', quality=85)
print('band', band.size, 'W', W, 'floor h', fh)
