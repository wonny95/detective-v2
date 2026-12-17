# The game plays these as MP3: after making clips, run node scripts/wav-to-mp3.js (2026-12-17).
# Word-book recordings (audio/words) in Kokoro af_heart with the dictionary phonemes (misaki). Free, on this computer.
# Tools live outside the repo in ../tools/kokoro next to the dev folder (E:\GPT\Detective-v2\tools\kokoro on the first
# computer; ~350MB, not in git): its venv, kokoro-v1.0.onnx, voices-v1.0.bin, readings.json (times read aloud).
# On a new computer, set it up once there: python -m venv venv; venv/Scripts/pip install kokoro-onnx soundfile "misaki[en]";
# and the two model files from github.com/thewh1teagle/kokoro-onnx releases (model-files-v1.0). KOKORO_DIR overrides
# the folder. Keep VOICE/SPEED/model as they are so new words sound like the old ones.
# ② = dictionary phonemes; ③ = the same with each flapped t said clearly (only made when the word has one).
# Usage (from the tools folder): venv/Scripts/python <dev>/scripts/kokoro-word-audio.py <words.json> readings.json <out folder>
#   words.json: [[key, group, display], ...]   readings.json: [[key, reading], ...]
# Writes <out>/<file>.wav (②), <out>/<file>-clear.wav (③) and <out>/list.json for the review page.
import sys, os, re, json
import soundfile as sf
from kokoro_onnx import Kokoro
from misaki import en, espeak

VOICE, SPEED = 'af_heart', 0.95
# Recordings use ② (the dictionary's own phonemes, a flapped t as Americans say it: pattern "패러언"), not ③ (-clear,
# t said clearly) — user pick 2026-12-14. The -clear files are only made for comparing.
# phonemes set by hand after listening (user picks)
OVERRIDE = {
    'umbrella': 'ʌmbɹˈɛlɑ.',   # "엄브렐라": the dictionary's weak end came out as "엄베렐리" (user pick 5, 2026-12-14)
    # the dictionary gives these no stress at all (as inside a sentence); said alone they sound swallowed
    'there are': 'ðˈɛɹ ˈɑɹ', 'there is': 'ðˈɛɹ ˈɪz',
}

here = os.environ.get('KOKORO_DIR') or os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools', 'kokoro')
words = json.load(open(sys.argv[1], encoding='utf-8'))
readings = dict(json.load(open(sys.argv[2], encoding='utf-8')))
out = sys.argv[3]
os.makedirs(out, exist_ok=True)
k = Kokoro(os.path.join(here, 'kokoro-v1.0.onnx'), os.path.join(here, 'voices-v1.0.bin'))
g2p = en.G2P(trf=False, british=False, fallback=espeak.EspeakFallback(british=False))
lex = g2p.lexicon

def known(w):
    w = w.replace('’', "'")
    return any(x in lex.golds or x in lex.silvers for x in (w, w.lower(), w.capitalize()))

def speech(key, display):
    if key in readings: return readings[key]
    d = display or key
    if '~' in d.rstrip(' ~?'):   # a ~ inside ("What is ~ like?", "give ~ back"): say the key instead
        d = key
    d = re.sub(r'\s*~\s*', ' ', d).strip()
    d = re.sub(r'\s+([?.!])', r'\1', d)
    return d[0].upper() + d[1:] if d[0].isalpha() and d.split()[0] in ('i', "i'm", 'what', 'who', 'that', "that's", 'let') else d

rows = []
for key, group, display in words:
    f = re.sub(r'[^a-z0-9]+', '-', key).strip('-')
    text = speech(key, display)
    ph = OVERRIDE.get(key) or g2p(text)[0]
    # a word said alone keeps its stress: the dictionary gives small words (some, any) only the weak stress they have
    # inside a sentence ("sˌʌm"), which sounds swallowed on a word card
    if ' ' not in ph.strip() and 'ˈ' not in ph and 'ˌ' in ph: ph = ph.replace('ˌ', 'ˈ', 1)
    clear = ph.replace('T', 't')
    unknown = [w for w in re.findall(r"[A-Za-z][A-Za-z'’]*", text) if not known(w) and w.lower() not in ('a', 'i')]
    s, r = k.create(ph, voice=VOICE, speed=SPEED, is_phonemes=True)
    sf.write(os.path.join(out, f'{f}.wav'), s, r)
    if clear != ph:
        s2, r2 = k.create(clear, voice=VOICE, speed=SPEED, is_phonemes=True)
        sf.write(os.path.join(out, f'{f}-clear.wav'), s2, r2)
    rows.append({'key': key, 'file': f, 'group': group, 'text': text, 'ph': ph, 'clear': clear != ph,
                 'unknown': unknown, 'hand': key in OVERRIDE, 'sec': round(len(s) / r, 2)})
json.dump(rows, open(os.path.join(out, 'list.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
print(len(rows), 'words,', sum(r['clear'] for r in rows), 'with a flapped t,', sum(bool(r['unknown']) for r in rows), 'with a word not in the dictionary')
