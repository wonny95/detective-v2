# 장소 그림

- ‘바뀐 소풍 가방’ 기획안은 사용자 제공 넓은 소풍 대화 배경 `picnic-storyboard/picnic-wide.png`, 서류 증거 확대 `picnic-documents.png`, 낮 카페 `cafe-day.png`, 벤의 집 `ben-home.png`, 기존 정원 `garden.webp`를 사용한다. 게임에는 아직 연결하지 않았다. 출처·용도는 [소풍 배경 README](picnic-storyboard/README.md).

## 쌍둥이 사건 장소 (`twins/`)

- **넓은 수리점 안(지금 게임)** `workshop-wide-api-original.jpg`(2496×1664): 2026-12-10 Claude 제작(사용자 OK), 제미나이 API(Nano Banana 3, 3:2 2K, 약 ₩90), 참조 `workshop-musicbox-higgsfield-original.png`. 크림 벽·초록 판자벽, 들보·매달린 등, 왼쪽 창, 선반(탁상시계 둘·스탠드·토스터), 공구판, 작업대(바이스·열린 오르골과 빈 이름표·톱니·고장 난 라디오), 갈색 문, 오른쪽 서랍장. 뒷벽 아래 끝 약 75%. `scripts/cut-workshop-wide.py`가 띠 `workshop-wide.webp`(2752×1288)와 그대로의 바닥 `workshop-wide-floor.jpg`(547줄)로 자름. 예전 `workshop.webp`·`workshop-floor.jpg`는 게임에서 안 씀(예전 원본은 `make-ada-clock.py`가 써서 남김).
- **넓은 병실(지금 게임)** `hospital-wide-api-original.jpg`(2496×1664): 2026-12-10 Claude 제작(사용자 OK), 제미나이 API(Nano Banana 3, 3:2 2K, 약 ₩90), 참조 `hospital-higgsfield-original.png`. 민트 벽·흰 판자벽, 파란 칸막이 커튼, 나무 의자, 흰 커튼 창, 나뭇잎 액자, 협탁(물컵·노란 꽃), 링거대, 가운데 바닥은 빅터 침대(인물 그림) 자리로 비움. 뒷벽 아래 끝 약 70%, 양옆 벽·천장이 비스듬함. `scripts/cut-hospital-wide.py`가 띠 `hospital-wide.webp`(2752×1288)와 그대로의 바닥 `hospital-wide-floor.jpg`(547줄)로 자름. 예전 `hospital.webp`·`hospital-floor.jpg`는 이제 안 씀.
- **넓은 사고 현장(지금 게임)** `road-wide-api-original.jpg`(2496×1664): 2026-12-10 Claude 제작(사용자 OK), 제미나이 API(Nano Banana 3, 3:2 2K, 약 ₩90), 참조 `road-fixed.png`. 언덕·먼 집들·큰 나무·나무 울타리와 들꽃, 가로로 쭉 이어진 흙길, 오른쪽에 고깔 셋·출입 금지 테이프·급정거 자국 두 줄. 울타리 아래 끝 약 66%, 고깔 약 69%. `scripts/cut-road-wide.py`가 띠 `road-wide.webp`(2752×1288)와 그대로의 바닥 `road-wide-floor.jpg`(547줄)로 자름. 예전 `road.webp`·`road-floor.jpg`는 이제 안 씀.
- **넓은 수리점 앞(지금 게임)** `outside-wide-api-original.jpg`(2496×1664): 2026-12-10 Claude 제작(사용자 OK), 제미나이 API(`scripts/gemini-image.js`, Nano Banana 3, 3:2 2K, 약 ₩90), 참조 `outside-higgsfield-original.png`. 초록 수리점(톱니·렌치 간판, 왼쪽 문, 시계·라디오·스탠드 진열창, 상자·밧줄), 벽돌 담 앞 찌그러진 파란 승합차와 출입 금지 테이프, 양옆 나무. 가게 아래 끝·바퀴가 약 72%로 규칙보다 낮음. `scripts/cut-outside-wide.py`가 2752 폭으로 키워 띠 `outside-wide.webp`(2752×1288)와 그대로의 바닥 `outside-wide-floor.jpg`(547줄)로 자름. 예전 `outside.webp`·`outside-floor.jpg`는 이제 안 씀.

- 수리점 앞 `outside-higgsfield-original.png`(1792×2400): 2026-11-25 Claude 제작(사용자 승인), Higgsfield nano_banana_2_1 3:4 2K, job `0d1888e3-313a-407a-a157-910d966f2d5d`, 2크레딧. 참고: 꿀 가게 거리 job `a9d09de1-0e98-481a-bc1a-c28a4b4642c6`(화풍·구도), 면담 그림 job `8f9b17b6-…`(밴). 요지: 세이지색 나무·크림색 벽의 작은 수리점(톱니바퀴·렌치 간판, 진열창의 시계·라디오·등), 오른쪽 연석에 앞이 찌그러지고 전조등이 깨진 파란 밴, 글자 없는 노랑·흰 통제선, 빈 자갈길, 글자·사람 없음. `scripts/cut-twins-places.py`가 1376 폭으로 줄여 1056 띠(`outside.webp`)와 바닥(`outside-floor.jpg`)으로 자름.

- 사고 현장 `road`(job `17e13cc8-d3b6-4e2f-95a8-2680a708e23b`), 병실 `hospital`(`c11c0ab8-5769-4adf-95e4-ef71b06e2ba5`), 수리점 안 `workshop`(`ab802042-8793-45f2-b0c6-7b054c742c81`): 2026-11-25 Claude 제작(사용자 승인), 같은 모델 3:4 2K, 장당 2크레딧, 참고는 수리점 앞 job. 원본 `<id>-higgsfield-original.png`. 사고 현장은 원본에 참고 그림의 자갈길이 아래에 남고 바퀴 자국이 U자로 돌아 `scripts/fix-twins-road.py`(0크레딧)가 흙길과 곧은 급정거 자국으로 고쳐 `road-fixed.png`를 만든다. 자르기는 `scripts/cut-twins-places.py`(띠 1056).
- **지금 게임의 수리점 안**은 `workshop-musicbox-higgsfield-original.png`(1792×2400, job `20226936-b45a-4d5e-8116-e920d19f504f`, 2크레딧, 참고: 위 수리점 job): 드라이버 둘 자리에 열린 오르골과 빈 이름표. 예전 원본은 `scripts/make-ada-clock.py`가 시계를 오려 쓰므로 남긴다.
- 밴 안 `van-inside-higgsfield-original.png`(2400×1792, 4:3, job `181e16c9-fbf4-434b-9773-d4b82da61eb7`, 2크레딧, 참고: 수리점 앞·에반 면담 job): 휜 핸들·쌍둥이 사진·선인장·사탕·빵·시계 장식. 크기만 줄여 `van-inside.webp`(1600×1195). 둘 다 2026-11-25 사용자 승인, 만든 그대로.
- **넓은 밴 안(지금 게임, 2026-12-10)** `van-inside-wide-api-original.jpg`(2496×1664): Claude 제작(사용자 요청 "밴 안 다시 만들어줘", OK), 제미나이 API(Nano Banana 3, 3:2 2K, 약 ₩90), 참조 `van-inside-higgsfield-original.png`. 같은 시점·물건 여섯(휜 핸들·쌍둥이 사진·선인장·사탕 컵·빵 봉투·작은 시계)에 양옆 창·미러·문을 더 그림. 확대 화면이라 바닥 없이 `scripts/make-van-wide.py`가 크기만 줄여 `van-inside-wide.webp`(2400×1600). 예전 `van-inside.webp`는 이제 안 씀.

- 지도 `map-higgsfield-original.png`(2048×2048, 1:1 2K): 2026-11-25 Claude 제작(사용자 승인), nano_banana_2_1, job `f414056b-8cce-4aea-9e09-a4e834d15408`, 2크레딧, 참고는 수리점 앞 job(화풍·수리점·밴만). 요지: 위에서 비스듬히 본 새 마을, 왼쪽 위 병원·오른쪽 위 경찰서·가운데 분수 광장·냇물과 다리·굽은 길의 급정거 자국과 고깔·오른쪽 아래 수리점과 밴, 인물·글자 없음.

- 지도(건물 지도) `map-board.webp`: 바탕은 `world/twins-board4-a-higgsfield-original.png`(출처는 `world/README.md`)의 흰 여백을 잘라 1060×1618로 줄인 것. 건물 `map-police.webp`·`map-hospital.webp`·`map-repair.webp`는 기존 지도 그림에서 OpenCV GrabCut으로 오려 흰 테두리를 단 것(시안 `design/map-sticker-old/`와 같음, 0크레딧).
- **건물 다시(2026-12-02, 사용자 요청: GrabCut 스티커가 쥐 파먹은 듯함)**: 지도 원본 job `f414056b`를 참고로 Nano Banana 2.1 16:9 2K, 마젠타 배경에 병원·경찰서(깃발)·수리점(밴·통제선) 세 채 job `aa312b53`(약 2크레딧) → `map-buildings-higgsfield-original.png`(2752×1536). `scripts/cut-twins-map-buildings.py`가 마젠타를 빼고 붙은 덩어리별로 나눠(깃발은 경찰서로) 예전 스티커 폭(415·339·431)으로 줄이고 흰 테두리 8px을 달아 `map-hospital.webp`(439×453)·`map-police.webp`(363×352)·`map-repair.webp`(455×355). 예전 스티커는 `map-<id>-v1.webp`.

## 쌍둥이 면담 (`twins/`)

- 2026-11-24 Claude 제작(사용자 요청): `interview-evan-higgsfield-original.png`(896×1200, Higgsfield nano_banana_2_1 3:4, job `8f9b17b6-b7bc-42cd-b4d7-f99572dd8db1`, 1.5크레딧, 참고 그림 `station-interview-room`·`evan-talk`). 프롬프트 요지: 지금 조사실과 같은 방에서 책상을 사이에 두고 마주 본 1인칭, 미어캣이 의자에 앉아 두 손을 책상에 올림, 노트북·서류·길과 파란 밴 사진, 글자·다른 인물 없음.
- **지금 게임의 그림(2026-11-25)**: `interview-evan-v2-higgsfield-original.png`(1792×2400, nano_banana_2_1 3:4 2K, job `bde5cff8-efe6-4581-b679-f56ced087be5`, 2크레딧, 참고: 아래 첫 그림과 수리점 앞). 파란 셔츠·진한 갈색 멜빵 작업복·이마 거즈·책상 사진의 밴. 에반은 원본 그대로(사용자 요청, 책상 사진의 밴 색만 밝게). 마일로는 같은 그림에서 거즈를 지우고(첫 그림의 이마가 똑같이 겹침) 셔츠를 베이지로 바꾸고 손가락 붕대를 그린 것(0크레딧, `scripts/make-twins-rooms.py`). → `interview-evan-v2.png`·`interview-milo-v2.png`, `evan.webp`(복습 사진).
- 게임의 면담실은 `room-evan.webp`·`room-milo.webp`(1344×1800, 위 두 그림을 자르지 않고 크기만 줄임, 사용자 요청 2026-11-25). 첫 그림으로 만든 예전 면담 그림(`interview-evan·milo`, 두 방 `interview.webp`)과 그 스크립트는 지웠고 원본 시트만 남김.

## 파출소 조사실

- **2026-11-13 교체(사용자 요청: 나무색 실내라 다른 장소와 구분이 안 됨, 3안 중 A 선택)**: 청회색 타일 벽·회색 바닥·형광등·왼쪽 어두운 유리창·벽시계·배지·오른쪽 철제 책상과 의자 둘. Higgsfield Nano Banana 2.1 1:1, 예전 그림을 구도 참조(media `237c7e94-…`), job `74fd7944-5b4b-41f2-9b27-eb216dd561ff`(1.5크레딧, 3안 합계 4.5) → 원본 `interview-room-higgsfield-original.png`(1024), 1536으로 키워 `station-interview-room.png`. 아래는 예전(나무색) 그림의 기록이다.

