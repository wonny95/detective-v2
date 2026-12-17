# The game plays these as MP3: after making clips, run node scripts/wav-to-mp3.js (2026-12-17).
# The recipe case review's number listening (audio/recipe/num-<n>.wav, "Sixteen.", the number only: user request 2026-12-15 "PAGE 붙이지마"), made again in the word book's
# free voice, Kokoro af_heart at 0.95 with the dictionary phonemes (user request 2026-12-15 "무료로 단어 녹음했던거 활용";
# they were the Windows voice Zira). Same tools as scripts/kokoro-word-audio.py (../tools/kokoro, KOKORO_DIR overrides).
# Usage (from the tools folder): venv/Scripts/python <dev>/scripts/kokoro-recipe-numbers.py <dev>/audio/recipe
import sys, os
import soundfile as sf
from kokoro_onnx import Kokoro
from misaki import en, espeak

VOICE, SPEED = 'af_heart', 0.95
NUMS = {13:'thirteen', 14:'fourteen', 16:'sixteen', 18:'eighteen', 19:'nineteen',
        30:'thirty', 40:'forty', 60:'sixty', 80:'eighty', 90:'ninety'}
here = os.environ.get('KOKORO_DIR') or os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools', 'kokoro')
out = sys.argv[1]
k = Kokoro(os.path.join(here, 'kokoro-v1.0.onnx'), os.path.join(here, 'voices-v1.0.bin'))
g2p = en.G2P(trf=False, british=False, fallback=espeak.EspeakFallback(british=False))
for n, word in NUMS.items():
    ph = g2p(f"{word.capitalize()}.")[0]
    s, r = k.create(ph, voice=VOICE, speed=SPEED, is_phonemes=True)
    sf.write(os.path.join(out, f'num-{n}.wav'), s, r)
    print(n, ph, round(len(s) / r, 2))
