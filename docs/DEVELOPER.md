# 개발 안내 — 달튼 탐정사무소

이 문서는 이 게임을 이어서 개발하는 분이 처음 읽을 문서입니다. 게임이 무엇인지와 지켜야 할 규칙은 [`GAME_SPEC.md`](GAME_SPEC.md)에 있습니다(2026-12-22 기준).

> 코드에서 위치를 찾을 때는 줄 번호 대신 **이 문서에 적은 이름(상수·함수)으로 검색**하세요. 줄 번호는 금방 바뀝니다.

## 1. 한눈에

- **게임 전체가 `index.html` 한 파일**입니다(약 2MB, 2만 3천 줄). 순서는 CSS → HTML → JS입니다.
- 빌드 단계, 프레임워크, npm 의존성이 없습니다. 브라우저가 이 파일을 그대로 엽니다.
- 그림은 `assets/`(WebP), 소리는 `audio/`(mp3), 글꼴은 `assets/fonts/`에 있습니다. 외부 CDN이나 API는 쓰지 않습니다.
- 저장은 모두 브라우저 `localStorage`입니다. 서버·계정·네트워크가 없습니다.
- 13개 사건이 **하나의 엔진**을 함께 쓰고, 사건마다 **데이터 묶음**만 다릅니다.

## 2. 실행

정적 서버라면 무엇이든 됩니다. 들어 있는 서버를 쓰려면 Node만 있으면 됩니다(의존성 없음).

```bash
node server.js              # http://localhost:5173  (파일을 저장하면 자동 새로고침)
```

| 주소 | 내용 |
|---|---|
| `/` | 홈(첫 실행이면 스플래시 → 캐릭터 고르기 → 이름 짓기) |
| `/?case=kite` 등 | 그 사건을 바로 시작합니다(주소 값은 `GAME_SPEC.md` 3절 표). `?case`가 없으면 사건 데이터는 도서관(`case01`) |
| `?lang=ja` / `?lang=ko` | 그 페이지만 설명 언어를 바꿈 |
| `?dev=1` | 테스트 도구를 켬(아래 8절) |
| `?preview=<파트>` | (테스트) 사건의 한 단계를 메모리 기록으로 바로 열기. 실제 저장은 건드리지 않음 |

- 화면 폭이 768px 이상이면 폰 화면 양옆에 **테스트 도구**(왼쪽)와 **미리보기**(오른쪽) 버튼이 나옵니다.
- `server.js`의 다른 모드(`--review` 5176, `--test` 5177, `--design` 5179, `--dist` 5180)는 우리 쪽 작업 방식(사용자 확인용, AI 테스트용, 시안 보기)에 쓰는 것입니다. 개발에는 기본 모드로 충분합니다.

## 3. 폴더

| 경로 | 내용 |
|---|---|
| `index.html` | 게임 전체 |
| `assets/characters/` | 인물 그림, 입 모양(`mouths/`) |
| `assets/places/<사건>/` | 장소 배경(넓은 띠 + 바닥), 확대 화면, 사건 물건 그림 |
| `assets/places/world/` | 마을 지도 |
| `assets/ui/` | 손그림 UI 부품(버튼, 9조각 틀 `parts/b9/`, 아이콘 `icons-v2/`, 메뉴 `nav/`) |
| `assets/montage/` | 몽타주(꿀 가게·포피) 부위 그림 |
| `assets/fonts/` | Paperlogy(한글·일본어) |
| `audio/<사건>/` | 그 사건의 대사 녹음. 이름은 `<인물id>-<키>.mp3`, 탐정은 `detective-<키>.mp3` |
| `audio/words/` | 단어장 발음, `audio/examples/` 예습 예문, `audio/bgm/` 배경음 |
| `scripts/` | 그림 자르기, 녹음 변환 같은 **제작 도구**입니다(Python·Node). 게임 실행과는 무관합니다. 자르기 스크립트 대부분은 Higgsfield 원본 그림을 읽는데, 원본은 2026-12-22에 지워서(Git 기록에는 남음) 지금은 다시 돌릴 수 없습니다. 기록으로 둡니다 |
| `server.js` | 개발용 정적 서버 |
| `code-exact.json` | 게임이 부르는 파일 경로 목록(점검용) |
| `docs/` | 이 문서와 `GAME_SPEC.md` |