- 적용 파일: `station-interview-room.png` (1254×1254, 불투명 PNG). Codex가 기본 내장 `image_gen` 도구로 생성했으며 Higgsfield·CLI는 사용하지 않았다. 원본 출력 `exec-775099ed-d51e-4f18-aad7-1536ec5e74d1.png`를 후처리·크롭 없이 복사했다.
- `library-higgsfield-v2.png`와 `bakery-higgsfield.png`는 화풍 참조다. 크림색 벽·목재 바닥·황토색 램프·청록색 창틀·밤 숲과 달·빈 메모 코르크판·별 배지로 기존 색연필/과슈 그림책 분위기를 맞췄다. 인물·글자·사건 증거는 없다.
- 지목한 모든 인물과 오소리 경사가 공통으로 사용하는 대화 전용 방이다. 지도 탐색 장소에 추가하지 않는다. 배경과 캐릭터·말풍선·증거 UI는 분리돼 있다.
- SVG 논리 좌표는 1536×1536으로 정규화한다(원본은 정사각형이므로 비율 유지). 바닥이 그림 안에 포함돼 `ART_FLOOR` 조각이 필요 없다. 임시 전신 좌표는 오소리 x25%, 지목한 인물 x64%, 발82%, 키44%. 조사실 카메라는 전신이 장면 높이 약52%, 머리가 약35%에 오도록 잡아 말풍선 아래 얼굴을 보여 준다.
- 최종 생성 프롬프트(참조 순서: 도서관·빵집, `transparent_background:false`):

```text
Use case: illustration-story. Create ONE empty background illustration for the woodland detective game in the attached references. Both input images are STYLE REFERENCES ONLY, not edit targets: match their warm hand-drawn gouache and colored-pencil texture, soft uneven dark brown contours, gentle storybook proportions and muted teal / ochre / cream / terracotta palette. Subject: the small interview room of a friendly forest village police station at night. It should feel cozy, quiet and serious enough for a conversation, never bleak or threatening. Square 1:1 composition, 1536x1536 canvas. Straight-on view into the room, modest room-depth perspective. Honey-colored wooden floor fills the bottom 45 percent all the way to the bottom edge; warm cream plaster and lower wood panel walls fill the upper half. Keep the central broad standing area, from x 15 percent to x 85 percent, clear of furniture, with a plain softly lit wall behind it: full-body animal characters will be added separately by code at x 25 percent and 64 percent, with feet at y 82 percent and heads around y 38 percent. No furniture in front of those standing areas. A small wooden filing cabinet and a cork board with a few blank cream papers are tucked to the far left wall. A teal-framed window on the upper right shows a quiet dark blue woodland and a small moon, without bars. A warm amber hanging lamp and a little desk lamp on a narrow side shelf at the far right create gentle pools of light. A simple small wooden plaque bearing a star badge silhouette suggests a village police station; no lettering. Slightly worn natural materials, warm paper grain, charming asymmetry, flat illustrative shading matching the references. All objects are fixed in the room, no foreground overlay. The room must continue fully behind the characters, including all floor; no separate floor extension needed. Absolutely no people, no animals, no silhouettes of characters, no chairs or central table blocking the standing characters, no prison bars, no restraints, no interrogation mirror, no weapons, no crime evidence, no photographs of suspects, no readable text, no UI, no frame, no border, no watermark. Do not copy the references' bakery oven, library crime clues, clock or green door. Return the completed room background alone.
```

# 도서관 배경

- 적용 파일: `library-higgsfield-v2.png` (1376×768)
- 사용자 제작: Higgsfield / Nano Banana
- 공유 출처: https://higgsfield.ai/s/s2Ajq1IuOdk (2026-10-15 교체)
- 2026-10-27 큰 시계에 부딪힌 흔적(사용자 결정): 이 그림을 참조로 Nano Banana 2.1(16:9, 1K, thinking high)로 시계만 고친 4장을 차례로 만들었다(흔적 → 숫자 → 바늘 두 개 → 7·8 숫자, job `8fd70d91-…`·`20f2b7e0-…`·`e6459e33-…`·`5af42d02-…`, 약 6크레딧). 마지막 판(job `5af42d02-7245-4f52-bec3-251e60f26c13`, `library-clock-higgsfield-original.png`)에서 시계·유리 조각 부분(x 964–1172, y 84–572, 가장자리 5px 흐림)만 원래 그림에 붙였다. 바늘은 그림 안에 있어 SVG로 덧그리지 않는다.
- 앱의 SVG 레이어에서는 피해자 윤곽선(`library-chalk-owl.png`)만 얹는다.
- **넓은 도서관(지금 게임, 2026-12-10)** `library-wide-api-original.jpg`(2496×1664): Claude 제작(사용자 OK), 제미나이 API(Nano Banana 3, 3:2 2K, 약 ₩90), 참조 `library-higgsfield-v2.webp`. 초록 창(보라 잼)·창가 화분과 책, 책상과 펼친 책, 책장, 금 간 큰 시계와 유리 조각, 주황 털이 걸린 문, 바닥 크레용 넷, 켜진 전등 셋. 왼쪽 벽이 비스듬함, 뒷벽 아래 끝 약 62%. 그림 속 숫자판은 10이 두 번 쓰여 있어 게임은 SVG 숫자판(8:40)으로 숫자판만 덮는다(사용자 OK). `scripts/cut-library-wide.py`가 띠 `library-wide.webp`(2752×1288)와 그대로의 바닥 `library-wide-floor.jpg`(547줄)로 자름. 예전 `library-higgsfield-v2.webp`·`library-floor.jpg`는 이제 장소에 안 씀(예전 저장의 증거 사진이 쓸 수 있어 남김).
- `library-chalk-owl.png`: Hoot 교수(부엉이)의 분필 윤곽선. Claude 제작, Higgsfield Nano Banana 2.1(job `418fefc0-4d1f-4393-82b8-8ceec2c1115c`), 원본 `library-chalk-owl-original.png`(1376×768, 검은 배경). 밝기를 투명도로 바꾸고 선을 5px 굵힌 뒤 잘라 2/3로 줄였다(640×450). 위에서 본 모양이라 SVG에서 세로 0.56배·-10도로 바닥에 눕힌다. 프롬프트 요지: 날개를 양옆으로 편 통통한 부엉이가 누운 실루엣, 귀깃·작은 발·짧은 꼬리, 흰 분필 크레용의 거친 한 줄, 그림책 화풍, 순수 검은 배경, 얼굴·채움·피 없음.
- 도서관 대화 배경·현장 조사·사건 카드에서 공통으로 사용한다.
- 새 창문 잼·시계판·문 오른쪽 털 위치에 맞춰 핫스팟과 4:3 증거 촬영 범위를 조정했다.

# 빵집·카페·언덕 배경

- 모두 1376×768 PNG이며 현장 조사·인물 대화 배경·증거 사진에서 공통으로 사용한다.
- `bakery-higgsfield.png`: 사용자 제작, Higgsfield / Nano Banana.
- **넓은 빵집(지금 게임, 2026-12-10)** `bakery-wide-api-original.jpg`(2496×1664): Claude 제작(사용자 OK), 제미나이 API(Nano Banana 3, 3:2 2K, 약 ₩90), 참조 `bakery-higgsfield.webp`. 정면 벽, 문 안내판 "CLOSED at 7 PM"과 계산대 앞 칠판 "TODAY'S ORDERS / Mrs. Bear - 1 loaf - 8:30 PM / Mr. Duck - 12 muffins - 7 AM"은 그림 속 글씨(정확함), 창과 화분, 신문 꽂힌 쓰레기통, 빈 빵 바구니 선반, 잼 병(주황·빨강)·밀대, 탄 블루베리 파이가 든 벽돌 오븐. 벽 아래 끝 약 62%. `scripts/cut-bakery-wide.py`가 띠 `bakery-wide.webp`(2752×1288)와 그대로의 바닥 `bakery-wide-floor.jpg`(547줄)로 자름. 예전 `bakery-higgsfield.webp`·`bakery-floor.jpg`는 이제 안 씀.
- `cafe-higgsfield.png`, `hill-higgsfield.png`: Claude Code 제작, Nano Banana 2.1 · 16:9 · 1K · thinking high. 빵집 그림을 스타일 참고 이미지로 사용했다.
- 출처와 적용 좌표는 2026-10-15 `CLAUDE_REQUEST.md`의 인계 내용에 따른다.
- 2026-10-27 언덕 벤치에 즉석카메라 추가(사용자 결정, 증거 `hill-5`): 지금 그림을 참조로 Nano Banana 2.1(16:9, 1K, thinking high, 1장 약 1.5크레딧)로 카메라만 그려 넣게 한 판(job `21f906f2-cb54-48ee-985d-ccaec6058da5`, `hill-camera-higgsfield-original.png`)에서 카메라 부분(x 1016–1150, y 370–502, 가장자리 4px 흐림)만 원래 그림에 옮겨 붙였다. 나머지 화면·바닥 확장은 그대로다.
- **넓은 달 언덕(지금 게임, 2026-12-10)** `hill-wide-api-original.jpg`(2496×1664): Claude 제작(사용자 OK), 제미나이 API(Nano Banana 3, 3:2 2K, 약 ₩90), 참조 `hill-higgsfield.webp`. 밤하늘, 보름달, 별똥별, 양옆 소나무, 망원경과 둘레의 토끼 발자국, 즉석카메라와 파란 노트가 놓인 벤치. 흰 꽃은 작은 점으로만 보임. 풀밭 끝 약 50%. `scripts/cut-hill-wide.py`가 띠 `hill-wide.webp`(2752×1288, 지도 배지도 이것)와 그대로의 풀밭 `hill-wide-floor.jpg`(547줄)로 자름. 예전 `hill-higgsfield.webp`·`hill-floor.jpg`는 이제 안 씀.
- 빵집 안내판 `CLOSED / at 7 PM`은 그림 안의 손글씨다(2026-10-27, 사용자 요청: SVG 글씨가 인위적): 이 그림을 참조로 Nano Banana 2.1 1장(job `cf013a4e-4155-4f34-81c7-889885e3c160`, `bakery-sign-higgsfield-original.png`, 약 1.5크레딧)에서 안내판 부분(x 96–212, y 200–292)만 붙였다.
- 카페 포스터 `LIVE / MUSIC / Ray Raccoon / 8:00 - 9:30 PM`(기타·음표 낙서 포함)도 그림 안의 손글씨다(2026-10-28, 사용자 요청): 포스터 주변(x 522–1002, y 90–360)을 3배로 키워 Nano Banana 2.1 1장(job `335f4194-15f0-4e2b-985b-8d86452715d0`, `cafe-poster-higgsfield-original.png`, 약 1.5크레딧)으로 글씨를 그려 넣게 한 뒤 포스터 부분(x 702–832, y 132–296, 가장자리 4px 흐림)만 붙였다. 앱의 SVG 글씨는 없다.
- **넓은 호수 카페(지금 게임, 2026-12-10)** `cafe-wide-api-original.jpg`(2496×1664): Claude 제작(사용자 OK), 제미나이 API(Nano Banana 3, 3:2 2K, 약 ₩90), 참조 `cafe-higgsfield.webp`. 정면 벽, 꼬마전구 줄, 호수와 보름달이 보이는 창, 계산대와 의자, 컵·원두 선반, 포스터 "LIVE / MUSIC / Ray Raccoon / 8:00 - 9:30 PM"(그림 속 글씨, 정확함), 분홍 무대와 마이크, 기댄 기타, 컵 세 개가 놓인 둥근 탁자(앞바닥까지 나와 오른쪽 끝에 잘림). 벽 아래 끝 약 50%. `scripts/cut-cafe-wide.py`가 띠 `cafe-wide.webp`(2752×1288)와 그대로의 바닥 `cafe-wide-floor.jpg`(547줄)로 자름. 예전 `cafe-higgsfield.webp`·`cafe-floor.jpg`는 이제 안 씀.
- 새 그림에 맞춘 핫스팟은 비율 좌표, 증거 촬영 영역은 원본 픽셀 좌표(4:3)로 `PLACES`에 지정한다.

# 대화용 바닥 확장 (`<id>-floor.jpg`)

