"""Build the artifact copy of the game.

usage: python -I build.py <project dir> <out dir> <title> [--show-dev | --hide-dev]

- copies index.html with the given <title>, without the <!doctype>/<html>/<head>/<body> wrapper tags
  (the artifact host adds its own document skeleton)
- the test buttons outside the phone frame are hidden until the link ends in #dev (user pick 2026-12-21: the artifact
  is public; index.html's DEV_GATE turned on, #dev-off turns them off again); --show-dev keeps them always shown,
  --hide-dev hides them for good
- finds every assets/... and audio/... file the page references and writes files.json:
  {"<published path>": "<absolute source path>"} for the Artifact tool's `files`
- prints the page path, the file count and the total size, and fails on a missing file or a size limit
"""
import json, os, re, sys

project, out, title = sys.argv[1], sys.argv[2], sys.argv[3]
show_dev, hide_dev = '--show-dev' in sys.argv[4:], '--hide-dev' in sys.argv[4:]

src = open(os.path.join(project, 'index.html'), encoding='utf-8').read()

html, n = re.subn(r'<title>.*?</title>', f'<title>{title}</title>', src, count=1)
assert n == 1, 'no <title> in index.html'
for tag in (r'<!doctype html>\s*', r'<html[^>]*>\s*', r'</html>\s*', r'<head>\s*', r'</head>\s*', r'<body[^>]*>\s*', r'</body>\s*'):
    html = re.sub(tag, '', html, count=1, flags=re.I)
if not show_dev:
    # hidden until #dev (the gate in index.html's head, as dist/ has it)
    assert html.count('const DEV_GATE = false;') == 1, 'index.html: DEV_GATE not found once, the test tools would stay on'
    html = html.replace('const DEV_GATE = false;', 'const DEV_GATE = true;', 1)
if hide_dev:
    # the handlers stay (their buttons still exist); the buttons are just not shown
    html = html.replace('</style>', '.devtools,.devtoggle{display:none!important}\n</style>', 1)

# comments can name files loosely (e.g. "tack-red/-grey.webp"), so only the code is scanned
code = re.sub(r'/\*.*?\*/|<!--.*?-->|^[ \t]*//[^\n]*', '', html, flags=re.S | re.M)
EXT = r'\.(?:png|jpe?g|webp|svg|mp3|wav|ogg|woff2)'
refs = set()
# a folder kept in a constant (`const XM = 'assets/places/christmas/'`, then `${XM}tree.jpg`, `XM + g.src`): its uses are
# read with the folder written in, and every file in that folder goes along (some names come from data)
# also the second name of one const line (`const A = 'assets/characters/', P = 'assets/places/lostchild/street/'`: P was
# missed, and the 2026-12-17 page had no street arrows or shop-door icons in the kitten case)
for name, folder in re.findall(r"(?:const|,)\s*([A-Z_][A-Z0-9_]*) = '((?:assets|audio)/[\w./-]*/)'", code):
    code = code.replace('${%s}' % name, folder)
    base = os.path.join(project, *folder.strip('/').split('/'))
    refs.update(folder + f for f in os.listdir(base) if re.search(EXT + '$', f) and 'original' not in f)
refs.update(re.findall(r'(?:assets|audio)/[\w./-]+?' + EXT, code))
# paths built in a template, with any number of ${...} (`audio/violin/${id}-${k}.mp3`): the template becomes a pattern
# and every file under its folder that fits goes along. A choice between quoted words (`tack-${locked ? 'grey' :
# 'red'}.webp`) fits only those words, never the ones it tests (`has('lit') ? '-lit' : ''`, `id === 'badger' ?
# 'sgt-badger' : id`); a choice that can also give a variable (`FACE_ICONS.includes(id) ? id : 'pending'`) or a plain
# variable fits any name. Higgsfield originals sit beside the pictures in the same folders but the page never shows them.
def choice(expr):
    words = re.findall(r"[?:]\s*'([\w./-]*)'", expr) if '?' in expr else re.findall(r"^\s*'([\w./-]*)'\s*$", expr)
    # a branch that is not a quoted word (`? FACE_FILES[id] || id :`, `: id`) can give any name
    variable = not words or ('?' in expr and re.search(r"[?:]\s*(?!['\s])", expr))
    return '(?:' + '|'.join([re.escape(w) for w in words] + ([r'[\w.-]*'] if variable else [])) + ')'
