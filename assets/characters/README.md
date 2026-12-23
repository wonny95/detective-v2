# 캐릭터 일러스트

## 적용 중: 사용자 제공 Sgt. Badger

- 출처: https://higgsfield.ai/s/VhySEcEzf5k (사용자 제작, Higgsfield / Nano Banana)
- 원본: `sgt-badger-higgsfield-original.png` (1376×768)
- 적용본: `sgt-badger-higgsfield.png` (1060×1484, 투명 배경)
- 내장 `image_gen` 도구로 배경을 제거했다. 전신과 작은 얼굴 아이콘에 사용한다.
- 최종 편집 프롬프트:

BACKGROUND REMOVAL ONLY. Return this exact existing badger policeman as a clean transparent alpha cutout. Keep the exact original pixels/appearance of the character as faithfully as possible, same drawing, pose, uniform, face, all proportions. Remove the cream paper background, ALL surrounding decorative stars dots and floor shadow. Absolutely no glow, no halo, no vignette, no gray or cream haze behind the subject. All pixels outside the character silhouette must be alpha=0, including between the legs. A tiny original paper rim touching the character is okay but there must not be any diffused light around it. Center the entire head-to-feet character on a portrait transparent canvas with small margin. Do not redesign, do not add lighting or effects. Plain isolated sprite ready for compositing over a dark library background.

## 적용 중: 두더지·여우·너구리·토끼 (Claude 제작, 2026-10-15)

- 도구: Higgsfield Nano Banana 2.1, 16:9, 1K, 사고 수준 높음. 참조 이미지로 `sgt-badger-higgsfield-original.png`를 넣어 화풍·비율을 맞췄다.
- 배경 제거: Higgsfield `remove_background`. 그다음 알파 경계로 자르고 3% 여백을 남겼다.
- 원본(크림 배경, 1376×768): `<id>-higgsfield-original.png`

| id | 적용본 | 크기 | 얼굴 아이콘 viewBox |
|---|---|---|---|
| mole | `mole-higgsfield.png` | 454×665 | `65 25 340 340` |
| fiona | `fiona-higgsfield.png` | 493×677 | `40 25 340 340` |
| ray | `ray-higgsfield.png` | 569×675 | `55 25 340 340` |
| rosie | `rosie-higgsfield.png` | 361×724 | `28 150 300 300` |

### 공통 프롬프트

Draw a NEW character in exactly the same art style, proportions, size and framing as the reference badger: same storybook crayon and colored-pencil texture, same soft dark outline, same thin white sticker-like rim around the character, same big round head and short chunky body, same tiny dot eyes and round red blush cheeks, standing straight and facing the viewer, arms relaxed at the sides, full body from head to feet centered on a plain flat cream paper background, the same height on the canvas as the reference. Character: {아래 설명}

### 인물별 설명

- mole: Mrs. Mole, a kind old mole librarian woman with grey-brown velvety fur, round glasses, a big pink nose, a lavender button cardigan, a green skirt and small brown shoes, a gentle worried smile. No stars, dots or decorations around her, no floor shadow, no text, exactly one character.
- fiona: Fiona Fox, a young orange fox woman baker with a white apron that has a small peach heart pocket, a peach blouse, a fluffy orange tail with a cream tip visible beside her, a slightly prim polite smile. No stars, dots or decorations around her, no floor shadow, no text, exactly one character.
- ray: Ray Raccoon, a young grey raccoon musician man with a dark mask around the eyes, a light blue shirt, a coral striped scarf, blue jeans and red sneakers, a striped ringed tail visible beside him, a slightly nervous smile. No guitar, no stars, dots or decorations around him, no floor shadow, no text, exactly one character.
- rosie: Rosie Rabbit, a shy young white rabbit girl stargazer with long ears with pink insides, round glasses, a honey yellow shirt, lavender overalls with a small yellow star patch, and a round fluffy tail, a shy worried look. No telescope, no stars, dots or decorations around her, no floor shadow, no text, exactly one character.

## 흰 스티커 테두리 제거 (2026-10-16)

- 두더지·여우·너구리·토끼 원본에는 캐릭터를 두른 흰 스티커 테두리가 함께 그려져 있었고, 배경 제거 후에도 남아 있었다.
- Claude가 투명 바깥에서부터 밝고 채도 낮은 픽셀만 깎아(갈색 잉크 외곽선에서 멈춤) 테두리를 지우고 다시 잘랐다.
- 새 크기: mole 408×620, fiona 439×621, ray 509×628, rosie 316×661. `SPRITES`의 얼굴 viewBox·`anchor`·`mouth` 좌표를 잘라 낸 만큼 옮겼다.

## 적용 중: 오리 아저씨 (Claude 제작, 2026-10-16)

- 카페 참고인 NPC. Higgsfield Nano Banana 2.1, 16:9, 1K, thinking high. 참조: `ray-higgsfield-original.png`(화풍·비율), 이전 카페 배경(오리 생김새·초록 앞치마). job `6f92a3f3-dcaa-471e-b35e-edfa9f3af87b`.
- 배경 제거: Higgsfield `remove_background`(job `b64889c1-…`). 알파 경계로 자르고 3% 여백. 스티커 테두리 없음.
- 원본 `duck-higgsfield-original.png`(1376×768), 적용본 `duck-higgsfield.png`(447×694). `SPRITES.duck`: face `52 0 340 340`, anchor .5, mouth `{x:218,y:224,w:46,h:16}`(부리 가운데 선).
- 프롬프트: 위 공통 프롬프트의 기준 캐릭터를 raccoon으로 바꾸고 "Mr. Duck, a cheerful plump middle-aged white duck cafe owner with an orange bill and orange webbed feet, wearing the same green apron as the duck in the second reference image over a cream shirt, a friendly proud smile … no white sticker outline".

## 적용 중: 피오나 표정 2종 (Claude 제작, 2026-10-16)

- 엔딩 대질·자백용. Nano Banana 2.1, 16:9, 1K, thinking high, 참조 `fiona-higgsfield-original.png`. 배경 제거 후 알파 경계 + 3% 여백.
- `fiona-nervous.png`(477×641, job `9789584a-…`): 눈을 옆으로 피하고 땀방울, 두 손을 모은 당황한 표정. mouth `{x:200,y:230,w:52,h:22}`, anchor .42.
- `fiona-sad.png`(569×624, job `390cc566-…`): 귀가 처지고 앞치마를 쥔 고개 숙인 표정. mouth `{x:236,y:215,w:36,h:16}`, anchor .415.
- 기본 그림과 같은 화면 배율이라고 보고 `height`를 스프라이트 높이 비(641/621, 624/621)로 둔다.

## 플레이어 탐정 다람쥐 (Claude 제작, 2026-10-22, 적용 중)

- 사용자 요청: 플레이어인 탐정의 비주얼을 다람쥐로. 후보 3장 중 **A안**(사용자 선택, 털은 주황색 그대로).
- 적용본 `detective-higgsfield.png`(627×700, 투명): Higgsfield `remove_background`(job `93e2ad30-681e-4015-af3a-7d1be40dd9e6`) 후 알파 경계로 자르고 3% 여백. 원본 `detective-higgsfield-original.png`(= 후보 A).
- 도구: Higgsfield Nano Banana 2.1, 16:9, 1K, thinking high, 참조 오리 아저씨 원본(job `6f92a3f3-dcaa-471e-b35e-edfa9f3af87b`). 장당 1.5크레딧.
- 공통 프롬프트: 위 공통 프롬프트(기준 캐릭터 duck) + "Pioo, a clever young red squirrel detective, the hero of the game. Warm russet-orange fur with a cream belly and muzzle, small ear tufts, a big fluffy curled russet tail … no white sticker outline".

- 후보 B(겨자색 헌팅캡, job `5dd13d0d-…`)·C(올리브색 야전 코트, job `23f91937-…`)는 고르지 않아 파일을 지웠다. A는 원본과 같다.

## 탐정 포즈 4종 (Claude 제작, 2026-10-23, 적용 중)

