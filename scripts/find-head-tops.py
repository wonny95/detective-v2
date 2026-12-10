"""Where each person's head is in their picture, for the ! over it (user request 2026-12-10: "느낌표 위치 캐릭터 머리 위
가운데오게 … 모든 캐릭터 점검해서 수정"): the ! sat over the middle of the picture's box, so a wide picture (Suzy's tail)
put it off to one side. For every SPRITES entry: x = the middle of its face square (face, the icon crop: the head), top =
the first row with paint in the middle half of that square (ears and hats count: the ! goes over them). Writes the table
between the HEAD_AT markers in index.html as fractions of the picture's width and height, keyed by the picture's file
(2026-12-10: a case's own sprites, PACK.sprites, reuse names like 'penny:work' for another picture, so a table by name
put the ! beside Penny's head in the time capsule case).
Run from the project folder: python -I scripts/find-head-tops.py   (Pillow only)"""
import re, json
from PIL import Image
html = open('index.html', encoding='utf-8').read()
def block(i):   # from the { at i to its matching }
    depth = 0
    for j in range(i, len(html)):
        depth += {'{': 1, '}': -1}.get(html[j], 0)
        if depth == 0: return html[i:j + 1]
blocks = []   # const SPRITES = {...}, every Object.assign(SPRITES, {...}) after it, and every case's own sprites:{...}
for head in re.finditer(r"const SPRITES = \{|Object\.assign\(SPRITES, \{|\bsprites:\s*\{", html):
    blocks.append(block(head.end() - 1))
table = {}
# pictures of two: the face square is the other one; the ! goes over the one who talks (Mia, the mouse on the right)
X_AT = {'mia': .70}
for m in re.finditer(r"(?:^|[{,])\s*'?([\w:-]+)'?\s*:\s*\{src:'([^']+)',\s*w:([\d.]+),\s*h:([\d.]+)(?:,[^}\n]*?face:'([-\d. ]+)')?", '\n'.join(blocks), re.M):
    key, src, w, h, face = m.group(1), m.group(2), float(m.group(3)), float(m.group(4)), m.group(5)
    if src in table and key not in X_AT: continue
    try: im = Image.open(src).convert('RGBA')
    except Exception as e: print('skip', key, e); continue
    sx, sy = im.width / w, im.height / h
    a = im.getchannel('A')
    if key in X_AT:
        cx = X_AT[key] * w; x0, x1 = int((cx - w * .06) * sx), int((cx + w * .06) * sx)
    elif face:
        fx, fy, fw, fh = map(float, face.split())
        cx = fx + fw / 2
        x0, x1 = int((cx - fw / 4) * sx), int((cx + fw / 4) * sx)
    else:   # no face square: the middle of the paint in the top 8% under the highest paint (the head and its ears)
        t = (a.point(lambda v: 255 if v > 60 else 0).getbbox() or (0, 0, 0, 0))[1]
        bb = a.crop((0, t, im.width, t + int(im.height * .08))).point(lambda v: 255 if v > 60 else 0).getbbox() or (0, 0, im.width, 0)
        cx = (bb[0] + bb[2]) / 2 / sx; x0, x1 = int(cx * sx - im.width * .12), int(cx * sx + im.width * .12)
    col = a.crop((max(0, x0), 0, min(im.width, x1), im.height)).point(lambda v: 255 if v > 60 else 0)
    bb = col.getbbox()
    top = bb[1] / im.height if bb else 0
    table[src] = [round(cx / w, 3), round(top, 3)]
out = 'const HEAD_AT = ' + json.dumps(table, separators=(',', ':')) + ';'
a, b = '/* HEAD_AT from scripts/find-head-tops.py */', '/* /HEAD_AT */'
if a in html:
    html = html[:html.index(a) + len(a)] + '\n' + out + '\n' + html[html.index(b):]
else:
    i = html.index('const MOUTHS = {')
    html = html[:i] + a + '\n' + out + '\n' + b + '\n' + html[i:]
open('index.html', 'w', encoding='utf-8', newline='').write(html)
print(len(table), 'sprites')
for k, v in table.items():
    if abs(v[0] - .5) > .06 or v[1] > .06: print(k, v)