for lit in re.findall(r'`([^`]*)`', code):
    for t in re.findall(r'((?:assets|audio)/(?:[\w./-]|\$\{[^}]*\})*?' + EXT + ')', lit):
        if '${' not in t: continue
        parts = re.split(r'\$\{([^}]*)\}', t)
        pattern = re.compile(''.join(re.escape(p) if i % 2 == 0 else choice(p) for i, p in enumerate(parts)))
        folder = parts[0].rsplit('/', 1)[0]
        for root, _, names in os.walk(os.path.join(project, *folder.split('/'))):
            rel = os.path.relpath(root, project).replace(os.sep, '/')
            refs.update(f'{rel}/{f}' for f in names if 'original' not in f and pattern.fullmatch(f'{rel}/{f}'))
# recordings are packed (below), so every one in audio/ goes along: some paths come from folders chosen at run time
# (`${DEDUCE_DIR}${key}.mp3`), and a recording left out would be a silent line
for root, _, names in os.walk(os.path.join(project, 'audio')):
    rel = os.path.relpath(root, project).replace(os.sep, '/')
    refs.update(f'{rel}/{f}' for f in names if re.search(EXT + '$', f) and 'original' not in f)
# and every picture the developer package finds (scripts/build-dist.js: it also reads NAME + 'file' joins and checked
# that no file the code names is left out), so the two never differ
import subprocess
subprocess.run(['node', os.path.join('scripts', 'build-dist.js')], cwd=project, check=True, capture_output=True)
for root, _, names in os.walk(os.path.join(project, 'dist', 'assets')):
    rel = os.path.relpath(root, os.path.join(project, 'dist')).replace(os.sep, '/')
    refs.update(f'{rel}/{f}' for f in names if re.search(EXT + '$', f))
refs = sorted(refs)
files, missing, total = {}, [], len(html.encode('utf-8'))
for ref in refs:
    path = os.path.join(project, *ref.split('/'))
    if not os.path.isfile(path):
        missing.append(ref)
        continue
    size = os.path.getsize(path)
    if size > 15 * 1024 * 1024:
        sys.exit(f'too large for one artifact file (15MB): {ref} {size}')
    files[ref] = os.path.abspath(path).replace('\\', '/')
    total += size
if missing:
    sys.exit('referenced but missing: ' + ', '.join(missing))

# An artifact version holds at most 511 files and one publish at most 255 files / 64MB. The game has hundreds of short
# recordings, so those set from script (not an <audio src> in the markup) go into a few packs: the recordings' bytes
# one after another (published as .mp3 so the host serves them; the page reads the bytes, not the type). A small script
# at the top of the page cuts a pack into blob: URLs and swaps one in when the game sets an <audio>'s src to its path
# (the getter still returns the path the game set, play() waits for a pack still loading, and fetch() of a packed path
# answers from the pack). All packs load in the background once the page is up.
os.makedirs(out, exist_ok=True)
markup = set(re.findall(r'<audio[^>]*\ssrc="([^"]+)"', html))
packable = [r for r in files if r.startswith('audio/') and r not in markup]
MIME = {'.mp3': 'audio/mpeg', '.wav': 'audio/wav', '.ogg': 'audio/ogg'}
packs, index, cur = [], {}, bytearray()
for ref in sorted(packable):
    raw = open(files[ref], 'rb').read()
    if cur and len(cur) + len(raw) > 6 * 1024 * 1024:
        packs.append(cur); cur = bytearray()
    index[ref] = [len(packs), len(cur), len(raw), MIME[os.path.splitext(ref)[1]]]
    cur += raw
if cur: packs.append(cur)
os.makedirs(os.path.join(out, 'audio-pack'), exist_ok=True)
for n, pack in enumerate(packs):
    open(os.path.join(out, 'audio-pack', f'{n}.mp3'), 'wb').write(pack)
