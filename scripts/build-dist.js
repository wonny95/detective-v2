// The package handed to a developer (user request 2026-12-17): dist/ with index.html and only the pictures, sounds and
// fonts the game loads. Not in it: design/ (mockups, case plans), the Higgsfield originals and old pictures kept for
// editing, scripts/, the work logs and the AI rules. dist/ is made anew each time and is not in Git.
//
//   node scripts/build-dist.js          → dist/ (prints its size and what was left out)
//   node server.js --dist               → http://localhost:5180 serves dist/ to check nothing is missing
//   node scripts/build-dist.js --why    → also which built path took how many files (to spot one that takes too much)
//
// In dist/ the test tools (both columns beside the phone, ?preview= and the other test addresses) are off; open
// http://localhost:5180/#dev (or ?dev=1) to turn them on for that tab (#dev-off or ?dev=0 off). The developer removes this before release.
//
// What the game loads is read from index.html: every quoted path or url(...) that starts with assets/ or audio/. A path
// built in code (`audio/twins/badger-${key}.mp3`, `${XM}corner.jpg`) becomes a pattern, the constants it starts with
// (const XM = 'assets/places/christmas/') filled in, and every file it can match is taken. Files only named in comments
// are not taken. A file the game builds from a name the script cannot see shows as a 404 when dist/ is played.
const fs = require('fs');
const path = require('path');

const ROOT = path.join(__dirname, '..');
const OUT = path.join(ROOT, 'dist');
const html = fs.readFileSync(path.join(ROOT, 'index.html'), 'utf8');

// the code without its comments (/* */ and // to the line's end, not inside a string), so a file named only in a
// comment is not taken
function stripComments(src) {
  let out = '', i = 0, q = null;
  while (i < src.length) {
    const c = src[i], n = src[i + 1];
    if (q) {
      out += c;
      if (c === '\\') { out += n ?? ''; i += 2; continue; }
      if (c === q) q = null;
      i++; continue;
    }
    if (c === '/' && n === '*') { const e = src.indexOf('*/', i + 2); i = e < 0 ? src.length : e + 2; continue; }
    // a // comment: not in a url (http://) and not a regular expression's end (a guess good enough here)
    if (c === '/' && n === '/' && src[i - 1] !== ':' && src[i - 1] !== '\\') { const e = src.indexOf('\n', i); i = e < 0 ? src.length : e; continue; }
    if (c === "'" || c === '"' || c === '`') q = c;
    out += c; i++;
  }
  return out;
}
// in the HTML part an <!-- --> comment
const code = stripComments(html.replace(/<!--[\s\S]*?-->/g, ''));

