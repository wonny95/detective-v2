# 시크릿 레시피 상자 사건 녹음 (audio/recipe/)

Claude 제작, 2026-11-27. Higgsfield `text2speech_v2` MiniMax, 감정 없음. 수지 **Skye**(`1fb253b8-928b-4d29-a349-f242a71eaddf`), 탐정 **Grady**(`e2a2d2e6-9ed2-59cd-82af-feaa27f8a678`). 11줄 새로(약 2크레딧) + 복사 1. 대본은 `design/case-recipe-box.md`, 들어 보는 페이지 `design/recipe-voice.html`.

- `detective-suzy-r0.mp3`: "How can I help you?" — 화단 사건 `audio/flowerbed/detective-ollie-n0.mp3` 복사.
- `suzy-end1.mp3`("Lemon! It's Grandma's lemon cake!")는 감정 없이 녹음함. 더 신나게 하려면 higgsfield.ai/audio 웹에서 emotion을 넣어 다시(AGENTS "감정이 있는 음성").
- `detective-end.mp3`는 9.8초(2026-11-30 새 쪽수로 다시): 숫자·글자 사이마다 쉼.

| 파일 | 대사 | job |
|---|---|---|
| `suzy-hello.mp3` | Hi, Detective! Please help me. | `9d03f452-a683-4072-b646-a979301bfd81` |
| `suzy-r0.mp3` | Grandma's recipe box is locked. Can you open it for me? (2026-11-30 부탁을 더함. 전 첫 문장만 `09834934…`) | `d36e3e89-c05b-40ed-b88a-50fd6332cc56` |
| `suzy-r1.mp3` | It's a word lock. The word has five letters. | `0ddde4a7-6412-4f04-8ff0-aefb052760c0` |
| `suzy-r2.mp3` | Grandma left a note in her recipe book. The book is on the shelf. (2026-11-30. 같은 날 앞선 "Grandma gave me a note. Here it is." `607b5e99…`, 그 전 "She passed away last year…" `893e1ed9…`) | `ba5e6302-4bcf-44ed-8dd9-997cdfeb591e` |
| `suzy-shelf.mp3` | Grandma's recipe book? It's on the shelf. | `2d1cc63f-9c12-46c4-99ee-a830c957798a` (2026-11-30부터 안 씀: r2 대답이 책 위치를 말함) |
| `suzy-end1.mp3` | Lemon! It's Grandma's lemon cake! | `d2df28a0-0ad3-421d-bec0-6650a0b4f654` |
| `suzy-end2.mp3` | Thank you, Detective! | `21026f34-17e4-442e-9ba2-6616c8260524` |
| `detective-suzy-r1.mp3` | What kind of lock is it? | `f4f06f3d-f6e3-44a6-85db-604ce99cfe1e` |
| `detective-suzy-r2.mp3` | Is there a clue for the lock? (2026-11-30. 전 "Where is your grandma?" `c58b0d0a…`) | `ee15c267-2403-489b-b366-c93273f24121` |
| `detective-think-book.mp3` | Let's find the pages. | `f4691222-a90a-428f-bee8-962c2d413dad` |
| `detective-memo-full.mp3` | L, E, M, O, N. Let's try the box! (메모가 다 찼을 때, 2026-11-30) | `330ea99d-1e80-411c-a414-54cc865bbb8e` |
| `suzy-note.mp3` | Let me read it. Pages forty, sixteen, thirty, eighteen and ninety. (2026-11-30 정답 쪽을 -teen·-ty로 섞으며 다시; 그 전 nineteen… `22ad7724`) | `dbf6f47d-117d-464c-89f8-1d47fa39be25` |
| `detective-box-first.mp3` | Let's find the password first. (메모가 차기 전 상자, 2026-11-30) | `5239c371-2c33-40ff-a052-65ce6deaedb6` |
| `num-13·14·16·18·19·30·40·60·80·90.mp3` | Thirteen. … Ninety. (복습 숫자 듣기, 숫자만 — 사용자 요청 2026-12-15 "PAGE 붙이지마"; 2026-12-21 Gemini Despina로 다시(`gemini-word-audio.js --words`에 숫자를 낱말로 넣고 이름을 바꿈), 그 전 Kokoro·Windows Zira) | — |
| `detective-think-note.mp3` | It's a note from Grandma! Let's read it. (레시피북 뒤 쪽지를 처음 열 때, 2026-11-30) | `3e642223-c867-4406-af09-e2cf3679142d` |
| `detective-apron.mp3` | An old apron hangs on the wall. It was Grandma's. (주방 소품, 2026-11-27) | `484208d5-b796-42c9-8f97-695b842ce755` |
| `detective-stove.mp3` | A little pot sits on the stove. It smells sweet. (끝의 작은 소리를 잘라 4.6초) | `4796a140-a95a-4adb-9119-3413e4fc8eaf` |
| `detective-spoons.mp3` | Wooden spoons and a rolling pin. Grandma used them every day. | `d40d1c1c-4ef6-404d-8839-4cf835f7b521` |
| `detective-window.mp3` | It is snowing outside. The kitchen is warm. | `77924aa8-ec91-4dfc-9468-a969e1f803be` |
| `detective-end.mp3` | Pages forty, sixteen, thirty, eighteen and ninety. L, E, M, O, N. (2026-11-30 다시, 9.8초; 그 전 nineteen… 판) | `b5c5b4b5-fe12-4c5e-980d-d11225383cb1` |

## 효과음

| 파일 | 내용 | job |
|---|---|---|
| `page-turn-higgsfield-original.mp3` | 레시피북 쪽 넘기기(Higgsfield Mirelo SFX `mirelo_text_to_audio`, 2초, 0.5크레딧, 2026-11-30). 게임은 앞 0.4초만 Web Audio로 3.2배 키워 재생(`rbPageSound`, 뒤는 작은 바스락) | `ad4da301-6080-4a07-9898-b9b664477c2e` |

## 2026-12-02 · 6스테이지 학습 표현(-teen) 레인지

탐정 Grady(MiniMax `e2a2d2e6…`). 예전 녹음은 `backup-stove-v1/`. (앞치마 "Grandma wore it for fifty years." job `f834ef81`는 사용자가 바꿔 쓰지 않음)

| job | 문장 | 파일 |
|---|---|---|
| `0548f223` | A little pot sits on the stove. It smells sweet. It needs fifteen more minutes. | detective-stove.mp3 |
