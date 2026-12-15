# 아기 고양이(포피) 사건 녹음 (audio/kitten/)

Claude 제작, 2026-12-14(사용자 요청 "목소리 있는 친구들부터 녹음 진행해줘"). Higgsfield `text2speech_v2` MiniMax, 감정 없음. 대본은 `design/case-lost-child-recording.md`(`node scripts/kitten-recording-script.js`). 파일이 없는 줄은 브라우저 음성으로 읽는다(`KITTEN_CASE.silent`).

다른 사건에서 목소리가 정해진 인물만 먼저 녹음했다: 탐정 **Grady**(`e2a2d2e6-9ed2-59cd-82af-feaa27f8a678`), 베티 **Vera**(`0c51919f-0756-5f8d-8169-026a339d8fd7`, 꿀 가게 사건과 같음), 테스 **Callan**(`d8061b90-ff25-5882-8384-7a6a28806f30`, 우산 사건과 같음, 우산에서는 웹에서 감정 행복으로 만들었고 여기는 감정 없음), 핍 **Pixie**(`0178ef57-ada4-43d9-992b-8d9221045bb4`, 바이올린 사건과 같음). 11줄 새로 만듦(2.25크레딧), 나머지 7개는 복사.

| 파일 | 목소리 | 대사 | job |
|---|---|---|---|
| `detective-pebble-act-p0.mp3` | Grady | What's wrong? | `4ef0709b-5c88-4303-9441-7ed2dea11eb2` |
| `detective-pebble-act-look.mp3` | Grady | What does she look like? | `5e25db4d-ccc8-4b63-a428-c8a5954a8622` |
| `detective-betty-b1.mp3` | Grady | Did you see this little kitten? (`detective-gray-d1`·`-flora-act-e1`·`-nora-act-ask`·`-tess-act-ask`·`-pip-act-ask`는 이 파일 복사) | `c5158274-cbef-47b1-922d-0e17a9b7e5ae` |
| `detective-poppy-act-home.mp3` | Grady | Let's take Poppy to her mom. | `9873b98f-c882-49a3-a719-58c9f083e856` |
| `detective-think-poster.mp3` | Grady | Let's make a poster of Poppy. | `82d1c701-7f83-4f89-ae3e-c5c3dd0f2ddd` |
| `detective-think-go1.mp3` | Grady | Let's go! (`detective-think-go2`는 복사) | `dc3fe125-bfef-402b-b6a0-061c8e7c7b64` |
| `../detective-clear-lost-kitten.mp3` | Grady | We found Poppy together! (홈, 사건을 마친 뒤) | `40045379-8f51-4622-80dc-db869012dd6d` |
| `betty-hello.mp3` | Vera | Hi, Detective! What's up? (사용자 요청 2026-12-15: 전단을 보기 전이라 고양이 얘기 없이 인사만, 감정 없음, 0.15크레딧; 그 전 Oh no! A little kitten is lost? `952fcfe6`·감정판 `0a8527ff`) | `8c9b4567-48ea-4d02-a7fe-de307d7825f2` |
| `betty-b1.mp3` | Vera | Yes! She went outside a minute ago. Turn left and go straight past the bakery. At the corner, turn left. She went into the shop on your right. (2026-12-15 카페·은행 자리를 바꿔 go straight가 모퉁이를 건너는 뜻으로 들어감. 0.45크레딧; 그 전 `7e1c9dce`·`2f792127`·`2c5b11de`) | `a56745eb-8db5-49e0-b99c-dc89babc5128` |
| `tess-ask.mp3` | Callan | No, I didn't see her. Many kids came today, but no kittens. | `98c41a32-1edf-4bfe-b83f-f244d1e5ec28` |
| `pip-ask.mp3` | Pixie | No, I didn't see a kitten. I only see letters here! | `5922701e-3159-4c17-a9a1-f2907ba609f7` |

남은 것 없음. 감정을 넣어 다시 만든 줄은 맨 아래 표(2026-12-14, 웹).

## 사용자가 고른 목소리 (2026-12-14, 감정 없음, MCP)

