// The game plays these as MP3: after making clips, run node scripts/wav-to-mp3.js (2026-12-17).
// Record the clips of 이번 사건의 열쇠 (예습) with a Gemini API voice, in place of the Windows voice of
// generate-example-audio.ps1 (user decision 2026-12-14: the lost kitten case's directions with the voice Despina).
// The key is read from GEMINI_API_KEY (set by the user, never written in a file).
// Usage (from the project folder):
//   node scripts/gemini-example-audio.js --grammar directions --voice Despina [--model gemini-3.8-flash-tts] [--missing]
// Each form (GRAMMAR[g].examples[p].head) -> audio/examples/<g>-<p>.wav, its example sentences -> <g>-<p>-<line>.wav.
// Only the text is sent: a style instruction put before it is read aloud by the 3.8 model.
// The answer is a WAV (24 kHz mono) with a C2PA provenance chunk after the sound: it is saved as given (wrapping it in a
// new header turns that chunk into a crackle at the end).
const fs = require('fs'), path = require('path');
const args = process.argv.slice(2), opt = {};
for(let i = 0; i < args.length; i++){
  const k = args[i].replace(/^--/, '');
  if(k === 'missing') opt.missing = true; else opt[k] = args[++i];
}
if(!opt.grammar || !opt.voice){ console.error('need --grammar and --voice'); process.exit(1); }
const model = opt.model || 'gemini-3.8-flash-tts', key = process.env.GEMINI_API_KEY;
if(!key){ console.error('GEMINI_API_KEY is not set'); process.exit(1); }
const root = path.join(__dirname, '..'), html = fs.readFileSync(path.join(root, 'index.html'), 'utf8');
const grammar = Function('return (' + html.match(/const GRAMMAR = (\{[\s\S]*?\n\});/)[1] + ')')()[opt.grammar];
if(!grammar){ console.error('no such grammar: ' + opt.grammar); process.exit(1); }
const entries = (grammar.examples || []).flatMap((ex, p) => [
  { file:`${opt.grammar}-${p + 1}.wav`, text:ex.head.replace(/\bA\b/g, 'ay').replace(/\bB\b/g, 'bee').replace(/\s*[\/→]\s*/g, ', ') },
  ...ex.lines.map(([en], i) => ({ file:`${opt.grammar}-${p + 1}-${i + 1}.wav`, text:en.replace(/[{}]/g, '') }))
]);
function wav(pcm, rate){
  const h = Buffer.alloc(44);
  h.write('RIFF', 0); h.writeUInt32LE(36 + pcm.length, 4); h.write('WAVEfmt ', 8); h.writeUInt32LE(16, 16);
  h.writeUInt16LE(1, 20); h.writeUInt16LE(1, 22); h.writeUInt32LE(rate, 24); h.writeUInt32LE(rate * 2, 28);
  h.writeUInt16LE(2, 32); h.writeUInt16LE(16, 34); h.write('data', 36); h.writeUInt32LE(pcm.length, 40);
  return Buffer.concat([h, pcm]);
}
(async () => {
  let tokens = 0;
  for(const e of entries){
    const out = path.join(root, 'audio/examples', e.file);
    if(opt.missing && fs.existsSync(out)) continue;
    let j;
    // Tier 1 allows 10 requests a minute and 100 a day per model (3.8 Flash TTS): on a quota answer, wait the time it
    // names ("retry in 23.4s", or "retry in 4h16m4.7s" when the day's 100 are used up) and try again
    for(let tries = 0; ; tries++){
      const r = await fetch(`https://generativelanguage.googleapis.com/v1beta/models/${model}:generateContent`, {
        method:'POST', headers:{ 'x-goog-api-key':key, 'content-type':'application/json' },
        body:JSON.stringify({ contents:[{ parts:[{ text:e.text }] }], generationConfig:{ responseModalities:['AUDIO'],
          speechConfig:{ voiceConfig:{ prebuiltVoiceConfig:{ voiceName:opt.voice } } } } })
      });
      j = await r.json();
      if(j.error?.code === 429 && tries < 5){
        const m = j.error.message.match(/retry in (?:(\d+)h)?(?:(\d+)m)?([\d.]+)s/);
        const wait = m ? Math.ceil((+m[1] || 0) * 3600 + (+m[2] || 0) * 60 + +m[3]) + 5 : 30;
        console.log(`(rate limit: waiting ${wait}s, until ${new Date(Date.now() + wait * 1000).toLocaleTimeString('ko-KR')})`);
        await new Promise(res => setTimeout(res, wait * 1000));
        continue;
      }
      break;
    }
    if(j.error){ console.error(e.file, j.error.message); process.exit(1); }
    const part = j.candidates[0].content.parts[0].inlineData, raw = Buffer.from(part.data, 'base64');
    const rate = +(part.mimeType.match(/rate=(\d+)/) || [0, 24000])[1];
    const file = raw.toString('ascii', 0, 4) === 'RIFF' ? raw : wav(raw, rate);
    fs.writeFileSync(out, file);
    const secs = file.readUInt32LE(40) / (file.readUInt32LE(28) || rate * 2);
    tokens += j.usageMetadata?.candidatesTokenCount || 0;
    console.log(`${e.file.padEnd(22)} ${secs.toFixed(2)}s  ${e.text}`);
  }
  // estimate: Flash TTS audio output about $10 a million tokens, 1786 won a dollar (the picture ledger's rate)
  console.log(`audio tokens ${tokens}, about ₩${Math.ceil(tokens / 1e6 * 10 * 1786)}`);
})();