// the path constants: const XM = 'assets/places/christmas/', also the second of one line (const A = '…', P = '…':
// before 2026-12-22 P was missed and the cat case's "enter" button picture left out of dist)
const consts = {};
for (const m of code.matchAll(/(?:\b(?:const|let|var)\s+|,\s*)([A-Za-z_$][\w$]*)\s*=\s*(['"`])((?:assets|audio)\/[^'"`$]*)\2/g)) consts[m[1]] = m[3];
// a constant that picks one of several folders (const DEDUCE_DIR = KITE ? 'audio/kite/deduce/' : … : 'audio/deduce/')
const choices = {};
for (const m of code.matchAll(/(?:const|let|var)\s+([A-Za-z_$][\w$]*)\s*=\s*([^;\n]*\?[^;\n]*);/g)) {
  const dirs = [...m[2].matchAll(/'((?:assets|audio)\/[^'$]*\/)'/g)].map(d => d[1]);
  if (dirs.length >= 2 && !consts[m[1]]) choices[m[1]] = dirs;
}

// every string or url(...) holding assets/ or audio/, or starting with a path constant
const pieces = new Set();
// a constant joined in front (A + `dalton-map-${n}.webp`) is written into the string: 'assets/characters/dalton-map-${n}.webp'
const joined = code.replace(/\b([A-Za-z_$][\w$]*)\s*\+\s*(['"`])/g, (all, name, q) => consts[name] ? q + consts[name] : all);
for (const m of joined.matchAll(/(['"`])((?:(?!\1)[^\\\n]|\\.)*)\1/g)) pieces.add(m[2]);
for (const m of joined.matchAll(/url\(\s*['"]?([^'")]+)['"]?\s*\)/g)) pieces.add(m[1]);

// bare file names in the data ({ src:'box-mittens.webp' }), for a folder the code joins them to at run time
const bare = new Set([...pieces].filter(p => /^[\w.-]+\.\w{3,4}$/.test(p)));
const exact = new Set(), patterns = [], folders = [], named = [];
const esc = s => s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
// a string using such a constant stands for one string per folder
for (const piece of [...pieces]) for (const [name, dirs] of Object.entries(choices))
  if (piece.includes('${' + name + '}')) dirs.forEach(d => pieces.add(piece.split('${' + name + '}').join(d)));
for (let s of pieces) {
  // a constant at the start: ${XM}corner.jpg
  s = s.replace(/\$\{([A-Za-z_$][\w$]*)\}/g, (all, name) => consts[name] ?? all);
  // a path runs to a quote, space or bracket, a ${...} inside it whole (it may hold quotes and spaces)
  for (const m of s.matchAll(/(?:assets|audio)\/(?:\$\{(?:[^{}]|\{[^{}]*\})*\}|[^'"`\s)<>,;$])*/g)) {
    const p = m[0];
    if (!p.includes('${')) { if (/\.\w+$/.test(p)) exact.add(p); else if (p.endsWith('/')) folders.push(p); continue; }
    // a built path: a ${...} made only of a choice between words (${lit ? 'tree-lit' : 'tree'}) becomes those words,
    // any other ${...} any run of characters
    const gaps = p.match(/\$\{(?:[^{}]|\{[^{}]*\})*\}/g) || [], parts = p.split(/\$\{(?:[^{}]|\{[^{}]*\})*\}/);
    const fill = g => { const words = [...g.matchAll(/'([\w.-]*)'/g)].map(m => m[1]);
      return words.length >= 2 && /\?/.test(g) && !/\+|`/.test(g) ? '(?:' + words.map(esc).join('|') + ')' : '.*'; };
    const re = parts.map((t, i) => esc(t) + (i < gaps.length ? fill(gaps[i]) : '')).join('');
    // the whole file name a ${...} (${XM}${src}): like a folder named alone, its files whose bare name the data holds
    if (gaps.length === 1 && parts[1] === '' && parts[0].endsWith('/') && fill(gaps[0]) === '.*') { folders.push(parts[0]); continue; }
    // the name a ${...} but the ending written (assets/ui/${a}.webp, assets/places/kite/${name}.webp): that folder's own
    // files (not its subfolders) whose name the code holds as a word ('crayon-x-thin-1', img:'tree6-left-front').
    // Taking every .webp there put 30 pictures the game never shows into dist (the whole pictures the UI pieces are
    // cut from, 2026-12-22)
    if (gaps.length === 1 && parts[0].endsWith('/') && /^\.(webp|png|jpe?g|svg)$/.test(parts[1]) && fill(gaps[0]) === '.*') { named.push({ dir:parts[0], ext:parts[1] }); continue; }
    patterns.push(new RegExp('^' + re + (/\.\w+$/.test(p) ? '$' : '')));
  }
}

// the files there are, and which of them the game can load
const all = [];
(function walk(rel) {
  for (const name of fs.readdirSync(path.join(ROOT, rel))) {
    const r = rel + '/' + name, st = fs.statSync(path.join(ROOT, r));
    if (st.isDirectory()) walk(r); else all.push({ rel:r, size:st.size });
  }
})('assets');
(function walk(rel) {
  for (const name of fs.readdirSync(path.join(ROOT, rel))) {
    const r = rel + '/' + name, st = fs.statSync(path.join(ROOT, r));
    if (st.isDirectory()) walk(r); else all.push({ rel:r, size:st.size });
  }
})('audio');

const notes = /\.(md|txt|py|json)$/i;   // the folders' README notes and leftovers
// a pattern that matches an original (…-original.png) takes it only when the code names that file exactly (the recipe
// page turn sound is one)
// a folder named alone (const XM = 'assets/places/christmas/') takes only its files whose bare name the data holds
// (a sound also when the data holds only its key: DEDUCE_DIR + key + '.mp3' with keys 'q1', 'r1'…)
const inFolder = f => folders.some(d => { const name = f.rel.slice(d.length);
  return f.rel.startsWith(d) && !name.includes('/') && (bare.has(name) || (/\.(mp3|wav)$/i.test(name) && pieces.has(name.replace(/\.\w+$/, '')))); });
// …a name the code holds as a whole word ('tent-wrapped', not capsule-open inside capsule-open-wide), or its start
// followed by a ${...} (`tree6-${k.tree}-front` holds every tree6-…). After a / it counts only in that same folder
// (audio/violin/detective-${…} is not assets/ui/detective-id-card). A folder below it is part of the name ('me/bar')
const nameInCode = (dir, stem) => {
  const here = at => joined[at - 1] !== '/' || joined.slice(0, at).endsWith(dir);
  for (const m of joined.matchAll(new RegExp('(?<![\\w-])' + esc(stem) + '(?![\\w-])', 'g'))) if (here(m.index)) return true;
  for (let i = 0; (i = stem.indexOf('-', i) + 1) > 0;)
    for (const m of joined.matchAll(new RegExp('(?<![\\w-])' + esc(stem.slice(0, i)) + '\\$\\{', 'g'))) if (here(m.index)) return true;
  return false; };
const namedCache = new Map();
const inNamed = f => named.some(({ dir, ext }) => { if (!f.rel.startsWith(dir) || !f.rel.endsWith(ext)) return false;
  const stem = f.rel.slice(dir.length, -ext.length), k = dir + '|' + stem;
  if (!namedCache.has(k)) namedCache.set(k, nameInCode(dir, stem));
  return namedCache.get(k); });
const keep = f => exact.has(f.rel) || inFolder(f) || (!notes.test(f.rel) && !/-original\./i.test(f.rel) && (inNamed(f) || patterns.some(re => re.test(f.rel))));
const take = all.filter(keep), left = all.filter(f => !keep(f));
const missing = [...exact].filter(p => !all.some(f => f.rel === p));

fs.rmSync(OUT, { recursive:true, force:true });
fs.mkdirSync(OUT, { recursive:true });
// the test tools hidden unless the address ends in #dev or has ?dev=1 (user pick B 2026-12-21: DEV_GATE in index.html's head)
const GATE = 'const DEV_GATE = false;';
if (html.split(GATE).length !== 2) throw new Error(`index.html: "${GATE}" not found once, the test tools would stay on in dist/`);
fs.writeFileSync(path.join(OUT, 'index.html'), html.replace(GATE, 'const DEV_GATE = true;'));
fs.writeFileSync(path.join(OUT, 'README.txt'), [
  '달튼 탐정사무소 — 개발자 전달 묶음',
  '',
  '- index.html 한 파일이 게임 전체이고, assets/·audio/는 게임이 불러오는 그림·소리·글꼴만 담았습니다.',
  '- 테스트 도구: 평소에는 숨어 있습니다. 주소 끝에 #dev (또는 ?dev=1) 를 붙여 열면 그 탭에서 화면 양옆의 테스트 버튼·단계 미리보기가 켜지고(화면 너비 768px 이상), #dev-off (또는 ?dev=0) 로 끕니다.',
  '- 출시 전에 지울 것: index.html <head>의 "Test tools" 스크립트(DEV_GATE)와 <!-- test tools --> 아래의 .devtools 버튼들, 그 버튼들의 코드(dev* id), 미리보기(PREVIEW_OF·PREVIEW_RUN). 앱에는 주소창이 없어 사용자가 켤 수는 없지만, 치즈 +10·사건 모두 열기 같은 기능이 코드에 남지 않게 합니다.',
  ''].join('\r\n'));
for (const f of take) {
  const to = path.join(OUT, f.rel);
  fs.mkdirSync(path.dirname(to), { recursive:true });
  fs.copyFileSync(path.join(ROOT, f.rel), to);
}

const mb = n => (n / 1048576).toFixed(1) + 'MB';
const sum = list => list.reduce((n, f) => n + f.size, 0);
console.log(`dist/: index.html + ${take.length} files, ${mb(sum(take) + fs.statSync(path.join(ROOT, 'index.html')).size)}`);
console.log(`left out: ${left.length} files, ${mb(sum(left))} (originals ${mb(sum(left.filter(f => /-original\./i.test(f.rel))))})`);
if (missing.length) console.log(`named in the code but not on disk (${missing.length}):\n  ` + missing.join('\n  '));
if (process.argv.includes('--why')) {
  const byPat = new Map();
  for (const f of take) { if (exact.has(f.rel)) continue; const re = patterns.find(r => r.test(f.rel)); const k = String(re); const v = byPat.get(k) || [0,0]; v[0]++; v[1]+=f.size; byPat.set(k, v); }
  [...byPat].sort((a,b)=>b[1][1]-a[1][1]).slice(0,25).forEach(([k,[n,s]]) => console.log(mb(s), n, k));
}
if (process.argv.includes('--why')) console.log('choices:', Object.keys(choices).join(', '), '| folders:', folders.length);