사용자 선택: 페블 **Naomi**(`caeba733-3c17-43db-863e-69c7025512cd`), 그레이 **Opal**(`66f35c82-2088-55eb-a0aa-7bf715dc03b7`), 플로라 **Romy**(`2e5f5f01-6d50-5335-a9ae-e8f81cd42342`), 포피 **Luna**(`375a3398-e3b4-4f91-845d-42181e352899`), 노라 **Quinn**(`80914268-dfae-4f76-8306-36f2d55f58f8`). 페블이 포피를 잃어버린 동안의 10줄(hello, p0, fur·hat·scarf, yes, no-fur·no-hat·no-scarf, end)은 사용자 요청으로 **슬픈 감정** → 웹에서 만들었다(맨 아래 표). 아래 표에서 같은 이름이 맨 아래 표에도 있으면 감정 없는 예전 파일은 지웠다(사용자 승인 2026-12-14, 휴지통).

| 파일 | 목소리 | 대사 | job |
|---|---|---|---|
| `gray-hello.mp3` | Opal | Welcome! Some hot chocolate? | `fbd939aa-7383-4e91-a1b5-e98349affce8` |
| `gray-d1.mp3` | Opal | Yes! She was here a minute ago. Turn right and go to the corner. Turn left. She went into the shop on your right, across from the post office. (2026-12-15 카페가 동쪽 길로 옮겨 새로. 0.45크레딧; 그 전 `88f4d28f`) | `35ee7472-0264-4ed2-85f5-42f089847620` |
| `flora-hello.mp3` | Romy | Hello! Look at all my winter flowers. | `eb0bbdee-eba2-49b9-800e-de8cdd3c86b9` |
| `flora-e1.mp3` | Romy | This little kitten? She's right here! She's picking some flowers. | `3c85da1a-5677-403c-9a8f-efa12d4aa02f` |
| `poppy-hello.mp3` | Luna | Shh! It's a surprise. It's Mommy's birthday today! | `ee070207-3b38-45f2-ac17-fd3fb1f849ee` |
| `poppy-end2.mp3` | Luna | Happy birthday, Mommy! These are for you. | `029f64e7-f289-44f0-b883-fa36b6e5878e` |
| `nora-ask.mp3` | Quinn | Sorry, I didn't see her. It's very busy today. | `9a01d46f-a77b-44c8-a517-610ef1de93fc` |
| `pebble-end1.mp3` | Naomi | Poppy! There you are! | `24ded847-0794-4641-b630-4bf523c1cfa9` |
| `pebble-end3.mp3` | Naomi | Oh, Poppy… Thank you. And thank you so much, Detective! | `a552e847-1a6d-4954-aa20-19cb5a0c708c` |

## 감정을 넣은 녹음 (2026-12-14, higgsfield.ai/audio 웹, MiniMax Speech 2.8 HD)

사용자 요청 "각 캐릭터들 감정에 맞게". `show_generations`의 `params.emotion`으로 확인했다. 듣기 문제가 되는 길 안내(betty-b1, gray-d1)와 노라·테스·탐정은 또렷하게 들리도록 감정 없이 두었다. 바꾼 파일의 예전 것(`-v1`)은 사용자 승인으로 휴지통에 보냈다.