- 대화 화면이 질문 버튼 뒤까지 그림으로 채워지도록 원본 아래 바닥을 이어 그린 조각이다. 대화 카메라에서만 원본 바로 아래(`ART_FLOOR`)에 붙는다.
- Claude Code 제작(2026-10-16): Higgsfield `outpaint_image`, 3:4 캔버스로 원본을 확장한 뒤 원본 위치를 찾아 그 아래만 잘라 원본 폭 1376에 맞췄다. 확장 전체 원본은 `<id>-outpaint-original.png`(1792×2400)로 보관한다.
- 크기: library 1376×506, bakery 1376×518, cafe 1376×725, hill 1376×370.
- 원본 배경을 교체하면 이 조각도 다시 만들어야 이음새가 맞는다.
- 도서관 이음새 보정(2026-10-28, 사용자 요청: 대화 화면에서 잘린 줄이 보임): outpaint가 원본 아래 끝에 흐릿한 가로 띠를 남겼다. 그림+바닥을 이은 1376×1274에서 y 400–1174를 Nano Banana 2.1 1장(job `52afa19f-b165-4efc-b08a-218cd6a49301`, `library-seam-higgsfield-original.png`, 약 1.5크레딧)으로 띠만 다시 그리게 하고, 3px 위로 맞춘 결과의 y 700–852(가장자리 5px 흐림)만 붙인 뒤 다시 `library-higgsfield-v2.png`(y 0–768)와 `library-floor.jpg`(y 768–1274)로 나눴다. 핫스팟·크레용 증거 좌표는 그대로다.

# 마을 지도 (`village-map-higgsfield.png`)

- 768×1376(9:16), Claude Code 제작(2026-10-16): Nano Banana 2.1, 1K, thinking high, 빵집 그림을 화풍 참조로 사용. 해 질 녘 숲 마을을 위에서 내려다본 그림책 지도이며 글자는 없다.
- 위치(그림 %): 달빛 언덕(망원경·벤치) ~(64–75, 14), 도서관 ~(27, 37), 호수 카페 ~(83, 46)·호수 ~(71, 57), 빵집 ~(28, 69). 위 12%는 하늘, 아래 20%는 풀밭으로 비워 제목과 버튼을 올린다.
- 지도 화면은 이 그림을 9:16 비율 그대로 화면 전체에 꽉 채우고(좌우가 조금 잘림), `PLACES[].x/y`(그림 %)에 핀을 놓는다.

# 카페 배경에서 오리 지우기 (2026-10-16)

- 오리 아저씨를 NPC로 세우려고 카운터 뒤에 그려져 있던 오리를 지웠다. Nano Banana 2.1 편집(job `354bb7cb-245c-43da-b41f-3c27bbe0634c`).
- 원본과 어긋나지 않도록 **오리 주변 상자(345,182)–(515,398)만** 편집본에서 가져와 흐리게 섞고 나머지는 원본 픽셀을 그대로 썼다. 핫스팟·증거 좌표와 `cafe-floor.jpg` 이음새는 바뀌지 않는다.

# 탐정 사무소 (Claude 제작)

- 플레이어 탐정의 참나무 구멍 속 사무소. 첫 실행 사무소 화면·탐정 이름 짓기·홈 사무소에 쓴다.
- `detective-office-center-gemini-original.jpg`: Claude 제작(2026-12-11), 제미나이 API Nano Banana 3 16:9 2K(2720×1530), 약 ₩90, 참조 `detective-office-wide.jpg`. 달튼 자리가 가운데인 방 하나짜리 홈 사무소(왼쪽 둥근 창·초록 안락의자, 가운데 책상·단서판·랜턴·깔개, 오른쪽 책장·벽걸이·둥근 문). 깔개 가운데가 높이 약 83%. 옷장 있는 v2로 바뀌어 게임에는 안 씀(v2의 참조 그림).
- `detective-office-center-v2-gemini-original.jpg`: Claude 제작(2026-12-11), 제미나이 API Nano Banana 3 16:9 2K(2720×1530), 약 ₩90, 참조 위 `detective-office-center-gemini-original.jpg`. 같은 방에 옷장(가로 약 62–75%)을 책상 오른쪽에 넣고 책장은 왼쪽 창 아래로, 안락의자·탁자는 뺌. 사용자 OK → 크기 그대로 `detective-office-center.webp`(2720×1530)로 저장, 홈과 첫 만남·이름 짓기 화면에 씀. 예전 `detective-office-home.webp`·`detective-office-wide.jpg`는 게임에서 안 씀(지울지 물어볼 것).
- **게임에 쓰는 그림 `detective-office-wide.jpg` (1843×1376, 4:3)**: 사용자 요청(홈 사무소를 옆으로 밀어 둘러보기). 아래 세로 원본을 Higgsfield `outpaint_image`(4:3, 2크레딧, job `8061e105-90ad-465c-b0ca-26cd1aa9ae82`)로 양옆을 넓힌 2400×1792를 높이 1376으로 줄여 JPEG(품질 90)로 저장했다. 바깥 확장이 그림 전체를 다시 그려서, 세로 원본과 물건 크기·위치가 조금 다르다(왼쪽 둥근 창 전체, 오른쪽 끝 문이 새로 생김). 확장 원본은 `detective-office-outpaint-original.png`.
- 그림 기준 위치(%): 깔개 가운데 x 50.2·y 72.3, 코르크 게시판 x 47.8–63.4·y 28.8–44.1, 책장 x 64.8–80·y 52.5–77.
- 세로 원본(768×1376, 9:16, 파일은 지움. 넓힌 전체는 `detective-office-outpaint-original.png`): Nano Banana 2.1(1K, thinking high, 1.5크레딧), 화풍 참조 카페 편집본(job `354bb7cb-…`). job `0b35855d-efca-4847-8d9c-ad46af85aae4`. 인물 없음, 글자 없음. 아래 3분의 1은 탐정이 설 빈 바닥(가운데 둥근 깔개).
- 프롬프트 요지: cozy detective office inside the hollow of a big old oak tree, evening; round window to the forest village at dusk, hanging lamp, desk with open notebook, pencil, magnifying glass, jar of acorns, desk lamp; cork board with blank pinned photos and red string; coat hook with scarf, small bookshelf, cup of tea; lower third empty wooden floor with a round woven rug; no characters, no text.

# 곰 베티의 집 (`betty-home-higgsfield.png`, `betty-home-floor.jpg`)

- Claude 제작(2026-10-28, 사용자 결정: 바닥 확장을 따로 하지 않고 처음부터 바닥까지 한 장으로): Nano Banana 2.1 · 3:4 · 2K · thinking high(약 2크레딧), 빵집 그림을 화풍 참조로(업로드 media `39e83b77-…`). job `5a023938-5be9-49d1-86c8-9385ba7c4481`, 원본 `betty-home-higgsfield-original.png`(1792×2400).
- 원본을 1376×1843으로 줄여 위 768을 장소 그림, 아래 1075를 대화 바닥(`ART_FLOOR.bettyhome`)으로 나눴다. 한 그림이라 이음새가 없다.
- **넓은 베티네 집(지금 게임, 2026-12-10)** `betty-home-wide-api-original.jpg`(2496×1664): Claude 제작(사용자 OK), 제미나이 API(Nano Banana 3, 3:2 2K, 약 ₩90), 참조 `betty-home-higgsfield.webp`. 통나무 벽, 매달린 등불, 체크 천과 빈 빵 바구니가 놓인 식탁과 의자 둘, 달과 소나무가 보이는 창, 꿀단지 셋이 놓인 선반, 흔들의자와 털실 바구니. 구도가 예전 그림과 거의 같아 양옆 벽이 비스듬하고 식탁·꿀 선반이 양 끝에 붙음, 뒷벽 아래 끝 약 72%. `scripts/cut-betty-home-wide.py`가 띠 `betty-home-wide.webp`(2752×1288)와 그대로의 바닥 `betty-home-wide-floor.jpg`(547줄)로 자름. 예전 `betty-home-higgsfield.webp`·`betty-home-floor.jpg`는 이제 안 씀.
- 물건 핫스팟: 빈 빵 바구니 (213,367)–(360,500), 꿀단지 (1200,253)–(1347,327), 털실 바구니 (927,580)–(1087,707).

# 마을 지도에 곰 베티의 집 (2026-10-28)

- 사용자 요청. 지도 (448,780)–(768,1100)을 3배로 키워 Nano Banana 2.1(1:1, 1K, job `bea993c0-0b10-403f-af25-08958b491590`, 원본 `map-betty-higgsfield-original.png`, 약 1.5크레딧)로 울타리 안 덤불 자리에 작은 통나무집을 그리게 한 뒤, 집과 길 부분(지도 (548,908)–(700,1063), 가장자리 4px 흐림)만 붙였다. 핀은 `PLACES` `bettyhome` x 82, y 78.

# 빵집 고침 (2026-10-28, 사용자 결정: 이야기 고침)

- 계산대: (220,300)–(920,600)을 2배로 키워 Nano Banana 2.1(21:9, 1K, job `39a1956e-6808-4885-8e88-eea4e14adc69`, 원본 `bakery-counter-higgsfield-original.png`)로 쪽지를 지우고 계산대 앞 칠판 "TODAY'S ORDERS / Mrs. Bear - 1 loaf - 8:30 PM / Mr. Duck - 12 muffins - 7 AM"과 왼쪽 쓰레기통 속 구겨진 신문을 그리게 한 뒤 (228,308)–(912,592)만 붙였다(가장자리 5px 흐림).
- 오븐: (1040,120)–(1376,456)을 3배로 키워 Nano Banana 2.1(1:1, 1K, job `879e3094-9cc4-4135-a8df-b31aee6649d3`, 원본 `bakery-oven-higgsfield-original.png`)로 오븐 안 쟁반 위 까맣게 탄 블루베리 파이 세 개와 연기를 그리게 한 뒤 (1099,150)–(1302,378)만 붙였다.
- 각 약 1.5크레딧. 핫스팟: 주문 보드 x 43.2 y 54.8, 쓰레기통 x 23.1 y 59.

# 우산 사건 장소 (`umbrella/`, Claude 제작, 2026-11-03)

- 사용자 결정(그림 계획): 베티의 집처럼 바닥까지 세로 한 장. Nano Banana 2.1 · 3:4 · 2K · thinking high, 베티의 집(job `5a023938-…`)을 화풍 참조로. 장당 2크레딧.
  - 회관 `a1d92bb6-30e1-4827-8bc3-37844a57c8c6`: 빈 우산꽂이·코르크 게시판·빈 안내문 종이·벽시계·햇빛 드는 창문·빈 의자, 바닥에 글자 없는 현수막.
  - 토이 네스트 `ec6369d3-828a-49c8-997e-143f6ef45fdb`: 장난감 선반·계산대 위 곰 인형과 종·빈 나무 간판·둥근 창.
  - 풍차 언덕 `07a632f5-8d4d-485e-8aac-d52ae1a6502f`: 맑은 하늘·언덕 위 풍차·풀밭의 작은 바람개비.
  - 원본 `<id>-higgsfield-original.jpg`(1792×2400).
- `scripts/cut-umbrella-places.py`: 1376×1843로 줄여 회관 100·가게 60·언덕 50부터 768 띠를 장소 그림(`<id>.webp`), 그 아래를 바닥(`<id>-floor.jpg`, 975·1015·1025)으로. 회관은 바닥의 현수막이 그림 안에 들도록 띠를 내렸다. 한 그림이라 이음새가 없다.
- 덧그림(`ART`): 현수막·안내문·게시판 사진 글자, 토이 네스트 간판 글자. 게시판의 큰 사진 자리에 실내 바자회 사진(`bazaar-photo.webp` 720×538, job `cc6471b9-62ab-4ae6-8f79-a30d3c9a525d`, 4:3 1K 1.5크레딧, 원본 `bazaar-photo-higgsfield-original.jpg`)을 폴라로이드로 얹는다. 우산꽂이에는 `umbrella-folded.png`를 위아래로 뒤집어(손잡이 위) 4° 기울여 꽂고, 꽂이 앞면(`stand-front.png`, 그림 (204,517)–(304,690))을 다시 덮는다.
- 접힌 우산 `umbrella-folded.png`: 아랫단(y 455–530)의 금빛 안감을 남색으로 칠함(크레딧 없음, 접었을 때 안감이 보이지 않게).
- 핫스팟(장소 그림 px): 현수막 (305,657)–(1035,750), 안내문 (722,213)–(852,387), 게시판 사진 (324,196)–(464,314), 시계 (708,18)–(852,162), 의자 (1143,405)–(1357,738), 창문 (905,65)–(1192,457). 가게 선반 (0,120)–(520,620), 곰 인형 (1010,368)–(1100,485). 풍차 (895,45)–(1240,450), 바람개비 (448,468)–(497,555).

# 마을 지도에 우산 사건 장소 (2026-11-03)

