# The place pictures the game shows as JPG become WebP at quality 90 (user request 2026-12-17, the app's size; quality
# kept high so the second compression is not seen). The game asks for the .webp.
#
#   python scripts/jpg-to-webp.py <list file>      one served path a line (assets/places/...jpg), made by build-dist
#   python scripts/jpg-to-webp.py a.jpg b.jpg       given pictures
#
# Run it after a script makes a JPG again (the cut-*-wide.py floors, add-christmas-*.py): the game no longer reads the
# .jpg. A .webp newer than its .jpg is skipped. The .jpg stays where it is until it is sent to the recycle bin by hand.
import os
import sys
from PIL import Image

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
args = sys.argv[1:]
if len(args) == 1 and not args[0].lower().endswith('.jpg'):
    with open(args[0], encoding='utf-8') as f:
        args = [line.strip() for line in f if line.strip()]
before = after = made = kept = 0
for rel in args:
    src = os.path.join(ROOT, rel)
    dst = src[:-4] + '.webp'
    if os.path.exists(dst) and os.path.getmtime(dst) >= os.path.getmtime(src):
        kept += 1
        continue
    with Image.open(src) as im:
        im.convert('RGB').save(dst, 'WEBP', quality=90, method=6)
    before += os.path.getsize(src); after += os.path.getsize(dst); made += 1
print(f'made {made} webp ({before / 1048576:.1f}MB of jpg -> {after / 1048576:.1f}MB), {kept} already done')
