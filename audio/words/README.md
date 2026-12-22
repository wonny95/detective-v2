# 단어장 발음

단어장 카드의 ▶는 이 폴더의 단어·표현 한 항목만 재생한다. 예문 대사 녹음은 사용하지 않는다.

- **모두 Gemini TTS `Despina`**(MP3, 32kbps 모노). 사용자 요청 2026-12-18(예전 무료 녹음 Kokoro의 발음이 부정확), 2026-12-22에 516개 모두 바꿈. Kokoro 도구와 스크립트는 2026-12-22 지움(사용자: 쓸 일 없음; 예전 스크립트는 Git 기록에 있음).
- 인물 이름은 단어가 아니라서(사용자 결정) 없다.
- 원문: `index.html`의 `WORDS`. 시간·숫자는 읽는 법(`nine thirty p.m.` 등), 나머지는 표시 글자(`~`는 뺌)를 읽는다(`scripts/gemini-word-audio.js`의 `say`).
- 파일명: 사전 키의 소문자 영숫자 외 문자를 `-`로 바꾸고 `.mp3`를 붙인다. 예: `library.mp3`, `9-pm.mp3`, `lake-cafe.mp3`.
- 재생: `data-word-play` → `pronounceWord(key)` → `#wordVoice`. 새 발음을 누르면 기존 대사·단어 재생을 정지한다. 앱의 `천천히` 설정에서는 같은 파일을 0.75배속으로 재생한다.
- 녹음이 있는 단어는 `index.html`의 `WORD_RECORDED`에도 적는다(단어 미니게임은 녹음이 있는 단어만 낸다).

## 새 단어 녹음

키는 환경 변수 `GEMINI_API_KEY`(파일에 적지 않음). 단어당 약 ₩0.4, 분당 10번·하루 100번(한국 시간 오후 5시에 다시 채워짐). 쓰기 전에 사용자에게 비용을 말하고 승인받는다.

```bash
node scripts/gemini-word-audio.js --words "eyebrows,didn't,went out"   # 적은 그대로 녹음
node scripts/gemini-word-audio.js --case missing-kite                   # 그 사건 복습 단어(WORDS 첫 묶음에 있는 것만)
node scripts/wav-to-mp3.js audio/words                                  # WAV → MP3 (게임은 .mp3를 부름)
```

- 목소리(Despina)·모델을 바꾸지 않는다(새 단어가 예전 단어와 같은 소리로 나오게).
- 만든 뒤 소리 크기를 잰다(거의 무음인 것은 다시 녹음). WAV 원본은 저장소 밖(`../gemini-wav/`)으로 옮긴다.