- 사용자 요청: 홈에서 탐정을 누를 때마다 포즈가 바뀌게. Higgsfield Nano Banana 2.1, 3:4, 1K, thinking high, 참조 `detective-higgsfield-original.png`(job `a66500b9-…`). 장당 1.5크레딧(모두 6크레딧).
- 배경 제거 Higgsfield `remove_background` 후 알파 경계 + 3% 여백으로 자르고 높이 700px로 맞췄다(기본 그림과 같은 키). 원본은 `detective-<포즈>-original.png`(896×1200).
- 프롬프트: "Redraw this exact same squirrel detective character from the reference image in a NEW POSE. Keep everything else identical: same face, … the same small closed w-shaped smile (mouth closed, clearly visible), … POSE: {아래} … plain flat cream paper background. No floor shadow, no text, no stars, dots or decorations, no white sticker outline, exactly one character."

| 파일 | 크기 | job | 포즈 |
|---|---|---|---|
| `detective-thinking.png` | 611×700 | `58376661-244d-43a4-8825-5e512a43536a` | 턱에 손, 위를 보며 생각 |
| `detective-point.png` | 614×700 | `7c0fdd81-efd4-4eae-9f93-ee0eaf546d33` | 앞을 손가락으로 가리킴 |
| `detective-lens.png` | 606×700 | `62fa87c7-51d3-4243-a57a-205966ca601a` | 돋보기를 얼굴 옆에 들고 들여다봄 |
| `detective-wave.png` | 614×700 | `52fb8489-d879-4471-8544-9986991169c9` | 한 손을 높이 들어 인사 |

## NPC 입 (`mouths/`)

- 사용자 요청: 말할 때 입 모양 개선. 그림의 입을 가리고 닫은 입·벌린 입을 번갈아. 크레딧을 아끼려고 **이미지 1장**에 모든 입을 모아 생성했다.
- `sheet-original.png`: Claude 제작, Higgsfield Nano Banana 2.1(job `bdd5aa63-00f7-4aa2-af64-3525b7a306bb`, 1.5크레딧), 1376×768. 순수 초록 배경 위 4×2: 미소 / 미소 벌림 / 당황(물결) / 당황 벌림(이) / 슬픔 / 슬픔 벌림 / 오리 부리 / 오리 부리 벌림. 프롬프트 요지: 그림책 동물 캐릭터의 말하기용 입 스프라이트, 진갈색 색연필 외곽선과 과슈 색, 칸마다 하나씩 같은 크기, 얼굴·코·글자 없음.
- 미소·당황·슬픔·오리 부리(각각 벌림 포함): 스크립트가 시트에서 초록을 빼고 하나씩 잘라 낸 입. 중간 단계라 파일로 남기지 않는다.
- `<인물>-closed.png`, `<인물>-open.png`(badger, mole, fiona, ray, rosie, fiona-nervous, fiona-sad, duck, detective, detective-thinking·point·lens·wave): 게임에 쓰는 그림. 그려진 입을 찾아 주변 털색으로 덮고(코는 남김) 그 위에 새 입을 얹었다. 닫은 입 선은 각 그림의 원래 선 굵기에 맞춰 굵혔다. 오리는 생성한 부리로 부리 전체를 바꾼다.
- 소풍 사건(Claude 제작, 2026-11-02, 크레딧 없음, 같은 시트): `nora`(입 상자 225,284,62,13), `mia`(638,328,72,22, 코에서 내려온 선은 남김), `mia-ollie`(322,205,143,45, 올리 코는 남김). 이 셋은 덮는 범위를 입 상자 둘레로 제한한다(`LIMIT`: 크레용 결이 입을 볼터치·수염과 이어 버림). 미아 흰 주둥이는 결이 짙어 어두운 선 기준을 50으로 올렸다(`DARK`). `ben`은 앞니가 미소선에 붙어 있어 닫은 입은 그림 그대로(236,222 160×70을 잘라 냄). 벌린 입은 Higgsfield 편집 한 장(사용자 요청, 2026-11-02, Nano Banana 2.1 1k 1.5크레딧, job `524c832a-8557-41fa-a4e7-174ffed2c2b0`): 스프라이트 얼굴 196..436 × 110..350을 1024로 키워 입만 벌리게 고친 것 → `mouths/ben-open-higgsfield-original.png`. 스크립트가 240으로 줄여 위쪽 얼굴로 색을 맞추고, 그림과 다른 곳(입과 조금 내려간 턱)만 번지게 잘라 `ben-open.png`(272,249 92×70)를 만든다(`ben_mouth()`).
- 크리스마스 사건(Claude 제작, 2026-11-12, 크레딧 없음, 같은 시트, 사용자 요청: 한 장으로 아끼기): `holly`(데이지)·`mae`(코알라 메이)는 닫은 입 그대로에 시트의 미소 벌림, `nico`·`nico-nervous`(=`nico-sad`)는 핍처럼 부리 아래쪽이 내려감(`beak_mouth()`).
- 쌍둥이 뺑소니 사건(Claude 제작, 2026-11-13, 스토리 인계 전에 미리, 사용자 요청: 공용 시트가 아니라 인물마다 자기 입): 다섯 얼굴(240px 정사각형)을 한 장 `mouths/twins-faces-before.png`(3×2)에 모아 Higgsfield에서 한 번 고침(Nano Banana 2.1 3:2, 업로드 media `4e005792-…`, job `acbc7e4a-6d1e-43bd-a474-8c9e5cc1f9b7`, 1.5크레딧) → `mouths/twins-faces-higgsfield-original.png`. 에반·에이다·아이리스·빅터는 벌린 입을, 마일로는 (그림이 벌린 입이라) 닫은 물결 입을 새로 그림. `face_sheet_mouths()`가 얼굴마다 원래 크기로 줄이고 윗얼굴로 색을 맞춘 뒤 입 둘레(`KEEPM`)에서 달라진 곳만 벤처럼 얹음, 다른 상태는 같은 상자의 원래 그림. 누운 빅터(`victor-bed-lying`)는 말하지 않아 입 없음. 인물 그림은 `scripts/cut-twins-characters.py`(높이 700). `MOUTHS` 값(아직 `index.html`에 없음, 사건 데이터를 만들 때 넣음, closed·open 같은 상자): evan [197,151,94,55], milo [196,165,89,40], iris [141,103,116,121], victor-bed [430,130,199,85].
- 에이다의 시계(2026-11-25, 사용자 결정: 대사 "We fixed a clock."에 맞춰 오르골 대신): `ada-clock.webp`·`ada-talk-clock.webp`, `scripts/make-ada-clock.py`가 수리점 안 그림의 선반 시계를 오려 무릎 위 상자 자리에 얹고 손·공구를 다시 앞에 둔다(0크레딧, 얼굴·입 좌표 그대로). 게임은 이 두 장을 쓴다.
- 쌍둥이 사건 빅터, 정면 침대(Claude 제작, 2026-11-25, 사용자 요청: 병실 배경은 정면인데 침대가 비스듬함): `victor-front-talk-higgsfield-original.png`(1792×2400, nano_banana_2_1 3:4 2K, job `73a17b83-9230-4c9f-8b62-85f9c2865704`, 참고: 예전 `victor-bed-talk` 업로드와 병실 job `c11c0ab8`), 눈 감고 누운 `victor-front-lying-…`(`e1190674-1d62-49f9-a19e-9c15ef4dc226`), 말하는 입 `victor-front-mouth-…`(`3fd86a3b-db45-458c-b2c3-9be8e5076699`). 장당 2크레딧, 사용자 확정. 자르기 `scripts/cut-victor-front.py` → `victor-front`·`victor-front-lying`(785×1000), `mouths/victor-front-closed·open`. 예전 `victor-bed*`는 게임에서 쓰지 않음.
- 쌍둥이 사건 대화 그림(2026-11-13, 사용자: 말할 때 플레이어를 보게, 안 보는 인물은 보는 버전도): 에이다 대화 그림 새로(앉은 채 한 손으로 이마의 고글을 잡아 올리고 다른 손은 무릎 위 오르골, 정면) `8bf084e1-…`(고글만 올림, 안 씀) → `ed4ab2ea-12d5-4dc2-8696-b3beb52872ce` → `ada-talk-higgsfield-original.png` → `ada-talk-higgsfield.png`. 쌍둥이 눈과 에이다 입은 세 얼굴을 한 장 `mouths/twins-faces2-before.png`에 모아 `662e6113-7e34-442e-b1e0-915478e3f385`(1.5)로 고침 → `scripts/make-twins-talk-faces.py`: `evan-talk`·`milo-talk-higgsfield.png`(눈동자가 정면), `mouths/ada-talk-closed/open.png`(MOUTHS ada-talk [120,206,98,65]). 정리: 말 걸기 전 = `evan`·`milo`(위를 봄)·`ada`(앉아서 일함)·`victor-bed-lying`, 대화 = `evan-talk`·`milo-talk`(입은 evan·milo 그대로)·`ada-talk`·`victor-bed`, 아이리스는 하나(처음부터 정면).
- 만드는 법: `python -I scripts/make-npc-mouths.py [키…]`(Pillow만 사용, 키를 주면 그 입만). 출력된 `[x, y, w, h]`를 `index.html`의 `MOUTHS`에 넣는다(`mia-ollie` → `'mia:ollie'`). 같은 입력이면 같은 파일이 나온다.

