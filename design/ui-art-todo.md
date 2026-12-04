# Higgsfield로 만들 UI 그림 목록

지금은 CSS나 SVG로 그려져 있어서, 다른 버튼처럼 손그림으로 바꿀 UI 부품을 모아 두는 곳이에요. 여러 개가 모이면 한 장(시트)에 한꺼번에 그려서 잘라 써요.

**만들 때 공통 규칙** (메모리 `ui-art-references` 참고)
- 배경은 자르기 쉽게 단색 마젠타(#FF00FF)로 해요.
- 크림색 종이에 연필 음영, 삐뚤빼뚤한 진갈색 테두리로 그리고, 장면은 넣지 않아요.
- 참고 그림은 둥근 닫기 버튼(`4cb64d76-b816-4afd-8f7b-0b75a0e89e8d`)과 나무 이전/다음 재생 버튼(`56fc880b-f7b0-4358-bd6a-0dc8183bd3b5`)이에요.
- 장소 배경 그림은 참고로 쓰지 않아요.
- 베리 핑크는 쓰지 않아요. 채우는 색은 꿀 노랑, 글자 포인트는 테라코타 주황이에요.
- 그림이 나오면 먼저 보여 드리고 OK를 받은 뒤에 게임에 넣어요.
- 크레딧은 시트를 만들기 전에 미리 말씀드려요.

## 만들 목록

| # | 부품 | 어디에 | 지금 모습 | 바라는 모습 | 상태 | 추가한 날 |
|---|---|---|---|---|---|---|
| 2 | 꾸미기 가격표·잠김 표시 | 꾸미기 아이템 칸 오른쪽 위(`.ward-item .price`), 안 산 아이템(`.ward-item.locked`) | 손그림 크림 판(`btn-cream`, 2026-12-04 시안 A) + 도토리 아이콘 + 숫자, 아이템 그림을 흐리게 | 손그림 꼬리표(가격표) 안에 도토리와 숫자 자리. 잠김은 흐리게 대신 손그림 표시가 필요하면 함께 | 대기 | 2026-12-04 |

## 다 만든 것

- **메모 핀 버튼 (꺼짐/켜짐)** — 2026-12-04. 처음 시트(`assets/ui/sheet-v3/ui-parts-v3-higgsfield-original.png`, 397559b4)의 입체 압정은 어색해서 버리고, 평면 압정으로 다시 그림(`assets/ui/pin/pin-flat-higgsfield-original.png`, edd8fd9a). 잘라서 `assets/ui/pin/pin-off.webp`·`pin-on.webp`(`scripts/cut-pin-buttons.py`), `.nb-pin`에 적용.
  - 같은 날 고침: 침을 짧게, 손잡이를 크게, OFF 손잡이를 회색으로, 누르면 돌아가게(사용자 요청). 원판과 압정을 따로 다시 그림(`pin-parts-v2-higgsfield-original.png`, 10e62b24; 첫 시도 10819628은 압정이 원판에 붙어 버림). ON 압정은 사용자 요청으로 스크립트로 진하게. `disc-off/on.webp`, `tack-off/on.webp`(`scripts/cut-pin-parts.py`). 이전 `pin-off/on.webp`와 `cut-pin-buttons.py`는 더 안 씀.
- **"모순!" 도장** — 2026-12-04. 영어 CONTRADICTION! 시안을 v3 시트(3개)와 흰 바탕 시트(`assets/ui/stamp/contra-stamps-v2-higgsfield-original.png`, 340ff5d0, 6개)로 뽑고 사용자가 v2의 2번 타원 도장을 고름. 잘라서 `assets/ui/stamp/contra.webp`(`scripts/cut-contra-stamp.py`, 안쪽에 옅은 크림 바탕), `.presented .contra`에 적용. 한국어·일본어 화면 모두 같은 영어 도장.
- 참고: 같은 v3 시트에 가격표 3개, 자물쇠 1개, CONTRADICTION! 도장 3개(네모·원·별)가 있음. 도장은 잉크가 반투명이라 마젠타가 비쳐 그대로 자르기 어려움 — 쓸 때 흰 바탕으로 다시 그리기 검토.
