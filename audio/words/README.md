# 단어장 발음

단어장 카드의 ▶는 이 폴더의 단어·표현 한 항목만 재생한다. 예문 대사 녹음은 사용하지 않는다.

- **지금은 대부분 Gemini TTS `Despina`다**(사용자 요청 2026-12-18, Kokoro 발음이 부정확; `scripts/gemini-word-audio.js` 뒤 `scripts/wav-to-mp3.js`, 파일은 MP3). 2026-12-21 기준 516개 중 461개. 남은 55개(목록은 `HANDOFF.md` 10절)만 아래 Kokoro 녹음이다.
- 예전 목소리: **Kokoro TTS `af_heart`**(미국 영어 여성), 속도 0.95. 이 컴퓨터에서 무료로 만든다(외부 서비스·크레딧 없음). 사용자 결정 2026-12-14(여러 목소리 비교 뒤 A안).
- 발음: 사전 발음 기호(`misaki` G2P, 사전에 없는 말만 espeak 규칙)로 읽는다. t를 굴리는 말(pattern, bottle, waiting room 등)은 사전대로 미국식(사용자 결정 ②). 손으로 정한 발음은 스크립트의 `OVERRIDE`(umbrella "엄브렐라", there are·there is에 강세). 한 단어만 읽을 때 사전이 강세를 빼 둔 말(some)은 강세를 준다.
- 라이선스(앱 출시 대비): Kokoro 모델·목소리 Apache 2.0, `kokoro-onnx` MIT, `misaki` Apache 2.0(spaCy 모델 MIT). espeak(GPL)은 이 컴퓨터에서 발음 기호를 만드는 도구로만 쓰고 앱에 들어가지 않는다. 만든 소리 파일은 자유롭게 쓸 수 있다.
- 형식: 24,000Hz, 16비트, 모노 PCM WAV(Kokoro 그대로). 인물 이름은 단어가 아니라서(사용자 결정) 없다.
- 원문: `index.html`의 `WORDS`. 시간·숫자는 읽는 법(`nine thirty p.m.` 등, 도구 폴더의 `readings.json`), 나머지는 표시 글자(`~`는 뺌, 가운데 `~`가 있으면 키)를 읽는다.
- 파일명: 사전 키의 소문자 영숫자 외 문자를 `-`로 바꾸고 `.wav`를 붙인다. 예: `library.wav`, `9-pm.wav`, `lake-cafe.wav`.
- 재생: `data-word-play` → `pronounceWord(key)` → `#wordVoice`. 새 발음을 누르면 기존 대사·단어 재생을 정지한다. 앱의 `천천히` 설정에서는 같은 파일을 0.75배속으로 재생한다.
- 녹음이 있는 단어는 `index.html`의 `WORD_RECORDED`에도 적는다(단어 미니게임은 녹음이 있는 단어만 낸다).

## 새 단어 녹음

도구는 저장소 밖 개발 폴더 옆 `tools/kokoro`(첫 컴퓨터는 `E:\GPT\Detective-v2\tools\kokoro`, 약 350MB)에 있다. 새 컴퓨터에서는 `scripts/kokoro-word-audio.py` 머리의 설치법대로 한 번 준비한다.

```bash
cd ../tools/kokoro
PYTHONIOENCODING=utf-8 ./venv/Scripts/python ../../Detective-dev/scripts/kokoro-word-audio.py words.json readings.json out
```

- `words.json`: `[[키, 묶음, 표시 글자], ...]`. `out/list.json`에 발음 기호가 나오니 사전과 맞는지 보고 `out/<파일>.wav`를 이 폴더로 복사한다.
- 목소리·속도·모델을 바꾸지 않는다(새 단어가 예전 단어와 같은 소리로 나오게).
- 예전 윈도우 음성 스크립트 `scripts/generate-word-audio.ps1`은 쓰지 않는다.
