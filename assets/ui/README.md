# UI 그림

## 적용 중

### 말풍선

- `speech-paper-frame.png` (1536×1024, 투명 바깥): 힌트·엔딩 공용 말풍선 본문. **Codex가 기본 내장 `image_gen` 도구로 생성**, Higgsfield·CLI 미사용. 기존 `buttons/cream-flat.png`는 재질 참조, `places/library-higgsfield-v2.png`는 화풍 참조로 사용했다. 따뜻한 아이보리 종이, 갈색 색연필선과 가는 황토색 안쪽 선, 장식 없는 읽기 영역이다. 생성 출력 `exec-19bb79b2-db66-495c-ad43-11e798066f23.png`를 알파 채널 그대로 복사했다(원본 보관 `speech-paper-frame-original.png`, 1536×1024).
  - 2026-10-22 Claude 다시 자름(사용자 제보: 말풍선이 크기에 따라 일그러짐): 원본은 위 52·아래 64·좌우 14px가 투명 여백이고 모서리 곡선이 가로 약 170·세로 약 125px인데, 9조각을 사방 100px로 잘라 모서리 곡선이 변 조각에 걸려 함께 늘어났다. 종이 외곽 (14,52)–(1522,960)으로 잘라 1508×908로 만들고, CSS 조각을 위·아래 150 · 좌우 190px(모서리를 다 담음), 화면 두께 33px·42px(예전과 같은 0.22배), `inset:0`으로 바꿨다(`.bubble::before`, `.office-say::before`·`.oh-say::before`).
  - 같은 날 꼬리 위치도 맞춤(사용자 요청): 종이가 상자 바닥까지 내려와 꼬리가 7px쯤 안으로 올라가 있었다. 꼬리 그림의 열린 윗변(48×30 상자에서 위 3.6px)이 말풍선 아래 테두리(마지막 약 5px)를 덮도록 `bottom:-21px`로 내렸다(설계 시안은 44×28이라 `-19px`).
  - `.bubble::before`의 `border-image`로 **9조각 확장**한다. slice `100`, 표시 테두리 `22px`, 원본 투명 여백을 고려해 `inset:-8px -3px`. 모서리와 선 두께를 유지하고 가운데만 늘린다. 본문 폭은 `min(88%,380px)`이며 화면 높이에 따라 내용만 스크롤한다.
  - 이미지의 반투명한 안쪽 조각 경계에 얇은 선이 드러나지 않도록 `background-clip:padding-box`인 불투명 종이색 바탕을 함께 쓴다(`--bubble-paper`, 기본 `#FFF8E9`). 바깥 투명 모서리는 채우지 않는다. 말풍선 안의 영어·한국어·버튼 영역에는 구분선을 넣지 않고 여백만 둔다.
- `speech-paper-tail-pencil.png` (1585×992, 투명): **현재 적용**. Codex가 내장 `image_gen`으로 편집. 원본 `exec-fe952193-7816-4263-b158-60420c65dc26.png`를 가공 없이 복사해 알파 유지. 직선 삼각형, 거친 갈색 연필 외곽·황토색 안쪽 선, 열린 윗변. 불투명 V 끝 아래 약 80px 여백이 있어 끝이 잘리지 않는다. `.bubble::after`의 48×30px 상자에서 `contain`, `bottom:-14px`로 배치한다. 본체는 그대로 9조각 확장, 꼬리 크기는 고정이다. 원본 색상 구간을 기준으로 축소 후 갈색 선 약 2.5–2.7px(본문 약 2.2px)로 확인했다. Higgsfield·CLI 미사용.
  - 본문과 꼬리 모두 글자·캐릭터·조작 요소가 없는 배경 부품이다. 이름·영어·한국어·버튼은 HTML이므로 콘텐츠를 추가하거나 문장이 길어져도 이미지를 다시 만들 필요가 없다.

### 말풍선 생성 프롬프트

본문(참조 순서: 기존 크림 버튼, 도서관 배경; `transparent_background:true`):

```text
Use case: illustration-story. Create ONE production-ready raster UI asset: an empty expandable speech-panel body for a cozy woodland detective listening game. Reference image 1 is the existing cream paper button material and brown outline. Reference image 2 is STYLE REFERENCE ONLY: warm colored pencil, gouache, subtle paper grain, slightly imperfect ink contours. Draw a single large warm ivory paper speech panel, viewed perfectly flat front-on, landscape 3:2 composition, nearly filling the canvas with only 8px transparent safety margin. Rounded softly irregular rectangle, slightly wavering dark warm brown pencil outline, a fine golden ochre inner rim and gentle warm paper grain. Rounded corners are modest, NOT pill-shaped. Mostly plain very light cream center (#FFF8E9) to read black text over it. Restrained handmade tactile appearance, neither glossy nor photoreal. Outline thin but clear, approximately 7 pixels on a 1024px wide asset. Very subtle shading near edge ONLY, no directional cast shadow. No speech tail on this body asset: the tail is a separate component to be positioned by code. The straight middle parts of all four edges must stay straight enough to stretch, with corner details confined to the outer 80px; this is a nine-slice UI frame. Fully opaque interior, truly transparent outside panel. Absolutely no text, no letters, no buttons, no icons, no ornaments, no scene, no characters, no watermark. Return the asset alone, never a mockup or sheet.
```

꼬리(참조: 생성된 본문; `transparent_background:true`):

```text
Use case: illustration-story. Generate ONE standalone UI speech-bubble TAIL asset that matches the attached cream paper frame exactly. The attachment is only a material/style reference; do NOT reproduce its rectangular frame. This output is only a single small downward-pointing speech tail, isolated on true transparent alpha. Front-on flat view. Shape is a broad gently curving downward triangular paper tongue, slightly leaning to the right, width about twice its height. The upper edge is a straight horizontal OPEN CONNECTION to the speech panel: there must be NO brown outline, NO gold outline and NO shadow across that top edge; just solid warm ivory #FFF8E9 paper all the way to its flat top. The left and right slanted edges and bottom tip have the same dark warm brown colored-pencil contour and fine golden ochre rim as the reference. Cream interior with barely perceptible paper grain, NO gradients to dark brown, no thick shadow. Tail fills almost the whole canvas, with only 8px transparent safety padding; landscape 2:1 canvas. Make it broad enough to read as a speech tail rather than a long spike. No rectangle body, no sheet, no labels, no text, no decorations, no characters, no mockup, no background.
```

### 플랫 삼각형 꼬리 프롬프트

기본 형태 편집(참조: 이전 곡선 꼬리(파일은 지움), 본체; `transparent_background:true`):

```text
Use case: precise-object-edit
Asset type: transparent PNG speech bubble tail, replacement for a woodland detective game's illustrated paper dialog.
Image 1 is the existing tail to replace. Image 2 is ONLY the color, paper grain, brown pencil outline and gold inner rim reference.
User specifically requests a FLAT TRIANGLE: a simple downward-pointing isosceles triangle with perfectly straight left and right diagonal sides meeting at a sharp point. Absolutely NO curved sides, rounded shoulders, rounded tip, bulge, swoosh or droplet. Flat 2D shape, no bevel or shadow.
Opaque pale warm ivory #FFF8E9 interior with very faint paper grain matching the reference body. Thin warm dark brown colored-pencil outer outline and restrained ochre inner rim ONLY along the TWO diagonal sides and bottom point. Top horizontal base must be OPEN, with no visible outline or colored rim across it, so it seamlessly overlaps the body. At mobile display size 40px wide, brown outline should read about 1.2px thick and gold about .8px. Keep the outline geometrically straight while its material has fine colored-pencil grain.
One standalone triangle only on a landscape 2:1 canvas. Top base nearly fills canvas width, begins at 2% canvas height; sharp bottom point at 97% height. Minimal transparent safety padding around silhouette. Preserve true transparent alpha outside triangle, no white halo or stray detached pixels. No bubble rectangle, sheet, text, icons, buttons, background, checkerboard, drop shadow or additional shapes.
```