- 사용자 요청. 지도 그림 전체를 편집하게 한 뒤 바뀐 부분만 지금 지도에 붙였다(베티의 집 때와 같은 방식, 다른 핀은 그대로). Nano Banana 2.1 · 9:16 · 1K · thinking high, 장당 1.5크레딧.
  - 1차(job `487057cf-9078-42ce-80c2-254cbf3ce5b5`, 원본 `map-umbrella-higgsfield-original.jpg`): 처음 낮 지도 job `627775f2-…`을 참조로 풍차·마을회관·장난감 가게를 더하게 함. 풍차(왼쪽 위 언덕)와 회관(오른쪽 위, 덤불 자리, 길이 회관 앞으로 이어짐)만 썼다. 참조에 베티의 집이 없어서 가게를 베티의 집 자리에 그렸기 때문에 가게는 버림.
  - 2차(job `96f44e4b-bd97-48f1-ac56-3dcb055bf0f5`, 원본 `map-toynest-higgsfield-original.jpg`): 1차를 붙인 지도를 올려(media `6187f858-…`) 호수 아래 오른쪽 끝 소나무 자리에 장난감 가게(민트색 정면·곰 인형 그림 간판)만 더하게 함.
- 붙이기: 지도와 편집본이 픽셀 단위로 맞아(어긋남 0) 상자 안에서 다른 곳(밝기 차 45 초과)만 넓혀 흐린 가장자리로 붙였다. 풍차 (215,110)–(375,340), 회관 (540,200)–(768,450), 가게 (590,720)–(768,1000)(베티의 집 (560,940)–(690,1000)은 붙이지 않음).
- 핀: 풍차 언덕 x 38 y 17, 마을회관 x 84 y 28, 토이 네스트 x 91 y 65.
- 우산 가장자리(2026-11-03, 사용자 요청: 우산 조사 화면에서 배경 없이 우산만): `umbrella-folded.png`·`umbrella-open.png`에 남아 있던 크림색 종이 테두리를 바깥 투명에서부터 8px 안까지, 밝고 채도 낮은 픽셀만 지움(파이썬 한 번, 크레딧 없음). 조사 화면 바탕은 크림색 면 대신 회관 그림을 흐리고 어둡게 깐다(`ART.umbrella`).

# 바이올린 사건 장소·물건 (`violin/`, Claude 제작, 2026-11-07, 원본만)

- 사용자 결정(그림 계획, 총 27.5크레딧). 아직 자르기·배경 제거·게임 연결을 하지 않은 원본이다. 받은 PNG를 품질 92 JPG로 저장했다(우산 원본과 같게, 크기 약 10분의 1). 인물 원본도 같다.
- 장소 4곳: 우산 사건처럼 바닥까지 세로 한 장. Nano Banana 2.1 · 3:4 · 2K · thinking high, 회관 원본(`umbrella/hall-higgsfield-original.jpg`, media `216af844-…`)을 화풍 참조로. 장당 2크레딧. 1792×2400.
  - 로비 `7b6d317d-1ae9-4f9d-bedb-dc835ef8f5b1` → `lobby-higgsfield-original.jpg`: 바이올린·음표 포스터, 그 아래 긴 벤치와 벤치 밑 안내지, 빈 안내판(이젤), 탁자 위 프로그램 묶음, 안쪽 복도 문.
  - 대기실 `e1ab2f17-86a3-4a76-8335-40b9b2d5720c` → `waiting-higgsfield-original.jpg`: 왼쪽 열린 문 너머 준비실 입구와 붉은 커튼, 의자 두 개(왼쪽 의자 옆 빈 바닥), 옷걸이, 전신거울, 탁자 위 물병. 니퍼는 그림에 없다(소지품 그림을 오른쪽 의자 아래에 얹는다).
  - 무대(다시 만듦, 2026-11-09, 사용자 요청: 무대답게; 첫 판 `8dbddf27-…`은 복도 옆방처럼 보였음) `db00b210-344d-41b3-8bed-936a47f1367b` → `stage-higgsfield-original.jpg`: 무대 위에서 객석을 보는 시점. 금색 무대 틀과 양옆으로 걷힌 붉은 막·술 달린 위 장식, 조명 봉의 스포트라이트, 무대 앞 각광, 어두운 붉은 객석과 2층, 비상구 등. 왼쪽 무대 옆 열린 문 너머 작업등 옆 사다리(이보 i4). 같은 날 문을 걷힌 검은 옆 가림막으로 고친 판(사용자 결정, 이보 i4를 side curtain으로) `58bc5c63-…`을 쓴다(이 판을 참조로 편집, 2크레딧), 오른쪽 악보대와 작은 의자. 참조 첫 판 무대·준비실 job, 3:4 2K thinking high, 2크레딧.
  - 준비실 `4c7728ea-0c9b-48b0-be61-0565a3a6eaf5` → `backstage-higgsfield-original.jpg`: 왼쪽 통로 문, 사다리와 켜진 작업등, 닫힌 긴 붉은 커튼, 오른쪽 무대 쪽 문.
  - 커튼을 연 준비실 `2e486cef-dbad-449d-9965-7f936977410b` → `backstage-open-higgsfield-original.jpg`(위 준비실을 참조로 편집, 2K라 2크레딧): 커튼을 오른쪽으로 걷어 선반 위 예비 전구들, 선반 아래 검은 공구함. 케이스·단추는 그림에 없다(소지품 그림을 얹는다).
- 소지품 시트 `1a72b2d8-fc85-4c82-acaf-4c7fe9885655` → `items-sheet-original.jpg`(16:9 2K, 2크레딧, 참조 `umbrella/umbrella-sheet-original.png`·타라와 오웬 시트): 닫힌 검은 케이스(노란 달), 연 케이스(현이 끊어진 바이올린·활), 금색 단추, 날에 은색 현 조각이 낀 빨간 손잡이 니퍼. 연 케이스의 달 스티커가 뚜껑 안쪽 안감에 그려졌다.
- 소매 확대 시트 `997b5f43-8664-4a83-a3cb-655ca3491c9f` → `sleeves-sheet-original.jpg`(16:9 2K, 2크레딧, 참조 세 인물 시트): 2×2 칸. 왼쪽 위 오웬(화면 왼쪽 소매는 빈 자리와 실, 오른쪽은 금색 단추, 사진 증거 sleeve-photo), 오른쪽 위 이보(어두운 단추), 왼쪽 아래 모모(은색 똑딱이 둘씩), 오른쪽 아래 빈 칸.
- 타라가 준 케이스 사진 `556e9eef-71bc-4676-9539-09cec339f321` → `tara-photo-higgsfield-original.jpg`(4:3 1K, 1.5크레딧, 참조 소지품 시트): 집 의자 위의 닫힌 케이스와 노란 달.
- 마을 지도에 음악회관 `e1f461aa-df1d-4a82-9f3e-d9b8e625a756` → `../map-violin-higgsfield-original.jpg`(9:16 1K, 1.5크레딧, 참조 지금 낮 지도 `village-map-day-higgsfield.webp`, media `6b7ce609-…`): 오른쪽 종탑 회관과 호수 오두막 사이 소나무 자리에 크림 벽·붉은 둥근 지붕·바이올린 그림 간판의 음악회관. 바뀐 부분만 지금 지도에 붙일 차례(우산 때와 같은 방식).
- 적용(2026-11-08, 앞 사건들처럼 Python으로 다시 자름): `scripts/cut-violin-places.py <배경 제거 폴더>`(Pillow). 장소는 1376×1843으로 줄여 띠 시작(로비 380: 벤치 밑 안내지가 들어가게·대기실 140·무대 300·준비실과 커튼을 연 판 250)부터 768을 `<id>.jpg`, 그 아래를 `<id>-floor.jpg`(로비 695·대기실 935·무대 775·준비실 825). 게임의 장소 id는 로비만 `foyer`(소풍 사건의 `lobby`와 겹치지 않게). 소지품은 배경 제거한 시트(`remove_background` `3f42bb9c-…`, 저장소에 넣지 않음)에서 남은 흰 스티커 테두리를 바깥에서 깎고(옅은 회백색만, 갈색 선에서 멈춤) 물건마다 잘라 `case-closed.png` 293×640·`case-open.png` 416×640·`gold-button.png` 240×240·`cutters.png` 302×460. 니퍼는 대기실 오른쪽 의자 아래, 케이스는 커튼을 연 준비실 선반 앞에 눕혀, 단추는 커튼 자락 아래에 `ART`로 얹는다. 소매는 시트의 세 칸에서 종이를 가장자리부터 지우고(사용자 요청: 종이 없이) 큰 조각만 남겨 높이 300 PNG로(`sleeves-owen.png` 442·`-ivo` 427·`-momo` 385 폭), 확대 조사에서는 방 그림을 흐리게 깐 위 가운데에 높이 260으로 놓는다(`closeLook()`). 타라의 사진은 1024×765 `tara-photo.jpg`.
- **사건 지도(2026-11-09, 사용자 요청: 대회장 안에서만 일어나는 사건이라 마을 전체가 필요 없음)**: 음악회관을 지붕을 걷고 위에서 본 그림책 지도 `cb7a0679-efeb-45be-84b5-8a4790b21ede` → `map-hall-higgsfield-original.jpg`(9:16 2K, 2크레딧, 참조 마을 지도 편집본·무대 그림). 아래 로비(포스터·프로그램 탁자·벤치·안내판), 가운데 객석, 위 무대, 왼쪽 대기실(의자 둘·거울·물병), 왼쪽 위 준비실(사다리·작업등·붉은 커튼·전구 선반·공구함). 글자 없음. 1080×1935 `map-hall.webp`(품질 86). 핀: 로비 50,78·대기실 22,46·무대 68,39·준비실 30,18.
- 마을 지도(처음 판): 편집본의 (540,410) 228×200에서 낮 지도와 달라진 곳만 가장자리를 흐려 `village-map-day-higgsfield.webp`에 붙였다(우산 사건 때와 같은 방식, 모든 사건의 지도). 핀: 로비 87,41·대기실 74,38·무대 91,33·준비실 76,29(한 건물의 네 방이라 둘레에 나눔).

