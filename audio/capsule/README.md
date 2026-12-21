# 10년 전의 약속 사건 녹음 (audio/capsule/)

Claude 제작, 2026-12-09(사용자 요청 "우선 탐정 목소리부터 녹음해서 개발해 줘"). Higgsfield `text2speech_v2` MiniMax, 감정 없음. 탐정 **Grady**(`e2a2d2e6-9ed2-59cd-82af-feaa27f8a678`). 11줄 새로(약 1.7크레딧) + 복사 2. 대본은 `design/case-time-capsule-promise.md`.

페니·동창 셋의 대사 31줄은 2026-12-09 녹음(아래 표). 파일이 없는 줄만 브라우저 음성으로 읽는다(`CAPSULE_CASE.silent`, `detectiveSay`의 `text`).

| 파일 | 대사 | job |
|---|---|---|
| `detective-penny-p0.mp3` | What's wrong, Penny? | `9d18378c-5f1b-424f-929b-299621e193ce` |
| `detective-penny-p1.mp3` | Where did you bury it? | `375d986c-f07a-4ec3-8c14-ad189eec4744` |
| `detective-max-act-m1.mp3` | What do you remember about the big tree? (`lulu-act-l1`·`bo-act-b1`은 이 파일 복사) | `d385976d-3ffa-46dc-8d5b-bdb5f9645a2e` |
| `detective-penny-act-tell.mp3` | Penny! The big tree was by the flagpole. (2026-12-10 다시 녹음: 지도를 풀면 바로 알림. 예전 "…old tree stump under the bushes."는 `-v1`, 안 씀) | `f7bc5d57-9c7b-427a-a9d2-107f43b7f13d` |
| `penny-look.mp3` (페니 Elena) | By the flagpole? Let's look under the bushes! (2026-12-10) | `15751584-2792-4054-8ef8-a1e81c010451` |
| `detective-think-map.mp3` | Let's look at the map again. (2026-12-09 다시 녹음, 지도가 페니 것으로 바뀜) | `3d3526ce-784f-4dce-97ce-8ed343515f2c` |
| `detective-think-penny.mp3` | Let's tell Penny. | `59a4ed75-5e9b-454d-a400-7609c1993ffd` |
| `detective-stump.mp3` | There's an old tree stump under the bushes. | `5729f2c3-75ca-4b7e-98a3-5f3e6e26f9aa` |
| `detective-not-here.mp3` | Hmm… that doesn't fit. Let me look again. (안 씀: 틀린 곳으로 가는 갈래가 없음) | `498ccee1-24ff-4eae-ba16-352e412059f6` |
| `detective-hint-cap-ask.mp3` | Let's ask Penny's classmates again. | `fe8bd38b-5121-4cf7-ae80-fa4d853da62d` |
| `detective-hint-cap-ask0.mp3` | Let's ask Penny's classmates. (아직 아무에게도 안 물었을 때, 2026-12-09 추가, 0.15크레딧) | `304977c3-66a7-4adf-a882-ac02421523a7` |
| `detective-hint-cap-go.mp3` | Let's go and look. (2026-12-10부터 안 씀: `여기로 가기`가 없어짐) | `9cc90d29-b936-404c-b09c-912e671416f7` |
| `detective-hint-cap-tell.mp3` | Let's tell Penny. (`detective-think-penny.mp3` 복사, 2026-12-10) | — |
| `../detective-clear-time-capsule.mp3` | We found the time capsule together! (홈, 사건을 마친 뒤) | `9b974db0-04fc-4890-8eed-0227ec7fed50` |

## 장소 살펴보기 (2026-12-10, 사용자 요청 "배경에 말할 요소들")

탐정 Grady, `text2speech_v2` MiniMax(`variant:'minimax'`), 9줄 약 1.4크레딧. 정문 앞 시계·현관·교문, 운동장 차양·하얀 선·언덕, 체육관 옆 문·지붕·울타리.

