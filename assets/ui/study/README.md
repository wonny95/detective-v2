# 학습 탭 부품

| 파일 | 출처 | 쓰는 곳 |
|---|---|---|
| `toggle-bookmark-higgsfield-original.png` (1200×896) | Claude 제작 2026-12-04, Higgsfield Nano Banana 2.1 4:3, job `11cd3c09-5562-4a28-8ab1-fdb58ba6f827`, 약 1크레딧. 참고: 닫기 버튼 job `4cb64d76-…`. 마젠타 위 토글 3안(OFF/ON) · 책갈피 3안(OFF/ON) | 시안 원본 |
| `toggle-off.webp`·`toggle-on.webp` (303×116) | 위 원본의 토글 1안을 `scripts/cut-study-toggle-bookmark.py`로 자름(마젠타를 빼고 가장자리 색을 풀어 냄, 0크레딧) | 단어장 "뜻 가리기" 스위치(`.sx-tog i`) |
| `bookmark-off.webp`·`bookmark-on.webp` (134×190·197) | 책갈피 1안을 같은 스크립트로 자르고, 사용자 요청("너무 긴 것 같아, 힉스필드 말고")대로 가운데 곧은 부분을 빼서 짧게(양옆 선이 맞는 줄에서 이음). 2026-12-07 사용자 요청("재생 원형 라인 두께와 일치")으로 테두리를 굵게(잉크를 5px 최대값 필터로 넓힘, `thicker`) → 138×194·201 | 단어장·학습 결과의 저장 버튼(`.sx-star`, 별 대신) |

사용자 선택(2026-12-04): 토글 1번, 책갈피 1번.
