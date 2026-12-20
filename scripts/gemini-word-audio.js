// The game plays these as MP3: after making clips, run node scripts/wav-to-mp3.js audio/words (2026-12-18).
// Record word-book words (audio/words) with a Gemini API voice, as the 예습 clips are (scripts/gemini-example-audio.js):
// user request 2026-12-18, the Kokoro words sounded off. The key is read from GEMINI_API_KEY (never written in a file).
// Usage (from the project folder):
//   node scripts/gemini-word-audio.js --case missing-kite [--voice Despina] [--model gemini-3.8-flash-tts] [--only kite,star]
//   node scripts/gemini-word-audio.js --words "eyebrows,didn't,went out"   exactly these words, as written
//   --case finds only the words in the first WORDS list: the ones a case adds later (PACK.words) and the library's are
//   missed, so take those from the case's 복습 word list and give them with --words (2026-12-20).
//   --case: the words of that case's 복습 (note blanks, phrases, reviewWords, caseWords) that are in WORDS
// Each word -> audio/words/<file>.wav (file as pronounceWord names it). Only the word is sent: a style instruction put
// before it is read aloud by the 3.8 model. Cost: the audio's length, about 25 tokens a second (Flash TTS about $10 a
// million audio tokens); Tier 1 allows 10 requests a minute and 100 a day per model, waited out as the example script does.
const fs = require('fs'), path = require('path');
const args = process.argv.slice(2), opt = {};
for(let i = 0; i < args.length; i++) opt[args[i].replace(/^--/, '')] = args[++i];
if(!opt.case && !opt.words){ console.error('need --case or --words'); process.exit(1); }
const model = opt.model || 'gemini-3.8-flash-tts', voice = opt.voice || 'Despina', key = process.env.GEMINI_API_KEY;
if(!key){ console.error('GEMINI_API_KEY is not set'); process.exit(1); }
const root = path.join(__dirname, '..'), html = fs.readFileSync(path.join(root, 'index.html'), 'utf8');
const WORDS = Function('return (' + html.match(/const WORDS = (\{[\s\S]*?\n\});/)[1] + ')')();
const keys = [];
if(opt.case){
  // the case's object: CASE_PACKS names it
  const constName = (html.match(new RegExp(`'${opt.case}':([A-Z_]+_CASE)`)) || [])[1];
  if(!constName){ console.error('no such case: ' + opt.case); process.exit(1); }
  const start = html.indexOf(`const ${constName} = {`), body = html.slice(start, html.indexOf('\n};', start));
  for(const m of body.matchAll(/\{\{\w+\|([^}]+)\}\}/g)) keys.push(m[1].split('/')[0].toLowerCase());
  for(const list of ['phrases', 'reviewWords', 'caseWords']){
    const i = body.indexOf(list + ':['); if(i < 0) continue;
    let d = 0, j = i + list.length + 1;
    for(; j < body.length; j++){ if(body[j] === '[') d++; if(body[j] === ']' && !--d) break; }
    for(const m of body.slice(i, j).matchAll(/\[\s*(["'])((?:\\.|(?!\1).)*)\1/g)) keys.push(m[2].replace(/\\'/g, "'"));
  }
}
const only = opt.only && opt.only.split(',');
const words = opt.words ? [...new Set(opt.words.split(',').map(w => w.trim().toLowerCase()).filter(Boolean))]
  : [...new Set(keys)].filter(k => WORDS[k] && (!only || only.includes(k)));
// what is read: the word as the card shows it, without "~" (What color ~? -> What color?), numbers as words
const READ = { 'two':'two', 'what is it like?':'What is it like?' };   // a card with ~ in the middle reads its own words
const say = k => READ[k] || (WORDS[k]?.[3] || k).replace(/\s*~\s*/g, ' ').replace(/\s+([?.!])/g, '$1').trim();
const file = k => k.replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');
function wav(pcm, rate){
  const h = Buffer.alloc(44);
  h.write('RIFF', 0); h.writeUInt32LE(36 + pcm.length, 4); h.write('WAVEfmt ', 8); h.writeUInt32LE(16, 16);
  h.writeUInt16LE(1, 20); h.writeUInt16LE(1, 22); h.writeUInt32LE(rate, 24); h.writeUInt32LE(rate * 2, 28);
  h.writeUInt16LE(2, 32); h.writeUInt16LE(16, 34); h.write('data', 36); h.writeUInt32LE(pcm.length, 40);
  return Buffer.concat([h, pcm]);
}
(async () => {
  let tokens = 0;
  console.log(`${words.length} words, ${voice}, ${model}`);
  for(const k of words){
    const out = path.join(root, 'audio/words', file(k) + '.wav'), text = say(k);
    let j;
    for(let tries = 0; ; tries++){
      const r = await fetch(`https://generativelanguage.googleapis.com/v1beta/models/${model}:generateContent`, {
        method:'POST', headers:{ 'x-goog-api-key':key, 'content-type':'application/json' },
        body:JSON.stringify({ contents:[{ parts:[{ text }] }], generationConfig:{ responseModalities:['AUDIO'],
          speechConfig:{ voiceConfig:{ prebuiltVoiceConfig:{ voiceName:voice } } } } })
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
    if(j.error){ console.error(k, j.error.message); process.exit(1); }
    const part = j.candidates?.[0]?.content?.parts?.[0]?.inlineData;
    if(!part){ console.error(k, 'no audio in the answer'); continue; }
    const raw = Buffer.from(part.data, 'base64'), rate = +(part.mimeType.match(/rate=(\d+)/) || [0, 24000])[1];
    // the answer is a WAV with a provenance chunk after the sound: saved as given
    const clip = raw.toString('ascii', 0, 4) === 'RIFF' ? raw : wav(raw, rate);
    fs.writeFileSync(out, clip);
    tokens += j.usageMetadata?.candidatesTokenCount || 0;
    console.log(`${(file(k) + '.wav').padEnd(20)} ${(clip.readUInt32LE(40) / (clip.readUInt32LE(28) || rate * 2)).toFixed(2)}s  ${text}`);
  }
  // estimate: Flash TTS audio output about $10 a million tokens, 1786 won a dollar (the picture ledger's rate)
  console.log(`audio tokens ${tokens}, about ₩${Math.ceil(tokens / 1e6 * 10 * 1786)}`);
})();