**참고**: `assets/`·`audio/`에는 게임이 부르는 파일(약 112MB)과 출처·라이선스 메모(`README.md`), 사용자가 직접 준 그림 몇 장(`*-user*`)만 있습니다. 잘라 쓰고 남은 제작 원본·옛 그림·안 쓰는 녹음은 2026-12-22에 지웠습니다(필요하면 Git 기록에서 되살림). `node scripts/build-dist.js`를 돌리면 게임이 쓰는 파일만 `dist/`에 모입니다(8절).

## 4. `index.html` 구조

| 부분 | 찾을 이름 | 내용 |
|---|---|---|
| `<head>`의 작은 스크립트 | `DEV_GATE` | 테스트 도구를 켜고 끄는 문. 지금은 `false`(늘 켜짐) |
| `<style>` | `/* ---------- 이름 ---------- */` 주석 | 화면별 CSS. 색·크기 토큰은 `:root`의 `--*` |
| `<body>` HTML | `#app`, `#talk`, `#dock`(노트), `.sheet`(지도·소지품) | 화면 틀. 내용은 JS가 그립니다 |
| JS 앞부분 | `FIT`, `DEV_ON`, `PREVIEW`, `CASE_PARAMS`, `CASE_ID` | 화면 맞춤, 주소 읽기, 이 페이지의 사건 고르기 |
| 사건 데이터 | `KITE_CASE`, `KITTEN_CASE`, `FLOWERBED_CASE`, `VALENTINE_CASE`, `RECIPE_CASE`, `CAPSULE_CASE`, `TWINS_CASE`, `MONTAGE_CASE`, `UMBRELLA_CASE`, `VIOLIN_CASE`, `CHRISTMAS_CASE`, `PICNIC_CASE` | 사건별 묶음. `const PACK = …`가 지금 사건의 묶음을 고릅니다(도서관은 `PACK`이 없고 `LIBRARY_PEOPLE` 등 최상위 데이터를 씀) |
| 공용 데이터 | `PEOPLE`, `WORDS`, `GLOSS`, `GRAMMAR`, `GRAMMAR_LINES`, `PLACES`, `ITEMS`, `SPRITES`, `MOUTHS` | 묶음에서 꺼낸 지금 사건의 표와, 모든 사건이 함께 쓰는 사전 |
| 엔진 | 아래 표 | 대화·노트·현장·지도·추리·심문·결말 |
| 그림 | `ART`, `ART_FLOOR` | 장소별 배경 SVG 함수, 바닥 그림 |
| 사건 밖 | `renderHome`, `renderCaseList`, `renderStudy`, `renderMe`, `openWardrobe`, `openSpellGame`, `openMatchGame` | 홈·사건·학습·마이·옷장·미니게임 |
| 계정(마이) | `/* ---------- 계정 (마이) ---------- */`, `account()`, `ACCOUNT_API`, `openAcctPw`, `openAcctDel`, `openAcctOut` | 로그인 방식 표시, 비밀번호 변경·계정 삭제·로그아웃 팝업 |
| 앱 정보(마이) | `APP_VERSION`, `APP_LINKS`, `appCard()` | 버전과 이용약관·개인정보 처리방침·오픈소스 라이선스. 출시 때 버전을 빌드에 맞추고 세 문서의 웹 주소를 `APP_LINKS`에 넣는다(비면 "아직 준비 중이에요.") |
| 테스트 도구 | `/* ---------- test tools ---------- */`, `PREVIEW_OF`, `PREVIEW_RUN` | 왼쪽 버튼들, 사건별 미리보기 파트 |
| 일본어 | `LANG`, `JA`, `JA_RULES` | 설명 언어 사전(아래 7절) |
| 시작 | `/* ---------- boot ---------- */` | 저장 읽기 → 첫 화면 |