## 곰 베티 (Claude 제작, 2026-10-28, 적용 중)

- 사용자 결정: 피오나의 예약 손님 Betty Bear(곰 베티), 필수 대화 참고인. Higgsfield Nano Banana 2.1, 16:9, 1K, thinking high, 참조 오리 아저씨 원본(job `6f92a3f3-dcaa-471e-b35e-edfa9f3af87b`), job `f733a908-6d1c-4c6e-8649-95e6faf98784`(약 1.5크레딧).
- 배경 제거 Higgsfield `remove_background`(job `fc620315-7242-491d-95e1-47c999ebea91`) 후 알파 경계 + 3% 여백. 원본 `betty-higgsfield-original.png`(1376×768), 적용본 `betty-higgsfield.png`(445×680). `SPRITES.betty`: face `52 -5 340 340`, anchor .5.
- 프롬프트: 위 공통 프롬프트(기준 캐릭터 duck) + "Betty Bear, a warm, kind, slightly plump middle-aged brown bear lady … chestnut-brown fur with a lighter tan muzzle … cozy knitted cream shawl over a dusty rose dress with tiny white flower dots, small brown slippers … no white sticker outline".
- 얼굴 아이콘 `assets/ui/icons-v2/betty.png`(160×160): 적용본에서 머리·어깨(22,0)–(422,400)를 잘라 줄였다.
- 입: `scripts/make-npc-mouths.py`의 `S`에 `betty`(입 상자 224,210,66,16, 미소, 선 2.6px) → `mouths/betty-closed/open.png`, `MOUTHS.betty`.

## 후트 교수 (Codex 제작, 적용 중)

- 피해자 Professor Hoot의 전신 그림. Higgsfield Nano Banana 2.1, 16:9, 1K, thinking high, 이미지 **한 장만 생성**(job `bc0e43f0-32f3-4e38-bbd3-700e3461c3bd`, 1.5크레딧). 참조: 오리 아저씨 원본(job `6f92a3f3-dcaa-471e-b35e-edfa9f3af87b`)의 화풍·비율만 사용.
- 프롬프트 요지: 기존 그림책 색연필·과슈 질감, 진갈색 연필 외곽선, 둥근 볼과 눈을 유지한 따뜻한 황갈색 노교수 부엉이. 둥근 안경·이끼색 트위드 조끼·버건디 나비넥타이·갈색 바지, 정면 전신, 팔을 내린 차분한 자세, 크림 단색 바탕, 소품·글자·스티커 테두리 없음.
- 원본 `hoot-higgsfield-original.png`(1376×768). 배경은 로컬에서 가장자리와 연결된 크림 영역만 투명하게 제거하고 캐릭터 바깥 경계(원본 x480–903, y96–727)에 약 3% 여백을 두어 `hoot-higgsfield.png`(461×669)로 잘랐다. 별도 이미지 생성·배경 제거 크레딧은 쓰지 않았다.
- 적용: 사건 완료 뒤 복습 첫 페이지의 사건 요약에 피해자 초상으로 표시한다(`CASES[0].victimPhoto`). 추리 인물 선택창에는 같은 적용본의 머리·어깨를 (28,0)–(433,405)로 잘라 160×160으로 줄인 `assets/ui/icons-v2/hoot.png`를 쓴다. 현장 분필 윤곽선은 유지한다.

## 적용 중: 소풍 사건 벤·노라·미아와 올리 (Claude 제작, 2026-10-30)

- 사용자 결정: 크레딧을 아끼려 **두 명씩 한 장**. Higgsfield Nano Banana 2.1, 16:9, **2K**, thinking high, 참조 `duck-higgsfield-original.png`·`rosie-higgsfield-original.png`. 장당 2크레딧.
  - 벤 비버 + 노라 고슴도치: job `0af39333-877b-4d1a-911f-52702b371c10` → `ben-nora-higgsfield-original.jpg`(2752×1536, 보관용 JPEG)
  - 수달 올리 + 생쥐 미아: job `54654c8f-bfc1-49a1-8a30-4845ad024a73` → `mia-ollie-higgsfield-original.jpg`
- 배경 제거: Higgsfield `remove_background`(벤·노라 `22f50dfb-…`, 미아·올리 `00e22088-…`) → `ben-nora-cutout.webp`, `mia-ollie-cutout.webp`.
- `scripts/cut-picnic-characters.py`: 벤(왼쪽)·노라(오른쪽)는 반으로 나누고, 미아와 올리는 게임에서 한 사람(`mia`, `Mia & Ollie`)이라 함께 자른다. 알파 경계 + 3% 여백, 높이 700px. 얼굴 아이콘(`assets/ui/icons-v2/ben·nora·mia.png`, 160px, 흰 테두리)도 같은 스크립트가 자른다(미아·올리는 두 얼굴을 겹쳐 한 장). 지도 핀용으로 한 얼굴씩 `mia-solo.png`·`ollie.png`도 자른다(`save(..., sprite=False)`).
- 적용본: `ben-higgsfield.png` 542×700, `nora-higgsfield.png` 475×700, `mia-higgsfield.png` 909×700. 말하는 입은 `mouths/`의 `ben`·`nora`·`mia`·`mia-ollie`(위 NPC 입 절).
- 프롬프트 요지: 참조 그림과 같은 크레용·색연필 화풍·비율로 두 인물을 나란히, 크림 종이 배경, 빈손. 벤 — 갈색 털, 옅은 주둥이, 앞니 두 개, 납작한 꼬리, 겨자색 니트 조끼·흰 셔츠·갈색 바지. 노라 — 갈색 가시, 크림 얼굴, 청록 재킷·흰 블라우스·남색 치마. 올리 — 갈색 털·크림 얼굴·긴 꼬리, 초록 티셔츠·황갈색 반바지. 미아 — 회색 생쥐, 분홍 귀·꼬리, 흰 점 하늘색 원피스, 노란 머리띠, 올리보다 머리 하나 작음.

## 적용 중: 우산 사건 엘라·핀·테스·루비 (Claude 제작, 2026-11-03)

- 소풍 사건처럼 **두 명씩 한 장**(한 화면에 함께 서는 테스와 루비를 한 장에). Higgsfield Nano Banana 2.1, 16:9, 2K, thinking high, 참조 벤·노라 시트(job `0af39333-…`)와 오리 아저씨 원본(job `6f92a3f3-…`). 장당 2크레딧.
  - 거북 테스 + 고양이 루비: job `a429340b-ad97-40d1-be9f-e20badd92fce`. 루비 옷은 사용자 요청("좀 세련된 옷으로")으로 같은 그림을 편집해 다시 그림(job `07d90f37-e824-4854-957f-d389a3ddfdb7`, 2크레딧, 테스는 그대로) → `tess-ruby-higgsfield-original.jpg`
  - 사슴 엘라 + 개구리 핀: job `af3a0080-e3d5-48bb-8e22-48589d3a5393` → `ella-finn-higgsfield-original.jpg`
