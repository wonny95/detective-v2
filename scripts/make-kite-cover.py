# The kite case's list photo (user request 2026-12-11): crying Toby holding the empty reel in the park, close on his
# head and the reel (like the umbrella cover), not the park alone. Both pictures as made: assets/characters/toby-sad.webp
# over assets/places/kite/park-v6.webp, cut to the list photo's ratio (1.42).
from PIL import Image
OUT = 'assets/places/kite/toby-sad-cover.webp'
T = Image.open('assets/characters/toby-sad.png').convert('RGBA')
P = Image.open('assets/places/kite/park-v6.webp').convert('RGBA')
th = 1000; T = T.resize((round(T.width * th / T.height), th), Image.LANCZOS)
cx, feet = 760, 1160                      # on the path, left of the flowerbed fence
tx, ty = cx - T.width // 2, feet - th
P.alpha_composite(T, (tx, ty))
Ht = round(th * .7); W = round(Ht * 1.42)
x0, y0 = cx - W // 2, ty - 30
P.crop((x0, y0, x0 + W, y0 + Ht)).convert('RGB').resize((800, round(800 / 1.42)), Image.LANCZOS).save(OUT, quality=88, method=6)
print(OUT, W, Ht)

# After the case is solved (user request 2026-12-11): Toby flying his kite in the park (Gemini, toby-fly-gemini-original),
# the list photo (cut to 1.42 around Toby and the kite) and the review's first photo.
F = Image.open('assets/places/kite/toby-fly-gemini-original.jpg').convert('RGB')
fw = round(F.height * 1.42); fx = (F.width - fw) // 2
F.crop((fx, 0, fx + fw, F.height)).resize((800, round(800 / 1.42)), Image.LANCZOS).save('assets/places/kite/toby-fly-cover.webp', quality=88, method=6)
F.resize((1200, 800), Image.LANCZOS).save('assets/places/kite/toby-fly.webp', quality=86, method=6)
print('toby-fly-cover.webp, toby-fly.webp')
