"""Time capsule case (10년 전의 약속): the three places, drawn wide like stage 1's park (user decision 2026-12-08: one
picture with the whole school looked wrong, "배경을 분리하는건 어때?"; wide so the talk camera never runs past the
picture). Nano Banana 2, 16:9 2K (2752x1536), the kite park (job b5548faf) as the style reference:
  gate-v6-higgsfield-original.png  the main gate and the front yard, walled all round but the gate (a low wall and railing on
                                   the right), a row of bushes inside it by the flagpole: the old stump is among them (job
                                   d49ed91e, an edit of gate-v5 b1bff23c; user decisions: the stump in the front yard, no
                                   reunion props, "담벼락을 다 막고 앞쪽에 풀숲들이")
  field-v3-higgsfield-original.png the dirt sports ground, the goal, the sunshade; no flagpole or bushes (job 12805995)
  gym-higgsfield-original.png      beside the gym, the bike rack, the small tree (job b9d81241)
  yard-end-higgsfield-original.png (replaced by yard-end-v2 below, file removed 2026-12-10) the ending's place: the yard by the stump, bushes cleared, a small dug hole, open ground on
                                   both sides for the four (Nano Banana 3, 16:9 2K 2720x1530, job 21864eeb, an edit of
                                   stump-yard; user OK 2026-12-10); scaled to the others' width 2752 first
  gate-board-api-original.jpg      the notice board with posters (user pick 2026-12-10, "1,3번으로": a class reunion poster
                                   and school posters, no text; Gemini API nano-banana-3 16:9 2K 2720x1530, an edit of
                                   gate-v6). Only the board's inner panel is laid on gate-v6 (BOARD below), so the rest of
                                   the gate (the bushes, the stump) stays as it was (user OK "게시판 포스터 그림도 게임에 넣어줘")
  gate-board-v2-api-original.jpg   the same board with the reunion poster's children drawn as animal classmates (hedgehog,
                                   hippo, alpaca, bunnies, a fox; user 2026-12-10 "동물마을인데 사람들로 되어있는 것 이상함",
                                   A안, Gemini API edit of gate-board-api-original, OK "포스터 만든것도 게임에 넣어줘"); used now
                                   The clock's hour hand is moved from 8 to 4 by mirroring the face (below), no new picture.
Each band is rows 0..BAND (the sky is thin; the gate's pillars end at 1443); the floor is the ground under it, then
mirrored and again, to FLOOR px (as scripts/cut-kite-park-v6.py). Also the case card's cover from the gate.
Also the school map and the opened capsule as webp (end of this file).
Run from the project folder: python -I scripts/cut-capsule-places.py"""
from PIL import Image, ImageOps, ImageDraw, ImageFilter
D = 'assets/places/capsule/'
BAND, FLOOR = 1444, 560
BOARD = [(802, 780), (999, 778), (997, 938), (802, 999)]   # the board's inner panel in gate-v6 (2752 wide), inside its frame
for name, src in [('gate', 'gate-v6'), ('field', 'field-v3'), ('gym', 'gym')]:
    im = Image.open(D + src + '-higgsfield-original.png').convert('RGB')
    if im.width != 2752: im = im.resize((2752, round(im.height * 2752 / im.width)), Image.LANCZOS)
    if name == 'gate':   # the posters on the notice board
        board = Image.open(D + 'gate-board-v2-api-original.jpg').convert('RGB').resize(im.size, Image.LANCZOS)
        mask = Image.new('L', im.size, 0); ImageDraw.Draw(mask).polygon(BOARD, fill=255)
        im = Image.composite(board, im, mask.filter(ImageFilter.GaussianBlur(2)))
        # the clock at 4:00 (the detective's line "It's four o'clock"; user 2026-12-10 "4시로, 이미지 만들지 말고"): the face
        # mirrored about the minute hand (x 1444) gives a 4 o'clock hour hand and a clean face where the 8 o'clock one was
        CLOCK = (1334, 85, 1555, 305)
        mir = im.copy(); mir.paste(ImageOps.mirror(im.crop(CLOCK)), CLOCK[:2])
        mask = Image.new('L', im.size, 0); d = ImageDraw.Draw(mask)
        d.line([(1441, 197), (1418, 213)], fill=255, width=14); d.line([(1447, 197), (1470, 213)], fill=255, width=14)
        im = Image.composite(mir, im, mask.filter(ImageFilter.GaussianBlur(1.5)))
    im.crop((0, 0, im.width, BAND)).save(D + name + '.webp', quality=88)
    ground = im.crop((0, BAND, im.width, im.height))
    floor = Image.new('RGB', (im.width, FLOOR)); y, flip = 0, True
    while y < FLOOR:
        floor.paste(ImageOps.flip(ground) if flip else ground, (0, y)); y += ground.height; flip = not flip
    floor.save(D + name + '-floor.jpg', quality=85)
    print(name, im.width, BAND, 'ground', ground.height, 'floor', FLOOR)
    if name == 'gate':   # the school's front, for the case list
        im.crop((280, 30, 2480, 1259)).resize((688, 384), Image.LANCZOS).save(D + 'cover.jpg', quality=86)

# The ending's place, redrawn by the stage 1 way (user 2026-12-10: the first yard-end had 104 px of marked ground under
# the band, so its flipped floor showed a V pattern in the wide shot; "연 스테이지때 정했잖아"): yard-end-v2, Nano Banana 3,
# 16:9 2K 2720x1530 (job 05d73a4c, the yard-end as the reference): little sky, the wall, bushes and stump in the upper
# half, plain dirt down to the bottom. Scaled to 2752 wide; the whole picture is the band (STUMP_H 1548, so the camera
# keeps the most picture above the four), the floor the plain bottom FLOOR rows mirrored once
# (no repeated seam: all of them are plain dirt).
im = Image.open(D + 'yard-end-v2-higgsfield-original.png').convert('RGB')
im = im.resize((2752, round(im.height * 2752 / im.width)), Image.LANCZOS)
im.save(D + 'stumpyard.webp', quality=88)
ImageOps.flip(im.crop((0, im.height - FLOOR, im.width, im.height))).save(D + 'stumpyard-floor.jpg', quality=85)   # once, no repeat
print('stumpyard', im.width, im.height, 'floor', FLOOR)

# The school map (the board's close look and the case map, job b9c2f868: top-down, no text; the labels are the game's)
# and the opened capsule (its close look; v2 2026-12-10, Nano Banana 2.1 job 6a82bfb1, 2400 x 1792: the capsule, the
# photo with the four as children, the stump and bushes where they were), both 1200 × 896
# (schoolmap.webp itself is made by its own scripts now, from schoolmap-v6: not redone here)
for name, src in (('capsule-open', 'capsule-open-v2'),):
    Image.open(D + src + '-higgsfield-original.png').convert('RGB').resize((1200, 896), Image.LANCZOS).save(D + name + '.webp', quality=90)
    print(name + '.webp')

# The review's photo (the case card at COMPLETE, user request 2026-12-10 "엔딩 타임캡슐 이미지로"): the stump, the capsule
# and the class photo, cut from the same picture (no painting), 740 × 460
im = Image.open(D + 'capsule-open-v2-higgsfield-original.png').convert('RGB'); s = im.width / 1200
im.crop((int(400 * s), int(400 * s), int(1140 * s), int(860 * s))).resize((740, 460), Image.LANCZOS).save(D + 'review-photo.webp', quality=88)
print('review-photo.webp')