- 배경 제거: Higgsfield `remove_background`(테스·루비 `d5fc2a32-…`, 엘라·핀 `d62816f2-…`) → `tess-ruby-cutout.webp`, `ella-finn-cutout.webp`. 배경 제거가 크림 종이와 비슷한 밝은 부분(테스의 소매, 루비의 스타킹, 엘라의 주둥이, 핀의 밑창)을 비우거나 반투명하게 만들어, `scripts/cut-umbrella-characters.py`가 윤곽 안쪽을 원본 시트 색으로 다시 채운다.
- 같은 스크립트가 반으로 나눠 알파 경계 + 3% 여백, 높이 700px로 맞추고 얼굴 아이콘(`assets/ui/icons-v2/<id>.png`, 160px, 흰 테두리)을 자른다. 적용본: `tess-higgsfield.png` 459×700, `ruby-higgsfield.png` 517×700, `ella-higgsfield.png` 472×700, `finn-higgsfield.png` 420×700. 화면 높이(`positions`)는 시트 안의 키 비율로(엘라·루비 46, 테스 43, 핀 37).
- 엘라가 우산을 양손에 들고 내미는 모습(우산 v2, 사용자 요청 2026-11-18): Higgsfield Nano Banana 2.1, 16:9, 참조 `ella-finn-higgsfield-original.jpg`(job `af3a0080`)·확정 우산 그림(job `0e9a6716`), 마젠타 배경, job `56109bd9-fe5f-4a43-8746-2d9c50e695d1`(1.5크레딧) → `ella-give-higgsfield-original.png`. `scripts/cut-ella-give.py`가 배경을 빼고 높이 700, 얼굴이 가운데 오게 좌우를 맞춰 `ella-give.png`(620×700, 얼굴은 기본 그림보다 73px 오른쪽)로 자른다. 입은 `make-npc-mouths.py`의 `ella-give`.
- 로지가 파란 가방을 들고 내미는 모습(소풍 가방, 사용자 요청 2026-11-24): Higgsfield Nano Banana 2.1, 16:9, 참조 `rosie-higgsfield-original.png`·`../places/picnic-storyboard/bag-blue.png`, 마젠타 배경, job `ba656f25-5792-4cc6-bc33-46e55a7716ae`(1.5크레딧) → `rosie-give-higgsfield-original.png`. 같은 크기로 그려져 `scripts/cut-rosie-give.py`가 배경만 빼고 기본 그림과 같은 자리 316×661로 자른다(`rosie-give.png`, 얼굴 위치 같음). 입은 `make-npc-mouths.py`의 `rosie-give`.
- 입: `scripts/make-npc-mouths.py`의 `tess`·`ruby`·`ella`·`finn`. 닫은 입은 그림 그대로(`AS_DRAWN`: 고양이·사슴의 코 밑 입 모양을 살림), 벌린 입만 시트의 미소 벌림.
- 프롬프트 요지: 참조와 같은 크레용·색연필 화풍·비율로 두 인물을 나란히, 크림 종이 배경, 빈손, 우산 없음, **남색·금색 없음**(우산 특징과 겹치지 않게, 설계서 3절). 테스 — 올리브색 피부, 갈색 등딱지, 크림 셔츠에 민트색 가게 앞치마. 루비 — 회색 줄무늬 고양이, 흰 둥근 깃의 루비색 원피스·검정 벨트·크림 스타킹·검정 메리제인. 엘라 — 황갈색 사슴(뿔 없음), 테라코타 니트 가디건·흰 블라우스·베이지 치마. 핀 — 연두색 개구리, 주황 줄무늬 티셔츠·황갈색 반바지·빨간 운동화.

## 바이올린 사건 타라·오웬·이보·모모·핍 (Claude 제작, 2026-11-07, 원본만)

- 사용자 결정(그림 계획). 우산 사건처럼 Higgsfield Nano Banana 2.1, 16:9, 2K, thinking high, 참조 `tess-ruby-higgsfield-original.jpg`·`ella-finn-higgsfield-original.jpg`(업로드 media `dfbb2e87-…`·`a129b601-…`). 장당 2크레딧. 아직 배경 제거·자르기·입을 하지 않은 원본이다.
  - 족제비 타라 + 여우 오웬: job `10d6669d-b559-4cd2-bbe0-bfce23d6d736` → `tara-owen-higgsfield-original.jpg`. 오웬 재킷의 민무늬 금색 단추, **화면 왼쪽(오웬의 오른쪽) 소매 단추가 빠지고 실이 나온 자리**, 화면 오른쪽 소매에는 금색 단추(설계서 8절).
  - 두더지 모모 + 참새 핍(같은 화면에 섬): job `9e3f5b63-83d8-4ce3-bbd2-11ea736d9146` → `momo-pip-higgsfield-original.jpg`. 모모는 도서관의 몰 부인과 구별되게 안경 없이 올리브색 작업 멜빵·줄무늬 셔츠, 소매마다 은색 똑딱이 단추 둘.
  - 염소 이보: job `aebc6daf-da25-45c6-9781-147d0b92f52c` → `ivo-higgsfield-original.jpg`. 남색 재킷, 소매마다 납작하고 어두운 단추.
- **오웬을 강아지로 바꿈(사용자 결정, 2026-11-09: 범인이 도서관과 같은 여우라서).** 지금 쓰는 오웬 세 장은 아래 강아지 판이고, 위의 여우 오웬 job은 기록으로만 남긴다(타라는 여전히 `tara-owen` 시트의 왼쪽).
  - 기본: Nano Banana 2.1, 3:4, 2K, thinking high, 참조 `10d6669d-…`(여우 오웬), 2크레딧. job `273bc0cd-ea5e-449d-addc-43a00da7260c` → `owen-higgsfield-original.jpg`. 갈색·크림색 처진 귀 강아지, 같은 초록 재킷·금색 단추·나비넥타이·회색 바지·갈색 구두, 화면 왼쪽 소매 단추 빠지고 실밥, 오른쪽 소매 금색 단추.
  - 당황: 1K, 참조 위 강아지 job과 여우 당황 `581e5172-…`, 1.5크레딧. job `a68ad591-3ba0-41a8-884d-30831619496e` → `owen-nervous-original.jpg`.
  - 고개 숙임: 1K, 참조 강아지 job과 여우 고개 숙임 `5b073cde-…`, 1.5크레딧. job `17267e35-ed72-4799-9b01-d05918f6239b` → `owen-sad-original.jpg`(한 마리만).
  - 배경 제거 `cf2d5d88-…`·`794a91fe-…`·`8a54745e-…` → `scripts/cut-violin-characters.py <폴더> owen owen-nervous owen-sad`. 그 뒤 바깥에 닿은 흰 테두리 조각(소매 실밥 옆·손과 재킷 사이·구두 옆)을 따로 지웠다. 적용본 `owen-higgsfield.png` 471×700(얼굴 `68 0 336 336`), `owen-nervous-higgsfield.png` 470×700, `owen-sad-higgsfield.png` 471×700. 입은 `scripts/make-npc-mouths.py owen owen-nervous owen-sad`(닫은 입은 그린 그대로).
  - 소매 사진 `places/violin/sleeves-owen.png`의 주황 여우 발을 강아지 털색으로 바꿨다(Python, 색상만).
- 오웬 표정 2종(심문용, 도서관 피오나처럼, 여우 판): 16:9, 1K, 참조 위 오웬 job. 장당 1.5크레딧.
  - 당황: job `581e5172-d478-45d9-aa35-6f3a3129d222` → `owen-nervous-original.jpg`(첫 판 `70a59d9f-…`는 다리·꼬리가 하나 더 그려져 버림).
  - 고개 숙임: job `5b073cde-e582-4779-bf6d-d10c53a9ec25` → `owen-sad-original.jpg`. 같은 오웬이 둘 그려졌다. 왼쪽(두 손을 모은 쪽)을 쓴다.