for ref in packable: del files[ref]
for n in range(len(packs)): files[f'audio-pack/{n}.mp3'] = os.path.abspath(os.path.join(out, 'audio-pack', f'{n}.mp3')).replace(chr(92), '/')
shim = """<script>(() => {
const INDEX = %s, urls = {}, loading = {}, set = new WeakMap(), wait = new WeakMap();
// #audiodebug on the artifact link shows what each sound did, at the bottom of the page. The host hands the hash over
// after the page has started and the test buttons reload the page, so it is checked at each line and kept for the tab.
const t0 = performance.now(), lines = [];
let on = false;
try { on = sessionStorage.getItem('audiodebug') === '1'; } catch {}
const show = () => { if(!on && location.hash === '#audiodebug'){ on = true; try { sessionStorage.setItem('audiodebug', '1'); } catch {} }
  if(!on || !document.body) return;
  const box = document.getElementById('audioDebug') || document.body.appendChild(Object.assign(document.createElement('pre'), { id:'audioDebug',
    style:'position:fixed;left:0;right:0;bottom:0;z-index:99999;margin:0;max-height:40vh;overflow:auto;font:11px/1.3 monospace;background:#000c;color:#9f9;padding:6px;white-space:pre-wrap;pointer-events:none' }));
  box.textContent = lines.join('\\n'); };
addEventListener('hashchange', show);
const log = (...a) => { lines.push(`${((performance.now() - t0) / 1000).toFixed(1)}s ${a.join(' ')}`); if(lines.length > 25) lines.shift(); show(); };
// a pack's recordings become blob: URLs (the game seeks in them and plays one sentence with #t=start,end)
const realFetch = window.fetch.bind(window);
// bg: the background download at low priority, so the pictures on screen get the connection first
const load = (n, bg) => loading[n] ||= (log('pack', n, bg ? 'loading (background)' : 'loading'), realFetch(`audio-pack/${n}.mp3`, bg ? { priority:'low' } : undefined)
  .then(r => { if(!r.ok) throw new Error('http ' + r.status); return r.arrayBuffer(); })
  .then(b => { for(const k in INDEX){ const [p, at, len, type] = INDEX[k];
      if(p === n) urls[k] = URL.createObjectURL(new Blob([b.slice(at, at + len)], { type })); }
    log('pack', n, 'ready'); },
    e => { log('pack', n, 'FAILED', e); delete loading[n]; throw e; }));
const base = location.href.replace(/[#?].*$/, '').replace(/[^/]*$/, '');
const parse = v => { let s = String(v); if(s.startsWith(base)) s = s.slice(base.length);
  const i = s.indexOf('#'); return i < 0 ? [s, ''] : [s.slice(0, i), s.slice(i)]; };
const M = HTMLMediaElement.prototype, src = Object.getOwnPropertyDescriptor(M, 'src'), play = M.play;
Object.defineProperty(M, 'src', { configurable:true, enumerable:true,
  get(){ return set.has(this) ? set.get(this) : src.get.call(this); },
  set(v){
    const [path, frag] = parse(v), n = INDEX[path]?.[0];
    if(n === undefined){ set.delete(this); wait.delete(this); return src.set.call(this, v); }
    set.set(this, v);
    if(urls[path]){ wait.delete(this); return src.set.call(this, urls[path] + frag); }
    wait.set(this, load(n).then(() => { if(set.get(this) === v) src.set.call(this, urls[path] + frag); }));
  } });
M.play = function(){
  const name = String(this.src).split('/').pop(), w = wait.get(this);
  log('play', name, navigator.userActivation?.isActive ? 'in tap' : 'later', w ? 'waits for pack' : '');
  const p = w ? (wait.delete(this), w.then(() => play.call(this))) : play.call(this);
  Promise.resolve(p).then(() => log('playing', name), e => log('play FAILED', name, e?.name, e?.message));
  return p;
};
// new Audio(path) sets the source without the setter above (the lock and match sounds): it goes through it here
const RealAudio = window.Audio;
window.Audio = function Audio(v){ const a = new RealAudio(); if(v !== undefined) a.src = v; return a; };
window.Audio.prototype = RealAudio.prototype;
// the game also fetches a recording to play one sentence of it
window.fetch = function(input, init){
  const [path] = parse(typeof input === 'string' ? input : input?.url ?? ''), n = INDEX[path]?.[0];
  if(n === undefined) return realFetch(input, init);
  return load(n).then(() => realFetch(urls[path]));
};
for(const ev of ['error', 'ended']) document.addEventListener(ev, e => e.target instanceof HTMLMediaElement &&
  log(ev, String(e.target.src).split('/').pop(), e.target.error?.code ?? ''), true);
// load every pack once the page is up, one at a time, so a sound starts right on the tap that asks for it (a browser
// may refuse a sound that starts seconds after the tap, while its pack was still downloading)
// Before each one it waits for the pictures being shown (<img>s still loading, at most 4s), so a new screen's pictures
// are not slowed down by 6MB of sound
const idle = () => Promise.all([...document.images].filter(i => !i.complete).map(i => new Promise(r => {
  i.addEventListener('load', r, { once:true }); i.addEventListener('error', r, { once:true }); setTimeout(r, 4000); })));
addEventListener('load', () => setTimeout(() => [...new Set(Object.values(INDEX).map(e => e[0]))]
  .reduce((p, n) => p.then(idle).then(() => load(n, true).catch(() => {})), Promise.resolve()), 1500));
})();</script>
""" % json.dumps(index, separators=(',', ':'))
html = html.replace('<script>', shim + '<script>', 1)

