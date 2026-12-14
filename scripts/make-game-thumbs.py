"""The two training games' pictures on the case list (user request 2026-12-13: the same thumbnails as before, drawn in
the game's illustrated style): the Gemini originals cut to the card's 1.42 from the middle.
assets/ui/game-match-gemini-original.jpg -> game-match.webp, game-spell-v2-gemini-original.jpg -> game-spell.webp
(spell v2 2026-12-14: the spelling puzzle on a desk, user pick A, the first one looked empty)
Run from the project folder: python -I scripts/make-game-thumbs.py   (Pillow only)"""
from PIL import Image

SRC = {'match': 'game-match-gemini-original.jpg', 'spell': 'game-spell-v2-gemini-original.jpg'}
for n in ('match', 'spell'):
    im = Image.open(f'assets/ui/{SRC[n]}').convert('RGB')
    W, H = im.size; w = round(H * 1.42); x = (W - w) // 2
    im.crop((x, 0, x + w, H)).resize((800, 563), Image.LANCZOS).save(f'assets/ui/game-{n}.webp', quality=88)
    print(f'game-{n}.webp')