- 프롬프트 요지: 참조와 같은 크레용·색연필 화풍·비율, 흰 스티커 테두리, 크림 종이 배경, 빈손, 악기·케이스 없음. 타라 — 크림·세이블 털과 눈가 띠, 자두색 연주 원피스·흰 둥근 깃·검정 플랫. 오웬 — 붉은 주황 여우, 짙은 초록 연주 재킷·검정 나비넥타이·회색 바지. 모모 — 짙은 회색 두더지, 분홍 코, 안경 없음. 핍 — 갈색 참새, 하늘색 자원봉사 조끼와 글자 없는 흰 배지. 이보 — 흰 염소, 굽은 뿔, 남색 재킷, 금색 없음.
- 적용(2026-11-08): Higgsfield `remove_background`(타라·오웬 `60c41134-…`, 모모·핍 `b953d4e8-…`, 이보 `c27799c2-…`, 오웬 당황 `b0b16f89-…`, 오웬 고개 숙임 `ac464ae9-…`; 결과 PNG는 저장소에 넣지 않고 job에서 다시 받는다) → `scripts/cut-violin-characters.py <배경 제거 폴더>`(Python + Pillow, 우산 스크립트와 같은 3% 여백·높이 700·160px 얼굴 아이콘). 배경 제거 뒤에도 남은 흰 스티커 테두리는 바깥에서 깎는다(옅은 회백색만, 갈색 선에서 멈춤). 적용본: `tara-higgsfield.png` 470×700, `owen-higgsfield.png` 485×700, `ivo-higgsfield.png` 457×700, `momo-higgsfield.png` 420×700, `pip-higgsfield.png` 480×700, `owen-nervous-higgsfield.png` 486×700, `owen-sad-higgsfield.png` 566×700(시트 왼쪽 오웬), 얼굴 `assets/ui/icons-v2/tara·owen·ivo·momo·pip.png`. 입은 `scripts/make-npc-mouths.py`로 `mouths/<id>-closed·open.png`(오웬은 표정 셋 모두, 닫은 입은 그림 그대로, 핍은 부리가 벌어짐).
- 타라(`tara-higgsfield.png`): 원피스와 양팔 사이 빈틈 두 곳에 남은 흰 배경(왼쪽 x149–173·y448–500, 오른쪽 x382–401·y450–485 근처)을 스크립트 뒤에 따로 투명하게 지웠다(사용자 지적, 2026-11-09). 스크립트를 다시 돌리면 이 두 곳을 다시 지워야 한다.
- 타라가 케이스 사진을 두 손에 들고 내미는 모습(바이올린, 사용자 요청 2026-12-02, 엘라 우산과 같은 방식): Higgsfield Nano Banana 2.1, 16:9, 참조 타라 원본(job `10d6669d`)·엘라 건네기(job `56109bd9`), 마젠타 배경, job `ede5335d-3410-4726-ab10-24b60078cd1d`(약 1.5크레딧) → `tara-give-v2-higgsfield-original.png`. 사진 속은 검은 케이스 실루엣만(확대해 보지 않음). `scripts/cut-tara-give.py` → `tara-give.png`·`.webp`(555×700, 얼굴은 기본 그림과 같은 자리). `scripts/cut-tara-photo.py`가 사진 칸(188,358–368,525)을 `tara-give-photo.webp`(발 자리는 구멍)로, 두 발을 `tara-give-paws.webp`로 자른다(index.html `hold.artBox`). 입은 `make-npc-mouths.py`의 `tara-give`. 처음 시도(job `ba36dd3b`, 타라와 사진을 따로 그림, 사용자: 이상함)는 `tara-give-higgsfield-original.png`로 남아 있다(안 씀).

# 크리스마스 별 사건 인물 (Claude 제작, 2026-11-10)

- 데이지(양)·메이(생쥐, 앉아서 가위질)·니코(펭귄) 한 장 `b7571dd2-ea5c-4ea3-86bd-4f79f863a91f` → `holly-mae-nico-higgsfield-original.jpg`(16:9 2K, 2크레딧, 참조 엘라·핀과 테스·루비 시트 업로드 media `5ed35ee6-…`·`37934cf2-…`), 배경 제거 `a2a05aec-…`. 니코 당황 `8e15f2a7-c1f5-4829-be44-973fab4497d3` → `nico-nervous-original.jpg`(1K, 1.5크레딧), 배경 제거 `45c2e2c2-…`.
- 메이를 코알라로 바꿈(2026-11-12, 사용자 결정: 생쥐는 이전 사건의 두더지·생쥐 미아와 비슷해 니코만 튀어 보였음): 대화 그림 1장(job `1142b35c-37c1-4b41-8dc4-c953d1f98e0b`, 참조용)을 본으로 일하는 그림·말하는 그림을 한 장에 `65e30674-f971-4d48-b391-4a866d6d4eb6` → `mae-koala-sheet-higgsfield-original.png`(1200×896, 흰 배경), `scripts/cut-mae-koala.py`로 `mae-higgsfield.png`(일하는 그림)·`mae-talk.png`(말하는 그림). 얼굴 아이콘은 `scripts/make-christmas-face-icons.py`. 이름도 메이 → 코코(Coco Koala, 사용자 결정). 일하는 그림의 치마가 흰색으로 나와 사용자가 직접 보라색으로 고친 시트 `mae-koala-sheet-user-original.png`를 씀(자르기 스크립트가 이 파일을 읽음). 뒷모습 `bc27b61b-44fd-47a3-8de1-fffaaefa8615` → `mae-koala-back-higgsfield-original.png`(의자 위에 선 그림이라 `scripts/cut-mae-koala-back.py`가 의자를 잘라 냄) → `mae-back.png`.
- `scripts/cut-christmas-assets.py`로 인물마다 잘라 높이 700(`holly-`·`mae-`·`nico-`·`nico-nervous-higgsfield.png`). 말하는 입(`MOUTHS`)·얼굴 아이콘(`ui/icons-v2`)은 아직 만들지 않았다(얼굴은 `SPRITES[].face`로 그림에서 잘라 보임).
- 흰 스티커 테두리는 `scripts/remove-sticker-border.py`로 지웠다(데이지 `200 6`, 메이·니코·니코 당황은 기본값; 잘라 낸 그림을 덮어씀, 높이 700). 위 자르기 스크립트를 다시 돌리면 그 뒤에 이것도 다시 돌린다.
- **대화하는 모습**(사용자 요청: 일하다가 탐정을 보고 말하기): 데이지(리본을 늘어뜨리고 정면)·메이(의자에 앉은 채 가위·눈송이를 무릎에, 정면) 한 장 `c7030135-61c3-4009-8874-15aa5adb4b2f` → `holly-mae-talk-higgsfield-original.png`(16:9, 1.5크레딧, 참조 엘라 그림만, 마젠타 배경). `scripts/cut-christmas-talk.py` → `holly-talk.png`·`mae-talk.png`. 게임에서 이 그림이 기본(대화·얼굴·엔딩 방문), 자기 장소에서 대화하지 않을 때는 일하는 그림(`holly:work`·`mae:work`, `spriteKey`). 첫 시도 `47a3c1fd-…`(`holly-mae-talk-try1.png`)는 손일을 계속하는 자세라 쓰지 않고 지움(사용자 승인).
- **데이지 대화 모습 다시 그림**(사용자 요청: 말을 걸면 통통한 양털 몸이 너무 얄쌍해짐): 일하는 그림 `holly-higgsfield.png`를 참조로 올려(media `a7f387f6-…`) 같은 통통한 몸으로 정면·리본을 늘어뜨린 자세, Nano Banana 2.1 3:4 1K 마젠타 배경, job `5e30114d-7383-4472-9fb1-a9fb46f17e81`(1.5크레딧) → `holly-talk2-higgsfield-original.png`. `scripts/cut-holly-talk.py` → `holly-talk.png`(483×700). `cut-christmas-talk.py`는 이제 메이만 자른다.