**주요 함수**

| 흐름 | 함수 |
|---|---|
| 대화 | `talkTo(id)` 대화 시작, `playGreeting`, `playLines(id, lines, onDone)` 여러 줄 차례로, `renderAsk()` 질문 버튼, `ask(qid)` 질문 → 음성 + 노트, `doAction(aid)` 행동(건네기·내밀기·고르기) |
| 노트 | `renderDock()`, `finishRecord()` 채점, `unlock(u)` 열기, `revealDiscoveries()` 새 인물·장소 알림 |
| 현장 | `enterPlace(id)`, `renderScene()`, `captureEvidence()`, `openInspect()` 확대 화면 |
| 지도·시트 | `openSheet('map' / 'bag' / null)`, `renderPlaces()` |
| 결론 | `askWhich()` 누구냐고 묻기, `openDeduce()` 추리 보드, `startEnding()` 심문, `startHandoff()` 건네주기 결말, `startScript()` 결말 대본 |
| 힌트 | `useTalkHint`(대화), `useFindHint`(현장), `useMapHint`(지도), `useHint`(받아 적기), `deduceHint`, `hintGo`. 기다리기는 `HINT_WAIT`, `hintReady()`, `useUpHint()` |
| 소리 | `speak(text, key, who, onDone)`(mp3가 없으면 TTS), `pronounceWord(key)`, `playExample(file)`, `stopVoice()` |
| 저장 | `saveGame()`, `loadGame()`, `markSolved(id)` |
| 복습 | `openReview()`, `renderReview()` |

**상태**: 사건 진행은 전역 객체 `S` 하나에 있습니다. 인물별 진행은 `per(id)`(`S.per[id]`)이고, `phase`는 `wait → choose → record → … → done` 순서로 바뀝니다. 그 밖에 `S.flags`(한 일), `S.items`(소지품), `S.evidence`(사진), `S.found`(찾은 단서)가 있습니다. 저장하면 `S` 전체를 JSON으로 씁니다(Set은 `{ $set:[…] }`).

## 5. 사건 데이터 형식

예시는 가장 작은 사건인 `FLOWERBED_CASE`를 보세요. 주요 키는 아래와 같습니다(사건마다 쓰는 것만 둡니다).

```js
const FLOWERBED_CASE = {
  start:'ollie',            // 처음 대화할 인물
  noBoard:true,             // 추리 보드 없음(결론은 인물의 pick이나 건네기로)
  noMap:true,               // 지도 대신 장소끼리 좌우 화살표(places[].side)
  people:{ ollie:{ … } },   // 인물(아래)
  places:[ … ],             // 장소: 지도 핀 x,y · clues(살펴보기/사진) · spots(누르는 영역, %)
  items:{ flower:{ … } },   // 소지품: label, en/ko 설명, img, 녹음
  thoughts:[ { when:[…], line:{ key, en, ko } } ],  // 조건이 되면 탐정이 하는 혼잣말
  positions:{ ollie:{ x:31, floor:96, height:38 } }, // 인물 위치(배경 기준 %)
  caseWords, phrases, grammarLines, answersKo,       // 복습·학습용 단어, 표현, 문법, 대답 해석
  deduce:{ … },             // 추리 보드(쓰는 사건만)
  ending:{ handoff:[…] }    // 결말(건네주기 대본, 또는 심문 confront)
};
```

**인물(`people.<id>`)**

