// Make one picture with the Gemini API (Nano Banana 3 by default) and save it into the project.
// The key is read from the GEMINI_API_KEY environment variable (set by the user, never written in a file).
// Usage (from the project folder):
//   node scripts/gemini-image.js --prompt prompt.txt --ref tall-reference.png --out assets/places/x/y-gemini-original.png
//     [--aspect 16:9] [--size 2K] [--model gemini-nano-banana-3]
// --prompt takes a text file (or the prompt itself); --ref may be given more than once (reference pictures).
// Prints the saved picture's size and the token use the API reports.
//
// Credits left (user request 2026-12-10): the API key cannot read the prepaid balance, so every picture is written in a
// ledger on this computer (outside the repository: %USERPROFILE%\.gemini-image-ledger.json) at its estimated price, and
// the estimate left is printed after each picture. The real balance is on the AI Studio billing page.
//   node scripts/gemini-image.js --balance          the estimate left, without making a picture
//   node scripts/gemini-image.js --topup 8000       credits bought (won), added to the ledger
//   node scripts/gemini-image.js --sync 7820        the real balance read on the AI Studio billing page: the estimate
//                                                   starts again from it
//   node scripts/gemini-image.js --sync 7820 --promo 13436
//        the same with the monthly Google AI Pro credit left (Google Developer Program premium benefit, Cloud billing
//        credits page); pictures are taken from it first (a guess: check the two pages after a picture and --sync again)
const fs = require('fs'), path = require('path'), os = require('os');
const LEDGER = path.join(os.homedir(), '.gemini-image-ledger.json');
// estimated price of one picture in US dollars by size (Nano Banana 3 per published write-ups, not Google's own table),
// and the won per dollar used for the estimate: 1786, fitted to the real bill (2026-12-10: two 2K pictures took the
// balance from 8,000 to 7,820, 90 won each, the thinking tokens and the exchange rate included)
const USD = { '1K':0.039, '2K':0.0504, '4K':0.113 }, KRW_PER_USD = 1786;
const readLedger = () => { try { return JSON.parse(fs.readFileSync(LEDGER, 'utf8')); } catch { return { bought:[], images:[] }; } };
const won = n => '₩' + Math.round(n).toLocaleString('ko-KR');
function showBalance(l){
  const bought = l.bought.reduce((a, b) => a + b.krw, 0), spent = l.images.reduce((a, b) => a + b.krw, 0);
  // from the last real balance read (--sync): it, plus what was bought since, less the pictures made since
  const sync = l.sync?.at(-1), after = x => !sync || Date.parse(x.date) > Date.parse(sync.date);
  const since = l.images.filter(after).reduce((a, b) => a + b.krw, 0);
  if(sync?.promo != null){
    const promo = Math.max(0, sync.promo - since), prepaid = sync.krw + l.bought.filter(after).reduce((a, b) => a + b.krw, 0) - Math.max(0, since - sync.promo);
    console.log(`남은 크레딧(추정) 구독 월 크레딧 ${won(promo)} + 선불 ${won(prepaid)} = ${won(promo + prepaid)}, 확인 뒤 그림 ${l.images.filter(after).length}장 — 실제는 결제 화면(구독 크레딧은 클라우드 크레딧 화면)`);
    return;
  }
  const left = sync ? sync.krw + l.bought.filter(after).reduce((a, b) => a + b.krw, 0) - since : bought - spent;
  console.log(`남은 크레딧(추정) ${won(left)} / 충전 ${won(bought)}, 그림 ${l.images.length}장` + (sync ? ` (실제 잔액 ${won(sync.krw)} 확인 뒤 ${l.images.filter(after).length}장)` : '') + ' — 실제 잔액은 AI Studio 결제 화면');
}