최종 굵기 편집(참조: 삼각형 꼬리 시안 `exec-f4c5b3fb-e6fa-4e13-b385-b3a5874589b8.png`; `transparent_background:true`):

```text
Precise image edit of the attached flat triangular speech tail.
The ONLY requested change is to TRIPLE the thickness of BOTH colored outline bands. Keep the same straight-sided triangle, sharp point, cream paper color, open top base and transparent background.
IMPORTANT: the current image has only about 43 pixels of brown and 44 pixels of gold along a horizontal scanline through a diagonal side. The result MUST instead have about 130 pixels of BROWN followed by about 125 pixels of GOLD at each side on that horizontal scanline. This means about 90 pixels thickness perpendicular to each diagonal for each color. Make the outline three times bolder than the attached image. NOT a subtle adjustment.
The combined brown and gold contour should take up roughly 30% of the triangle's vertical height at its bottom point, with a much smaller inset cream triangle remaining inside. It may look unusually thick at this large asset scale; that is intentional, since it is displayed at only 40px wide in the UI. Final rendered band widths should each be about 2px, a visible 4px total double border.
Warm dark brown outer band, golden ochre inner band, both strong opaque textured colored pencil. Straight geometry, flat 2D, no rounded edges, shadows, bevel or glossy effects. Do NOT put any horizontal colored line across the open upper base. Triangle nearly fills a landscape 2:1 canvas. Preserve genuine transparent alpha outside the triangle and opaque pale ivory paper inside, with no extra objects, specks, text or background.
```

### 수첩·공용 부품

- `casefile-panel.webp` (728×2206): 노트 패널 배경(2026-10-19 교체). 남색 서류철 위에 크림색 서류 한 장, 오른쪽 위 클립. **사용자가 직접 누끼 딴 그림** `casefile-cutout-original.png`(762×1071)의 빈 여백을 잘라 내고(18,7–746,1071), 아래 y 560–1064 구간을 위아래로 뒤집어 가며 이어 붙여 예전 그림과 같은 세로 비율(가로의 3.03배)로 늘렸다. 서류 위치·머리줄(가로의 21.7%)이 예전 그림과 같아 CSS 수치는 그대로다.
  - 2026-10-23 클립 지움(사용자 요청: 노트 오른쪽 위 UI를 가림): 클립 자리(x 570–640, y 0–135)를 같은 줄의 75px 왼쪽(파란 테두리·종이)으로 덮고 가장자리를 3px 흐리게 섞었다(Pillow).
  - 남색은 나무 바닥·타일·풀밭 같은 따뜻한 배경과 대비되도록 고른 색이다.
  - CSS는 그림 폭 기준 %로 맞춘다: 서류 윗변 7.9%, 머리 띠 높이 13.6%, 서류 폭 6.5%–93.8%. 클립(약 81–86%)을 피해 탭은 오른쪽 22%까지만 놓는다.
- `tab-1.png` … `tab-3.png` (160×148): 인덱스 탭(2026-10-27 교체, 사용자 선택 A). Higgsfield Nano Banana 2.1(1K, thinking high), 노트 종이 윗부분(`casefile-cutout-original.png`의 왼쪽 위를 마젠타 위에 놓은 것)을 참조로 그 거친 연필선과 같은 선으로 탭 6개를 마젠타 위에 한 장 그렸다(job `13d92d57-fc24-4a03-addf-5d9011ae4521`, 원본 `tabs-pencil-a-higgsfield-original.png`, 같은 프롬프트 두 장 중 하나 → 약 3크레딧). `scripts/cut-note-tabs.py`로 윗줄 세 개를 잘랐다: 연필 알갱이 사이로 비친 마젠타는 모양을 메워 선 색으로 칠하고, 선을 조금 굵히고(화면 58px에서 종이 테두리와 비슷한 굵기), 진하기(초록 채널)만 남겨 흰 바탕 위 한 가지 잉크(`#342C2A`, 종이 테두리 색)로 다시 칠하고, 아래 외곽선을 잘라 냈다. 안쪽이 흰색이라 곱하기로 입힌 색이 그대로 보인다.
- `casefile-paper-edge.png` (728×44): 노트 탭(칸막이 종이)용 종이 위 테두리 조각. `casefile-panel.webp`의 y 40–84에서 열마다 종이와 그 바로 위 연필선 2줄만 남기고(그 위·종이 밖은 투명) 잘라 냈다(PIL, 크레딧 없음). 그림의 연필선은 5–7줄로 두꺼워서(폴더에 대고 그은 선) 그대로 얹으면 닫힌 탭 밑에 짙은 띠가 보였다(사용자: 아래 여백 없게). 게임에서 닫힌 탭의 발 위에 같은 크기로 겹쳐 얹는다(독 너비의 5.49%부터).
  - 탭은 서류철 그림(`.dock::before`) 뒤(`z-index:-1`)에 놓여 윗변 너머로 머리만 나온다. 아래 14px은 서류철에 가려지고, 선택된 탭은 더 높이 나온다.
  - 탭 버튼은 이 PNG로 마스크하고 `--tab-bg` 색 위에 곱하기로 겹쳐 색을 입힌다. 선택된 탭은 꿀색(`--honey`)이며 조금 더 높다. 순서대로 1–3번 모양을 돌려 쓴다.

- `corkboard-cork.webp` (512×512, 화면에서 320px 타일): 사건 수첩 코르크판 바탕. Higgsfield Nano Banana 2.1(1K, thinking high), 카페 배경 그림(job `354bb7cb-…`)을 화풍 참조로 한 손그림 코르크 2장 중 고른 것(job `b4aa7ed9-993b-4f17-8c5e-e42688cb7edf`, 원본 `corkboard-cork-higgsfield-original.png`). 반 칸 밀어 낸 사본과 가장자리만 섞어 이음매 없는 타일로 만들었다. 처음 뽑은 사진 같은 코르크(job `96438498-…`)는 사용자가 "너무 리얼하다"고 해 버렸다.
- `corkboard-frame.webp` (804×1093, 투명): 코르크판 나무 액자. 같은 모델, 카페 배경 그림(job `354bb7cb-…`) 화풍 참조로 손그림 나무 액자 2장 중 고른 것(job `60b9f138-bafa-4736-9dd5-53bca97a5ecd`, 원본 `corkboard-frame-higgsfield-original.png`). 마젠타 배경을 로컬에서 지우고 잘랐다. 나무 두께 네 변 약 86px → CSS `border-image` 조각 `86`, 화면 두께 18px, `stretch`. 액자 안쪽 가장자리는 반투명이라 코르크를 액자 밑까지 깐다(`background-clip:border-box`, 바깥 둥근 모서리는 `border-radius:9px`로 자름) — 안 그러면 뒤 종이색이 얇은 흰 선으로 비친다. 처음 액자(job `75a1eb0e-…`, 오리 그림 참조)는 일러스트 느낌이 약하다는 피드백으로 바꿨다.
- `title-sign.webp` (720×474, 투명): 사건 시작 때 내려오는 제목 나무판. nano_banana_2 2k, `corkboard-frame` 화풍 참조 1장(job `615ad4ea-d5f4-4508-b590-b098190e1b65`, 원본 `title-sign-higgsfield-original.png`, 2026-11-19). 흰 배경을 로컬에서 지우고 잘랐다. 테두리 약 44px → CSS `border-image` 조각 `44 fill`, 화면 두께 15px, `stretch`(제목 길이에 따라 늘어나도 테두리 두께 유지).