# The page passed 511 files (2026-11-30: 591), so:
# - a .png beside a .webp of the same name goes only when the code names that .png itself (a folder taken whole, such as
#   `const XM = 'assets/places/christmas/'`, brought both, and the game shows the .webp)
# - the talking-mouth pictures (118 small files, about 0.4MB) go inside the page as data: URIs. Their paths are built at
#   run time (`mouths/${file}-${state}.webp` into innerHTML, `new Image().src`), so a small script swaps any such path
#   for its data: URI as it is written into the page (innerHTML, outerHTML, insertAdjacentHTML, img.src, setAttribute)
import base64
for ref in [r for r in files if r.endswith('.png') and r[:-4] + '.webp' in files and r not in code]:
    total -= os.path.getsize(files.pop(ref))
# 2026-12-17 the page passed 511 files again (949: the town walk, the kitten case, the hand-drawn UI parts), so every
# small picture (under SMALL bytes: UI parts, icons, sprites, the talking mouths) goes inside data files img-data-<n>.js
# as data: URIs, at most PER_FILE a file (a file with several hundred data: URIs cannot be reviewed for sharing). The
# page loads them first (plain <script src>), then a small script swaps any such path for its data: URI wherever the
# game writes it (innerHTML, outerHTML, insertAdjacentHTML, img.src, setAttribute), and rewrites the <style> and the
# markup already parsed above it once (their url(...) and src/href/style).
SMALL, PER_FILE = 32 * 1024, 140
MIMES = {'.webp': 'image/webp', '.png': 'image/png', '.jpg': 'image/jpeg', '.jpeg': 'image/jpeg', '.svg': 'image/svg+xml'}
small = sorted(r for r in files if r.startswith('assets/') and os.path.splitext(r)[1] in MIMES
               and (r.startswith('assets/characters/mouths/') or os.path.getsize(files[r]) < SMALL))
datafiles = []
for n in range(0, len(small), PER_FILE):
    part = {r: f'data:{MIMES[os.path.splitext(r)[1]]};base64,' + base64.b64encode(open(files[r], 'rb').read()).decode() for r in small[n:n + PER_FILE]}
    name = f'img-data-{len(datafiles)}.js'
    open(os.path.join(out, name), 'w', encoding='utf-8').write('Object.assign(window.__IMG ||= {}, %s);\n' % json.dumps(part, separators=(',', ':')))
    datafiles.append(name)