const args = process.argv.slice(2), opt = { ref:[] };
for(let i = 0; i < args.length; i += 2){
  const k = args[i].replace(/^--/, ''), v = args[i + 1];
  if(k === 'ref') opt.ref.push(v); else opt[k] = v;
}
if(['--balance', '--topup', '--sync'].includes(args[0])){
  const l = readLedger(), entry = { date:new Date().toISOString(), krw:Number(args[1]) };
  if(args[0] === '--topup') l.bought.push(entry);
  if(args[0] === '--sync'){ const i = args.indexOf('--promo'); if(i > 0) entry.promo = Number(args[i + 1]); (l.sync ||= []).push(entry); }
  if(args[0] !== '--balance') fs.writeFileSync(LEDGER, JSON.stringify(l, null, 1));
  showBalance(l); process.exit(0);
}
const model = opt.model || 'gemini-nano-banana-3', aspect = opt.aspect || '16:9', size = opt.size || '2K';
if(!opt.prompt || !opt.out){ console.error('need --prompt and --out'); process.exit(1); }
const key = process.env.GEMINI_API_KEY;
if(!key){ console.error('GEMINI_API_KEY is not set'); process.exit(1); }
const prompt = fs.existsSync(opt.prompt) ? fs.readFileSync(opt.prompt, 'utf8') : opt.prompt;
const mime = f => ({ '.png':'image/png', '.jpg':'image/jpeg', '.jpeg':'image/jpeg', '.webp':'image/webp' })[path.extname(f).toLowerCase()];

(async () => {
  const parts = [{ text: prompt }, ...opt.ref.map(f => ({ inline_data: { mime_type: mime(f), data: fs.readFileSync(f).toString('base64') } }))];
  const body = { contents: [{ parts }], generationConfig: { responseModalities: ['IMAGE'], imageConfig: { aspectRatio: aspect, imageSize: size } } };
  const r = await fetch(`https://generativelanguage.googleapis.com/v1beta/models/${model}:generateContent`, {
    method: 'POST', headers: { 'content-type': 'application/json', 'x-goog-api-key': key }, body: JSON.stringify(body) });
  const j = await r.json();
  if(!r.ok){ console.error('API error', r.status, JSON.stringify(j.error || j).slice(0, 600)); process.exit(1); }
  const img = (j.candidates?.[0]?.content?.parts || []).find(p => p.inlineData || p.inline_data);
  if(!img){ console.error('no picture in the answer:', JSON.stringify(j).slice(0, 600)); process.exit(1); }
  const data = (img.inlineData || img.inline_data);
  const buf = Buffer.from(data.data, 'base64');
  // the API answers JPEG (or PNG): the file gets the matching extension whatever --out says
  const ext = (data.mimeType || data.mime_type) === 'image/png' ? '.png' : '.jpg';
  if(path.extname(opt.out).toLowerCase() !== ext) opt.out = opt.out.replace(/\.[^.\\/]+$/, '') + ext;
  fs.mkdirSync(path.dirname(opt.out), { recursive: true });
  fs.writeFileSync(opt.out, buf);
  // PNG / JPEG size from the header
  let w = 0, h = 0;
  if(buf.readUInt32BE(0) === 0x89504e47){ w = buf.readUInt32BE(16); h = buf.readUInt32BE(20); }
  else for(let i = 2; i < buf.length - 9;){   // JPEG: walk the segments to the frame header (SOF0..SOF15 but DHT/JPG/DAC)
    if(buf[i] !== 0xFF){ i++; continue; }
    const m = buf[i + 1];
    if(m >= 0xC0 && m <= 0xCF && m !== 0xC4 && m !== 0xC8 && m !== 0xCC){ h = buf.readUInt16BE(i + 5); w = buf.readUInt16BE(i + 7); break; }
    i += 2 + buf.readUInt16BE(i + 2);
  }
  console.log('saved', opt.out, data.mimeType || data.mime_type, `${w}x${h}`, `${(buf.length / 1048576).toFixed(1)} MB`);
  console.log('model', model, 'usage', JSON.stringify(j.usageMetadata || {}));
  const l = readLedger(), usd = USD[size] ?? USD['2K'];
  l.images.push({ date:new Date().toISOString(), out:opt.out, model, size, usd, krw:usd * KRW_PER_USD });
  fs.writeFileSync(LEDGER, JSON.stringify(l, null, 1));
  console.log(`이번 그림 약 ${won(usd * KRW_PER_USD)}`); showBalance(l);
})();
