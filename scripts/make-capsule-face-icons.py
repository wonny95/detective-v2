"""160 px face icons for the time capsule case's people (Penny, Max, Lulu, Bo), cut from their talk sprites with the
same white rim as the other cases' icons (scripts/make-twins-face-icons.py). They were missing: the discovery notice
showed the pending silhouette (user request 2026-12-09 "아이콘 넣어줘"). The face boxes are the sprites' `face` (SPRITES).
usage: python -I scripts/make-capsule-face-icons.py
"""
from PIL import Image, ImageFilter

FACES = {   # id: face box x y side
    'penny': (23, 18, 440),   # her quills are wide: the whole round of her head, so the sides aren't cut straight
    'max': (78, 20, 300),
    'lulu': (25, 5, 340),
    'bo': (58, 8, 270),   # closer than his talk face box, his head is narrow
}
for id, (x, y, side) in FACES.items():
    im = Image.open(f'assets/characters/{id}-higgsfield.webp').convert('RGBA')
    face = Image.new('RGBA', (side, side)); face.paste(im.crop((x, y, x + side, y + side)), (0, 0))
    icon = Image.new('RGBA', (160, 160)); icon.paste(face.resize((148, 148), Image.LANCZOS), (6, 6))
    rim = icon.getchannel('A').point(lambda v: 255 if v > 40 else 0).filter(ImageFilter.MaxFilter(7)).filter(ImageFilter.GaussianBlur(.8))
    white = Image.new('RGBA', (160, 160), (255, 255, 255, 255)); white.putalpha(rim)
    white.alpha_composite(icon); white.save(f'assets/ui/icons-v2/{id}.png', optimize=True); white.save(f'assets/ui/icons-v2/{id}.webp', quality=90)
    print(id)