- **음악 대회장답게 다시 그림(2026-11-17, Claude, 사용자 요청: 악기가 없고 창고 같았다)**: Nano Banana 2.1 1K 16:9 편집(장마다 1.5크레딧, 지금 그림을 참고로 같은 구도·배치, 바이올린 케이스·검은 케이스·금색 단추·사람 없음) → 원본 `<id>-restyle-higgsfield-original.png`: 로비(빨간 카펫·음표 현수막·벽지·오케스트라 사진·진열장의 트로피·트럼펫·하프·호른·게시판 이젤; 진열장의 바이올린 모양 악기는 호른으로 다시 편집), 대기실(조명 거울·나비넥타이와 목도리 걸린 고리·보면대와 트럼펫·구석의 첼로), 무대(무대 왼쪽 위 그랜드 피아노·현수막, 객석의 피아노는 지움), 준비실·커튼 연 판(코르크 게시판·문의 금색 별). 띠는 처음과 같은 자리에서 768로 잘라 `<id>.jpg`.
- **세로 한 장(사용자 결정: 짧은 그림에 예전 바닥을 붙이면 벽과 바닥이 겹쳐 보임)**: Nano Banana 2.1 3:4 2K(장마다 2크레딧), 지금 그림을 참고로 천장부터 아래 40%의 빈 바닥까지. 1376×1842(3)로 줄여 자름 — 옆 통로 `77d0da52-…` → `passage-tall-higgsfield-original.png`, y 260–1028을 `passage.jpg`, 아래를 `passage-floor.jpg`(814); 로비 `dd121020-…` → `lobby-tall-higgsfield-original.png`, y 160–1216을 `lobby.jpg`(1376×1056, 포스터부터 벤치 밑 안내지까지), 아래를 `lobby-floor.jpg`(627). 예전 `passage-floor.webp`·`passage-outpaint-original.jpg`는 안 씀(지우기 승인 대기).
- **사건 지도 다시(2026-11-17)**: 사용자와 정한 방 배치(왼쪽 위 준비실·그 아래 옆 통로·대기실, 오른쪽 위 무대·그 아래 객석, 아래 전체 로비, 문은 준비실–무대 왼쪽 날개·준비실–통로·통로–대기실·대기실–로비·객석–로비·정문만)를 색 평면도로 그려 GPT Image 2.6로 지도화한 뒤, 2K high로 아이소메트릭 다시 그림 → `map-hall-restyle-higgsfield-original.png` → `map-hall.webp`(1080×1920). 핀: 로비 52,72·대기실 24,48·무대 72,27·준비실 30,17.
- **탑뷰 지도(2026-12-02, 사용자 요청: 완전히 위에서 본 지도, 일러스트 느낌, 가구는 적당히, 들쭉날쭉한 건물, 카펫은 정문에서 연주회장까지 한 줄)**: 직접 그린 평면도(무대 블록이 위로, 대기실 왼쪽, 로비 오른쪽으로 튀어나옴)를 참고로 Nano Banana 2.1 9:16 2K `a153b9fe` → 편집 `88b3f477`(카펫·대기실 의자) → `75823193`(벽 안쪽 면 지움) → `e62241ce`(대기실 벽 면, 정문을 연주회장 문 아래로, 카펫 한 줄) = `map-hall-topdown-higgsfield-original.png`(1536×2752). 버린 시도 `4d320a84`(예전 지도 참고 → 비스듬함 그대로)·`7f741858`(색 진함)·`aa348af6`(가구 너무 적음·직사각형)·`44606d86`(참고 그림 구조를 따라감). 합계 약 16크레딧. 1080×1935 `map-hall.webp`(품질 86, `mapRatio` 1080/1935). 핀: 로비 39,73·대기실 26,50·무대 66,20·준비실 29,22. 예전 아이소메트릭 지도는 `map-hall-iso-v1.webp`.
- **넓은 로비(지금 게임, 2026-12-10)** `lobby-wide-api-original.jpg`(2496×1664): Claude 제작(사용자 OK), 제미나이 API(Nano Banana 3, 3:2 2K, 약 ₩90), 참조 `lobby-tall-higgsfield-original.png`. 벽지·판자벽·색 리본·음표 현수막, 왼쪽 비스듬한 벽에 바이올린 포스터와 벤치(밑에 떨어진 안내지), 게시판 이젤과 화분, 가운데 열린 문과 아래 끝까지 빨간 카펫, 진열장(트로피·트럼펫·하프·호른)과 위 오케스트라 사진, 창과 탁자 위 안내지 묶음. 뒷벽 아래 끝 약 63%. `scripts/cut-lobby-wide.py`가 띠 `lobby-wide.webp`(2752×1288)와 그대로의 바닥 `lobby-wide-floor.jpg`(547줄)로 자름. 게시판 확대 뒤 흐린 배경도 이 그림. 예전 `lobby.jpg`·`lobby-floor.jpg`는 이제 안 씀.
- **넓은 대기실(지금 게임, 2026-12-10)** `waiting-wide-api-original.jpg`(2496×1664): Claude 제작(사용자 OK), 제미나이 API(Nano Banana 3, 3:2 2K, 약 ₩90), 참조 `waiting-restyle-higgsfield-original.png`. 줄무늬 벽지·판자벽, 왼쪽 열린 문 너머 붉은 커튼, 스위치, 옷걸이(목도리·넥타이·나비넥타이), 의자 둘, 악보 액자·포스터, 보면대와 트럼펫, 전구 거울, 구석 첼로, 탁자(물병·꽃). 뒷벽 아래 끝 약 65%. `scripts/cut-waiting-wide.py`가 띠 `waiting-wide.webp`(2752×1288)와 그대로의 바닥 `waiting-wide-floor.jpg`(547줄)로 자름. 오웬 소매 확대 뒤 흐린 배경도 이 그림. 예전 `waiting.jpg`·`waiting-floor.jpg`는 이제 안 씀.
- **넓은 무대(지금 게임, 2026-12-10)** `stage-wide-api-original.jpg`(2496×1664): Claude 제작(사용자 OK), 제미나이 API(Nano Banana 3, 3:2 2K, 약 ₩90), 참조 `stage-restyle-higgsfield-original.png`. 무대 위에서 객석을 보는 시점, 금색 틀·빨간 막·술, 음표 현수막, 객석과 2층, 각광, 심사석(이름표·트로피·꽃), 왼쪽 열린 검은 가림막 뒤 사다리와 켜진 작업등, 그랜드 피아노와 의자, 보면대(악보)와 둥근 의자. 무대 앞 끝 약 58%, 피아노·보면대·의자 다리 75–82%. `scripts/cut-stage-wide.py`가 띠 `stage-wide.webp`(2752×1288)와 그대로의 바닥 `stage-wide-floor.jpg`(547줄)로 자름. 이보 소매 확대 뒤 흐린 배경도 이 그림. 예전 `stage.jpg`·`stage-floor.jpg`는 이제 안 씀.
- **넓은 무대 뒤(지금 게임, 2026-12-10)**: 제미나이 API(Nano Banana 3, 3:2 2K, 장마다 약 ₩90) 두 장, Claude 제작(사용자 OK). 닫힌 판 `backstage-wide-api-original.jpg`(참조 `backstage-restyle-higgsfield-original.png`): 왼쪽 통로 문(비스듬한 옆벽), 사다리·켜진 작업등·접은 보면대, 게시판, 케이블, 닫힌 긴 빨간 커튼과 밧줄·모래주머니, 별 문(비스듬한 옆벽). 열린 판 `backstage-open-wide-api-original.jpg`는 닫힌 판을 참조로 커튼만 오른쪽으로 걷고 선반(예비 전구)·공구함을 그림(겹쳐 보면 바뀐 곳은 가로 54–80%·위 67%뿐). 뒷벽 아래 끝 약 64%. `scripts/cut-backstage-wide.py`가 띠 `backstage-wide.webp`·`backstage-open-wide.webp`(2752×1288)와 바닥 `backstage-wide-floor.jpg`(547줄, 두 판 같음)로 자름. 케이스·단추는 바닥 위에 얹음(`overFloor`). 케이스 확대·모모 소매 확대 뒤 흐린 배경도 열린 판. 예전 `backstage.jpg`·`backstage-open.jpg`·`backstage-floor.jpg`는 이제 안 씀.
- **넓은 옆 통로(지금 게임, 2026-12-10)** `passage-wide-api-original.jpg`(2496×1664): Claude 제작(사용자 OK), 제미나이 API(Nano Banana 3, 3:2 2K, 약 ₩90), 참조 `passage-tall-higgsfield-original.png`. 정면 벽, 천장 등 둘, 공연 사진 액자들, 접이식 의자 둘, 대걸레 양동이, 무대 뒤로 가는 문(너머로 빨간 커튼·작업등·케이블), 목도리 걸린 고리. 벽 아래 끝 약 70%. `scripts/cut-passage-wide.py`가 띠 `passage-wide.webp`(2752×1288)와 그대로의 바닥 `passage-wide-floor.jpg`(547줄)로 자름. 예전 `passage.jpg`·`passage-floor.jpg`는 이제 안 씀.
- **로비 게시판 확대 `winners`(2026-11-17)**: 처음엔 메달판(GPT Image 2.6 `winners-higgsfield-original.png`, 안 씀), 사용자 요청으로 로비의 이젤을 잘라 참고로 같은 모양을 다시 그림 `78eab01d-…`(3:4 1K high, 약 1.5크레딧) → `winners-easel-higgsfield-original.png`, 양옆 벽지를 잘라 `winners-board.jpg`(774×1168), 확대 화면에 (483,50) 410×619. 손글씨 7줄: 1st Tara Ferret - Violin · 2nd Ivo Goat - Flute · 3rd Owen Dog - Cello · 4th Lily Duck - Piano · 5th Sam Otter - Trumpet · 6th Zoe Owl - Harp · 7th Leo Lion - Drum. `winners.jpg`는 안 씀.

# 크리스마스 별 사건 장소 (`christmas/`, Claude 제작, 2026-11-10)

