# Case 03 꿀 가게 강도 녹음 (2026-11-18)

Higgsfield `text2speech_v2` MiniMax, 감정 없음, MCP로 생성. 파일 이름은 `<인물>-<키>.mp3`, 탐정은 `detective-<키>.mp3`
(행동 질문은 `detective-<인물>-act-<행동>`). 홈 클리어 멘트는 `audio/detective-clear-honey-robber.mp3`.

| 인물 | 목소리 | 줄 |
|---|---|---|
| 오소리 경사 | Fraser (다른 사건과 같음) | hello, what, see, end1(안 씀), end-know(2026-11-19 결말 대사) |
| 브루노 | Barrett (새로, Claude가 고름) | hello, eyes, scar, teeth, yes, end, no-eyes, no-scar, no-teeth (teeth·no-teeth 2026-11-19 "only one gold tooth"로 다시, 첫 녹음 -v1) |
| 토비 | Bram (연 사건과 같음, 이 사건은 감정 없음) | hello, past(2026-11-19 "He ran right past me!", 예전 back은 안 씀), hat, ears, yes, end, no-hat, no-ears |
| 베티 | Vera (도서관 사건과 같음) | hello, scarf, vest, yes, end, no-scarf, no-vest (vest·no-vest 2026-11-19 "a navy vest"로 다시, 첫 녹음 -v1) |
| 탐정 | Grady | badger-act-what, badger-act-see, bruno-act-face, toby-act-face(2026-11-19 "Did you see him?"로 다시, 첫 녹음 -v1), betty-act-wear, think-witness, think-badger(Sergeant Badger로 읽음), give-pic, clear |

## 2026-12-02 · 3스테이지 학습 표현(has) 살펴보기

탐정 Grady(MiniMax `e2a2d2e6…`), 약 0.9크레딧.

| job | 문장 | 파일 |
|---|---|---|
| `d1973ad4` | The sign has a honey pot on it. | detective-shop-sign.mp3 |
| `9f0149e5` | The awning has yellow and white stripes. | detective-shop-awning.mp3 |
| `afdf1d2c` | The round window has lots of honey jars. | detective-shop-window.mp3 |
