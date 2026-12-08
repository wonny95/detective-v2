"""Time capsule case (10년 전의 약속): the stump close look in the front yard (user decision 2026-12-08: the old stump is
hidden by bushes along the front wall, by the flagpole, and the bushes are cleared clump by clump as in stage 1's kite
looks; seen from inside the yard toward the wall, "반대방향으로 보는 이미지").
  stump-yard-higgsfield-original.png  from inside the yard: the low wall and railing, the bush row, the stump in front of it,
                                      the flagpole's foot on its left (job 719f07dd, 4:3 1200x896; references gate-v6
                                      d49ed91e, the first stump e20a4fd5, the bushes afd3a17b)
  bushes-higgsfield-original.png      four bush clumps on magenta, 2x2 (job afd3a17b, 1:1 1024)
stump-yard.webp: the picture as made (the close look draws it 768 high, STUMP_K in index.html).
bush-1..4.webp: each clump cut from its quarter, magenta made clear, trimmed to the clump.
Run from the project folder: python -I scripts/cut-capsule-stump.py"""
from PIL import Image
D = 'assets/places/capsule/'
Image.open(D + 'stump-yard-higgsfield-original.png').convert('RGB').save(D + 'stump-yard.webp', quality=88)
print('stump-yard')

sheet = Image.open(D + 'bushes-higgsfield-original.png').convert('RGB')
w, h = sheet.size
for n, (qx, qy) in enumerate([(0, 0), (1, 0), (0, 1), (1, 1)], 1):
    q = sheet.crop((qx * w // 2, qy * h // 2, (qx + 1) * w // 2, (qy + 1) * h // 2)).convert('RGBA')
    px = q.load()
    for j in range(q.height):
        for i in range(q.width):
            r, g, b, _ = px[i, j]
            m = min(r, b) - g                # magenta: red and blue high, green low
            if m > 120: px[i, j] = (r, g, b, 0)
            elif m > 40:                     # the soft edge: partly clear, the pink taken out
                a = int(255 * (120 - m) / 80); px[i, j] = (g + 20, min(255, g + 40), g // 2, a)
    box = q.getbbox()
    q.crop(box).save(D + f'bush-{n}.webp', quality=90)
    print(f'bush-{n}', q.crop(box).size)
