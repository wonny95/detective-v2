// The lost kitten case's recording script: every line the game says aloud, by speaker, with the file it will be saved
// as, pulled from KITTEN_CASE (and KIT_ASK, the 홈 clear line) in index.html so the script and the game cannot drift apart.
// Run from the project folder: node scripts/kitten-recording-script.js  -> design/case-lost-child-recording.md
const fs = require('fs'), path = require('path'), os = require('os');
const html = fs.readFileSync('index.html', 'utf8');
function block(head){
  const start = html.indexOf(head);
  if(start < 0) throw new Error('not found: ' + head);
  let depth = 0, end = html.indexOf('{', start);
  for(let k = end; k < html.length; k++){
    if(html[k] === '{') depth++;
    else if(html[k] === '}' && !--depth){ end = k; break; }
  }
  return html.slice(html.indexOf('{', start), end + 1);
}
// KITTEN_CASE spreads KIT_ASK and POSTER_ART and calls LC_W, posterSrc(): stand-ins are enough to read its lines
const tmp = path.join(os.tmpdir(), 'kitten-case.js');
fs.writeFileSync(tmp, `const KIT_ASK = ${block('const KIT_ASK =')};
const POSTER_ART = {}, LC_W = 0, LC_H = 0, posterSrc = () => '';
module.exports = { P:${block('const KITTEN_CASE = {')}, KIT_ASK };`);
const { P, KIT_ASK } = require(tmp);
const clear = html.match(/'clear-lost-kitten':\{ en:'([^']+)', ko:'([^']+)' \}/);

const DIR = 'audio/kitten/';
const NAMES = { pebble:'페블', betty:'베티', gray:'그레이', flora:'플로라', poppy:'포피', nora:'노라', tess:'테스', pip:'핍', detective:'탐정' };
const lines = Object.fromEntries(Object.keys(NAMES).map(k => [k, []]));
const add = (who, file, scene, en, ko) => lines[who].push({ file:file.includes('/') ? file : DIR + file + '.mp3', scene, en, ko,
  todo:!fs.existsSync(file.includes('/') ? file : DIR + file + '.mp3') });

// greetings, the questions (asked with the poster) and their answers, the actions and their lines
for(const [id, p] of Object.entries(P.people)){
  [].concat(p.hello).forEach(l => add(id, `${id}-${l.key}`, '첫 인사', l.en, l.ko));
  p.questions.forEach(q => {
    add('detective', `detective-${id}-${q.id}`, `${NAMES[id]}에게 질문 ${q.id}`, q.en, q.ko);
    add(id, `${id}-${q.id}`, `대답 ${q.id}`, p.answers[q.id], P.answersKo[id][q.id]);
  });
  (p.actions || []).forEach(a => {
    add('detective', `detective-${id}-act-${a.id}`, `${NAMES[id]}에게 ${a.button ? `버튼 "${a.button}"` : `질문 ${a.id}`}`, a.en, a.ko);
    (a.lines || []).forEach(l => add(id, `${id}-${l.key}`, `대답 ${a.id}`, l.en, l.ko));
  });
}
// the poster (montage): Mrs. Pebble tells each part; a wrong pick is "No." and the part again (no-<key>)
const mt = P.montage;
mt.lines.pebble.forEach(l => add('pebble', `pebble-${l.key}`, `전단 · ${l.part}`, l.en, l.ko));
add('pebble', `pebble-${mt.yes.pebble.key}`, '전단 · 맞게 골랐을 때', mt.yes.pebble.en, mt.yes.pebble.ko);
mt.lines.pebble.forEach(l => add('pebble', `pebble-no-${l.key}`, `전단 · ${l.part} 틀렸을 때`, `No. ${l.en}`, `아니요. ${l.ko}`));
add('pebble', `pebble-${mt.end.pebble.key}`, '전단 · 완성', mt.end.pebble.en, mt.end.pebble.ko);
// the detective's thoughts once their conditions hold
P.thoughts.forEach(t => add('detective', `detective-${t.line.key}`, '생각(조건이 맞을 때)', t.line.en, t.line.ko));
// the ending at the bookstore
P.ending.handoff.forEach(round => [round.open, ...(round.lines || [])].forEach(l => {
  const who = l.det ? 'detective' : l.who || round.to;
  add(who, who === 'detective' ? `detective-${l.key}` : `${who}-${l.key}`, '결말 (서점)', l.en, l.ko);
}));
// 홈, after the review
if(clear) add('detective', 'audio/detective-clear-lost-kitten.mp3', '홈 · 사건을 마친 뒤', clear[1], clear[2]);

const esc = s => String(s).replace(/\|/g, '\\|');
const unique = l => new Set(l.map(x => x.en)).size;
const total = f => Object.values(lines).reduce((t, l) => t + f(l), 0);
let out = `# 아기 고양이(포피) 사건 — 녹음 대본

\`scripts/kitten-recording-script.js\`가 게임 데이터(\`index.html\`의 \`KITTEN_CASE\`, \`KIT_ASK\`, 홈의 \`clear-lost-kitten\`)에서 뽑은 목록이다. 대사를 고치면 이 파일도 다시 뽑는다. 파일 이름은 게임이 재생할 녹음 파일이다(Higgsfield MiniMax). 모든 줄이 녹음되어 있다(2026-12-14). 목소리·감정은 \`audio/kitten/README.md\`. **녹음 필요**는 파일이 아직 없는 줄이다.

- 목소리(2026-12-14, 다른 사건과 같음, 감정 없음): 탐정 Grady, 베티 Vera, 테스 Callan, 핍 Pixie(목록·job은 \`audio/kitten/README.md\`). 페블 Sloane(감정 없음, Naomi에서 바꿈), 그레이 Opal, 플로라 Romy, 포피 Luna, 노라 Quinn.
- 같은 화자의 같은 문장은 한 번만 녹음하고 파일을 복사해 쓴다(**같은 녹음**에 처음 나온 번호).
- 노트 빈칸 줄(베티 b1, 그레이 d1)은 듣기 문제이므로 녹음이 화면 글과 똑같아야 한다.

| 화자 | 줄 수 | 녹음할 문장 |
|---|---|---|
${Object.entries(lines).map(([who, l]) => `| ${NAMES[who]} | ${l.length} | ${unique(l)} |`).join('\n')}
| **합계** | **${total(l => l.length)}** | **${total(unique)}** |
`;
for(const [who, l] of Object.entries(lines)){
  out += `\n## ${NAMES[who]} (${l.length}줄)\n\n| # | 파일 | 장면 | 영어 | 해석 |\n|---|---|---|---|---|\n`;
  l.forEach((x, i) => {
    const first = l.findIndex(y => y.en === x.en), same = first < i ? `<br>**같은 녹음**: ${first + 1}번` : '';
    out += `| ${i + 1} | \`${x.file.replace(DIR, '')}\`${x.todo ? '<br>**녹음 필요**' : ''} | ${esc(x.scene)} | ${esc(x.en)}${same} | ${esc(x.ko)} |\n`;
  });
}
fs.writeFileSync('design/case-lost-child-recording.md', out.replace(/\n/g, '\r\n'));
console.log(Object.fromEntries(Object.entries(lines).map(([w, l]) => [w, `${l.length} lines, ${unique(l)} to record`])),
  'total', total(l => l.length), 'record', total(unique));
