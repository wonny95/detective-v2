// Which pictures in the repository the game does not use (user request 2026-12-10, "사용하지 않은 이미지 폴더에서 삭제").
// Reads index.html: a picture is used when its file name is written there, or when it fits a path written with ${...}
// (read backwards from each .webp/.png/.jpg, so `${XM}box-cut-${j}.webp` covers box-cut-1.webp …). It deletes nothing.
//   node scripts/find-unused-images.js            → a summary, and the groups to design/cleanup-unused-images.json
// Groups: original (Higgsfield/user originals, always kept) · used · png-twin (a PNG whose same-named webp/jpg is used) ·
// unused (not in the game; `scripts` says which scripts still name it, `design` which design pages show it).
const fs = require('fs'), path = require('path'), cp = require('child_process');
process.chdir(path.join(__dirname, '..'));
const all = cp.execSync('git ls-files -co --exclude-standard', { maxBuffer: 1e8 }).toString().split('\n').filter(Boolean);
const files = all.filter(f => /\.(png|webp|jpe?g|gif|svg)$/i.test(f) && !f.startsWith('.preview') && fs.existsSync(f));
const html = fs.readFileSync('index.html', 'utf8');
const esc = s => s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');

// paths built with ${...}: the literal pieces around each ${} must match, the ${} itself may be anything
const pats = new Set();
for (const m of html.matchAll(/\.(webp|png|jpe?g|svg)\b/g)) {
  let i = m.index - 1, parts = [], lit = '';
  while (i >= 0) {
    const c = html[i];
    if (/[A-Za-z0-9_./-]/.test(c)) { lit = c + lit; i--; continue; }
    if (c === '}') {
      let d = 1, j = i - 1;
      while (j >= 0 && d) { if (html[j] === '}') d++; else if (html[j] === '{') d--; j--; }
      if (j >= 0 && html[j] === '$') { parts.unshift(lit); parts.unshift(null); lit = ''; i = j - 1; continue; }
    }
    break;
  }
  parts.unshift(lit);
  // a path that is all ${} (`${a}${b}.webp`) would match every picture: skip it
  if (!parts.includes(null) || !parts.some(p => p && p.replace(/[^A-Za-z0-9]/g, '').length >= 2)) continue;
  pats.add(parts.map(p => p === null ? '.*' : esc(p)).join('') + esc(m[0]));
}
const dyn = [...pats].map(p => new RegExp('(^|/)' + p + '$'));
const inGame = f => html.includes(path.basename(f)) || dyn.some(r => r.test(f));
// a name in the game's data without its extension (img:'kite-3') counts for a webp/jpg, not for its PNG twin
const stemIn = f => new RegExp('(^|[^A-Za-z0-9_-])' + esc(path.basename(f).replace(/\.[^.]+$/, '')) + '([^A-Za-z0-9_-]|$)').test(html);

const texts = {};
for (const f of all) if (/\.(py|js|ps1|md|html)$/i.test(f) && f !== 'index.html' && !f.startsWith('.preview') && fs.existsSync(f)) texts[f] = fs.readFileSync(f, 'utf8');
const namedBy = (f, re) => Object.keys(texts).filter(t => re.test(t) && texts[t].includes(path.basename(f)));

const used = new Set(), out = { original: [], used: [], 'png-twin': [], unused: [] };
for (const f of files) {
  if (/higgsfield-original|-original\.|-user\.png$/i.test(f)) out.original.push(f);
  else if (inGame(f) || (!/\.png$/i.test(f) && stemIn(f))) { out.used.push(f); used.add(f.replace(/\.[^.]+$/, '')); }
}
for (const f of files) {
  if (out.original.includes(f) || out.used.includes(f)) continue;
  const size = fs.statSync(f).size;
  if (used.has(f.replace(/\.[^.]+$/, ''))) out['png-twin'].push({ f, size, scripts: namedBy(f, /^scripts\//) });
  else out.unused.push({ f, size, scripts: namedBy(f, /^scripts\//), design: namedBy(f, /^design\/.*\.html$/) });
}
fs.writeFileSync('design/cleanup-unused-images.json', JSON.stringify(out, null, 1));
const mb = a => (a.reduce((s, x) => s + (x.size || fs.statSync(x).size), 0) / 1e6).toFixed(1) + 'MB';
for (const k in out) console.log(k, out[k].length, mb(out[k]));
