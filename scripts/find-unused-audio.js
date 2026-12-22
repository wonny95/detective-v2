// Which recordings in audio/ the game does not use (user request 2026-12-09, "음성파일도 안쓰는거 있으면 지우려고 함").
// Same idea as find-unused-images.js. It deletes nothing.
//   node scripts/find-unused-audio.js            → a summary, and the groups to design/cleanup-unused-audio.json
// Comments in index.html are left out first: they still name many old recordings. A recording is used when
//   - its whole path (audio/…/x.mp3) is written in index.html, or
//   - it is one of a person's recordings listed as Object.fromEntries(['hello', 'g1'].map(key => [key, `audio/…-${key}.mp3`])), or
//   - it fits a path built with ${...} (`audio/picnic/detective-${id}-${qid}.mp3`) AND every piece that fills a ${} is a word
//     written in that case's own data or the shared engine (PICNIC_CASE + code outside every pack for audio/picnic/…),
//     or a key built from such words by a short template (`${p.id}-act-${a.id}`), or a number;
//   - audio/words/ and audio/examples/: named from WORDS and GRAMMAR (evaluated);
//   - audio/<case>/deduce/: only for a case with a deduction board (all packs have noBoard); audio/deduce/ is the library
//     case's board, q/r/h 1…N for its N questions and miss.
// It errs on the side of "used" (a key that happens to be written elsewhere in the same case keeps a file).
// Groups in the JSON: used · unused (`scripts` / `design` = scripts or design pages that still name it).
const fs = require('fs'), path = require('path'), cp = require('child_process');
process.chdir(path.join(__dirname, '..'));
const all = cp.execSync('git ls-files -co --exclude-standard', { maxBuffer: 1e8 }).toString().split('\n').filter(Boolean);
const files = all.filter(f => f.startsWith('audio/') && /\.(mp3|wav|ogg|m4a)$/i.test(f) && fs.existsSync(f));
const html = fs.readFileSync('index.html', 'utf8')
  .replace(/\/\*[\s\S]*?\*\//g, ' ')
  .replace(/<!--[\s\S]*?-->/g, ' ')
  .replace(/(^|[\s;{}(),])\/\/[^\n]*/g, '$1');
const esc = s => s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');

// case packs: const PICNIC_CASE = { … \n};
const packs = {};
for (const m of html.matchAll(/const ([A-Z]+)_CASE = \{/g)) packs[m[1].toLowerCase()] = [m.index, html.indexOf('\n};', m.index)];
let outside = html;
for (const [a, b] of Object.values(packs).sort((x, y) => y[0] - x[0])) outside = outside.slice(0, a) + outside.slice(b);
const domainOf = f => { const d = f.split('/')[1]; return packs[d] ? d : ''; };
// a case's words: its own pack plus the shared engine (which passes keys like 'hint-go' for every case), never another case's pack
const domText = d => d ? html.slice(...packs[d]) + '\n' + outside : outside;

// consts whose value is one of several 'audio/…/' strings (DEDUCE_DIR)
const dirConsts = {};
for (const m of html.matchAll(/const\s+([A-Z_][A-Z0-9_]*)\s*=\s*([^;\n]*'audio\/[^;\n]*);/g)) {
  dirConsts[m[1]] = [...m[2].matchAll(/'(audio\/[^']*)'/g)].map(x => x[1]);
}

// every path written backwards from .mp3/.wav: literal pieces and ${} holes
const pats = [], exact = new Set();
const PERSON = /\[([^[\]]*)\]\.map\(key => \[key, `$/;
for (const m of html.matchAll(/\.(mp3|wav)\b/g)) {
  let i = m.index - 1, parts = [], lit = '';
  while (i >= 0) {
    const c = html[i];
    if (/[A-Za-z0-9_./-]/.test(c)) { lit = c + lit; i--; continue; }
    if (c === '}') {
      let d = 1, j = i - 1;
      while (j >= 0 && d) { if (html[j] === '}') d++; else if (html[j] === '{') d--; j--; }
      if (j >= 0 && html[j] === '$') { parts.unshift(lit); parts.unshift({ expr: html.slice(j + 2, i).trim() }); lit = ''; i = j - 1; continue; }
    }
    break;
  }
  parts.unshift(lit);
  parts.push(m[0]);
  const holes = parts.filter(p => typeof p === 'object');
  if (!holes.length) continue;
  const first = parts.findIndex(p => p !== '');
  if (typeof parts[first] === 'object' && dirConsts[parts[first].expr]) {
    if (parts[first].expr !== 'DEDUCE_DIR') for (const dir of dirConsts[parts[first].expr]) pats.push([dir, ...parts.slice(first + 1)]);
    continue;   // DEDUCE_DIR: see deduceUsed below
  }
  if (!parts.filter(p => typeof p === 'string').join('').includes('audio/')) continue;   // no folder: too loose to judge by
  const person = holes.length === 1 && holes[0].expr === 'key' && html.slice(Math.max(0, i - 3000), i + 1).match(PERSON);
  // a list with a built key (`here-flowers-${VAL_SHORT}`) cannot be read exactly: judge it like any other built path
  if (person && !person[1].includes('`')) {
    const h = parts.indexOf(holes[0]), pre = parts.slice(0, h).join(''), post = parts.slice(h + 1).join('');
    for (const k of person[1].matchAll(/'([^']+)'/g)) exact.add(pre + k[1] + post);
    continue;
  }
  pats.push(parts);
}

// keys built with a short template (`${p.id}-act-${a.id}`, `q${i + 1}`)
const keyPats = [];
for (const m of html.matchAll(/`([^`\n]{0,60})`/g)) {
  const t = m[1];
  if (!t.includes('${') || /[<>\s'"]/.test(t.replace(/\$\{[^}]*\}/g, ''))) continue;
  const parts = t.split(/\$\{[^}]*\}/).flatMap((s, i, a) => i < a.length - 1 ? [s, {}] : [s]);
  if (!parts.filter(p => typeof p === 'string').join('').replace(/[^A-Za-z0-9]/g, '')) continue;
  keyPats.push(parts);
}
const tokenCache = new Map(), keyCache = new Map();
const isToken = (v, d) => {
  const id = d + '|' + v;
  if (!tokenCache.has(id)) tokenCache.set(id, new RegExp('(^|[^A-Za-z0-9_-])' + esc(v) + '([^A-Za-z0-9_-]|$)').test(domText(d)));
  return tokenCache.get(id);
};
const isWord = (v, d, depth) => {
  if (!v) return false;
  if (/^\d+$/.test(v) || isToken(v, d)) return true;
  if (depth) return false;
  const id = d + '|' + v;
  if (!keyCache.has(id)) keyCache.set(id, keyPats.some(p => fits(v, p, d, 1)));
  return keyCache.get(id);
};
// does f fit the parts, every hole filled by a word of case d (or a key built from such words)?
function fits(f, parts, d, depth = 0) {
  const go = (pi, si) => {
    if (pi === parts.length) return si === f.length;
    const p = parts[pi];
    if (typeof p === 'string') return f.startsWith(p, si) && go(pi + 1, si + p.length);
    for (let e = si + 1; e <= f.length; e++) {
      const v = f.slice(si, e);
      if (v.includes('/')) break;
      if (isWord(v, d, depth) && go(pi + 1, e)) return true;
    }
    return false;
  };
  return go(0, 0);
}

// audio/words/<slug of a WORDS key>.mp3 · audio/examples/<grammar>-<page>(-<line>).mp3 (made as WAV, scripts/wav-to-mp3.js)
const literal = name => {
  const i = html.indexOf(`const ${name} = {`), j = html.indexOf('{', i);
  let d = 0, k = j;
  for (; k < html.length; k++) { if (html[k] === '{') d++; else if (html[k] === '}' && !--d) break; }
  return eval('(' + html.slice(j, k + 1) + ')');
};
const dataUsed = new Set();
const wordFile = w => `audio/words/${w.replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '')}.mp3`;
for (const w of Object.keys(literal('WORDS'))) dataUsed.add(wordFile(w));
// words the game adds to WORDS as it starts ([['went',['w','갔다']], ...].forEach(([k, v]) => { if(!WORDS[k]) ...),
// and a case's own words (PACK.words: words:{ 'left':[...] }); missed before 2026-12-22, which called 76 used clips unused
for (let p = 0; (p = html.indexOf('.forEach(([k, v]) => { if(!WORDS[k])', p + 1)) > 0;) {
  const seg = html.slice(html.lastIndexOf('\n[[', p), p);
  for (const m of seg.matchAll(/\[\s*(['"])((?:(?!\1).)+)\1\s*,\s*\[\s*'[a-z]'/g)) dataUsed.add(wordFile(m[2]));
}
for (const m of html.matchAll(/\bwords:\s*\{([^}]*)\}/g))
  for (const k of m[1].matchAll(/(['"])((?:(?!\1).)+)\1\s*:/g)) dataUsed.add(wordFile(k[2]));
// the picnic case's magnifier lines (hintFirst key:'bag-owner'): detectiveSay('hint-<key>') with no case folder, audio/detective-hint-<key>.mp3
for (const m of html.matchAll(/hintFirst:\s*\[([\s\S]*?)\n\s*\]/g))
  for (const k of m[1].matchAll(/\bkey:\s*'([^']+)'/g)) exact.add(`audio/detective-hint-${k[1]}.mp3`);
const GRAMMAR = literal('GRAMMAR');
for (const g in GRAMMAR) (GRAMMAR[g].examples || []).forEach((e, n) => {
  if (!e.lines?.length) return;
  dataUsed.add(`audio/examples/${g}-${n + 1}.mp3`);
  e.lines.forEach((_, i) => dataUsed.add(`audio/examples/${g}-${n + 1}-${i + 1}.mp3`));
});
const deduceUsed = f => {
  const m = f.match(/^audio\/(?:([a-z]+)\/)?deduce\/([a-z]+?)(\d*)\.mp3$/);
  if (!m) return true;
  if (m[1]) return packs[m[1]] ? !/\bnoBoard\s*:\s*true/.test(domText(m[1])) : true;
  const i = html.indexOf('const DEDUCE = PACK ? PACK.deduce : {');
  const n = (html.slice(i, html.indexOf('\n};', i)).match(/\{ step:/g) || []).length;
  return m[2] === 'miss' || (/^[qrh]$/.test(m[2]) && +m[3] >= 1 && +m[3] <= n);
};

const texts = {};
for (const f of all) if (/\.(py|js|ps1|md|html)$/i.test(f) && f !== 'index.html' && !f.startsWith('.preview') && fs.existsSync(f)) texts[f] = fs.readFileSync(f, 'utf8');
const namedBy = (f, re) => Object.keys(texts).filter(t => re.test(t) && (texts[t].includes(f) || texts[t].includes(path.basename(f))));

const out = { used: [], unused: [] };
for (const f of files) {
  const used = /^audio\/(words|examples)\//.test(f) ? dataUsed.has(f)
    : /\/deduce\//.test(f) ? deduceUsed(f)
    : exact.has(f) || html.includes(f) || pats.some(p => fits(f, p, domainOf(f)));
  if (used) { out.used.push(f); continue; }
  out.unused.push({ f, size: fs.statSync(f).size, scripts: namedBy(f, /^scripts\//), design: namedBy(f, /^design\/.*\.html$/) });
}
fs.writeFileSync('design/cleanup-unused-audio.json', JSON.stringify(out, null, 1));
const mb = a => (a.reduce((s, x) => s + (x.size || fs.statSync(x).size), 0) / 1e6).toFixed(1) + 'MB';
console.log('patterns', pats.length, 'person lists', exact.size);
for (const k in out) console.log(k, out[k].length, mb(out[k]));
