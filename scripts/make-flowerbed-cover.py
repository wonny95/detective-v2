"""Case 04 list cover (user request 2026-12-12): the garden picture closer on the flowerbed, so the trodden hole shows.
garden.webp (2752x1288) cut around the bed to the card's 1.42 and saved as garden-cover.webp (800x563).
Run from the project folder: python scripts/make-flowerbed-cover.py"""
from PIL import Image

im = Image.open('assets/places/flowerbed/garden.webp').convert('RGB')
w = 1150; h = round(w / 1.42)               # the bed runs about 870-2400 across, the hole near 1500, 900
cx, bottom = 1560, 1110                     # the hole a little left of the middle, the bed edge low in the card
box = (cx - w // 2, bottom - h, cx + w // 2, bottom)
im.crop(box).resize((800, 563), Image.LANCZOS).save('assets/places/flowerbed/garden-cover.webp', quality=88)
print('garden-cover.webp', box)

# solved (user request 2026-12-12): Ollie and Gus planting new seedlings in the trodden patch, from
# replant-gemini-original.jpg: the list card (centre cut to 1.42) and the review's first photo (3:2)
src = Image.open('assets/places/flowerbed/replant-gemini-original.jpg').convert('RGB')
W, H = src.size; cw = round(H * 1.42)
src.crop(((W - cw) // 2, 0, (W - cw) // 2 + cw, H)).resize((800, 563), Image.LANCZOS).save('assets/places/flowerbed/replant-cover.webp', quality=88)
src.resize((1200, 800), Image.LANCZOS).save('assets/places/flowerbed/replant.webp', quality=86)
print('replant-cover.webp, replant.webp')