- 사용자 결정(그림 계획 약 19크레딧, 실제 27크레딧: 천막 상자 수 수정·창고 저울 지우기·배경 제거 포함). Higgsfield Nano Banana 2(`nano_banana_2`), 장소는 3:4 2K 바닥까지 한 장(1792×2400), 화풍 참조는 바이올린 로비·준비실 job(`7b6d317d-…`·`4c7728ea-…`)과 첫 광장 그림.
  - 트리 광장 `5f133213-ab30-41c8-a659-5d77f85cddf0` → `tree-higgsfield-original.jpg`: 큰 트리(별 없음, 낮은 가지의 종·리본), 오른쪽 줄무늬 차양 안내소, 왼쪽 위로 올라가는 눈길.
  - 밤 광장: 위 그림을 어둡고 푸르게(Python, 크레딧 없음, `tree-night.jpg`). 불 켜진 트리는 그 어둡게 한 판을 참조로 편집 `0f4a3ae2-3b33-4029-96b5-ee11ee207a82` → `tree-lit-higgsfield-original.jpg`(전구·꼭대기 금별·창문 불빛, 2크레딧).
  - **넓은 트리 광장(지금 게임, 2026-12-10, 사용자 계획 OK)**: 제미나이 API(Nano Banana 3, 3:2 2K, 한 장 약 ₩90) 세 장. 낮 `tree-wide-api-original.jpg`(참조 `tree-higgsfield-original.jpg`: 트리 전체·꼭대기 별 없음, 화환 문, 언덕 눈길, 줄무늬 안내소와 안내지, 집 사이 등불 줄; 밑동 약 70–75%, 안내소가 오른쪽 끝에 조금 잘림), 밤 `tree-night-wide-api-original.jpg`(낮 그림을 참조로 같은 구도, 불 꺼짐), 점등 `tree-lit-wide-api-original.jpg`(밤 그림을 참조로 전구·꼭대기 금별·등불·창문 불빛). `scripts/cut-tree-wide.py`가 각각 띠 `tree[-night|-lit]-wide.webp`(2752×1288)와 그대로의 눈밭 `tree[-night|-lit]-wide-floor.jpg`(547줄)로 자름. 예전 `tree*.jpg`·`tree-floor*.jpg`·하늘 `tree-lit-sky.jpg`는 이제 장소에 안 씀(`tree-cover.jpg`는 사건 표지로 계속 씀).
  - 창고 `848bb86b-5992-4051-8fb3-46d7d9ffe795` → `storeroom-higgsfield-original.jpg`: 왼쪽 앞 장식 작업대, 장식 상자 더미, 벽 화환·사다리, 접이식 의자 앞 양팔 저울, 전구 줄 상자·식탁보 바구니, 오른쪽 뒷문과 별 받침이 빈 보관함 선반·선반 아래 반짝이, 포장지 선반. 저울을 지운 판 `9bf23ead-3b69-4f33-9adb-21b58013cf52` → `storeroom-noscale-original.jpg`(2크레딧), 저울 자리만 섞어 `storeroom-noscale.jpg`(저울을 가져간 뒤의 창고).
  - **넓은 창고(지금 게임, 2026-12-10, 사용자 OK)**: 제미나이 API(Nano Banana 3, 3:2 2K, 한 장 약 ₩90) 두 장. `storeroom-wide-api-original.jpg`(참조 `storeroom-higgsfield-original.jpg`: 지붕 들보, 사다리, 화환이 놓인 작업대, 나무 상자 더미, 접이식 의자, 바닥의 양팔 저울, 엉킨 전구 줄 상자, 식탁보 바구니, 뒷문, 선반 위 빈 보관함, 포장지 선반; 양옆 벽 비스듬, 작업대가 앞으로 나옴, 포장지 선반이 오른쪽 끝에 조금 잘림)과 그것에서 저울만 뺀 `storeroom-noscale-wide-api-original.jpg`(바뀐 곳은 저울 자리뿐, 약 0.7%). `scripts/cut-storeroom-wide.py`가 각각 띠 `storeroom[-noscale]-wide.webp`(2752×1288)와 그대로의 바닥 `storeroom[-noscale]-wide-floor.jpg`(547줄, 저울 받침이 띠 아래까지 내려와 바닥도 둘)로 자름. 예전 `storeroom.jpg`·`storeroom-noscale.jpg`·`storeroom-floor.jpg`는 이제 안 씀.
  - 창고 모퉁이 사진 c-track-yard: 처음 그림 `c22d4912-0409-479f-88c7-2a578feca526` → `corner-higgsfield-original.jpg`(4:3 1K, 1.5크레딧, 이제 안 씀: 오른쪽 자국이 창고에서 시작하지 않고 손수레가 없었음). 지금 그림은 이것을 고친 `80cdd3ed-5fde-46bd-b596-c8953243afee` → `corner-cart-higgsfield-original.jpg`(nano_banana_2 편집, 1.5크레딧, 사용자 요청): 문 옆에 트리 장식(공 장식·갈랜드·화환·전구 줄·종)을 가득 실은 데이지의 손수레, 손수레에서 시작해 트리까지 굽는 바퀴 자국, 문에서 나와 나무 기둥 옆을 지나 왼쪽 아래로 가는 썰매 자국, 멀리 트리. 창고 뒷문을 누르면 열리는 확대 화면 `backyard`(창고 뒤 눈밭)의 그림이고, 거기서 찍는 `Marks outside` 증거 사진도 이 그림 전체다.
  - 천막 `6469c9fa-09d8-4963-aa2d-1f21f309fee1` → `tent-higgsfield-original.jpg`: 상자가 다섯이라(자동차와 별 장난감이 한 상자) 전체 편집 `597d611d-…`(실패, 2크레딧) 뒤 작업대 부분만 잘라 편집 `522fa594-eb33-4aac-b385-13b75464b6e0`(4:3 1K, 1.5크레딧)으로 여섯 상자(자동차 상자·별 장난감 상자 따로)를 만들어 붙임 → `tent-fixed-original.jpg`. 진행된 천막은 빨간 리본 상자를 오려(`tent-wrapped.png`) 자동차 상자 위에 덮고 클립보드 체크를 넷으로(`ART.tent`, `xmasList()`).
  - **넓은 선물 텐트(지금 게임, 2026-12-10, 사용자 "많이 달라지긴 했는데... 일단 넣어봐")**: 제미나이 API(Nano Banana 3, 3:2 2K, 약 ₩90) `tent-wide-api-original.jpg`(참조 `tent-higgsfield-original.jpg`: 줄무늬 천막과 꼬마전구 줄, 왼쪽 열린 옆면 밖 눈밭의 썰매, 포장지 두루마리와 바닥의 긴 리본, 가운데 긴 탁자 위 빨간 리본 상자·초록 리본 상자·닫힌 상자·장난감 자동차 상자·금별 상자·빈 클립보드와 연필, 난로, 오른쪽 눈송이 탁자와 접힌 쪽지). `scripts/cut-tent-wide.py`가 띠 `tent-wide.webp`(2752×1288)와 바닥 `tent-wide-floor.jpg`(547줄)로 자름. 테스의 목록 종이는 그 클립보드에 얹음. 테스의 탁자가 바뀐 뒤(table-seen)는 같은 그림에서 자동차 상자만 포장된 상자로 바꾼 `tent-wrapped-wide-api-original.jpg`(제미나이 API 약 ₩90, 사용자 OK 2026-12-10, 바뀐 픽셀 0.27%)를 같은 스크립트가 `tent-wrapped-wide.webp`·`-floor.jpg`로 자름. 예전 `tent.jpg`·`tent-floor.jpg`·`tent-wrapped.webp`는 이제 안 씀.
  - 썰매 `25c189bc-3204-4b7e-ac01-6832755e132a` → `sleigh-higgsfield-original.jpg`: 똑같은 빨간 상자 다섯(가운데가 조금 낮음), 옆의 빈 상자·선물 자루, 왼쪽 나무 기둥과 썰매 밑으로 드는 자국, 뒤 오른쪽 천막. (지금은 쓰지 않음: 아래 천막 옆 썰매로 바꿈.)
  - **넓은 배달 썰매(지금 게임, 2026-12-10, 사용자 "이 그림으로 정해")**: 제미나이 API(Nano Banana 3, 3:2 2K, 약 ₩90) `sleigh-wide-api-original.jpg`(참조 `sleigh.jpg`: 왼쪽 멀리 창고와 썰매 자국, 말뚝·빈 상자·큰 자루, 빨간 썰매와 금색 리본 상자 다섯, 오른쪽 텐트 안 테스의 탁자; 텐트와 창고가 양끝에서 조금 잘림). `scripts/cut-sleigh-wide.py`가 띠 `sleigh-wide.webp`(2752×1288)와 눈 바닥 `sleigh-wide-floor.jpg`(547줄)로 자름. 상자를 열면 열린 상자 그림(`box-star`·`box-empty`·`box-mittens.webp`)을 그 자리에 얹고, 그 앞에 서 있던 상자·썰매 옆판·오른쪽 곡선은 같은 그림을 다각형으로 잘라(SVG clip) 다시 위에 그림(`XMAS_SLEIGH`). 예전 `sleigh.jpg`·`sleigh-floor.jpg`·`box-gap-*`·`box-cut-*`·`sleigh-front.webp`는 이제 안 씀.
  - 천막 옆 썰매 `d2a69ace-01b9-4c8d-af3c-f353423d4c89` → `sleigh-side-higgsfield-original.jpg`(3:4, 896×1200, 1.5크레딧, 위 썰매 원본과 창고 모퉁이 사진을 참고로): 같은 썰매·상자·자루·기둥 자리, 오른쪽 천막의 열린 옆면과 작업대, 뒤쪽 마을 대신 나무, 왼쪽 멀리 창고와 그 문에서 기둥 옆을 지나 썰매 밑으로 드는 자국(사용자 요청: 천막 앞은 너무 눈에 띔, 창고에서 이어지는 자국). `scripts/cut-sleigh-side.py`가 위 1028을 장소 그림(이 장소만 더 김), 아래를 바닥으로 자르고 자국을 연하게 함(사용자: 너무 진함). 앞서 자국만 고친 Higgsfield 수정(1.5크레딧)은 자국이 더 흐려져 쓰지 않음.
  - 물건 시트 `7ff573b5-8062-4c09-a671-9e9f1afa154d` → `items-sheet-original.jpg`(16:9 2K, 2크레딧, 참조 바이올린 물건 시트·썰매), 배경 제거 `f80127de-…`: 별 장난감 뒷면 `toy-star-back.png`, 상자 속 금별 `box-star.png`, 금별 뒷면 잎사귀 `star-back.png`, 털장갑 상자 `box-mittens.png`, 닫힌 상자 `box-closed.png`, 저울 `scale.png`(배경 제거 그대로는 `scale-sticker-original.png`: 흰 스티커 테두리가 남아 `scripts/clean-christmas-scale.py`로 지움).
  - 저울 화면 배경 무늬 `1d707443-619e-4378-99ed-42ffbb3b5894`(gpt_image_2_6, 1:1, 약 0.25크레딧; 짙은 소나무색 바탕, 크림색 눈송이·별, 연두 호랑가시잎, 빨강·금색 없음) → `weigh-pattern-higgsfield-original.png`, `scripts/make-weigh-pattern.py`로 이음새 없는 `weigh-pattern.jpg`(640×640).
  - 열린 상자 뒤 썰매·빈 상자(Claude, 2026-11-16, gpt_image_2_6, 약 0.5크레딧): 썰매 그림 일부 (416, 388)-(992, 772)에서 앞 가운데 상자를 지운 편집 job `ea67f0e4-2a2c-4df8-9ec6-b930d8718f84` → `sleigh-nobox-higgsfield-original.png`, 상자 자리만 가장자리를 흐려 붙인 `sleigh-nobox.jpg`(상자가 열리면 배경). `box-star-higgsfield-original.png`에서 별을 지운 편집 job `00958f63-ddc4-4340-a1df-1a0044850798` → `box-empty-higgsfield-original.png`, 회색 바탕을 잘라 `box-star.png`와 같은 크기의 `box-empty.png`(별을 꺼낸 뒤). 둘 다 `scripts/fix-sleigh-open-box.py`.
  - 썰매 상자를 하나씩 그림(Claude, 2026-11-16, gpt_image_2_6 4장 약 1크레딧): 썰매 그림 일부 (380, 320)-(1100, 800)에서 상자 다섯을 모두 지운 편집 job `77d5e28f-9403-4b10-9fbe-6ea3690c3523` → `sleigh-empty-higgsfield-original.png`, 붙인 `sleigh-empty.jpg`(썰매 배경)와 그 위에 얹는 앞판 `sleigh-rail.png`. 같은 상자의 닫힌 모습 job `e9fb63cc-e376-4546-b20e-a4425f1d157d` → `box-shut-higgsfield-original.png` → `box-closed.png`(썰매·저울), 장갑이 든 모습 job `fdbc02bb-bed5-4c2f-b121-ac9e65526bb9` → `box-mittens-open-higgsfield-original.png` → `box-mittens.png`(예전 초록 리본 그림을 바꿈). 처음 해 본 좁은 빈 썰매 job `a48109fd-…`는 오른쪽 상자 끝이 잘려 쓰지 않음. `scripts/make-sleigh-boxes.py`. 게임은 원래 `sleigh.jpg`를 그대로 쓰고, 여는 상자 자리만 `scripts/make-sleigh-box-slots.py`가 자른 조각으로 바꿈: 빈 썰매 조각 `box-gap-0…4.png`, 앞에 선 상자 `box-cut-1…3.png`, 왼쪽 벽·앞판 `sleigh-front.png`. 쓰지 않는 그림: `sleigh-nobox.jpg`(셋째만 지운 썰매), `sleigh-rail.png`(빈 썰매 위에 새 상자를 그리던 때의 앞판; 사용자: 부자연스러움).
  - 소지품 금별(정면) `f72a6bd0-…` → `star-front-higgsfield-original.png`(gpt_image_2_6, 상자 속 금별을 참고로 별만), 마젠타를 빼 `star-front.png`(700×662): 소지품 칸·가방 그림.
  - 테스의 선물 목록 클립보드(정면) `5e46d6df-ed0c-4aec-a227-58c82aef1a73` → `gift-list-higgsfield-original.png`(gpt_image_2_6, 3:4, 0.25크레딧, 천막 그림의 클립보드를 참고로 빈 종이). `scripts/make-christmas-gift-list.py`가 마젠타를 빼고 손글씨 글꼴(Windows Ink Free)로 목록(Gifts for This Delivery · Toy gifts: 6 · 여섯 이름과 체크 칸)을 써 `gift-list-2.png`(체크 둘)·`gift-list-4.png`(체크 넷, 779×1138, 종이 64,172–716,1066)를 만듦.
  - 코코의 인수증: 바닥에 붙였던 빈 종이(`tent-slip-higgsfield-original.png`)를 `scripts/fix-christmas-tent-slip-table.py`가 예전 천막 그림(git e096264)의 바닥으로 덮음.
  - 탁자 위 접힌 종이(2026-11-16): `tent.jpg` 960,384–1376,768 조각에 Higgsfield(gpt_image_2_6, 약 0.25크레딧)가 접힌 종이를 그린 `coco-table-higgsfield-original.png`(1008×896). 조각이 원본과 어긋나 종이만 테두리째 다각형으로 잘라 82%로 줄여 오른쪽 6px·위 16px에 붙임: `scripts/add-christmas-coco-slip-table.py`(종이 없는 `tent.jpg`에서 한 번 돌림).
  - 펼친 인수증(확대 `cocoslip`, 2026-11-16): Higgsfield(gpt_image_2_6, 약 0.25크레딧) 빈 종이 `coco-slip-higgsfield-original.png`(마젠타 배경) → `scripts/make-christmas-coco-slip.py`가 마젠타를 빼고 글씨(Ink Free 연필, 서명은 Segoe Script 파란 잉크: Hand-over Slip · Mittens · wrapped by Coco · Ivy·Toby·Wren·Hugo 체크 · 4 boxes · Taken by: Nico)를 써 `coco-slip.png`.
  - 축제장 지도 `e40f2a1f-38aa-4585-904e-10ac1d0cfdd3` → `map-higgsfield-original.jpg`(9:16 1K, 1.5크레딧) → `map-festival.webp`. 핀: 광장 50,74·창고 26,20·천막 82,20·썰매 58,33.
- 적용: `scripts/cut-christmas-assets.py <받은 파일 폴더>`(Pillow). 장소는 1376×1843으로 줄여 띠 시작(광장 330·창고 380·천막 520·썰매 260)부터 768을 `<id>.jpg`, 그 아래를 `<id>-floor.jpg`(745·695·555·815).

