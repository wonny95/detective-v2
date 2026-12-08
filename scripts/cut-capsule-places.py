"""Time capsule case (10년 전의 약속): the three places, drawn wide like stage 1's park (user decision 2026-12-08: one
picture with the whole school looked wrong, "배경을 분리하는건 어때?"; wide so the talk camera never runs past the
picture). Nano Banana 2, 16:9 2K (2752x1536), the kite park (job b5548faf) as the style reference:
  gate-v6-higgsfield-original.png  the main gate and the front yard, walled all round but the gate (a low wall and railing on
                                   the right), a row of bushes inside it by the flagpole: the old stump is among them (job
                                   d49ed91e, an edit of gate-v5 b1bff23c; user decisions: the stump in the front yard, no
                                   reunion props, "담벼락을 다 막고 앞쪽에 풀숲들이")
  field-v3-higgsfield-original.png the dirt sports ground, the goal, the sunshade; no flagpole or bushes (job 12805995)
  gym-higgsfield-original.png      beside the gym, the bike rack, the small tree (job b9d81241)
Each band is rows 0..BAND (the sky is thin; the gate's pillars end at 1443); the floor is the ground under it, then
mirrored and again, to FLOOR px (as scripts/cut-kite-park-v6.py). Also the case card's cover from the gate.
Also the school map and the opened capsule as webp (end of this file).
Run from the project folder: python -I scripts/cut-capsule-places.py"""
from PIL import Image, ImageOps
D = 'assets/places/capsule/'
BAND, FLOOR = 1444, 560
for name, src in [('gate', 'gate-v6'), ('field', 'field-v3'), ('gym', 'gym')]:
    im = Image.open(D + src + '-higgsfield-original.png').convert('RGB')
    im.crop((0, 0, im.width, BAND)).save(D + name + '.webp', quality=88)
    ground = im.crop((0, BAND, im.width, im.height))
    floor = Image.new('RGB', (im.width, FLOOR)); y, flip = 0, True
    while y < FLOOR:
        floor.paste(ImageOps.flip(ground) if flip else ground, (0, y)); y += ground.height; flip = not flip
    floor.save(D + name + '-floor.jpg', quality=85)
    print(name, im.width, BAND, 'ground', ground.height, 'floor', FLOOR)
    if name == 'gate':   # the school's front, for the case list
        im.crop((280, 30, 2480, 1259)).resize((688, 384), Image.LANCZOS).save(D + 'cover.jpg', quality=86)

# The school map (the board's close look and the case map, job b9c2f868: top-down, no text; the labels are the game's)
# and the opened capsule (its close look, job 9ed2aa82), both 1200 × 896 as drawn
for name in ('schoolmap', 'capsule-open'):
    Image.open(D + name + '-higgsfield-original.png').convert('RGB').save(D + name + '.webp', quality=90)
    print(name + '.webp')
