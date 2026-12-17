// Spoken clips made as WAV (Kokoro, Gemini: scripts/kokoro-word-audio.py, kokoro-recipe-numbers.py,
// gemini-example-audio.js) are played as MP3, like every other recording: 32 kbps mono, 24 kHz (user request
// 2026-12-17, the app's size: 24 MB of WAV → about 3 MB). Run it after making new clips; the game asks for the .mp3.
//
//   node scripts/wav-to-mp3.js                       → audio/words, audio/examples, audio/recipe
//   node scripts/wav-to-mp3.js audio/words           → one folder
//
// A clip whose .mp3 is already newer than its .wav is skipped. The .wav is left where it is (send it to the recycle
// bin by hand once the .mp3 is heard). The two short sound effects in audio/ stay WAV: an MP3 starts with a few
// milliseconds of silence, which a click sound would feel.
const fs = require('fs');
const path = require('path');
const { execFileSync } = require('child_process');

const ROOT = path.join(__dirname, '..');
const dirs = process.argv.slice(2).length ? process.argv.slice(2) : ['audio/words', 'audio/examples', 'audio/recipe'];
let made = 0, kept = 0, before = 0, after = 0;
for (const dir of dirs) {
  const abs = path.join(ROOT, dir);
  for (const name of fs.readdirSync(abs).filter(n => n.toLowerCase().endsWith('.wav'))) {
    const wav = path.join(abs, name), mp3 = wav.replace(/\.wav$/i, '.mp3');
    if (fs.existsSync(mp3) && fs.statSync(mp3).mtimeMs >= fs.statSync(wav).mtimeMs) { kept++; continue; }
    execFileSync('ffmpeg', ['-v', 'error', '-y', '-i', wav, '-ac', '1', '-ar', '24000', '-c:a', 'libmp3lame', '-b:a', '32k', mp3]);
    before += fs.statSync(wav).size; after += fs.statSync(mp3).size; made++;
  }
}
console.log(`made ${made} mp3 (${(before / 1048576).toFixed(1)}MB of wav → ${(after / 1048576).toFixed(1)}MB), ${kept} already done`);
