---
name: tall-place-backgrounds
description: "New place backgrounds are drawn WIDE like stage 1's park (16:9 2K, room to the sides) so the camera never runs past the picture; blur is only a stopgap"
metadata:
  type: feedback
  modified: 2026-12-08
---

Make every new place background like stage 1 (the kite park, `park-v6-wide`, scripts/cut-kite-park-v6.py): one Nano Banana 16:9 2K picture drawn wide, the scene's things spread across with picture left beyond the outermost person and prop, empty ground at the bottom. Cut it into a wide band (park: 2752×1190 from y 150) and a floor below (park: grass flipped, 560). User 2026-12-08: "배경 이미지를 만들땐 확장성도 고려해서 … 스테이지1처럼. 나머지 스테이지는 크레딧이 별로 없어서 안만들고 일단 블러처리로 해놓은거야."

**Why:** a person near the edge of a narrow picture makes the talk camera go past it into the blurred strip (talkBackdrop), and wide screens show empty sides. Older cases keep the blur only because there were no credits to redraw them; the user does not want it in new cases. (Before this the rule was tall 9:16/3:4 pictures for the floor; the park showed a wide picture can still give a floor by flipping the ground.)

**How to apply:** ask Higgsfield for 16:9 2K, wide composition, little sky, ground to the bottom edge; keep people and tap spots well inside the edges; write a cut script per case modelled on cut-kite-park-v6.py. Related: [[confirm-generated-art]]