| 파일 | 대사 | job |
|---|---|---|
| `detective-prop-clock.mp3` | There's a big clock on the school. It's four o'clock. | `4e282a98-8997-4060-ae76-acf2196d3479` |
| `detective-prop-doors.mp3` | There are two glass doors. | `091893cd-fe06-4551-8a18-439f563d7542` |
| `detective-prop-gate.mp3` | The gate is open. There's a stone path to the school. | `02a78263-9fd4-41a1-ab8b-47e195501442` |
| `detective-prop-sunshade.mp3` | There's a small sunshade. The cloth is white. | `7c7f7177-166c-401a-835d-9d4f2af8700f` |
| `detective-prop-lines.mp3` | There are white lines on the ground. | `81da72c9-a3c2-451d-b485-c0f3166edc42` |
| `detective-prop-hills.mp3` | There are hills behind the school. | `39102077-21f9-40e3-b98f-a242d99e414f` |
| `detective-prop-gymdoors.mp3` | There are two big doors. They're closed. | `e9d4dc3f-98eb-4b51-a7b8-c767178c13be` |
| `detective-prop-roof.mp3` | There's a round roof on the gym. | `4060599d-5a24-48de-a69e-ff2d2963aaea` |
| `detective-prop-fence.mp3` | There's a tall fence behind the wall. | `7759680a-f085-4802-9ce6-33b711c6d3ba` |

열쇠 카드 예문(There was / There were, 6문장과 형태 2개)은 `audio/examples/there-was-*.wav`(Windows Zira, `scripts/generate-example-audio.ps1 -Missing`, 0크레딧).

## 페니·동창 (2026-12-09, 사용자 요청 "페니와 동창 셋의 목소리")

Higgsfield `text2speech_v2` MiniMax, 감정 없음, 31줄 약 5.85크레딧. 목소리(사용자 결정): 페니 **Elena**(`ca83ca7f-c186-493d-bd69-0d765fa861b2`, 발렌타인과 같음), 맥스 **Brooks**(`c2acff45-84b2-4974-892d-89fa2d4e5598`), 룰루 **Kaia**(`bb9db352-f345-59f3-90b3-fa9432bcff91`), 보 **Benji**(`e6f9b893-51b1-51d3-afe9-9e0482cb7ac1`; 처음엔 Landon이었으나 탐정과 비슷하다는 지적으로 2026-12-09 바꿈, 예전 녹음은 `backup-bo-landon/`). 지도 반응 다섯 줄(`yes1`·`yes2`·`no`·`done`·`more`, `CAP_SAY`)은 동창마다 자기 목소리로.