## 화단 사건 옆집 마당 (Claude 제작, 2026-11-23)
- 사용자 제안(용의자들이 다른 배경에서 공놀이): Nano Banana 2.1 3:4 2K, job `97d6b7b4-3f6a-4837-b26b-7da31d48a96a`, 정원 그림 참조 → `flowerbed/yard-higgsfield-original.png`(1792×2400). `scripts/cut-flowerbed-yard.py`: 1376 폭으로 줄여 위 360부터 768을 `yard.webp`, 아래 잔디를 뒤집어 이은 `yard-floor.jpg`(900).


## 1스테이지 공원 16:9 (Claude 제작, 2026-12-04)
- 사용자 요청: 늘이기(outpaint)가 아니라 제미나이 2K로 새로 그린 넓은 공원, 양옆 나무 연을 바깥으로. Nano Banana 2.1 16:9 2K, 2크레딧, job `b5548faf` → `kite/park-v6-wide-higgsfield-original.png`. `scripts/cut-kite-park-v6.py`: 밴드 `park-v6.webp`(2752×1190, 위 150부터), 바닥 `park-v6-floor.jpg`(560, 잔디를 뒤집어 이음).
- 나무 조각 시트 `kite/tree6-higgsfield-original.png`(job `2a982403`), 화단 시트 `kite/bed6-higgsfield-original.png`(job `2806b4b5`), 각 2크레딧. `scripts/cut-kite-v6-pieces.py`가 새 밴드에 맞춰 `tree6-<left|mid|right>-parted|front|front-parted.webp`, `bed6-parted|front|board.webp`, 화단 자리를 바꾼 `park-v6-bed.webp`.
- 쓰지 않는 시도(지울지 승인 대기, 커밋하지 않음): `kite/park-wide-*`(outpaint 판), `kite/tree-outer-*-higgsfield-original.png`, `scripts/cut-kite-park-wide.py`.

## 10년 전의 약속 장소 셋 16:9와 밑동 확대 (Claude 제작, 2026-12-08)
- 사용자 결정: 장소 배경은 1스테이지 공원처럼 넓게(대화 카메라가 그림 밖 흐린 띠로 나가지 않게). 학교 전체를 한 장에 넣은 운동장(job `8c7aa969`, `8f0e3b14`, 각 2크레딧)은 "학교 운동장 같지 않다", "학교 건물·교문이 이상하다"로 쓰지 않고, 장소를 셋으로 나눔("배경을 분리하는건 어때?"). 휴지통에 보냄.
- 사용자 결정: 밑동은 운동장이 아니라 **정문 앞마당**의 게양대 옆 덤불 밑("운동장에 밑동이 있다는 기획 자체를 고쳐줬으면", "앞마당으로 가자"). 동창회 소품(현수막·간식 탁자·삽)은 뺌("동창회 분위기가 날 필요 없음"), 게양대와 덤불은 겹치지 않게.
- Nano Banana 2(서버 표기 nano_banana_flash), 화풍 참조는 1스테이지 공원 job `b5548faf-44a6-4beb-b4ac-f31d9b52840d`:
  - 정문 앞마당 `capsule/gate-v6-higgsfield-original.png`(job `d49ed91e-5df9-4212-9eec-fb082b8bd7f2`, 16:9 2K, gate-v5 편집): 학교 밖에서 교문을 들여다본 구도, 본관(큰 시계)·게시판(빈 지도)·화단·벤치·게양대. 오른쪽도 낮은 벽돌 담과 초록 철책으로 막혀 정문만 열려 있고, 담 안쪽에 덤불이 줄지어 있음(사용자: "담벼락을 다 막고 앞쪽에 풀숲들이"). 이전 판(gate-v2–v5, job `0bdf3d4d`·`87b7a3d0`·`69e3afda`·`b1bff23c`)은 지움.
  - 정문 게시판 포스터 `capsule/gate-board-api-original.jpg`(Gemini API nano-banana-3, 16:9 2K 2720×1530, gate-v6 편집, 2026-12-10): 동창회 포스터(풍선 든 친구들)와 운동회·음악회 포스터, 글자 없음. `scripts/cut-capsule-places.py`가 게시판 안쪽 판(BOARD)만 gate-v6에 덮어 `gate.webp`·`cover.jpg`를 만든다(나머지는 gate-v6 그대로).
  - 게시판 포스터 v2 `capsule/gate-board-v2-api-original.jpg`(Gemini API nano-banana-3, 위 그림 편집, 2026-12-10): 동창회 포스터의 아이들을 동물 친구들로 바꿈(사용자 "동물마을인데 사람들로 되어있는 것 이상함", A안). 지금 게임은 이 그림의 게시판 판을 씀. 정문 시계는 같은 스크립트가 판을 좌우로 뒤집어 4시로 맞춤(새 그림 없음).
  - 운동장 `capsule/field-v3-higgsfield-original.png`(job `12805995-6393-4e12-8ace-3c6074af85b2`, 16:9 2K): 흙 운동장, 골대, 그늘막(게양대·덤불 없음). 이전 판(field·field-stump·field-v2, job `c687036e`·`c1ac0e0c`·`6050e8fd`)은 지움.
  - 체육관 옆 `capsule/gym-higgsfield-original.png`(job `b9d81241-6cb9-4080-8978-09f38ac8500d`, 16:9 2K): 둥근 지붕 체육관, 자전거 거치대, 작은 나무.
  - 밑동 확대 `capsule/stump-yard-higgsfield-original.png`(job `719f07dd-91c1-4004-86b2-a99d59118f04`, 4:3 1200×896): 마당 안에서 담 쪽(길 쪽)을 본 모습, 낮은 담과 철책, 덤불 줄, 그 앞 밑동, 왼쪽에 게양대 받침(사용자: 학교가 보이는 쪽이 아니라 "반대방향으로 보는 이미지"). 참조 gate-v6·첫 밑동·덤불 시트. 첫 밑동(stump-look, job `e20a4fd5`)과 그 조각은 지움.
  - 덤불 `capsule/bushes-higgsfield-original.png`(job `afd3a17b-ba3b-4141-bb14-2ceaad2f79ab`, 1:1 1024): 자홍 바탕에 덤불 네 무더기(2×2).
  - 학교 지도 v6(지금 쓰는 것, Claude 제작 2026-12-09, nano_banana_2 4:3 2K 2크레딧씩): 바탕 `capsule/schoolmap-v6-higgsfield-original.png`(job `6d30d8b0`, 사용자 스케치 배치: 왼쪽 위 축구장, 오른쪽 위 낮은 담 뒤 둥근 지붕 체육관, 가운데 긴 본관과 시계, 앞 담 가운데 정문, 잔디는 앞 담 안쪽 띠만; 높은 곳에서 건물 앞면이 조금 보이게, 글씨·물건 없음) → `schoolmap.webp`(1752×1308). 물건 `capsule/schoolmap-v6-objects-top-higgsfield-original.png`(job `75d79747`, 위에서 본 물건 시트: 생울타리 넷·화단·벤치·게양대·게시판·골대·그늘막·자전거 거치대·나무) → `mapobj/<이름>.webp`(종이색과의 거리로 투명, 덩어리마다 잘라 칸으로 이름 붙임; 그늘막은 자르지 않음). 소지품 그림 `schoolmap-item.webp`(바탕+물건 600×448). 놓는 자리는 `index.html`의 `CAP_SPOTS`·`CAP_DECOR`. 쓰지 않은 시도(v4, v5 바탕·물건, v6 앞모습 물건)와 예전 지도 v1·v3의 원본은 지움.
  - (지움, 사용자 승인 2026-12-10, v2로 바뀜) 열린 타임캡슐 `capsule/capsule-open-higgsfield-original.png`(job `9ed2aa82`, 4:3 1200×896): 담 쪽 마당, 밑동, 파낸 구멍, 열린 양철통·편지·곰 인형·큰 나무 밑 반 사진(560–960). 확대 화면 높이 768, 양철통이 가운데(x 37). 덤불 줄은 그려지지 않음.
  - 열린 타임캡슐 v2(지금 쓰는 것, Claude 제작 2026-12-10, nano_banana_2_1 2K, job `6a82bfb1`, 2400×1792) `capsule/capsule-open-v2-higgsfield-original.png`: 캡슐 모양 통, 어린 넷이 있는 반 사진, 밑동·덤불 → `capsule-open.webp`(1200×896)·복습 카드 사진 `review-photo.webp`(밑동·캡슐·사진만 잘라 740×460, 덧칠 없음).
  - 엔딩 밑동 마당 v2(지금 쓰는 것, Claude 제작 2026-12-10, nano_banana_3 16:9 2K 0.75크레딧, job `05d73a4c`, 예전 엔딩 job `21864eeb`를 참고) `capsule/yard-end-v2-higgsfield-original.png`(2720×1530): 1스테이지 방식(하늘 조금, 담·덤불·게양대·밑동·구덩이는 위쪽, 아래 절반은 고른 흙) → 폭 2752로 키워 그림 전체를 `stumpyard.webp`(2752×1548), 맨 아래 560줄을 한 번 뒤집어 `stumpyard-floor.jpg`. 예전 `yard-end-higgsfield-original.png`(job `21864eeb`)는 안 씀.
- `scripts/cut-capsule-places.py`: 띠 `gate|field|gym.webp`(2752×1444, 위 0부터; 정문 기둥이 1443에서 끝남), 바닥 `<id>-floor.jpg`(560, 아래 92줄을 뒤집어 이음), 사건 목록 표지 `cover.jpg`(688×384, 정문 그림 280,30–2480,1259), `schoolmap.webp`·`capsule-open.webp`(그림 그대로).
- `scripts/cut-capsule-map-objects.py`: 위 물건 시트를 `mapobj/`로 자르고, `--game`이 `schoolmap.webp`·`schoolmap-item.webp`를 씀, `--preview PATH`가 배치 미리보기.
- `scripts/cut-capsule-stump.py`: `stump-yard.webp`(그림 그대로, 확대 화면에서 높이 768·x 174), `bush-1..4.webp`(자홍을 투명으로, 무더기마다 잘라 냄). 확대 화면 좌표는 `index.html`의 `CAP_BUSHES`.
- `scripts/widen-capsule-stump.py`: `stump-yard-wide.webp`·`capsule-open-wide.webp`(2080×896, 게임이 쓰는 것). 위 두 4:3 그림의 양옆 440px을 엔딩 마당 `stumpyard.webp`에서 가져와 기둥에 맞춰 이음(넓은 창의 빈 옆, 새 그림 없음).

- `world/map-school-v2-higgsfield-original.png`: Claude 제작(2026-12-10), Higgsfield nano_banana_3 3:4 2K, job `43de65ef-476f-4d10-a713-4dc743fb06bd`. 참조: 지금 지도 표시 `map-school.webp`(스티커 모양)와 타임캡슐 정문 `capsule/gate-v6-higgsfield-original.png`(건물 모양). 크림색 벽·벽돌 모서리 3층 학교, 가운데 시계탑, 유리문·계단, 빨간 깃발, 분홍 배경. 분홍을 지우고 420×387로 줄여 `world/map-school.webp`(발렌타인 지도 Classroom, w 40)로 씀.