## 크리스마스 점등: 뒷모습 넷

- 사용자 요청(점등 때 모두 트리를 보게, 뒷모습은 한 장에만). Higgsfield Nano Banana 2.1, 16:9, 1K, thinking high, 참조 `ella-finn-`·`holly-mae-nico-`·`tess-ruby-higgsfield-original.jpg`, job `b5ff3ce7-2534-4964-a7e6-e1c6bd91b4c9`(약 1.5크레딧) → `xmas-backs-higgsfield-original.png`(마젠타 배경, 왼쪽부터 데이지·메이(의자 위)·엘라·테스). `scripts/cut-christmas-backs.py`가 `holly|mae|ella|tess-back.png`(높이 700)로 자른다.

## 시안(앱 미적용): 생쥐 달튼 + 고양이 테리 (Claude 제작, 2026-11-19)

- 사용자 요청: 사용자가 준 참고 그림(오렌지 생쥐 탐정·보라 고양이)의 두 캐릭터를 지금 앱 화풍으로, 한 장에 둘, idle(서 있는) 자세. 앱에는 아직 넣지 않음.
- Higgsfield Nano Banana 2.1, 16:9, 2K, 한 장(약 2크레딧), job `238ec958-8fb8-448e-bf9c-f94777761c8f` → `dalton-terry-higgsfield-original.png`(2752×1536). 참고 그림(media `3252d948-…`)과 화풍 참조 `tess-ruby-higgsfield-original.jpg`(media `b4fe9a31-…`)를 올려 두었으나 **생성 요청에 참조를 빠뜨려 글 프롬프트만으로 그려짐**.
- 달튼(왼쪽): 오렌지 털, 금빛 안쪽의 큰 둥근 귀, 빨간 띠 크림 중절모, 파란 재킷·크림 셔츠·청바지·보라 부츠. 테리(오른쪽): 보라 털에 분홍 줄무늬, 흰 주둥이, 머리 위 노란 연필, 초록 스웨터·주황 바지·파란 신발.
- v2(사용자 요청: 원래 캐릭터 느낌이 더 나게, 꼬리 없이): 같은 설정, 참고 그림·화풍 참조를 넣어(`image_references`) 한 장(약 2크레딧), job `711eb938-85b3-4374-9cc8-1e952afa6e7a` → `dalton-terry-v2-higgsfield-original.png`(2752×1536). 달튼은 큰 검은 코·모자·파란 재킷 그대로, 테리는 머리 양옆 분홍 지그재그 무늬·큰 흰 눈 그대로, 둘 다 꼬리 없음.
- v3 경찰 테리(사용자 요청: 플레이어가 달튼, 테리는 경찰 동료라고 보고 테리 의상만 경찰복으로. 그림만, 앱에는 넣지 않음): v2를 올려(media `380035f1-b01b-45d1-b471-9b28008c35a3`) 편집, Nano Banana 2.1 16:9 한 장(1.5크레딧), job `9f7a077e-d118-4949-9695-b38ca5b24efb` → `dalton-terry-v3-police-higgsfield-original.png`(1376×768). 테리: 남색 경찰모(금별), 남색 반팔 제복(가슴 주머니 둘·금별 배지), 어깨 무전기, 검은 벨트, 남색 바지, 검은 구두. 머리 위 연필은 빠짐. 달튼은 그대로.

## 달튼·테리 적용 (Claude, 2026-11-19, 사용자 결정)

- 탐정은 생쥐 달튼, 경찰은 고양이 테리 경관(id `badger` 유지). 다람쥐(`detective-*`)·오소리(`sgt-badger-*`)·예전 입(`mouths/detective*`, `mouths/badger-*`)은 남겨 두고 쓰지 않음.
- 기본 자세 달튼·테리: v3(`dalton-terry-v3-police-higgsfield-original.png`) 배경 제거(job `3ba5d28c-…`) → `dalton-terry-v3-cutout.png`.
- 달튼 4자세: Nano Banana 2.1 16:9 2K(2크레딧), v3 참조, job `370e5cbd-611a-4d6a-97f6-3a5e514b628b` → `dalton-poses-higgsfield-original.png`, 배경 제거 job `3e1600d0-…` → `dalton-poses-cutout.png`. 왼쪽부터 생각·가리키기·돋보기·손 흔들기.
- 자르기 `scripts/cut-dalton-terry.py` → `dalton.png`·`dalton-thinking/point/lens/wave.png`·`terry.png`(높이 700), 얼굴 아이콘 `assets/ui/icons-v2/dalton.png`·`terry.png`.
- 눈 통일(사용자 요청 2026-11-23): 기본·손 흔들기의 점 눈을 흰자 눈으로 `scripts/fix-dalton-eyes.py`(크레딧 없음, 위 스크립트 다음에 실행). 얼굴 아이콘도 다시 자름.
- 점 눈으로 되돌림(사용자 요청 2026-11-23: 흰자 눈이 무서움, 흰자 모두 없애기): 4자세 시트를 눈만 고침(Nano Banana 2.1 16:9 2K 약 2크레딧, job `338b1ba7-9559-4d52-b1f3-e5f59fa1b571`) → `dalton-poses-doteyes-higgsfield-original.png`(생각 자세만 흰자가 남음). `scripts/make-dalton-doteyes.py`가 가리키기·돋보기 새 눈을 붙이고 생각 자세는 털색으로 덮어 점 눈을 그림 → `dalton-poses-doteyes-cutout.png` → `cut-dalton-terry.py`. `fix-dalton-eyes.py`는 더 안 씀.
- 입: 한 장(1.5크레딧, job `09dddce9-34cc-46b5-828e-ffb14b29a9f8`) → `mouths/dalton-terry-sheet-higgsfield-original.png`(초록 배경 2×2: 생쥐 닫은·벌린, 고양이 닫은·벌린). `scripts/make-dalton-terry-mouths.py` → `mouths/<이름>-closed|open`.

## 판다 파블로 (화단 사건, Claude, 2026-11-23)
- 사용자 결정: 화단 사건의 테니스공 친구를 곰 토비 대신 새 인물로. Nano Banana 2.1 3:4 1K(약 1.5크레딧), job `d7cfa603-1a3b-4998-a7e3-4aaa69e42a60`, 참조 `gus-ollie-higgsfield-original.png`(job `c8f27f30-…`), 마젠타 배경 → `pablo-higgsfield-original.png`(896×1200). `scripts/cut-pablo.py` → `pablo-higgsfield.png/.webp`(464×700, face `78 14 322 322`), `assets/ui/icons-v2/pablo.png/.webp`.

