"""Japanese part of Paperlogy for the 日本語 설명 언어 (user request 2026-12-10: "페이퍼로지로 다 적용해줘").

The web Paperlogy we load (assets/fonts/Paperlogy-*.woff2, 눈누 v1.0) has no kana or kanji, so Japanese fell to each
device's own font. Paperlogy v1.001 (TTF) does have them. This keeps only the kana and the kanji the game uses
(every Japanese character in index.html) and writes small woff2 files that index.html adds to the same families with
a unicode-range, so Korean and Latin still come from the v1.0 files.

Run again after adding Japanese text with new kanji:
    python scripts/subset-paperlogy-ja.py <folder with Paperlogy-4Regular.ttf, -6SemiBold.ttf, -7Bold.ttf>
Needs fontTools and brotli (pip install fonttools brotli).
"""
import sys, os
from fontTools import subset
from fontTools.ttLib import TTFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = sys.argv[1] if len(sys.argv) > 1 else os.path.expanduser('~/Downloads/Paperlogy-1.001')
JA = lambda c: 0x3000 <= c <= 0x30FF or 0x4E00 <= c <= 0x9FFF or 0xFF00 <= c <= 0xFFEF

text = open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read()
want = {ord(c) for c in text if JA(ord(c))} | set(range(0x3041, 0x3097)) | set(range(0x30A1, 0x30FB)) | {0x30FC}

for w in ['4Regular', '6SemiBold', '7Bold']:
    font = TTFont(os.path.join(SRC, f'Paperlogy-{w}.ttf'))
    have = set(font.getBestCmap())
    keep = sorted(want & have)
    opts = subset.Options(); opts.flavor = 'woff2'; opts.layout_features = ['*']; opts.name_IDs = ['*']; opts.notdef_outline = True
    sub = subset.Subsetter(opts); sub.populate(unicodes=keep); sub.subset(font)
    out = os.path.join(ROOT, 'assets', 'fonts', f'Paperlogy-ja-{w}.woff2')
    font.flavor = 'woff2'; font.save(out)
    miss = ''.join(chr(c) for c in sorted(want - have) if c > 0x30FF or c < 0x3040)
    print(f'{w}: {len(keep)} glyphs, {os.path.getsize(out) // 1024}KB, not in Paperlogy: ' + ' '.join(f'U+{ord(c):04X}' for c in miss))