| 키 | 뜻 |
|---|---|
| `name`, `ko`, `place` | 영어 이름, 한국어 이름, 있는 장소 |
| `hello` | 첫 인사(줄 목록 `{ key, en, ko }`, 탐정 줄은 `det:true`) |
| `questions` | `[{ id, en, ko }]` 탐정이 묻는 말 |
| `openingQuestion` | 처음에 하나만 보일 질문 |
| `answers` | 질문 id → 대답 원문(녹음과 같은 문장) |
| `notes` | 질문 id → 노트 줄. 빈칸은 `{{빈칸id|정답/허용답}}`, `- `로 시작하면 메모 줄 |
| `bank` | 질문 id → 단어 카드(정답 + 오답, 6개 이상) |
| `unlocks` | 질문 id → `{ people:[…], places:[…] }`. 그 질문을 **바르게 적으면** 열림 |
| `needs` | 질문 id → 조건 목록(이 조건이 되어야 질문이 보임) |
| `actions` | 버튼 행동(건네기·내밀기·범인 말하기): `when` 조건, `button` 라벨, `lines`, `guess`, `ending` |
| `pick` | "누가 했어?"처럼 플레이어가 고르게 하는 질문(`when` 조건) |
| `after` | 질문을 적은 뒤 이어지는 장면(`lines`, 찍을 증거 `snap`, 받을 물건 `give`) |
| `audio` | 키 → mp3 경로(없는 키는 TTS) |
| `witness`, `required` | 참고인(용의자 아님), 참고인이지만 대화 필수 |

**조건 문법**(`when`, `needs`, `unless`, `ready`에 씀, 함수 `cond()`)

| 쓰는 법 | 뜻 |
|---|---|
| `'ollie:n1'` | ollie의 질문 n1을 바르게 적음 |
| `'@flower'` | 소지품에 flower가 있음 |
| `'!gus-sneezed'` | 깃발(한 일)이 섰음. 데이터에서 `flag`로 세움 |
| `'met:gus'` | gus의 인사를 들음 |
| `'<장소id>-<단서번호>'` | 그 단서를 찍었거나 살펴봄 |
| `'a|b'` | 둘 중 하나 |
| `'all-talked'` | 모든 대화 끝 |

**노트 채점**: 대소문자·문장부호·끝의 PM은 무시합니다. `/`로 허용 답을 줍니다(`{{b|7 PM/7/seven}}`). 빈칸 id는 **한 인물 안에서** 겹치지 않게 합니다(질문마다 a부터 다시 쓰면 앞 질문의 답이 미리 채워집니다).

**도서관 사건(`case01`)**은 가장 먼저 만든 사건이라 묶음 대신 최상위 데이터(`LIBRARY_PEOPLE`, `PLACES`의 기본값, `ENDING`)를 씁니다.

## 6. 저장 키(`localStorage`)

| 키 | 내용 |
|---|---|
| `detective.save` / `detective.save.picnic` / `detective.save.<주소값>` | 사건별 진행(`S`). 도서관은 `detective.save`, 이름 규칙은 `caseSaveKey()` |
| `detective.solvedCases`, `detective.caseStats` | 해결한 사건, 사건별 최고 기록(별·틀린 질문) |
| `detective.wordBook`, `detective.grammarBook`, `detective.srs` | 저장한 단어·문법, 단어 복습 간격 |
| `detective.studyDays`, `detective.bestStreak`, `detective.dayLog`, `detective.studyGoal`, `detective.studyToday`, `detective.linesRight` | 학습 기록 |
| `detective.spellsDone`, `detective.matchesDone`, `detective.safesOpened`, `detective.wordGame*` | 미니게임 기록 |
| `detective.acornBank`, `detective.caseCheese`, `detective.owned`, `detective.playerOutfit`, `detective.playerAnimal`, `detective.idBg` | 치즈, 사건별 치즈 받음, 산 옷, 입은 옷, 캐릭터, 카드 배경 |
| `detective.detectiveName` | 탐정 이름 |
| `detective.account` | 로그인한 계정 `{ via:'email'|'google'|'apple', id }`(첫 화면 로그인이 씀. 있으면 첫 화면을 건너뜀, `index.html` 첫 화면 바로 뒤 스크립트. 리셋이 지움) |
| `detective.hintAt` | 마지막 힌트 시각(2분 기다리기, 모든 사건 공용) |
| `detective.tutorialSeen`, `detective.caseGuide`, `detective.caseGuideOn`, `detective.walkGuide` | 화면 가이드 진행 |
| `detective.sfx`, `detective.slowDefault`, `detective.bgm`, `detective-lang` | 설정 |
| `detective.walk.*` | 포피 사건 거리 걷기 |
| `detective.dev`, `detective.devOpenAll`, `detective.devStudy`, `detective-devtools-hidden` | 테스트 도구용(출시 때 함께 제거) |

