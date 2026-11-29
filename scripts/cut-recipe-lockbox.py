"""The recipe box behind the case's spelling lock (user request 2026-11-30: the lock hangs on Grandma's recipe box, not
the minigames' treasure chest). Nano Banana 2.1 3:4, one picture, job 9ed39c31-a6d4-4703-8e6f-97935a7cf1aa (references:
the chest job a013f07f for the framing, the recipe props sheet job d033c844 for the box)
-> assets/places/recipe/lockbox-closed-higgsfield-original.png (896x1200).
Its staple sits where the chest's does (picture px x 436-461, y 676-744; the chest 437-460, 677-742), so index.html keeps
the chest's placement (.sg-chest) and only swaps the pictures (openCaseLock).
Writes assets/places/recipe/lockbox-closed.webp and lockbox-staple.webp (the staple alone, laid over the padlock).
Run from the project folder: python -I scripts/cut-recipe-lockbox.py"""
from PIL import Image, ImageFilter
SRC = 'assets/places/recipe/lockbox-closed-higgsfield-original.png'
im = Image.open(SRC).convert('RGB')
im.save('assets/places/recipe/lockbox-closed.webp', quality=88)
mask = Image.new('L', im.size); mp = mask.load()
R, X, Y0, Y1 = 14, 448, 676 + 13, 744 - 13      # a stadium: within R of the pill's centre line
for y in range(665, 760):
    for x in range(425, 472):
        if abs(x - X) <= R and Y0 - R <= y <= Y1 + R and (Y0 <= y <= Y1 or min(abs(y - Y0), abs(y - Y1)) ** 2 + (x - X) ** 2 <= R * R):
            mp[x, y] = 255
mask = mask.filter(ImageFilter.GaussianBlur(.8))
st = im.convert('RGBA'); st.putalpha(mask)
st.save('assets/places/recipe/lockbox-staple.webp', quality=90)
print('ok', mask.getbbox())