- `tack-red.webp`, `tack-grey.webp` (116×160): 코르크판 압정. 한 장(`tacks-higgsfield-original.png`, job `4c2a85c0-84ff-490d-a1c2-f1a064906458`)에 빨강·회색을 그려 마젠타를 지우고 반씩 잘랐다. 바늘 끝은 그림 가로 36.3%, 맨 아래 → SVG에서 24×33px로, 그 점이 압정 자리에 오게 놓는다.
- 사건 목록의 빈 서류철 시안 시트(2026-11-25, nano_banana_2_1 1:1 1K, job `8be15b7f-8bfd-4f01-9c55-f6c7ebafb387`, 1.5크레딧, 화풍 참고 `title-sign`·`polaroid-card`). 원본 `case-folders-higgsfield-original.png`(마젠타 배경), 자르기 `scripts/cut-case-folders.py`. 원본의 클립은 끊어져 있어 쓰지 않는다. 잘라 낸 가로·세로 서류철(`case-folder-wide/tall.webp`)은 지웠고 원본 시트만 남김.
- `polaroid-card.webp` (414×528): 사진 카드(사진 칸 없는 빈 폴라로이드 종이). job `68f66e93-f8c8-49b2-9a6e-d0eb3a8a0694`, 원본 `polaroid-card-higgsfield-original.png`. `.polaroid` 배경으로 100%×100% 늘린다(사진 카드 비율이 0.7–0.8로 비슷해 9조각 없이 씀).
- 셋 다 Nano Banana 2.1(1K, thinking high), 카페 배경 그림(job `354bb7cb-…`) 화풍 참조, 마젠타 배경을 로컬에서 지움.

## 튜토리얼 탐정 앞발

- `tutorial-paw.webp`(지금 쓰는 손): 달튼(생쥐 탐정)의 오른손 뒷모습, 주황 털·파란 재킷과 크림 셔츠 소매(사용자 요청 2026-12-14: 다람쥐 손 대신 생쥐 손). 원본 `tutorial-paw-mouse-gemini-original.jpg`(Gemini, 프롬프트 `design/tutorial-paw-mouse-prompt.txt`, 포즈 참조 `design/tutorial-paw-pose-reference.png` + `assets/characters/dalton-point.webp`)를 `scripts/cut-tutorial-paw-mouse.py`로 잘라 긴 변 200px, 손끝이 폭의 25%(안내 화면들이 이 위치로 맞춤).
- 아래 두 줄은 예전 다람쥐 손(더 이상 쓰지 않음).

- 옛 다람쥐 앞발 시트 `pointer-paws-back-higgsfield-original.png`는 달튼 손(`tutorial-paw-mouse-gemini-original.jpg`)으로 바꾼 뒤 휴지통으로 보냄(사용자 승인 2026-12-14).
- `tutorial-paw.png`: 위 시트의 위쪽 가운데 발을 `scripts/cut-tutorial-paw.py`로 자르고 좌우 반전한 오른발(긴 변 200px, 사용자 결정: 오른손 2). 튜토리얼 시연(`TUT_DEMO`)에서 버튼을 누르는 손가락. 손끝은 그림 폭의 25.8%(`PAW_TIP`).

## 제작

- Nano Banana 2.1, 1K, thinking high, 오소리 경사 그림을 화풍 참조(`image_references`)로 사용. 수첩 4:5, 탭 시트 3:2.

## 버튼·아이콘 (2026-10-19)

- `icons-higgsfield-original.png` (1200×896, job `4104e401-…`): 아이콘 12개 시트. 아이콘 12개 중 게임이 쓰는 play, note, magnifier만 `icons/`에 남겼다.
- `buttons-higgsfield-original.png` (1264×848, job `3599eae3-…`): 빈 버튼 시트. 알약 6색(sage·berry·honey·cream·sky·peach, 각각 보통·눌림)과 둥근 버튼 4색을 그렸다. 게임이 쓰는 `*-flat.png` 5색과 `round-cream.png`만 `buttons/`에 남겼다.
  - 문제: 보통 상태 알약 6개는 오른쪽 위 모서리가 각지게 나왔다. 눌린 상태는 온전한 알약 모양이다.
