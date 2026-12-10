"""The drawn buttons' frames as nine separate pictures (user report 2026-12-10: a thin line along each edge inside the
buttons, "1픽셀씩 미세하게 떨어져보이게"; a fill colour under the frame did not stop it, so the user picked C: "버튼부터").
A border-image draws its nine pieces from one picture, one by one: where a piece's edge falls between screen pixels
(decimal positions, a 1.25/1.5 screen scale, the page zoom on a PC) the graphics card leaves a line. Now each piece is its
own file and the CSS lays them as backgrounds, the sides and middle running 1px under their neighbours (index.html,
--b9-*), so there is no gap to see through and nothing to mix in from the next piece.
Cut at the frames' old slice: the buttons 60 from the top, 62 from the right, bottom and left; the speech bubble paper
(speech-paper-frame, user request 2026-12-10 "말풍선도 같은 방식으로") 150 top and bottom, 190 left and right.
Then every other stretched frame too (user request 2026-12-10 "나머지 틀도 전부 같은 방식으로"): cards, paper panels,
notes, the cork board, the case folder, the note panel, gauges, chart bars, the ID card, sticky labels. A side of 0 has
no pieces there (a gauge's ends only, a chart bar's top and bottom only); a frame without fill (the cork board, the photo
box) has no middle piece. Lossless, so the edges stay exact.
Writes assets/ui/parts/b9/<name>-<tl|t|tr|l|c|r|bl|b|br>.webp. Run from the project folder: python -I scripts/cut-button-pieces.py"""
import os
from PIL import Image
BTN = (60, 62, 62, 62)   # top, right, bottom, left
SRC = {'btn-cream': ('assets/ui/parts/btn-cream.webp', BTN), 'btn-honey': ('assets/ui/parts/btn-honey.webp', BTN),
       'btn-green': ('assets/ui/parts/btn-green.webp', BTN), 'sky-flat': ('assets/ui/buttons/sky-flat.webp', BTN),
       'title': ('assets/ui/parts/title.webp', BTN), 'speech': ('assets/ui/speech-paper-frame.webp', (150, 190, 150, 190)),
       'groove': ('assets/ui/me/groove.webp', (0, 46, 0, 46)), 'fill': ('assets/ui/me/fill.webp', (0, 43, 0, 43)),
       'panel-top': ('assets/ui/parts/panel-top.webp', (80, 80, 0, 80)), 'title-sign': ('assets/ui/title-sign.webp', (44,) * 4),
       'casefile-panel': ('assets/ui/casefile-panel.webp', (172, 50, 0, 50)),
       'paper-edge': ('assets/ui/casefile-paper-edge.webp', (0, 50, 0, 50)), 'card': ('assets/ui/casekey/card.webp', (20,) * 4),
       'panel-wide': ('assets/ui/parts/panel-wide.webp', (80,) * 4),
       'note-yellow': ('assets/ui/casekey/note-yellow.webp', (22, 54, 22, 22)),
       'note-blue': ('assets/ui/casekey/note-blue.webp', (22, 54, 22, 22)),
       'note-pink': ('assets/ui/casekey/note-pink.webp', (22, 54, 22, 22)),
       'deduce-note': ('assets/ui/deduce-note-3.webp', (32, 50, 90, 50)), 'cork': ('assets/ui/corkboard-frame.webp', (86,) * 4),
       'case-folder': ('assets/ui/case-page-folder.webp', (130, 30, 30, 420)),
       'case-paper': ('assets/ui/case-page-paper.webp', (28,) * 4), 'bar': ('assets/ui/me/bar.webp', (37, 0, 6, 0)),
       'bar-today': ('assets/ui/me/bar-today.webp', (37, 0, 6, 0)), 'tip': ('assets/ui/me/tip.webp', (20, 22, 34, 22)),
       'idcard': ('assets/ui/idcard/idcard-frame.webp', (340, 536, 544, 330)),
       'photo-box': ('assets/ui/idcard/photo-box.webp', (20,) * 4), 'sticky': ('assets/ui/parts/sticky.webp', (30, 60, 60, 30))}
NOFILL = {'cork', 'photo-box'}   # drawn without a middle (the cork shows through)
OUT = 'assets/ui/parts/b9/'
os.makedirs(OUT, exist_ok=True)
for name, (path, (T, R, B, L)) in SRC.items():
    im = Image.open(path).convert('RGBA'); W, H = im.size
    xs, ys = (0, L, W - R, W), (0, T, H - B, H)
    for j, row in enumerate('t m b'.split()):
        for i, col in enumerate('l m r'.split()):
            key = {'tm': 't', 'bm': 'b', 'ml': 'l', 'mr': 'r', 'mm': 'c'}.get(row + col, row + col)
            if xs[i + 1] <= xs[i] or ys[j + 1] <= ys[j] or (key == 'c' and name in NOFILL): continue
            im.crop((xs[i], ys[j], xs[i + 1], ys[j + 1])).save(f'{OUT}{name}-{key}.webp', lossless=True)
    print(name, W, H)