## 거스 표정·화단 사건 입 (Claude, 2026-11-23)
- 거스 재채기·미안함: job `9b3266c2-1c7d-420c-bc11-856abfdd68bb`(16:9 2K) → `gus-moods-higgsfield-original.png` → `scripts/cut-gus-moods.py` → `gus-sneeze`(좌우 뒤집음)·`gus-sorry`.
- 입: job `7ef8bc68-a4af-4916-a4ba-7d17b4aa7f5f`(16:9 1K) → `mouths/flowerbed-sheet-higgsfield-original.png` → `scripts/make-flowerbed-mouths.py` → `mouths/ollie·gus·gus-sorry·pablo-closed|open`.
- 노는 자세(사용자 제안 2026-11-23, 옆집 마당): job `39110115-6822-4a4f-a790-30cd601c5f0e` → `flowerbed-play-higgsfield-original.png` → `scripts/cut-flowerbed-yard.py` → `gus-play`·`pablo-play`·`puppy`.
- `penny-sheet-higgsfield-original.png`(2752×1536): 발렌타인 사건 페니(고슴도치 선생님) 인물 시트. Claude 제작, Higgsfield Nano Banana 2.1 16:9 2K, job `91a4c527-992f-4afa-a4d2-1002dd046011`, 2크레딧, 2026-11-26. 참조: 거스·올리 시트 job `c8f27f30`(화풍·크기), 교실 job `85836301`(빛·색). 마젠타 바탕에 왼쪽 평소 자세(초콜릿 판을 두 손으로 들고 갸웃), 가운데 정면(왼쪽으로 살짝 돈 3/4, 다문 입 미소), 오른쪽 입 조각 둘. 사용자 의견: 정면이 없음(가운데가 3/4로 돎), 손의 초콜릿 빼기 → 쓰지 않음.
- `penny-sheet-v2-higgsfield-original.png`: 페니 다시 그리기 첫 시도(2크레딧, job `ffb2508f-ecd7-420a-8740-d1190f45242a`, 첫 페니 장 + 수지 장 참조). 첫 장을 거의 그대로 따라 가운데가 여전히 3/4 → 쓰지 않음.
- `penny-sheet-v3-higgsfield-original.png`(2752×1536): **쓰는 페니 시트.** 2크레딧, job `3b472452-1956-4a6e-b109-42dfb01a5572`, 참조는 수지 장만(배치·크기·화풍). 왼쪽 평소 자세(빈 손을 모으고 옆 아래를 들여다봄), 가운데 정면, 오른쪽 입 조각 둘(정면, 같은 각도). 아직 자르지 않음.
- `suzy-sheet-higgsfield-original.png`(2752×1536): **쓰는 수지 시트.** 수지(다람쥐 초콜릿 가게 주인), 2크레딧, job `42cdfad8-da45-443a-a836-95a37cd609f1`, 참조 첫 페니 장·거스·올리 장·가게 v2. 왼쪽 평소 자세(쟁반에 봉봉을 놓음, 꼬리 보임), 가운데 정면(흰 요리 모자, 도토리 무늬 앞치마), 오른쪽 입 조각 둘. 아직 자르지 않음.
- `valentine-moods-higgsfield-original.png`(2752×1536): 페니 걱정(볼에 손, t0–t2) + 수지 미안(귀가 처지고 두 손을 모음, 쪽지 정답 뒤) + 둘의 벌린 입 조각. Claude 제작, 2크레딧, job `adf3df4b-f4f2-44f1-afc8-90c1d2fe3ad8`, 참조 페니 v3·수지 시트. 사용자 요청: 한 장에 둘, 정면으로는 어색한 표정만. `scripts/cut-valentine-characters.py` → `penny-worried.webp`·`suzy-sorry.webp`, `mouths/<id>-<표정>-patch-open.png`.
- `toby-moods-higgsfield-original.png`(1:1 1K): 토비 두 포즈(왼쪽 속상함: 실만 늘어진 릴, 오른쪽 기쁨). Claude 제작, 1.5크레딧, job `4692cf03`. 사용자 요청 2026-12-04. 왼쪽만 씀. `toby-happy-higgsfield-original.png`(3:4 1K): 기쁜 토비 다시 그림(연을 두 손에 쥠), 1.5크레딧, job `6c889f51`. `scripts/cut-toby-moods.py` → `toby-sad.png/webp`(340×700), `toby-happy.png/webp`(344×700), 기본 토비와 같은 크기·여백. 속상한 토비 말하는 입 `mouths/toby-sad-closed|open`(`scripts/make-npc-mouths.py`).

## 10년 전의 약속 동창 (Claude, 2026-12-08)
- 사용자 결정(안 A): 동창 한 명당 16:9 2K 시트 한 장(2크레딧). 왼쪽 평소 자세, 가운데 정면, 오른쪽 입 조각 둘(위 다문 입, 아래 벌린 입). 동물을 다른 사건과 겹치지 않게 바꿈: 맥스 하마, 룰루 레서판다, 보 알파카(이름은 그대로).
- `max-sheet-higgsfield-original.png`(2752×1536): 하마 맥스(초록 지퍼 운동복, 흰 줄무늬 소매, 베이지 바지, 갈색 운동화). Nano Banana 2, job `42091023-563d-423b-8684-007703e95ee1`. 왼쪽 평소 자세(손으로 햇빛 가리기)가 배경(나무·벽돌 기둥·학교) 속에 그려져 오려 낼 수 없음 → 사용자 결정 "지금 그림으로 우선 적용": 정면 하나로 평소·대화 모두.
- `lulu-sheet-higgsfield-original.png`(2752×1536): 레서판다 룰루(겨자색 가디건, 흰 칼라 블라우스, 남색 주름치마, 빨간 구두). Nano Banana 2, job `a8fb5443-c0aa-4c90-80e4-2202689fd141`, 2크레딧, 참조 페니 v3·맥스 시트, 평소 자세도 마젠타 바탕에만 그리라고 강조. 왼쪽 평소 자세(두 손을 등 뒤로, 꼬리 왼쪽) → `lulu-work.webp`(526×700, anchor .63), 가운데 정면 → `lulu-higgsfield.webp`(390×700, face `25 5 340 340`).
- `bo-sheet-higgsfield-original.png`(2752×1536): 알파카 보(동그란 안경, 갈색 코듀로이 재킷, 하늘색 셔츠, 초록 바지, 갈색 구두). Nano Banana 2, job `666f62bc-1e5e-4952-a53b-7a8a41297435`, 2크레딧, 참조 룰루·맥스 시트. 왼쪽 평소 자세(턱을 괴고 생각, 안경이 얼굴에서 조금 비껴 그려짐, 사용자 확인 후 그대로 씀) → `bo-work.webp`(358×700, anchor .47), 가운데 정면 → `bo-higgsfield.webp`(378×700, face `30 0 320 320`). 입: 조각의 주둥이가 정면과 맞지 않아(겹치면 윤곽·코 밑 선이 두 겹) 그려진 웃는 입을 주둥이 색으로 지우고 벌린 입만 코 밑 선 끝에 얹음(`make-capsule-mouths.py`의 `PIECE`), MOUTHS `[158,213,61,32]`.
- `scripts/cut-capsule-characters.py`: 마젠타를 `min(r, b) - g`로 뺌(평균으로 빼면 룰루의 빨간 구두가 반투명해짐) → `<id>-higgsfield.webp`, `<id>-work.webp`, `mouths/<id>-patch-closed|open.png`. `scripts/make-capsule-mouths.py`(발렌타인 입과 같은 방식, 룰루는 웃는 입 끝이 남아 타원을 옆·위로 넓힘) → `mouths/max·lulu-closed|open.png/.webp`. MOUTHS 맥스 `[105,198,239,102]`, 룰루 `[135,177,116,70]`.
- 길 잃은 아이 사건 인물 시트(Claude 제작 2026-12-11, 제미나이 API Nano Banana 3, 16:9 2K 2720×1530, 장당 약 ₩90, `scripts/gemini-image.js`): 왼쪽 평소 자세(말 걸기 전) · 가운데 정면(말할 때) · 오른쪽 같은 각도의 다문 입/벌린 입 원 두 개. 눈은 루비·토비처럼 작은 점 눈. 참조 `lulu-sheet-higgsfield-original.png`(배치)·앞 시트.
  - `pebble-sheet-v3-gemini-original.jpg`: 엄마 고양이 페블(흰 털에 주황 얼룩, 근심 어린 얼굴), 마젠타 바탕. v1(기뻐 보임)·v2(눈이 큼)는 안 씀: `pebble-sheet-gemini-original.jpg`·`pebble-sheet-v2-gemini-original.jpg`.
  - `poppy-sheet-v3-gemini-original.jpg`: 딸 포피(엄마와 같은 무늬, 분홍 모자, 줄무늬 목도리), 분홍이 빠지지 않게 초록 바탕. v1·v2(점박이, 안 씀) `poppy-sheet-gemini-original.jpg`·`poppy-sheet-v2-gemini-original.jpg`.
  - `gray-sheet-gemini-original.jpg`: 카페 주인 코끼리 그레이 아주머니(크림 머릿수건, 줄 달린 안경, 겨자 카디건, 갈색 앞치마; 평소 자세는 핫초코 따르기), 마젠타 바탕(귀 안쪽이 분홍빛이라 자를 때 확인).
  - `flora-sheet-gemini-original.jpg`: 꽃집 주인 플라밍고 플로라(살구색 깃털, 머리에 흰 꽃, 크림 터틀넥, 데님 앞치마; 평소 자세는 꽃다발 다듬기, 잎은 은회색), 초록 바탕.
  - 자르기: `scripts/cut-lostchild.py`(`<id>-higgsfield.webp` 정면, `<id>-work.webp` 평소 자세, 포피는 `poppy-flower`·`poppy-hush`도), 말하는 입·얼굴 아이콘 `scripts/make-lostchild-mouths.py`.