| 파일 | 목소리 | 감정 | 대사 | job |
|---|---|---|---|---|
| `pebble-hello.mp3` | Naomi | sad | Detective! Please help me! | `feaac6ba-af36-413f-aa1e-47f80a27b550` |
| `pebble-p0.mp3` | Naomi | sad | I can't find my daughter, Poppy. She was right here a minute ago! | `889cbd38-5ecb-4e66-ab2f-0dc1cfbefe55` |
| `pebble-fur.mp3` | Naomi | sad | She's white and orange, just like me. | `572d5f8d-e92a-484d-9d63-e644162e03ff` |
| `pebble-hat.mp3` | Naomi | sad | She's wearing a pink hat. | `c599e019-dbee-4d21-9885-fd41dfe69ff4` |
| `pebble-scarf.mp3` | Naomi | sad | She's wearing a striped scarf. | `dc195208-60e7-439c-89be-e0f860fe08c0` |
| `pebble-yes.mp3` | Naomi | sad | Yes! That's right. | `294ab51e-380c-4d73-8291-c7bf69f1e41f` |
| `pebble-no-fur.mp3` | Naomi | sad | No. She's white and orange, just like me. | `7e290008-4145-4db1-b2fc-324cd944cf3d` |
| `pebble-no-hat.mp3` | Naomi | sad | No. She's wearing a pink hat. | `63f54e03-da26-49b0-8e67-e0cbfed8291d` |
| `pebble-no-scarf.mp3` | Naomi | sad | No. She's wearing a striped scarf. | `50c1c3f4-6d64-4a7c-95d7-96cd627e52b3` |
| `pebble-end.mp3` | Naomi | sad | That's my Poppy! | `064ecaab-d793-4fde-97b2-74e4e4b3a25a` |
| `pebble-end1.mp3` | Naomi | happy | Poppy! There you are! | `2ba0d3f2-c955-4ac0-bc26-d599cb7938f0` |
| `pebble-end3.mp3` | Naomi | happy | Oh, Poppy… Thank you. And thank you so much, Detective! | `579a725a-43d0-4132-a8a6-f6b45e9cb186` |
| `poppy-hello.mp3` | Luna | happy | Shh! It's a surprise. It's Mommy's birthday today! | `1d9ae1c5-03cd-4c6a-96dd-1f3694d43ce5` |
| `poppy-end2.mp3` | Luna | happy | Happy birthday, Mommy! These are for you. | `9b5da51c-9c45-432d-9a51-aceef0f787f5` |
| `flora-hello.mp3` | Romy | happy | Hello! Look at all my winter flowers. | `af237c33-71df-41aa-ac48-97d3f8949518` |
| `flora-e1.mp3` | Romy | happy | This little kitten? She's right here! She's picking some flowers. | `516c1397-7735-4d8e-b88d-0a1501260deb` |
| `gray-hello.mp3` | Opal | happy | Welcome! Some hot chocolate? | `cbfa918d-9284-410e-8469-9df28376f334` |
| ~~`betty-hello.mp3`~~ (2026-12-15 감정 없는 새 인사로 바뀜) | Vera | surprised | Oh no! A little kitten is lost? | `0a8527ff-7611-4c5e-b0ee-4a16a32b2cec` |
| `pip-ask.mp3` | Pixie | happy | No, I didn't see a kitten. I only see letters here! | `c1a679dc-65e1-4684-94c0-2c94aad39847` |

잘못 만든 것: `abe746c2-…`(Petra 목소리로 잘못 고른 betty-hello, 쓰지 않음).

페블의 슬픈 10줄은 너무 느리다는 사용자 지적(2026-12-14)으로 ffmpeg로 1.2배 빠르게(음높이 그대로, `atempo=1.2`), 0.35초 넘는 쉼은 0.3초로 줄였다(`silenceremove`). 결말 end1·end3(행복)은 그대로.

## 페블을 감정 없는 목소리로 다시 (2026-12-14, MCP)

사용자 지적("페블 말투가 다 이상한것 같아. 감정 기본음성으로 다시 다 수정해줘"): 위의 슬픔·행복 페블 12줄과 빠르게 고친 것을 모두 버리고 Naomi 기본 음성으로 다시 만들었다. 위 표의 페블 job은 더 이상 쓰지 않는다. 다른 인물의 감정 녹음은 그대로.

| 파일 | job |
|---|---|
| `pebble-hello.mp3` | `13ad48b5-1a8a-4d9d-be48-f699fc2de089` |
| `pebble-p0.mp3` | `e2da4718-5af3-436d-9c55-fd9088c1f7cb` |
| `pebble-fur.mp3` | `3c64ccf2-26d9-4e40-8aa9-e4342944537d` |
| `pebble-hat.mp3` | `842080ea-01f4-4337-85ed-ccf322013627` |
| `pebble-scarf.mp3` | `a64d22c5-2371-492c-b091-bbce61ab0d06` |
| `pebble-yes.mp3` | `15afe4f9-f2da-413d-9d4a-9c51522a3221` |
| `pebble-no-fur.mp3` | `99a7131a-07c8-4ed7-855c-fc69b225c3a0` |
| `pebble-no-hat.mp3` | `d352b3e3-4930-4f1b-9546-d9a91a0363d2` |
| `pebble-no-scarf.mp3` | `d4341d55-7dd9-4652-9f28-0aa5e7a34110` |
| `pebble-end.mp3` | `637bda09-875e-4d3a-996e-3e4556d83705` |
| `pebble-end1.mp3` | `0a1d5782-b474-4406-b586-5ed12a204f9d` |
| `pebble-end3.mp3` | `d667867f-2345-47f0-b778-fa92a044a2b2` |

