---
name: tall-place-backgrounds
description: "Place backgrounds: one 3:2 2K picture drawn wide with the floor already in it (no floor made by script, no second picture); people and props well inside the edges"
metadata:
  type: feedback
  modified: 2026-12-10
---

Every place background is ONE generated picture that goes into the game as it is, floor included (user 2026-12-10: "추가로 뭐 비용이 드는 방식은 싫어. 이미지는 무조건 한장 만들면 그걸 넣으면 끝나게 해야해. 프롬프트를 너가 처음부터 잘 넣으면 되잖아."). Drawn wide like stage 1's park (user 2026-12-08, "확장성도 고려해서"): things spread across with picture left beyond the outermost person and prop.

**Why:** the game needs a 2752×1288 band plus about 560 rows of floor under it (the talk camera zooms in and phones are tall). A 16:9 picture has only ~260 floor rows, and the floor made up by script (flipped, repeated, stretched) kept showing seams, mirrored floors, repeated chair legs and broken tiles that the user had to point out one by one (2026-12-10). A second picture to draw more floor costs more, which the user refuses.

**How to apply:** ask for **3:2 2K** (2752 wide → ~1835 rows = the band 1288 + ~547 real floor rows). The prompt places the back wall/fence base and furniture feet at about 55–60% of the height, characters' standing line near 70%, and the bottom ~35–40% as plain empty floor/ground to the bottom edge, no objects, shadows or reflections there. Cut: band = rows 0..1288, floor = the rest as it is (ART_FLOOR h = the rows left). Check the result at full size before showing it. State variants that the story needs (night/lit, a thing taken away) are the only extra pictures; raise them with the user first. Related: [[confirm-generated-art]], [[gemini-api-credits]]