- `kite/toby-fly-gemini-original.jpg`: Claude 제작(2026-12-11), 제미나이 API Nano Banana 3 3:2 2K, 약 ₩90. 공원에서 연을 날리며 웃는 토비(참조 `toby-happy`·공원). → `kite/toby-fly-cover.webp`(800, 1.42 가운데 자름, 해결한 사건 목록 사진)·`kite/toby-fly.webp`(1200×800, 복습 첫 사진). `kite/toby-sad-cover.webp`(800×563): 공원 `park-v6.webp` 위에 우는 토비 `toby-sad.png`를 합성(해결 전 목록 사진). 모두 `scripts/make-kite-cover.py`.
- `lostchild/bookstore-gemini-original.jpg`: Claude 제작(2026-12-11), 제미나이 API Nano Banana 3 3:2 2K(2496×1664), 약 ₩90, 참조 발렌타인 가게 넓은 그림. 눈 오는 날 시내 서점(왼쪽 책장·그림책 탁자, 가운데 둥근 창, 오른쪽 종 달린 문·계산대), 벽 밑동 약 64%. 사용자 OK(2026-12-11), 아직 자르지 않음.
- `lostchild/cafe-gemini-original.jpg`: Claude 제작(2026-12-11), 제미나이 API Nano Banana 3 3:2 2K(2496×1664), 약 ₩90, 참조 서점 그림. 눈 오는 날 시내 카페(왼쪽 나무 계산대·구리 주전자·쿠키 덮개, 가운데 네모 창, 오른쪽 종 달린 문·둥근 탁자), 세이지 녹색 벽판, 벽 밑동 약 66%, 가구 다리 끝 약 73%. 문·오른쪽 등·바닥 널은 서점과 거의 같음. 사용자가 꽃집으로 넘어가 확정으로 봄(2026-12-11), 아직 자르지 않음.
- `lostchild/flowershop-gemini-original.jpg`: Claude 제작(2026-12-11), 제미나이 API Nano Banana 3 3:2 2K(2496×1664), 약 ₩90, 참조 카페 그림. 눈 오는 날 꽃집(왼쪽 크림색 문·종, 큰 돌출창, 가운데 오른쪽 포피가 뒤에서 나올 큰 꽃바구니, 오른쪽 작업대·꽃 선반), 회청색 벽판, 타일 바닥, 벽 밑동 약 69%, 작업대 앞다리 끝 약 87%(x 81–83%). 사용자가 은행으로 넘어가 확정으로 봄(2026-12-11), 아직 자르지 않음.
- `lostchild/bank-gemini-original.jpg`(줄 선 손님 여섯이 있던 옛 은행 원본, 2026-12-11)는 손님 없는 판으로 바꾼 뒤 휴지통으로 보냄(사용자 승인 2026-12-14).
- `lostchild/bank-empty-gemini-original.jpg`: Claude 제작(2026-12-14, 사용자 요청 "줄서 있는 손님들 없게 수정", 구글 API 2K 한 장), 제미나이 API Nano Banana 3 3:2 2K(2496×1664), 약 ₩90, 참조 `bank-gemini-original.jpg`. 같은 은행에서 줄 선 손님 여섯을 지운 그림(창구·시계·금고·유리문·화분·줄 기둥은 그대로). 지금 `bank.webp`·`bank-floor.jpg`는 이 그림에서 자름(`scripts/cut-lostchild.py`). 프롬프트 `design/lostchild-bank-empty-prompt.txt`. 예전 원본 `bank-gemini-original.jpg`는 쓰지 않음.
- `lostchild/toyshop-gemini-original.jpg`: Claude 제작(2026-12-11), 제미나이 API Nano Banana 3 3:2 2K(2496×1664), 약 ₩90, 참조 우산 사건 `toynest-higgsfield-original.jpg`(같은 가게)·꽃집 그림(화풍). 토이 네스트의 넓은 겨울판: 장난감 선반 둘, 눈 내리는 둥근 창, 빈 나무 간판, 곰 인형 계산대, 오른쪽 유리문. 테스가 설 빈 곳 x 약 40–62%. 벽 끝 약 68%. 블록에 A·B·C 글자가 남음(우산 사건 그림과 같음). 사용자 확정(2026-12-11), 아직 자르지 않음.
- `lostchild/postoffice-gemini-original.jpg`: Claude 제작(2026-12-11), 제미나이 API Nano Banana 3 3:2 2K(2496×1664), 약 ₩90, 참조 꽃집 그림(화풍). 눈 오는 날 우체국: 왼쪽 유리문·우편 가방, 편지 칸, 작은 창·봉투 간판, 저울·도장이 놓인 계산대, 소포 선반, 파란 우체통. 핍이 설 빈 곳 x 약 22–52%. 벽 끝 약 69%, 계산대 다리 약 80%. 소포·봉투에 아주 작은 글자 같은 자국(읽을 수 없음). 사용자 확정(2026-12-11), 아직 자르지 않음.
- `lostchild/townmap-base-gemini-original.jpg`: Claude 제작(2026-12-11), 제미나이 API Nano Banana 3 4:3 2K(2336×1752), 약 ₩90, 참조 스크립트로 그린 길 밑그림·학교 지도(화풍). 포피 사건 탑뷰 시내 지도 바탕: 눈 덮인 자갈길(아래 Main St, 가운데 W Ave, 위 North St)과 인도, 빈 가게 자리 여섯. 가게 자리(가로%·세로%, 왼쪽 위 → 오른쪽 아래): 서점 8–24·50–69, 장난감 가게 25.5–40·42–61, 카페 55–69·46–65, 우체국 72–88·37–55, 꽃집 70–86·2–18.5, 은행 85–99·68–91. 건물은 따로 그려 위에 올린다. 쓰지 않음(사용자 의견으로 지도를 다시 정함, 설계서 4절).
- `lostchild/townmap-buildings-gemini-original.jpg`: 첫 건물 시트(쓰지 않음, 2026-12-11). 지붕만 보이는 완전한 탑뷰라 사용자가 학교 지도처럼 앞면이 보이게 다시 요청함.
- `lostchild/townmap-buildings-v2-gemini-original.jpg`: Claude 제작(2026-12-11), 제미나이 API Nano Banana 3 4:3 2K(2336×1752), 약 ₩90, 참조 배치 밑그림·학교 지도(보는 각도)·첫 건물 시트(색과 그림). 순수 초록 배경 위 가게 여섯(BOOKS·TOYS·CAFE / POST OFFICE·FLOWERS·BANK): 위는 지붕, 아래는 간판과 창문이 있는 앞벽. 입구 차양은 길 쪽(서점·꽃집 앞, 장난감 가게 오른쪽, 카페·은행 왼쪽, 우체국 뒤). `scripts/cut-town-map.py --preview PATH`가 잘라서 바탕에 올린 미리보기, `--game`이 `lostchild/townmap.webp`·`lostchild/mapobj/*.webp`를 만든다(아직 실행 안 함). 쓰지 않음(사용자 의견으로 지도를 다시 정함, 설계서 4절).
- `lostchild/townmap-v3`…`v6-gemini-original.jpg`: Claude 제작(2026-12-11), 제미나이 API Nano Banana 3 4:3 2K(2336×1752), 각 약 ₩90. 위에서 본 손그림 마을 지도 시도(v3 앞면이 모두 아래, v4 눈 덮인 흙길, v5 바퀴 자국 없앰, v6 우체국 시계를 탑 지붕·빨간 우체통으로). 쓰지 않음.
- `lostchild/townmap-v7-gemini-original.jpg`: Claude 제작(2026-12-11), v6를 참조로 고침(프롬프트 `design/lost-child-townmap-fix-signs-prompt.txt`, 약 ₩90): 간판 열 개를 길에서 각 건물 지붕 위로. 예전 게임 지도였으나 내비게이션식 지도로 바뀌며 `townmap.webp`는 지움(원본만 남김).
- `lostchild/townmap-top-gemini-original.jpg`: Claude 제작(2026-12-14), 제미나이 API Nano Banana 3 4K(4544×3634), 약 ₩202, 프롬프트 `design/lost-child-townmap-top-prompt.txt`, 참조 `design/lost-child-townmap-top-reference.png`(길 배치 밑그림). 위에서 똑바로 내려다본 마을(지도가 돌아도 건물이 눕지 않게). 3000×2400으로 줄여 `lostchild/townmap-top.webp`(게임의 지도 걷기, 마을 좌표 -700…2300 × -600…1800, 사용자 승인).
- `lostchild/townmap-top-swap-gemini-original.jpg`: Claude 제작(2026-12-15), Higgsfield Nano Banana 3 2K(2272×1817), 0.75크레딧, job `53eb498e-c399-48ed-a0ab-e248214365a9`. 위 원본을 참조로 카페와 은행 건물만 맞바꿈(사용자 결정: 베티의 길에 건너는 모퉁이를 두어 go straight를 씀). 바뀐 곳은 두 건물뿐(그림의 0.6%). 3000×2400으로 늘려 지금의 `lostchild/townmap-top.webp`. 위 4K 원본은 예전 배치의 원본으로 남김.
- `lostchild/street/enter-icon-gemini-original.jpg`: Claude 제작(2026-12-14), 제미나이 API Nano Banana 3 2K, 약 ₩90, 프롬프트 `design/walk-enter-icon-prompt.txt`. 손그림 문 아이콘 시트에서 `scripts/cut-enter-icon.py`로 `street/enter-icon-orange.webp`(들어가기 버튼, 화살표 판 위, 사용자 선택).
- `lostchild/street/arrow-plate.webp`·`arrow-chevron.webp`: 손그림 길 화살표(판·꺾쇠, 프롬프트 `design/lost-child-arrows-prompt.txt`). 지도에서는 판을 동그랗게 늘려 씀. `street/front-*.webp`는 꺼진 거리뷰용.

## 사건 목록 사진 — 해결 뒤 그림 (2026-12-12–13)

모두 Claude 제작, 제미나이 API Nano Banana 3 3:2 2K(장당 약 ₩90), 사용자 확인 뒤 넣음. 참조는 그 사건의 인물 서 있는 그림(흰 바탕)과 장소 그림. 카드(800×563, 1.42)와 복습 사진(1200×800)은 사건마다 `scripts/make-<사건>-cover(s).py`가 원본에서 자름.

| 원본 | 장면 | 프롬프트 | 카드 · 복습 |
|---|---|---|---|
| `umbrella/ruby-umbrella-gemini-original.jpg` | 비 오는 날 우산을 펴며 기뻐하는 루비 | `design/ruby-umbrella-prompt.txt` | `ruby-umbrella-cover.webp` · `ruby-umbrella.webp` |
| `flowerbed/replant-gemini-original.jpg` | 올리와 거스가 화단 파인 자리에 튤립 모종을 심음 | `design/flowerbed-replant-prompt.txt` | `replant-cover.webp` · `replant.webp` |
| `valentine/handout-gemini-original.jpg` | 페니 선생님이 선물 상자를 건네고 아이들은 손만 | `design/valentine-handout-prompt.txt` | `handout-cover.webp` · `handout.webp` |
| `recipe/lemon-cake-gemini-original.jpg` | 수지가 레몬 케이크를 들고 웃음 | `design/recipe-lemon-cake-prompt.txt` | `lemon-cake-cover.webp` · `lemon-cake.webp` |
| `lostchild/worried-gemini-original.jpg` | 서점 문 앞에서 우는 페블 아주머니(해결 전 카드, 얼굴 쪽으로 자름) | `design/lostchild-worried-prompt.txt` | `worried-cover.webp` |
| `lostchild/homeward-gemini-original.jpg` | 엄마와 포피가 손잡고 집으로 | `design/lostchild-homeward-prompt.txt` | `homeward-cover.webp` · `homeward.webp` |
| `picnic-storyboard/rosie-lunch-gemini-original.jpg` | 돌아온 가방으로 점심을 먹는 로지 | `design/picnic-rosie-lunch-prompt.txt` | `rosie-lunch-cover.webp` · `rosie-lunch.webp` |
| `twins/evan-jail-gemini-original.jpg` | 철창 안의 에반 | `design/twins-evan-jail-prompt.txt` | `evan-jail-cover.webp` · `evan-jail.webp` |
| `violin/tara-stage-gemini-original.jpg` | 무대에서 바이올린을 켜는 타라 | `design/violin-tara-stage-prompt.txt` | `tara-stage-cover.webp` · `tara-stage.webp` |
| `violin/tara-photo-v3-gemini-original.jpg` | 타라가 보여 주는 의자 위 바이올린 케이스 사진을 앱 그림체로 다시 그림(게임 안 사진도 이것) | `design/violin-tara-photo-prompt.txt` | `tara-photo.jpg`(`scripts/cut-violin-places.py`), 해결 전 카드 `cover-photo.webp` |
| `fiona-jail-gemini-original.jpg` | 철창 안에서 고개 숙인 피오나 | `design/library-fiona-jail-prompt.txt` | `fiona-jail-cover.webp`(복습은 피오나 인물 사진 그대로) |
| `capsule/reunion-gemini-original.jpg` | 페니 선생님·맥스·룰루·보가 밑동 위 열린 타임캡슐과 옛 반 사진을 보며 웃음 | `design/capsule-reunion-prompt.txt` | `reunion-cover.webp`(복습은 `review-photo.webp` 그대로) |

새로 그리지 않고 잘라 쓴 카드: `flowerbed/garden-cover.webp`, `valentine/cover.webp`, `recipe/cover.webp`, `picnic-storyboard/picnic-cover.webp`(소풍 서류 장면), `twins/cover-van.webp`(찌그러진 밴), `library-cover-clock.webp`(괘종시계 쪽), `christmas/tree-lit-cover.webp`·`tree-lit-photo.webp`(밤 광장 `tree-lit-wide-api-original.jpg`).