## 페블 목소리를 Sloane으로 (2026-12-14, MCP, 감정 없음)

사용자 요청("페블은 다른 목소리 후보 뽑아줘. 저 목소리에 문제가 많은듯" → 후보 6개 중 "Sloane로 해줘"). Sloane `b57b22a0-f287-405b-bc82-6f08f5e6bb1f`. 위의 Naomi 페블 표는 모두 더 쓰지 않는다.

| 파일 | job |
|---|---|
| `pebble-hello.mp3` | `fc67bedf-e494-44d2-8c45-b0370fd86f15` |
| `pebble-p0.mp3` | `39fe3e7e-27a5-4c20-9710-03a2810f93a3` |
| `pebble-fur.mp3` | `63627331-bbfd-4ede-8ed9-03659885893a` |
| `pebble-hat.mp3` | `1ef11b80-5a53-4ff2-b5b6-567c86ba6006` |
| `pebble-scarf.mp3` | `b224d3cc-964c-4298-b7b5-3ec63dc1ac98` |
| `pebble-yes.mp3` | `fde019d2-436f-4165-ac27-e04522334860` |
| `pebble-no-fur.mp3` | `4aa537b0-49ed-4a88-be6d-70c5dc4eff7b` |
| `pebble-no-hat.mp3` | `0acd3233-f118-4c01-a3e1-b2f0350d1353` |
| `pebble-no-scarf.mp3` | `5aae423d-bfab-4428-bfa8-a5fb021a4046` |
| `pebble-end.mp3` | `2643fcb3-c7ba-4403-8f13-e5fffa38a23c` |
| `pebble-end1.mp3` | `c78477b3-0197-4e53-8839-ee82b88a632a` |
| `pebble-end3.mp3` | `52e1703a-8467-40e7-825f-9ab095b276d5` |

## 길 찾기 지도의 탐정 대사 (2026-12-14, 사용자 요청 "탐정의 목소리로 녹음")

Grady(`e2a2d2e6-9ed2-59cd-82af-feaa27f8a678`), MCP, 감정 없음. 걸을 때 화살표 방향을 말하고 건물을 누르면 한마디 한다(`walkView`의 `SAID`).

| 파일 | 대사 | job |
|---|---|---|
| `detective-walk-straight.mp3` | Go straight. | `759781ca-d2d9-4ae1-82b2-91c01479001d` |
| `detective-walk-right.mp3` | Turn right. | `1d1c1bfc-b776-43f8-8892-22d1e0bbef0f` |
| `detective-walk-back.mp3` | Go back. | `9c2b6839-06b4-4502-8804-989ef2b7eed8` |
| `detective-walk-left.mp3` | Turn left. | `d53b3eca-e39b-48a4-92e3-509ca52f7150` |
| `detective-walk-house.mp3` | This is someone's house. We can't go in. | `3abca96b-dfa4-44e2-a27c-17c2743491f5` |
| `detective-walk-shut.mp3` | We can't go in here now. | `6a4fa643-2d4b-42ab-860d-1097188e83a1` |
| `detective-walk-far.mp3` | It's too far. Let's walk there first. | `19e61154-8428-4a6e-a43a-5bc1d68395fe` |

## 가게 살펴보기 탐정 대사 (2026-12-14, 사용자 요청 "전체 31줄")

Grady(`e2a2d2e6-9ed2-59cd-82af-feaa27f8a678`), MCP, 감정 없음, 한 줄 0.15크레딧(모두 약 4.65). 가게 여섯 곳의 물건을 누르면 탐정이 한 줄 말한다(`KITTEN_CASE.places`의 `prop` 단서). 파일 이름은 `detective-look-<가게>-<물건>.mp3`.

