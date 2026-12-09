# 글꼴

게임 전체 글꼴은 **페이퍼로지(Paperlogy)** 하나다(사용자 결정). 인터넷 글꼴 서비스에 기대지 않도록 파일을 여기에 두고 `index.html`의 `@font-face`로 불러온다.

| 파일 | 굵기 | 쓰는 곳 |
|---|---|---|
| `Paperlogy-4Regular.woff2` | 400 | 본문·손글씨 자리(`--f-body`, `--f-hand`) |
| `Paperlogy-6SemiBold.woff2` | 400으로 등록(`Paperlogy Display`) | 제목·버튼·도장(`--f-display`) |
| `Paperlogy-7Bold.woff2` | 700 | 굵은 글자 |
| `Paperlogy-ja-4Regular.woff2`·`-ja-6SemiBold`·`-ja-7Bold` | 위와 같음 | 日本語 설명 언어의 가나·게임에 나오는 한자(`unicode-range` U+3000-30FF·4E00-9FFF·FF00-FFEF, 각 약 73KB) |

- 출처: 이주임 제작 Paperlogy v1.0, 눈누 배포본(jsDelivr `projectnoonnu/2408-3@1.0`). 2026-10-19 Claude가 받았다.
- 라이선스: SIL Open Font License 1.1. 상업적 사용·웹 임베딩·재배포가 가능하고, 글꼴 파일 자체를 단독으로 판매할 수 없다.
- 일본어 부분(`Paperlogy-ja-*`): 위 v1.0 웹 글꼴에는 일본어가 없어, 사용자가 받은 **Paperlogy v1.001 TTF**(일본어 포함, 2026-12-10)에서 가나 전부와 `index.html`에 나오는 한자만 `scripts/subset-paperlogy-ja.py <TTF 폴더>`로 잘랐다(fontTools·brotli 필요). 일본어 문장에 새 한자를 넣으면 다시 실행한다. Paperlogy에 없는 `、。〜！？（）：`은 기기 일본어 글꼴로 나온다.
- `--f-display`의 SemiBold는 `font-weight:400` 규칙을 그대로 둔 채 제목 굵기를 내려고 별도 이름으로 등록했다.

- `PatrickHand-Regular.woff2`: Patrick Hand (Google Fonts, SIL Open Font License 1.1), latin 부분만(약 24KB, 2026-12-01 fonts.gstatic.com). 시크릿 레시피의 손글씨 쪽지·레시피북(`RB_HAND`). 예전 Ink Free는 Windows에만 있어 폰에서 필기체로 바뀌었다.
