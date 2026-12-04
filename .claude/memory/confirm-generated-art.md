---
name: confirm-generated-art
description: show every newly generated Higgsfield picture to the user and get an OK before putting it into the game
metadata:
  type: feedback
  modified: 2026-12-01T01:51:10.914Z
---

After making a picture with Higgsfield, do not apply it to the game right away. Show it to the user first (as made) and wait for their confirmation, then cut/apply it.

**Why:** 2026-12-01, while redrawing the kite park (9:16): "이미지 만들면 바로 적용하지말고 나에게 먼저 컨펌 받아줘."

**How to apply:** generate → show the result (SendUserFile / generation widget) with a short note on what it is for → wait for OK → then cut scripts and index.html changes. Related: [[use-generated-art-as-made]], [[tall-place-backgrounds]]