## 7. 꼭 지킬 개발 규칙

- **사건 전용 화면을 만들지 않습니다.** 새 동작이 필요하면 기존 화면 모양 그대로 엔진에 더하고, 사건 데이터로 켭니다(`noBoard`, `autoAsk`, `walk`, `montage`처럼).
- **일본어**: 화면에 나오는 한국어 문장을 새로 쓰거나 고치면 `JA`(문장 사전) 또는 `JA_RULES`(정규식 규칙)에도 같은 줄을 넣습니다. 빠진 줄은 그 줄만 한국어로 나옵니다. 콘솔에서 `jaMissing()`으로 빠진 줄을 모을 수 있습니다.
- **UI는 그림 부품**으로 만듭니다(`GAME_SPEC.md` 4절). 9조각 틀이 있는 요소에 `background:` 줄임 속성을 쓰면 조각이 지워집니다. `background-color`만 쓰세요.
- **노트 빈칸 답을 새로 만들면** `WORDS`(단어장 사전)와 `GLOSS`(단어 뜻)에도 넣어야 단어장과 뜻 풀이에 나옵니다.
- **녹음**: 대사를 고치면 녹음도 다시 만들어야 합니다. 녹음이 없으면 TTS로 읽는데, 앱(WebView)에서는 TTS가 없거나 기기마다 다릅니다.
- **그림 형식**: 게임은 `.webp`를 부릅니다. 장소 배경은 3:2 한 장(위는 넓은 띠, 아래 약 547줄은 바닥)으로 자릅니다. 자르는 스크립트는 `scripts/cut-*.py`입니다.
- 수정한 뒤에는 인라인 스크립트 구문을 확인하세요. 예를 들면:
  ```bash
  node -e "const s=require('fs').readFileSync('index.html','utf8');for(const m of s.matchAll(/<script(?![^>]*src)[^>]*>([\s\S]*?)<\/script>/g))new Function(m[1]);console.log('ok')"
  ```

## 8. 테스트 도구와 출시 전 할 일

**테스트 도구**(`?dev=1` 또는 화면 768px 이상에서 보임)
- **왼쪽**: 노트 자동 채우기, 전체 대화 완료, 증거 모두 수집, 소지품 모두 받기, 추리 완성, 심문 완료, 튜토리얼 초기화, 리셋, BGM 켜기, 미니게임 바로 열기, 치즈 +10, 사건 모두 열기, 학습 모두 담기, 계정 방식 바꾸기(이메일→Google→Apple), 일본어 빠짐.
- **오른쪽 미리보기**: 사건을 고르고 단계(첫 대화·현장·건네기·복습 등)를 바로 엽니다. 실제 저장은 건드리지 않습니다. 단계 목록은 `PREVIEW_OF`, 실행 함수는 `PREVIEW_RUN`입니다.