| 파일 | 대사 | job |
|---|---|---|
| `penny-hello.mp3` | Detective! We need your help! | `80f7c58c-1e32-4be3-9f57-6615b8ed993e` |
| `penny-p0.mp3` | We're looking for our time capsule. My friends and I buried it at school ten years ago. Can you help us? | `30a904be-17c4-4660-ab8e-186321dd763b` |
| `penny-p1.mp3` | I only remember one thing. We buried it under the big tree. There was only one big tree at school. | `dac44ab5-c6e7-436e-8ca0-9a29fe5d1f49` |
| `penny-classmates.mp3` | But there's no big tree now. My classmates are looking for the place around the school, too. | `0b591ee8-771f-49f7-83dd-eb99412cc14c` |
| `penny-map.mp3` | Here's a map of our school. The tree was near one of these places. | `d83d2bd0-ddf1-41b4-87d9-17eca6e5b379` |
| `penny-dig.mp3` | Really? Let's dig there! | `afbd7243-98f1-4244-8a97-6b44d206c846` |
| `penny-end1.mp3` | There it is! Our time capsule! | `606cae75-69f6-4b04-9dcb-91325c8d3cd7` |
| `penny-end2.mp3` | There was a big tree here. I remember now. | `0daf6e40-4570-4600-9d88-00e9af493334` |
| `penny-end3.mp3` | Thank you, Detective! | `6a988aed-dabc-4f0b-bc92-080d5eb94a12` |
| `max-hello.mp3` | Hey, Detective! It's good to be back at school. | `2553bd9b-a1c4-479f-985e-a9a3dc08b5ee` |
| `max-m1.mp3` | Let me think… It was on the gym side, not the soccer field side. | `cb97c024-a1f9-4445-b256-be47cb89f870` |
| `max-end.mp3` | Look! Our class photo! There were twelve of us under the tree. | `f368df1e-c112-4ea4-8e94-e1f042513ddf` |
| `max-yes1.mp3` | Right! It wasn't there. | `72e03d81-33ed-4e4a-8e3d-f0a0a2693d45` |
| `max-yes2.mp3` | Yes, not there. | `9e0ad698-c526-439f-80f1-7dccc6b6045c` |
| `max-no.mp3` | Hmm… I'm not sure about there. | `453bec33-07f4-4a97-ad5b-ea08b8bba456` |
| `max-done.mp3` | That's all I remember. | `0e77f481-a1de-4d3d-b331-eb5bfb312ebf` |
| `max-more.mp3` | Wait! Look at the map again. | `62f04518-be12-4e19-8cd5-64b16fb30201` |
| `lulu-hello.mp3` | Oh! You're the detective? | `772feb12-328d-40d5-abc1-f6ad7f81ba92` |
| `lulu-l1.mp3` | Oh, I remember this! It was right by the front wall. We sat under it after school. | `ce4a9e6b-1ada-4080-88c1-5778784ed023` |
| `lulu-yes1.mp3` | Right! It wasn't there. | `64a4759a-0566-4a33-b73d-b70ad1f9675f` |
| `lulu-yes2.mp3` | Yes, not there. | `55f22429-d676-4c6c-9fcd-a2d5033ed4ee` |
| `lulu-no.mp3` | Hmm… I'm not sure about there. | `24b21683-d560-45b4-8b25-64d9691a0a10` |
| `lulu-done.mp3` | That's all I remember. | `e9cc58f7-5111-4f08-a5ce-1fc3bfc4dd96` |
| `lulu-more.mp3` | Wait! Look at the map again. | `1b0bd990-ce6c-4e9e-88f7-bb0187c64476` |
| `bo-hello.mp3` | Hmm? Can I help you? | `456424bd-6ccb-47dc-aa2b-d771d19e178c` |
| `bo-b1.mp3` | Just one thing. It wasn't in a corner. | `bd0519dc-411a-4a84-bad8-79ce4b1474e8` |
| `bo-yes1.mp3` | Right! It wasn't there. | `4c781b16-0690-41c0-a0bb-e01c8474ff18` |
| `bo-yes2.mp3` | Yes, not there. | `336ec548-07f6-4ec9-98d9-e198f1eefe84` |
| `bo-no.mp3` | Hmm… I'm not sure about there. | `276a0340-9995-4bb8-a0ff-2ae526af78ec` |
| `bo-done.mp3` | That's all I remember. | `c1fae595-8bc4-4e01-a779-0554a5806e08` |
| `bo-more.mp3` | Wait! Look at the map again. | `7e117232-d07f-4e4a-9ca3-9f09c32f59ab` |

### 엔딩 동창 세 줄 (2026-12-21, 사용자 요청 "엔딩이 너무 급하게 끝나는 느낌", 같은 목소리, MiniMax, 감정 없음, 약 0.6크레딧)

| 파일 | 대사 | job |
|---|---|---|
| `lulu-end.mp3` | There were letters from all of us, too! | `6a485f98-cf5e-40af-bdb2-04f600ae0817` |
| `bo-end.mp3` | We kept our promise. | `04838c35-7f73-4ac7-a323-725c3963d946` |
| `max-end2.mp3` | Let's read them together! | `616f00bb-20c2-4480-ba54-16e5e55ad1df` |