- 제작: Nano Banana 2.1, 1K, thinking high, 오소리 경사 그림을 화풍 참조로 사용. 배경은 마젠타(#FF00FF) 단색으로 지정해 로컬에서 지웠다(마젠타 정도로 알파를 매기고 가장자리 색에서 마젠타를 빼냄). 색은 게임 CSS 토큰(--moss, --berry, --honey, --paper, --sky, --peach)에 맞췄다.
- 적용:
  - 아이콘: 한 번 적용했다가 사용자 판단("안 어울린다")으로 되돌렸다. 게임은 원래의 SVG 선 아이콘을 쓴다.
  - 버튼: `.pill`과 `.tab`에 `border-image`로 `*-flat.png`를 입힌다(조각 `60 62 62 62`, 둥근 끝은 늘이지 않음, 크기 `--bw`). `*-flat.png`는 보통 상태 그림의 왼쪽 절반을 좌우로 뒤집어 붙여 만든 평평한 알약이다(각진 오른쪽 위 모서리를 없앰, 279×125 안팎). 입체감 있는 눌린 상태는 사용자가 별로라고 해 쓰지 않는다. 색: 기본 cream, `.big` berry, `.green`·`기록 완료` sage, 힌트·열린 Note honey, 켜진 토글 sky. 둥근 버튼은 cream만 쓴다(사건의 열쇠 ▶).

## 손그림 아이콘 v2 (2026-10-20)

- `icons-v2-higgsfield-original.png` (1024×1024, job `782fc121-af0e-4cb5-ae70-245350d74452`): 3×3 시트 — 돋보기, 카메라, 도토리 / 오소리 경사, 두더지 부인, 여우 피오나 / 너구리 레이, 토끼 로지, 오리 아저씨.
- 사용자 요청: 이전 아이콘(위 `icons/`)은 외곽선이 얇아 잘 안 보였다 → 굵은 갈색 외곽선(1024px 기준 약 14px), 노트(서류철)와 어울리는 색연필 화풍.
- 제작: Nano Banana 2.1, 1K, thinking high, 1.5크레딧. 참조: `notebook-v2-nobg.png`(화풍, 지금은 지운 수첩 그림) + 여섯 인물 `characters/<id>-higgsfield.png`(생김새). 마젠타 배경.
- 자르기: 마젠타 정도로 알파를 매기고 가장자리 색에서 마젠타를 빼낸 뒤, 칸이 아니라 이어진 덩어리(8방향)별로 잘라 정사각형 여백 4px를 두고 160×160으로 줄였다 → `icons-v2/<이름>.png`. 토끼 귀가 윗줄 칸까지 올라가 있어 칸 자르기는 쓰지 않는다.
- 적용: 증거 탭 카메라(`cameraIcon`, 30px), 힌트 도토리(`acorns()`, 17px), 작은 얼굴 전부(`miniSVG()`의 `FACE_ICONS`; 둥근 `.mini` 틀 안에서는 아래로 8% 내리고 1.06배).
`icons-v2/cheese.png`·`.webp`(160×160, 2026-12-10): 게임 재화 치즈(예전 도토리, 달튼이 생쥐가 되어 바꿈, 사용자 요청). 원본 `icons-v2-cheese-higgsfield-original.png`(Nano Banana 3, 2K, job `43b25115-c1aa-4d35-a7ce-9dd899496bbf`, 0.75크레딧, 위 아이콘 시트 `782fc121`을 화풍 참조, 마젠타 배경, 사용자 OK) → `scripts/cut-cheese-icon.py`(마젠타로 알파, 가장자리 마젠타 빼기, 여백 4px, 160). 치즈 칩·가격표·보상 날아가기·신분증 도장에 쓴다. `icons-v2/acorn.*`는 이제 쓰지 않는다.

`icons-v2/hoot.png`(160×160)는 별도 생성 없이 `characters/hoot-higgsfield.png`의 머리·어깨를 잘라 줄인 그림이다. 추리 인물 선택창의 Professor Hoot 얼굴로 쓴다(`DEDUCE.people`, `deducePic()`).

`icons-v2/pending.png`(160×160)은 아직 그림이 없는 인물(소풍 사건의 벤·미아와 올리·노라)의 임시 얼굴이다. Claude가 PIL로 그린 크림색 머리·어깨 점선 실루엣이며 크레딧을 쓰지 않았다. 그 인물의 Higgsfield 아이콘이 생기면 `FACE_ICONS`에 id를 넣고 이 그림은 쓰이지 않는다(`faceSrc()`).

## COMPLETE 도장·별 (2026-10-20)

- `complete-stamp.png` (900×332, 투명): 사용자 요청으로 `수사완료` 한글 도장을 영문 `COMPLETE` 도장으로 교체. Nano Banana 2.1(1K, thinking high, 16:9), 참조: 이전 한글 도장 `investigation-complete-stamp.png`(모양, 지금은 지움) + `notebook-v2-nobg.png`(화풍, 지금은 지운 수첩 그림). job `f656df82-84d3-447a-a9f1-29b1bfe258de`, 원본 `complete-stamp-higgsfield-original.png`. 마젠타 배경을 지우고(테두리 중앙값을 배경색으로 잡아 알파·색 분리) 잉크 영역으로 잘라 가로 900px로 줄였다. 복습 1단계 서류(`.rv-file img`)에 쓴다. 이전 `investigation-complete-stamp.png`는 미사용 보관.
- `star.png`, `star-empty.png` (160×155, 투명): 얻은 별 / 못 얻은 별. 같은 모델, 참조: 아이콘 v2 시트(job `782fc121-…`) + 노트 화풍. job `1d60cfdf-9737-437c-ac15-91b7f5f8aad5`, 원본 `stars-higgsfield-original.png`(왼쪽 금색, 오른쪽 베이지). 반씩 잘라 마젠타를 지웠다. 사건 목록 사진 카드(`.case-stars img`, 16px)와 복습 1단계(`.rv-stars img`, 50px)에 쓴다.
- 두 장 합계 3크레딧.

## 닫기 버튼 (2026-10-20)

- `close-button.png` (128×128, 투명): 지도·증거 서랍·문법 노트·홈에서 연 복습 창·범인 선택 창의 공용 닫기. 사용자 요청으로 Higgsfield 제작. Nano Banana 2.1(1K, thinking high, 1:1, 1.5크레딧), 참조: 아이콘 v2 시트(job `782fc121-…`) + 노트 화풍. job `4cb64d76-b816-4afd-8f7b-0b75a0e89e8d`, 원본 `close-button-higgsfield-original.png`. 둥근 크림 종이 + 굵은 갈색 테두리 + 갈색 X. 마젠타를 지우고 잘랐다. `.close-button` 배경(42px), 갈색 그림자·누를 때 1px 이동 공용. 문법 노트는 오른쪽 위에 배치하며 모두 화면별 접근성 이름을 둔다. 재사용 확장에는 추가 생성·크레딧 없음.

## 튜토리얼 그림

- `index.html`의 `TUT` 6장에 쓰는 인라인 SVG 조합. Codex가 현재 플레이 방식에 맞춰 구성했다. 새 비트맵 생성·기존 이미지 가공·추가 크레딧 사용 없음.
- 공용 `buttons/*-flat.png`, `casefile-panel.webp`, `icons-v2/camera.png`·`acorn.png`, `magnifier-paper.png`와 기존 인물·장소 그림을 그대로 참조한다. 심문 게이지는 크림/갈색 종이 외곽과 꿀색 채움으로 그린다. 노트의 네 버튼 배치, 단어 터치 후 빈칸으로 이동, 증거 획득 장소·듣기·해석, 파출소 심문을 안내한다.
- 정답·범인·핵심 증거를 보여 주지 않는다. 빈칸 예문은 사건과 무관한 문장이며 증거 사진은 카메라 아이콘으로 대신한다. 원본 이미지의 출처는 각 그림 항목을 따른다.

### 연필선 삼각형 꼬리 편집 프롬프트

내장 `image_gen`, `transparent_background:true`. 1차 편집은 이전 직선 꼬리 + 본체를 참조해 끝 아래 투명 여백과 온전한 V 끝을 생성했다(`exec-e51ecd10-8f3f-4313-bae5-d83a2d072c99.png`). 최종 편집의 참조 순서는 1차 꼬리(수정 대상), 본체(재질 참조)다.

```text
EDIT IMAGE 1 ONLY. Keep its complete triangular V point, exact overall triangle dimensions and open unoutlined top edge, transparent canvas and generous transparent safety space beneath its pointed tip. Image 2 is only the material reference. The most important change is dramatic THICKENING of the DARK BROWN OUTER CONTOUR on both diagonal sides: make the dark brown band THREE TIMES its existing normal perpendicular thickness, roughly 110-130 pixels thick at the source image's current width around 1600 pixels. It will be displayed only 44px wide, so without this extreme source thickness it becomes a thin hairline. This is a deliberately very bold chunky hand-drawn dark brown pencil/crayon V stroke, NOT a slender elegant outline. Grow the dark stroke inward into the cream area, so the exterior triangle size and the fully intact pointed tip do not change. Also thicken the muted golden ochre inner rim to 1.5 times its current width but keep dark brown dominant, not orange. Make the outline visibly imperfect and coarse: broad pencil marks, irregular pressure, small wavers around the straight underlying triangular geometry, slightly rough ragged pencil edges; NOT parallel ruler-cut vector bands. Cream interior remains warm pale #FFF8E9. No horizontal line at top. No curve in overall triangular silhouette, no round droplet, no flat cutoff at the V tip. Keep at least 100 pixels of transparent margin below the V point, no cropping. Do not add any object, any rectangle, any whole speech bubble, text, icon or cast shadow. One isolated transparent TAIL asset. The large brown band is essential; change it substantially, not subtly.
```

## 종이 심문 게이지

- 사용자 요청으로 같은 페이지의 종이 버튼·말풍선과 맞춘 디자인. 외곽은 CSS 2px 갈색 선·비대칭 둥근 모서리, 바탕과 진행 채움은 기존 `buttons/cream-flat.png`·`honey-flat.png`의 가운데 질감을 확대해 쓴다. 높이 36px로 뒤로 버튼과 맞추고, 내부 16px 채널의 꿀색만 진행률에 따라 표시한다. 숫자·칸 구분·바깥 그림자는 없다.
- `magnifier-paper.png` (1254×1254, 투명): Codex가 내장 `image_gen`으로 제작. 출력 `exec-dd3a8872-2ceb-4d40-9677-55cf2c687ab2.png`를 가공 없이 복사해 알파 유지. 크림 종이 렌즈·차분한 손잡이·갈색 연필선, 무광. 실제 표시 상자는 34px. Higgsfield·CLI 미사용, 추가 Higgsfield 크레딧 없음. 참조: `close-button.png`(갈색 손그림 선), `speech-paper-frame.png`(종이 재질).
- UI 구조는 `.gauge-track` → 아이콘 + `.gauge-meter` → `.gauge-fill`이고, 종이 외곽·아이콘은 고정한 채 채움만 clip-path로 표시한다. 튜토리얼 마지막 그림도 같은 아이콘/색으로 구성한다.

생성 프롬프트(`transparent_background:true`):

```text
Use case: illustration-story. Asset: ONE small magnifying-glass UI ICON on true transparent alpha for the progress gauge of a cozy paper storybook detective game. Images 1 and 2 are STYLE references only (dark brown hand-drawn X on cream paper and the speech paper frame). Do not reproduce their circular button or rectangular panel. Draw a simple magnifying glass, round lens at upper left, short diagonal handle to lower right, front-on flat paper-cut illustration. Warm DARK BROWN #4A3628 broad rough colored-pencil contours with slight pressure variation and paper grain, clear at just 26px displayed size. Source contour should be approximately 70-90px wide in a 1024px image so it remains around 2px at final small size. Lens is matte IVORY #FBF4E6 paper, not blue glass, no glass shine, no white reflection dots. Handle is a flat muted tan/cream with brown sketch contours, NOT glossy wood. Very simple restrained two-tone cream and brown appearance, matching the existing hand-drawn close/back paper buttons. NO gold metallic rim, NO blue, NO highlights, NO bevel, NO gradients, NO cast shadow, NO circular badge background, NO extra ring framing the entire icon, NO text, NO other objects. Keep lens and handle complete with at least 8 percent truly transparent margin on all sides, use about 80 percent of the square canvas for the icon. Coarse pencil edge irregularity should survive reduction; underlying circular lens geometry remains easy to recognize. Output this single isolated icon only, not a whole gauge, not a mockup, not a sprite sheet.
```

## 탐정 신분증·얼굴 (Claude 제작, 2026-10-22, 게임에는 아직 미적용)

- `detective-id-card.png` (1143×747, 투명): 탐정 이름 짓기 화면의 빈 신분증(왼쪽 위 도토리, 왼쪽 사진 칸, 오른쪽 빈 줄 세 개, 오른쪽 아래 도장 동그라미). Nano Banana 2.1(1K, thinking high, 3:2, 1.5크레딧), 화풍 참조 아이콘 v2 시트(job `782fc121-…`). job `ff14130a-afef-447c-bded-ba767b186f49`, 원본 `detective-id-card-higgsfield-original.png`. 마젠타를 로컬에서 지우고(가장자리 색 분리) 잘랐다.
  - 칸 위치(그림 대비 %): 사진 칸 left 11.3 · top 24.9 · w 29.6 · h 50.6 / 줄 x 47.5–90, 바닥선 y 37.1·49.8·62.5 / 도장 동그라미 중심 (85.1, 77.5), 지름 w 12.6.
- `icons-v2/detective.png` (160×160): 탐정 얼굴 아이콘. `characters/detective-higgsfield.png`에서 (95,15)–(465,385)를 잘라 줄였고, 왼쪽 아래 돋보기 테두리는 지웠다(크레딧 없음).

## 홈 메뉴 아이콘 (2026-10-23)

- `nav-icons-higgsfield-original.png` (1264×848, job `2ba9fd48-3269-4795-9c52-f945c8a0ea47`): 3×2 시트 — 동그란 나무 문, 돋보기, 펼친 책 / 다람쥐 탐정 얼굴, 탐정 모자, 나무 문 + 등불.
- 사용자 요청: 홈 메뉴 아이콘을 앱 일러스트와 같은 화풍으로, 지금 아이콘보다 더 단순하게. 사건 = 돋보기, 홈 = 동그란 나무 문(탐정사무소), 마이 = 다람쥐 탐정 얼굴 또는 탐정 모자.
- 제작: Nano Banana 2.1, 3:2, 1.5크레딧, 마젠타 배경. 참조 그림 없이 글로만 화풍을 지정했다(그래서 탐정 얼굴이 실제 탐정 그림과 조금 다르다).
- 자르기: `scripts/cut-nav-icons.py` — 마젠타 정도로 알파, 가장자리에서 마젠타를 빼고, 칸마다 그림만 잘라 정사각형 여백을 두고 160×160 → `nav/<이름>.png`.
- 사용처: 게임 메뉴(`.nav`, `.hn-ic`). 이 시트에서는 사건 돋보기·학습 책·마이 탐정 모자만 쓴다. 나무 문은 사용자가 직관적이지 않다고 해 집(아래 시트)으로 바꿨고, 다람쥐 얼굴·문 + 등불은 고르지 않았다(시트 원본에는 남아 있음).
- `nav-icons-2-higgsfield-original.png` (1264×848, job `cd4840ad-c696-42db-bb34-9b5829edc4f6`): 3×2 시트 — 집, 굴뚝 오두막, 나무 집 / 지도, 수첩 + 연필, 덮인 공책. 위 시트를 화풍 참조로 붙여 같은 결로 그렸다(Nano Banana 2.1, 1.5크레딧). 쓰는 것: 집 `home-house`(홈), `map`·`note`(사건 안 `지도`·`Note`).
- 자르기 문턱: 마젠타 정도 60–170 사이에서 알파가 줄고, 아이콘 범위는 알파 64 넘는 픽셀로 잡는다(시트 가장자리의 옅은 줄을 버리려고).
- `nav-icons-3-higgsfield-original.png` (1264×848, job `d57134fe-6a13-4afa-a8ee-efe7a1888f8f`, 2026-11-10): 소지품 칸 아이콘 후보 3×2 — 어깨 가방, 손잡이 가방, 끈 주머니 / 나무 상자, 배낭, 돋보기 든 가방. 지도·노트 시트(`cd4840ad-…`)를 화풍 참조로, Nano Banana 2, 1K, 마젠타 배경, 1.5크레딧. 어깨 가방만 `nav/bag-satchel.png`로 잘라 소지품 칸에 쓴다(나머지 후보와 시안은 지움).

## 이번 사건의 열쇠 종이 (2026-10-26)

- 사용자 요청: 사건의 열쇠 화면(모눈 종이 + 열쇠 카드 + 색 쪽지)을 게임 일러스트 화풍으로. Claude 제작, Nano Banana 2.1, 크레딧 약 3(1.5 × 2장).
- `casekey-pieces-higgsfield-original.png` (1264×848, job `b824d795-353a-49b3-90a6-2e4dbd276eae`, 3:2): 마젠타 바탕에 빈 크림 카드, 노랑·하늘·분홍 긴 쪽지(오른쪽 끝 말린 귀퉁이), 마스킹 테이프 두 조각. 참조: 아이콘 v2 시트(job `782fc121-…`) + 폴라로이드 카드(job `68f66e93-…`).
- `graph-paper-higgsfield-original.png` (1024×1024, job `2ddbcb24-d472-41d4-a350-03f69bcc6108`, 1:1): 손그림 모눈 종이 한 장(마젠타 위, 칸 약 50px). 참조: 폴라로이드 카드.
- `scripts/cut-casekey-pieces.py`로 `casekey/`에 잘라 냄: `card.webp`(539×194, 절반 크기, 9조각 `border-image` 20 → 12px), `note-yellow/blue/pink.webp`(632×110, 조각 22 54 22 22 → 11 26 11 11px, 오른쪽은 말린 귀퉁이까지), `tape.webp`(405×122, 쪽지 위 58×18px, 위 조각 하나만 씀), `graph-paper.webp`(352×352 타일: 원본 x 238–635, y 286–688 = 가운데 8×8칸을 연필선 사이에서 잘라 이음매에서 선이 이어짐, 화면 176px 반복 + 옅은 크림 덧칠).

## 인물 부르는 표시 (2026-10-26)

- `nudge-bang.png` (182×200, 투명): 장소에서 오래 가만히 있을 때 물어볼 게 남은 인물 머리 위에 뜨는 크림 말풍선 속 빨간 느낌표(사용자 결정). Claude 제작, Nano Banana 2.1(3:2), 참조: 아이콘 v2 시트(job `782fc121-…`) + 메뉴 아이콘 2 시트(job `cd4840ad-…`).
- 원본 `nudge-bang-higgsfield-original.png` (job `ad920057-7b41-4812-bcb7-9fece326cb5c`): 3×2 느낌표 6종 중 위 가운데. `scripts/cut-nudge-marks.py`로 마젠타를 지우고 잘라 긴 변 200px. 함께 그린 화살표 6종(job `aeb76a38-…`)과 다른 느낌표는 고르지 않았다. 두 장 크레딧 약 3.

# 추리 보드 크레용 X (`crayon-x-1.png`, `crayon-x-2.png`)

- Claude Code 제작(2026-10-28, 사용자 요청: 크레용으로 그린 듯한 X, 1장만): Nano Banana 2.1 · 1:1 · 1K · thinking high, 흰 종이 위 벽돌색(#A4352C) 크레용 X 두 획(job `09da62d6-a999-49fe-9352-16ba2cc866e2`, 원본 `crayon-x-higgsfield-original.png`, 약 1.5크레딧).
- `scripts/cut-crayon-x.py`: 흰색에서 먼 정도로 투명도를 만들고(흰 기운을 뺀 색), 픽셀을 가까운 획에 나눈다. 첫 획(왼쪽 위 → 오른쪽 아래)은 교차점을 포함한 띠 전체를 가진다. 두 장을 같은 정사각 영역(원본 (70,66)–(962,958))에서 240×240으로 줄였다.
- 게임에서는 두 장을 겹쳐 두고 `clip-path` 삼각형을 각 획 방향으로 넓혀 한 획씩 그린다(`.ded-x`).

# 추리 보드 O·X 포스트잇 (`deduce-note-3.webp`)

- Claude Code 제작(2026-11-13, 사용자 요청: 이 화면에서만 쓸 포스트잇): Nano Banana 2 · 3:4 · 1K, 열쇠 카드 조각(job `b824d795-…`) 참조, 마젠타 위 빈 노란 포스트잇 4가지(job `a13e98e2-c659-427b-9c18-f7df4cb67649`, 원본 `deduce-notes-higgsfield-original.png`, 1.5크레딧): 1 접착 띠 · 2 말린 귀퉁이 · 3 아래가 들뜬 그늘 · 4 물결 테두리. 사용자가 3번 고름.
- `scripts/cut-deduce-notes.py`로 잘라 냄(마젠타 빼기는 `cut-casekey-pieces.py`와 같음). 게임은 3번만 쓰고, 9분할 32 50 90 50(원본 px) → 14 20 36 20px.

# 추리 보드 가는 크레용 X (`crayon-x-thin-1.png`, `crayon-x-thin-2.png`)

- Claude Code 제작(2026-11-13, 사용자 요청: O·X 포스트잇의 X가 O보다 너무 두꺼움): Nano Banana 2 · 1:1 · 1K, 크레용 O 원본(job `6f432f4d-…`)을 참조로 같은 굵기의 X(job `c0249aa1-0efd-4de5-9b1e-424fc0a4a41d`, 원본 `crayon-x-thin-higgsfield-original.png`, 1.5크레딧).
- `scripts/cut-crayon-x-thin.py`: `cut-crayon-x.py`와 같은 방식(획 중심선만 이 그림에 맞춤, 종이가 조금 회색이라 투명도 48 아래는 버림). 추리 보드 O·X 포스트잇(`.ded-mk.x`)에만 쓰고, 용의자 사진 위 X(`.ded-x`)는 예전 두꺼운 X 그대로.

# 추리 보드 크레용 동그라미 (`crayon-o-1.png`, `crayon-o-2.png`)

- Claude Code 제작(2026-10-28, 사용자 요청: X처럼 크레용 느낌, 아래에서 시작하는 획): Nano Banana 2.1 · 3:4 · 1K · thinking high. 첫 판(job `d31582f9-772c-413e-8eb7-90a7e3656ce8`)은 위에 X처럼 겹친 획이 생겨 버리고, 아래 왼쪽에서 시작해 아래에서 끝이 겹치는 한 획으로 다시 그림(job `6f432f4d-1cda-496e-aa3f-8e293246bf42`, 원본 `crayon-o-higgsfield-original.png`). 두 장 약 3크레딧.
- `scripts/cut-crayon-o.py`: 흰색에서 먼 정도로 투명도를 만들고, 아래쪽 두 획 중 안쪽(끝 획, x 265–600, 따라 그린 경계선 위)을 `crayon-o-2.png`로, 나머지를 `crayon-o-1.png`로 나눈다. 원본 (121,79)–(780,1116)을 200×315로 줄였다. 고리 가운데가 잘라 낸 그림의 50%·50%다.
- 게임에서는 80×100 상자에 늘려 겹치고, 원뿔 마스크로 시작 각도(205°, 끝 획 211°)에서 시계 반대 방향으로 드러낸다(`.ded-o`).

# 철자 금고 (`safe-closed.png`, `safe-open.png`)

- Claude Code 제작(2026-11-23, 사용자 요청: 사건판 금고를 사건 사진만큼 크게, 그림으로): Nano Banana 2.1 · 16:9 · 2K, 그림체 참고 `assets/props/ball-basket.png`. 한 장에 닫힌 금고(왼쪽)와 문이 열린 금고(오른쪽, 안에 단어 카드와 별)를 나란히 그림(job `3562f58e-d65e-432e-8169-12cd344c6f7f`, 원본 `safe-higgsfield-original.png`, 약 2크레딧). 배경 제거(job `63a21025-615f-4eab-a23e-2daf71997c73`, `safe-cutout-original.png`).
- `scripts/cut-safe.py`: 누끼를 반으로 나눠 그림 둘레에 맞게 자르고 폭 400으로 줄인다.
- 게임: 사건판 5번째 사건마다 나오는 금고(`.safe-node .sn-box`). 다 푼 금고는 열린 그림.

## 미니게임 그림 (Claude 제작, 2026-11-23)
- 철자 자물쇠: Nano Banana 2.1 16:9 2K, job `3854cbc4-5032-454f-a115-443750f9d371`, 참조 `safe-closed`(media `6d860c34-db85-492f-9de7-f28b20e57c51`), 마젠타 배경, 닫힌·열린 황동 번호 자물쇠(가운데 빈 창) → `padlock-higgsfield-original.png` → `scripts/cut-padlock.py` → `padlock-closed.webp`·`padlock-open.webp`(600×722, 창 left .160 top .626 right .838 bottom .771).
- 도토리 저금통(2026-12-10부터 안 씀: 재화가 치즈로 바뀌고 저금통 없이 칩, 사용자 C안): job `9f78d2a5-082d-4d88-989d-b619dccb950b`(같은 참조), 유리 단지 빈·반·가득 → `acorn-jar-higgsfield-original.png` → `scripts/cut-acorn-jar.py` → `acorn-jar-0/1/2.webp`(300×417).
- 단어 짝맞추기 아이콘 시안: job `57740533-938e-4db3-b7bd-9801816e569b`(같은 참조), 메모판·퍼즐·집게 카드·수첩 → `match-icons-higgsfield-original.png` → `scripts/cut-match-icons.py` → 아이콘 4장(고르지 않고 시안은 2026-12-09에 지움. 다시 보려면 스크립트로 원본에서 다시 자름).
- 철자 자물쇠 보물상자(2026-11-23): Nano Banana 2.1 3:4. 넓은 상자 닫힘 job `0fc816a6-ac01-4e53-930b-248b470147bc`(문고리 판 `chest2-closed-higgsfield-original.png`, 안 씀) → 걸쇠판·꺾쇠로 편집 job `a013f07f-900d-45cc-95cc-501cc137303e` → `chest3-closed-higgsfield-original.png`; 빛만 나오는 열림 job `4e7e3802-3647-4e81-8db0-c36fb64db583` → `chest2-open-higgsfield-original.png`. `scripts/cut-chest.py` → `chest-closed.webp`·`chest-open.webp`(896×1200 그대로)·`chest-staple.webp`(꺾쇠만, 그림 x 436–460·y 676–747). 처음 만든 세로로 긴 상자 앞면(job `3dad7808-…`, `9cd336f7-…`) `chest-closed/open-higgsfield-original.png`와 문고리 덮개 `chest-ring.webp`는 안 씀(지울지 승인 대기).
- 자물쇠 효과음(2026-11-23, `audio/`): Higgsfield Mirelo SFX 2초, 열림 job `58480079-e31d-4789-b221-d691d9ba66f9`, 안 열림 job `927fc282-ea37-4d32-92fa-6649543fa3eb` → `audio/lock-open/fail-higgsfield-original.mp3` → 잘라서 `lock-open.mp3`(0.4초)·`lock-fail.mp3`(0.75초, -3dB).
- `case-page-folder.webp`(630×688)·`case-page-paper.webp`(541×689, 투명): 사건 페이지(시안 4-C)의 열린 서류철 뒷판(위쪽 왼편에 높은 인덱스 탭, 한 겹)과 매끈한 크림 종이. 사용자 요청으로 얇은 갈색 테두리. 모두 nano_banana_2_1 16:9 1K, 장당 1.5크레딧. v1(job `37bd5ce8-5e82-4a59-a7fd-798df22ad1b0`, `case-page-folder-higgsfield-original.png`): 서류철에 앞판 선이 있어 탭이 2단처럼 보이고 종이 가장자리가 구불구불해 둘 다 안 씀. v2(job `205d57a8-a8e6-4d18-881e-fc556522e01f`, `case-page-folder-v2-higgsfield-original.png`): 종이만 씀(서류철은 탭이 옆에 나옴). v3(job `4d8f3e91-64b1-40b6-8b01-8c07d6e421f6`, `case-page-folder-v3-higgsfield-original.png`): Claude가 PIL로 그린 모양 밑그림(위 탭 + 몸통 한 겹)과 v2 종이를 참조로 넣어 서류철만 그림. 자르기 `scripts/cut-case-page-folder.py`. 시안에서는 9조각 `border-image`(서류철 130 30 30 420, 종이 28)로 늘려 쓴다.
- `stamps/mission-clear-red.webp`: 해결한 사건·끝낸 훈련 서류철의 도장. `stamps-higgsfield-original.png`(nano_banana_2_1 16:9 2K, job d2b4be43, 도장 12개)의 MISSION CLEAR를 빨강으로(`scripts/cut-stamps.py`). 다른 11개는 시안에만 쓰고 지움(원본 시트에 남아 있음).
- 단어 짝맞추기 압정·감긴 실(2026-11-27, 사용자 요청: 압정에 실이 감긴 느낌, 압정 옆면이 덜 보이게): Nano Banana 2.1 16:9 2K, job `f10021a8-507a-4131-94c2-7a2712edd8e5`, 2크레딧 → `match-pins-higgsfield-original.png`(위에서 본 빨간 압정 4 · 실 감긴 압정 4(끝이 오른쪽·왼쪽·위·아래) · 꼬인 실 곧은 것·처진 것) → `scripts/cut-match-pins.py` → `match/pin.webp`(120)·`pin-wound-r.webp`·`pin-wound-l.webp`(160×107, 압정 머리 중심 약 (53,46)·(97,47), 실 끝 (158,36)·(1,36))·`thread.webp`(600×21), 실 끝을 둥글게 잘라 낸 `pin-wound.webp`(106, 시안에서 실 위에 얹음). 시안 `design/match-drag-options.html`에서 씀(게임 미적용).

## 마이 페이지 배지·아이콘 (2026-11-30)

- `rank-badges-higgsfield-original.png` (1024×1024, job `bed5f49f-fb2e-4a15-bc96-cf1e39852668`, Nano Banana 2.1 1:1, 1.5크레딧): 탐정 계급 메달. 4개를 부탁했는데 6개(3×2)로 나와, 점점 화려해지는 넷을 씀 → `me/rank-1.webp`(왼쪽 위, 견습) · `rank-2`(가운데 위, 탐정) · `rank-3`(왼쪽 아래, 베테랑) · `rank-4`(오른쪽 아래, 수석), 200×200.
- `me-icons-higgsfield-original.png` (1024×1024, job `ac53bb50-c23a-4619-93d1-93c02d067cec`, 같은 모델, 1.5크레딧): 3×3 아이콘 → `me/folder`·`bookmark`·`pencil`·`clock`·`music`·`speaker`·`turtle`·`rabbit`·`check.webp`, 128×128.
- 둘 다 화풍 참조: 아이콘 v2 시트(job `782fc121-…`) + 메뉴 아이콘 2 시트(job `cd4840ad-…`), 마젠타 바탕. 자르기 `scripts/cut-me-icons.py`.
- `me-parts-higgsfield-original.png` (1024×1024, job `7a549fbe-96c6-4dc2-a742-890ad65da8d8`, 같은 모델·참조·마젠타 바탕, 1.5크레딧, 사용자 요청: 그래프·버튼도 일러스트 느낌): 빈 홈 / 꿀색 채움 막대 / 칩 2색 / 그래프 막대 3개 / 갈색 말풍선 / 연필 바닥선 → 반 크기로 `me/groove`·`fill`·`chip`·`bar`·`bar-today`·`tip`·`baseline.webp`(호박색 칩과 옅은 막대는 안 씀). 9조각 늘이기로 마이의 스위치·진행 막대·요일 그래프에 씀. 자르기 `scripts/cut-me-parts.py`.

## 일러스트 UI 부품 (2026-12-03, Claude)

- `ui-parts-v2-higgsfield-original.png` (nano_banana 16:9 2K, 2크레딧, 참고: 닫기 X 버튼·종이 패널·라벨·도토리 카드, 마젠타 바탕): `scripts/cut-ui-parts.py` → `parts/back`·`btn-cream`·`btn-green`·`btn-honey`·`title`·`tape`·`sticky`·`streak.webp`. v1(`ui-parts-v1-…`, 카페 배경 참고, 2크레딧)은 배경이 섞여 안 씀.
- `parts/disc.webp`: back의 `<`를 cv2 inpaint로 지운 빈 원판(돋보기 힌트·철자 쓰기 돋보기·Q 머리표).
- `parts/panel-wide.webp` (1073×384): 사용자 라벨 시트 `paper-labels-higgsfield-original.png`(job `b824d795`)의 넓은 종이 카드를 원본 크기로 자름. 팝업·철자 쓰기 판. `parts/panel-top.webp` (1039×300): 그 양옆·아래 테두리를 자른 것(`scripts/cut-drawer-panel.py`), 서랍 판.
- `panel-paper-higgsfield-original.png`(job `68f66e93`): 예전 세로 종이 판 원본. 지금은 안 씀.
- `arrows-v1-higgsfield-original.png` (2크레딧, 닫기 X 버튼 참고): 화살표 8종 시트. `scripts/cut-arrows.py`로 꼬리 화살표만 `arrows/arrow-tail.webp`(장소 좌우 이동·문 화살표).

## 신분증 (2026-12-04)
- `idcard/idcard-frame-higgsfield-original.png`(3:2 2K, 2크레딧, job `93fa7d71`, 참조 `ff14130a`·`b824d795`): 9조각용 빈 창 신분증 테두리(왼쪽 위 도토리, 오른쪽 아래 도장 동그라미). Claude 제작. `idcard/idcard-frame-filled-user.png`: 사용자가 그 안쪽을 채운 그림(다운로드 폴더에서 가져옴). `scripts/cut-idcard.py` → `idcard/idcard-frame.webp`(2286×1494, 바깥 투명; 9조각 340 536 544 330).
- `idcard/idcard-bgs-higgsfield-original.png`(3:2 2K, 2크레딧, job `ce98a557`, 참조 `68f66e93`): 사진 배경 6종 시트 → `idcard/bg-paper|honey|leaves|stars|park|wood.webp`(둥근 모서리 안쪽으로 잘라 720 이하). 나무결(wood)은 2026-12-23 사용자 요청으로 꾸미기 목록에서 뺐고 파일만 남아 있다.
- `idcard/stamp-paw-higgsfield-original.png`(1:1 2K, Nano Banana 3, 약 0.75크레딧, job `231ab57e-cd38-4069-808f-ad13cfeb960e`, 참조 `ff14130a`, 2026-12-10): 사원증 도장 — 빨간 잉크 둥근 테 안에 생쥐 발자국(사용자 선택 "생쥐 발자국으로", 예전: CSS 빨간 테 안의 재화 아이콘) → `scripts/cut-idcard-stamp.py` → `idcard/stamp-paw.png`·`.webp`(240×240).
- `idcard/photo-box.webp`(356×396, 9조각 20)·`idcard/underline.webp`(500×22): 예전 신분증 `detective-id-card.webp`의 사진 칸 선과 밑줄을 선만 남겨 자른 것(사용자 요청: 그대로 유지).
- `brand/logo-temp.svg`: 사용자가 만든 임시 브랜드 로고(Detective Dalton, 사용자 제공 2026-12-08). 시작 화면에는 같은 그림을 `index.html`에 인라인으로 넣어 글자별로 움직인다. `design/logo-temp.svg`는 시안용 사본.
- `case-locked-mark-gemini-original.jpg`: Claude 제작(2026-12-11), 제미나이 API Nano Banana 3 2K, 약 ₩90. 잠긴 사건 사진 뒷면의 손그림 "?". → `case-locked-mark.webp`(480×320, `scripts/make-locked-mark.py`: 물음표를 0.8배로 줄이고 둘레는 원본 종이로 채움, 채도 0.55·밝기 0.96으로 서류철에 맞춤).
- `pick-elements-gemini-original.jpg`: Claude 제작(2026-12-11), 제미나이 API 2K. 흰 바탕 수채 요소 시트(발자국·별·반짝이·치즈·도토리 등). → `pick-pattern.webp`(캐릭터 고르기 화면 흐르는 타일, 수채 종이 + 발자국 2·도토리 2·별 3·치즈, `scripts/make-pick-pattern.py`).
- `assets/poster/poster-parts-gemini-original.jpg`: Claude 제작(2026-12-11), 제미나이 API Nano Banana 3 2K 3:2, 약 ₩90, 프롬프트 `design/lost-child-poster-prompt.txt`. 포피 사건 전단 조각(같은 자세의 고양이 털 4, 모자 4, 목도리 4)을 파란 바탕에서 잘라 `assets/poster/fur-0..3`·`hat-0..3`·`scarf-0..3.webp`(0이 포피의 것). 게임이 `case-page-paper.webp` 종이 위에 겹쳐 그린다(`POSTER_KIT`·`POSTER_HAT`·`POSTER_SCARF`).
- `assets/poster/poster-furs-v2-gemini-original.jpg`: Claude 제작(2026-12-11), 제미나이 API Nano Banana 3 3:2 2K, 약 ₩90, 프롬프트 `design/lost-child-poster-furs-prompt.txt`, 참조 `fur-0.webp`(자세)·`poppy-higgsfield.webp`(옷). 포피처럼 크림색 스웨터 원피스·갈색 부츠를 입고 꼬리를 내린 고양이 넷(털 무늬는 전과 같음). `scripts/cut-poster-furs.py`가 귀 폭·머리 위를 예전 고양이에 맞춰 `fur-0..3.webp`(467×865)로 자름(`--preview PATH`는 모자·목도리를 씌운 미리보기). 모자·목도리는 첫 시트 그대로.

## 훈련 칸 그림 (2026-12-13)

- `game-match-gemini-original.jpg`·`game-spell-gemini-original.jpg`: Claude 제작, 제미나이 API Nano Banana 3 3:2 2K(각 약 ₩90). 사건 목록의 예전 코드 그림(코르크판에 카드 6장·빨간 실 X / a·b·c 글자 타일)을 화면 캡처로 참조하고 레몬 케이크 그림을 그림체 참조로 넣어, 같은 구성 그대로 색연필 느낌으로 다시 그림. 프롬프트 `design/game-match-thumb-prompt.txt`·`game-spell-thumb-prompt.txt`. 가운데를 1.42로 잘라 `game-match.webp`·`game-spell.webp`(800×563, `scripts/make-game-thumbs.py`).

## 9조각 짧은 옆면 (Claude, 2026-12-15)
- 낮은 칸에서 긴 옆면이 눌려 얇은 손그림 선이 끊겨 보여서, 모서리와 같은 길이의 옆면을 따로 둔다. 말풍선 `parts/b9/speech-l-short.webp`·`speech-r-short.webp`(모든 말풍선), 종이 패널 `parts/b9/panel-wide-l-short.webp`·`panel-wide-r-short.webp`(80×80, 긴 옆면의 위 46줄과 아래 46줄을 12줄 겹쳐 섞음, 스크립트 없이 한 번 만듦; 종이 패널 10곳). 긴 원본 옆면은 그대로 둠.