| 파일 | 대사 | job |
|---|---|---|
| `detective-look-books-books.mp3` | So many books! | `96997ab7-fcf4-4b0a-986a-86e38d985e54` |
| `detective-look-books-picbooks.mp3` | These are picture books for kids. | `a1caf2b4-e4fc-4a8d-b9f4-41f212c6a4f6` |
| `detective-look-books-window.mp3` | It's snowing outside. | `2840a378-9ad5-4800-a7cf-79836490fd10` |
| `detective-look-books-bell.mp3` | A little bell. It rings when the door opens. | `d599be6d-4ca0-4fa1-9c4d-56d57c14d73c` |
| `detective-look-books-register.mp3` | An old cash register. | `3b3f173f-028b-4ab8-a232-657e9f27ba75` |
| `detective-look-cafe-muffins.mp3` | Mmm, chocolate muffins! | `1162db0b-7597-46b0-b66c-ed00715efe2a` |
| `detective-look-cafe-pot.mp3` | A coffee pot and white cups. | `bc57c773-9365-4813-9bf2-32e115c604d4` |
| `detective-look-cafe-jars.mp3` | Jars of cookies and sugar. | `161be0ea-efbd-4505-a554-862c6eba96eb` |
| `detective-look-cafe-plant.mp3` | A small green plant. | `5f620e30-fa5b-4929-8f3f-686a91408ec1` |
| `detective-look-cafe-cup.mp3` | Someone left a hot drink here. | `6adb3e84-58ce-4825-aef3-803a065e0d89` |
| `detective-look-cafe-window.mp3` | I can see the shops across the street. | `464d8c42-28df-4626-bd5b-78ac55ea722b` |
| `detective-look-flowers-basket.mp3` | What a big basket of roses! | `922f9852-1b55-4eb0-b5a7-58824beaeadb` |
| `detective-look-flowers-dried.mp3` | Dried flowers are hanging on a string. | `9f6c7675-c38d-483c-862a-95a77b7337c7` |
| `detective-look-flowers-tulips.mp3` | Red tulips and blue flowers. | `524af3cf-82c3-4c1e-a15a-117fa281c75d` |
| `detective-look-flowers-tools.mp3` | Scissors and string for making bouquets. | `1c34a6c5-4467-44cb-ad8a-11f8a0c2bcd2` |
| `detective-look-bank-line.mp3` | Nobody is waiting in line. | `046bca55-2649-4cc0-8f80-8658388acf72` |
| `detective-look-bank-safe.mp3` | That's a big, heavy safe! | `894d42a6-3dda-41a4-bf1e-851c16360bea` |
| `detective-look-bank-bars.mp3` | The windows have gold bars. | `1f2213bb-c8a5-4399-82e5-c723d74d0bbb` |
| `detective-look-bank-coin.mp3` | A sign with a gold coin. | `243a31db-4a4f-4ee1-b689-e2d62769e571` |
| `detective-look-bank-door.mp3` | It's still snowing outside. | `03eaab3d-7e6b-4aa2-9d7a-f7f1f8f23ea6` |
| `detective-look-toys-train.mp3` | A toy train! It's red and green. | `d62b311e-4916-4b44-ad08-cc25e6d8ccb3` |
| `detective-look-toys-blocks.mp3` | Colorful blocks on the shelf. | `190bb199-9afc-43d4-8729-5d99a19b73c1` |
| `detective-look-toys-dolls.mp3` | Two dolls are sitting together. | `a5e045ea-27f9-4867-a320-2965e2ba5725` |
| `detective-look-toys-teddy.mp3` | A cute teddy bear. | `ead353fe-514e-439b-a827-3d04709138e1` |
| `detective-look-toys-window.mp3` | A round window. I can see a tree. | `2626552f-f824-493f-9b8f-33332e7fb766` |
| `detective-look-post-letters.mp3` | Letters and cards in little boxes. | `b35fbf6f-1797-4e98-86f1-edc881d354a6` |
| `detective-look-post-scale.mp3` | A scale for weighing letters. | `a77e74a5-2004-4c92-bc80-05a8ba52c66e` |
| `detective-look-post-mailbox.mp3` | A blue mailbox. | `ba774d39-aa80-4fd4-90a2-086319f37f6c` |
| `detective-look-post-boxes.mp3` | Lots of boxes to send. | `575268fe-db68-41ab-a2e4-10f8ee77e45c` |
| `detective-look-post-bag.mp3` | A mail bag full of letters. | `f2c2320f-4272-4839-9013-0d235d5fa1e8` |
| `detective-look-post-stamp.mp3` | A stamp for the letters. | `8f5090dc-8e3c-403f-868a-9bc8bbb9b949` |