for r in small: del files[r]
for name in datafiles: files[name] = os.path.abspath(os.path.join(out, name)).replace(chr(92), '/')
IMG_SHIM = r"""<script>(() => {
const IMG = window.__IMG || {}, RE = /assets\/[\w\/.-]+?\.(?:webp|png|jpe?g|svg)/g;
const fix = v => typeof v === 'string' && v.includes('assets/') ? v.replace(RE, m => IMG[m] || m) : v;
const wrap = (proto, prop) => { const d = Object.getOwnPropertyDescriptor(proto, prop);
  Object.defineProperty(proto, prop, { ...d, set(v){ d.set.call(this, fix(v)); } }); };
wrap(Element.prototype, 'innerHTML'); wrap(Element.prototype, 'outerHTML'); wrap(HTMLImageElement.prototype, 'src');
const iah = Element.prototype.insertAdjacentHTML;
Element.prototype.insertAdjacentHTML = function(pos, h){ return iah.call(this, pos, fix(h)); };
const sa = Element.prototype.setAttribute;
Element.prototype.setAttribute = function(n, v){ return sa.call(this, n, /^(src|href|xlink:href|style)$/.test(n) ? fix(v) : v); };
// what is written in the page itself: the stylesheet's url(...) and the markup's src/href/style, now and once the
// markup below this script is read too
const page = () => { document.querySelectorAll('style').forEach(st => { const t = fix(st.textContent); if(t !== st.textContent) st.textContent = t; });
  document.querySelectorAll('[src],[href],[style]').forEach(el => ['src', 'href', 'style'].forEach(a => { const v = el.getAttribute(a); if(v && v.includes('assets/') && fix(v) !== v) sa.call(el, a, fix(v)); })); };
page(); document.addEventListener('DOMContentLoaded', page);
})();</script>
"""
img_shim = ''.join(f'<script src="{name}"></script>\n' for name in datafiles) + IMG_SHIM
html = html.replace('<script>', img_shim + '<script>', 1)

# Speed (2026-11-30): the host sends every file with max-age=0, and the game asks for a place's pictures only when it
# opens that place, so each new screen waited for its pictures. Now:
# - the office background (the first screen) is preloaded at high priority
# - once the page is up, every picture is fetched in the background, three at a time at low priority, and kept in the
#   page (new Image()), so later screens show at once; it waits for the <img>s being shown, like the sound packs
FIRST = 'assets/places/detective-office-wide.jpg'
if FIRST in files:
    html = html.replace('<link rel="preload"', f'<link rel="preload" href="{FIRST}" as="image" fetchpriority="high">\n<link rel="preload"', 1)
order = lambda r: (0 if r.startswith('assets/ui/') else 1 if r.startswith('assets/characters/') else 2, r)
pics = sorted([r for r in files if r.startswith('assets/') and r.endswith(('.webp', '.jpg', '.jpeg', '.png'))], key=order)
warm = '''<script>(() => {
const L = %s, keep = [];
let i = 0;
const idle = () => Promise.all([...document.images].filter(m => !m.complete && !keep.includes(m)).map(m => new Promise(r => {
  m.addEventListener('load', r, { once:true }); m.addEventListener('error', r, { once:true }); setTimeout(r, 4000); })));
const next = () => { if(i >= L.length) return; const src = L[i++];
  idle().then(() => { const m = new Image(); m.fetchPriority = 'low'; m.decoding = 'async';
    m.onload = m.onerror = next; keep.push(m); m.src = src; }); };
addEventListener('load', () => setTimeout(() => { next(); next(); next(); }, 800));
})();</script>
''' % json.dumps(pics, separators=(',', ':'))
html = html.replace('<script>', warm + '<script>', 1)
total =len(html.encode('utf-8')) + sum(os.path.getsize(v) for v in files.values())
if len(files) > 511 or total > 256 * 1024 * 1024:
    sys.exit(f'too much for one artifact: {len(files)} files, {total} bytes')
# split into publishes of at most 255 files / 60MB each (later publishes to the same url add to the files already there)
chunks, chunk, size = [], {}, 0
for ref, path in files.items():
    n = os.path.getsize(path)
    if chunk and (len(chunk) >= 250 or size + n > 60 * 1024 * 1024):
        chunks.append(chunk); chunk, size = {}, 0
    chunk[ref] = path; size += n
if chunk: chunks.append(chunk)

page = os.path.join(out, 'index.html')
open(page, 'w', encoding='utf-8').write(html)
json.dump(files, open(os.path.join(out, 'files.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
for n, c in enumerate(chunks, 1):
    json.dump(c, open(os.path.join(out, f'files-{n}.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(json.dumps({'page': page.replace(chr(92), '/'), 'files': len(files), 'audio_packed': len(packable), 'packs': len(packs),
                  'publishes': len(chunks), 'total_mb': round(total / 1048576, 1),
                  'dev_buttons': 'shown' if show_dev else 'hidden' if hide_dev else 'hidden until #dev'}, ensure_ascii=False))