- `player/player-accessories-v1-higgsfield-original.png`(3:2 2K 2496×1664, 마젠타 바탕, Nano Banana 3, 0.75크레딧, job `1d675181-3a11-4aa7-bfd8-32cfba294a74`, 2026-12-23, 프롬프트 `design/player-accessories-prompt.txt`): 소품 8개 — 가죽 가방·체크 가방·카메라·풍선 / 돋보기·바구니·랜턴·접은 우산. `scripts/cut-player-accessories.py` → `player/outfit/acc-<id>.webp`(캐릭터용), `acc-satchel|check|balloon-card.webp`(꾸미기 칸용).
- `player/outfit/coat-trench-flat.webp`: 트렌치코트(사용자 누끼판). 깃 안쪽(옷깃 사이 빗금 친 삼각형, 뒷깃 안쪽)을 투명하게 해 목이 보이게 함(사용자 지적 2026-12-14). 깃의 갈색 테두리는 남김.
- `player/outfit/bag-satchel.webp`·`bag-satchel-vest.webp`·`bag-satchel-raincoat.webp`(2026-12-23부터 안 씀, `acc-satchel.webp`로 바뀜): 가죽 어깨 가방 누끼를 다시 자름(`scripts/cut-player-satchel.py`, 외곽선·광택까지 남기고 다람쥐 꼬리·발 제외). 교복 조끼·노란 우비에서는 끈 윗부분을 같은 무늬로 늘려 어깨선에서 끝나게 함(`scripts/fit-satchel-shoulders.py`).

- `dalton-turnaround-gemini-original.jpg`: 달튼 앞·옆·뒷모습 시트(Gemini 2K, 2026-12-11, 프롬프트 `design/dalton-turnaround-prompt.txt`). `scripts/cut-dalton-turnaround.py`로 `dalton-map-front|side|back.webp`를 만든다. 시내 지도에서 걷는 달튼용, 왼쪽은 옆모습을 뒤집어 쓴다.
- `dalton-walk-gemini-original.jpg`: 달튼 걷는 자세 시트(Gemini 2K, 2026-12-11, 프롬프트 `design/dalton-walk-prompt.txt`). `scripts/cut-dalton-walk.py`로 `dalton-map-side-walk1|side-walk2|front-walk|back-walk.webp`(400×520)를 자른다. 앞·뒷모습은 서 있는 그림의 머리를 얹는다.

## 아기 고양이 사건: 전단을 들여다보는 자세 (2026-12-12)

- `<id>-poster-gemini-original.jpg`(betty·gray·flora·nora·tess·pip): Claude 제작, 제미나이 API Nano Banana 3 2:3 2K(장당 약 ₩90). 참조는 지금 서 있는 그림을 흰 바탕에 얹은 것, 종이 뒷면만 보이게 전단을 들고 들여다보는 자세. 프롬프트 `design/<id>-poster-prompt.txt`(베티·그레이·플로라는 그 전 작업). 오리기 `scripts/cut-poster-poses.py [betty gray flora nora tess pip]` → `<id>-poster.png`·`.webp`(서 있는 그림과 같은 700 높이·여백). 말하는 입 없음.

- `pebble-relief-gemini-original.jpg`: 딸을 찾고 안심한 페블(Claude 제작 2026-12-14, 제미나이 API Nano Banana 3 2:3 2K, 프롬프트 `design/pebble-relief-prompt.txt`, 참조 `design/pebble-relief-reference.png`). `scripts/cut-poster-poses.py pebble:relief`로 `pebble-relief.webp`(중간 파일 `pebble-relief.png`) → 결말 장면의 `pebble:relief`. 입 벌린 판 `mouths/pebble-relief-mouth-gemini-original.jpg`에서 `scripts/make-pose-mouth.py`로 `mouths/pebble-relief-closed|open.webp`.
- `mouths/flora-poster-mouth-gemini-original.jpg`: Claude 제작(2026-12-15), Higgsfield Nano Banana 3 2K(1664×2496), 0.75크레딧, job `41b7dcd5-d1f8-413f-846d-a1d17f6147b4`. `flora-poster-gemini-original.jpg`를 참조로 부리만 살짝 벌림. `python -I scripts/make-pose-mouth.py flora:poster`가 `mouths/flora-poster-closed|open.webp`(134,110,119,137)를 만들고, 벌린 부리 밑 틈을 `flora-poster.webp`에서 비운다(평소엔 닫힌 조각이 덮음). 6명을 한 장에 그린 `poster-mouths-gemini-original.jpg`의 플로라는 더 쓰지 않음.

## 포피 사건 전단지 자세의 입 (2026-12-14)

전단지를 든 6명(betty·gray·flora·nora·tess·pip `-poster`)은 입이 움직이지 않았다(사용자 지적). Gemini 그림 한 장(`mouths/poster-mouths-gemini-original.jpg`, 참고 `design/poster-mouths-reference.png`, 프롬프트 `design/poster-mouths-prompt.txt`, 약 ₩90)에 6명을 입 벌린 채 다시 그리고, `scripts/make-poster-mouths.py`가 인물마다 얼굴을 맞춰 입 부분만 잘라 `mouths/<id>-poster-closed|open.webp`를 만든다. 플라밍고는 벌린 부리 사이의 흰 바탕을 부리 안쪽 색으로 칠한다.

## 앞을 보는 올리 (화단 사건, Claude, 2026-12-15)
- 사용자 요청("올리가 플레이어랑 대화할 땐 앞을 보게"): Higgsfield nano_banana_3 3:4 2K(0.75크레딧), job `7cbf71f7`, 참조 `ollie-higgsfield.png`, 마젠타 바탕, 프롬프트 `design/ollie-front-prompt.txt` → `ollie-front-higgsfield-original.png`(1752×2336) → `scripts/cut-ollie-front.py` → `ollie-front.png/.webp`(496×700, face `140 14 322 322`). 게임의 `ollie`(대화), 옛 옆모습은 `ollie:work`.
- 입: `scripts/make-flowerbed-mouths.py`의 `ollie-front`(덮는 상자 286,211–345,236, 벌린 입 가운데 x 315, 위 y 211, 폭 56; 코에서 내려오는 선은 남김) → `mouths/ollie-front-closed|open.webp`(상자 282,207,67,44).

## 내 캐릭터 걷는 그림 (로딩 화면, Claude, 2026-12-15)
- 사용자 요청(캐릭터를 고른 뒤 숲속 마을로 걸어가는 로딩 화면 B안): Higgsfield nano_banana_3 3:2 2K 동물마다 한 장(각 0.75크레딧). 토끼 job `31c7a7f5`(참조 토끼 옆모습), 여우 `75337850`·너구리 `97e28dcd`·다람쥐 `c8722fa0`(참조 = 각 앞모습 + 토끼 걷기). 원본 `player/player-<동물>-walk-higgsfield-original.png`, 프롬프트 `design/player-<동물>-walk-prompt.txt`(옆모습 오른쪽으로 걷는 네 동작).
- `scripts/cut-player-walk.py <동물>` → `player/turn/<동물>-walk-1..4.webp`(코끝 x를 맞추고 원래 높낮이 그대로). `#walkLoad`에서 160ms마다 바꿈.
- 토끼 회전 시트 `player/player-rabbit-turnaround-gemini-original.jpg`(Gemini 3:2 2K, 프롬프트 `design/player-rabbit-turnaround-prompt.txt`, `scripts/cut-player-turnaround.py`)는 원본만 보관: 잘라 둔 회전 그림은 쓰지 않아 지움.