**출시 전에 할 일**
1. 테스트 도구를 지웁니다. `DEV_GATE`, `/* test tools */` 절, `PREVIEW_OF`·`PREVIEW_RUN`, `devParam` 주소(`?preview`, `?kites`, `?short`, `?fit`), `detective.dev*` 키를 함께 지웁니다. 당장은 `DEV_GATE = true`로 바꾸면 숨겨집니다.
2. 게임이 쓰는 파일만 묶습니다. `node scripts/build-dist.js` → `dist/`(약 112MB)에 `index.html`과 쓰는 그림·소리·글꼴만 모입니다. 코드가 부르는 경로를 읽어 고르는 스크립트라서, 새 경로 패턴을 쓰면 빠지지 않았는지 `node server.js --dist`(5180)로 확인하세요.
3. **계정 서버를 연결합니다.** 지금 계정은 시제품입니다. 첫 화면은 `시작하기` → 로그인 창(`data-splash-form`, 로그인/회원가입 전환 `data-splash-mode`)이고, @가 든 이메일과 비밀번호면 들어가며, Google·Apple(`data-splash-social`)도 바로 들어갑니다. 모두 `detective.account`에 저장하는 것뿐이라 실제 로그인·회원가입·소셜 로그인(Google의 이메일 받아 오기 포함)을 서버에 연결해야 합니다. 마이의 계정 카드는 `detective.account`를 보여 주고, 비밀번호 변경·계정 삭제 팝업은 입력 확인(지금 비밀번호, 새 비밀번호 8자 이상·지금과 다름·두 번 같음)까지 한 뒤 `ACCOUNT_API`를 부릅니다. `ACCOUNT_API = { changePassword(now, next), deleteAccount() }`(둘 다 Promise, 실패하면 그 메시지를 보여 줌)를 실제 서버로 채우면 됩니다. 비어 있으면 "계정 기능은 아직 준비 중이에요."만 띄우고 아무것도 바꾸지 않습니다. 계정 삭제에 성공하면 이 기기의 `detective.*` 기록을 지우고 첫 화면으로 갑니다. 로그아웃(`acctLogout`)은 `ACCOUNT_API.logout()`이 있으면 부르고(실패해도 진행), `detective.account`만 지운 뒤 첫 화면으로 갑니다. 게임 기록은 기기에 남으므로, 기록을 계정별로 나누려면 여기서 함께 처리해야 합니다. 앱스토어는 앱 안에서 계정 삭제를 요구하므로 이 버튼은 남겨 둡니다.
4. 마이 → 앱 정보의 `APP_VERSION`과 `APP_LINKS`(이용약관, 개인정보 처리방침, 오픈소스 라이선스 웹 페이지)를 채웁니다. 계정을 받는 앱은 스토어 등록 때 개인정보 처리방침 주소가 필요합니다. 오픈소스 라이선스에는 6번에서 확인한 출처를 적습니다.
5. 녹음이 없는 대사를 녹음으로 채웁니다(TTS에 기대지 않기).
6. 라이선스를 확인합니다. 그림(Higgsfield 등), 녹음(MiniMax, Gemini TTS 등), 글꼴(Paperlogy), 효과음의 상업 앱 사용 조건을 봅니다. 출처는 `assets/**/README.md`, `audio/**/README.md`에 있습니다.
7. 용량을 줄입니다. 소리를 m4a/opus로 바꾸는 것을 검토하세요.

## 9. 함께 작업하는 방식

- **같은 폴더를 SVN으로 함께 고칩니다.** SVN에는 게임 부분(`index.html`, `assets/`, `audio/`, `scripts/`, `server.js`, `code-exact.json`)과 이 `docs/`가 들어 있습니다.
- 기획 쪽(사용자 + AI)은 Git에 먼저 커밋한 뒤 SVN으로 주고받습니다. 개발자분 변경도 SVN으로 받습니다.
- **게임이 한 파일이라** 같은 부분을 동시에 고치면 충돌이 납니다. 작게, 자주 주고받는 것을 권합니다. 특히 사건 데이터 묶음과 `JA` 사전은 양쪽이 자주 고치는 곳입니다.
- 무엇을 왜 바꿨는지는 개발 폴더의 `CHANGELOG.md`에 날짜순으로 쌓입니다(SVN에는 없음). 사건 기획서는 `design/case-*.md`에 있는데, 개발이 끝난 사건(1–13)은 기획 당시의 기록이라 지금 게임과 다를 수 있습니다.
