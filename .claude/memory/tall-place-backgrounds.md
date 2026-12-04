---
name: tall-place-backgrounds
description: "Detective place backgrounds are generated tall: 9:16 from 2026-12-01 (was 3:4), then cut into a 1376x768 band + floor"
metadata:
  type: feedback
  modified: 2026-12-01T01:50:49.149Z
---

Generate every new place background as a tall portrait image, never a wide 16:9 one. Since 2026-12-01 the user wants it even taller: **9:16** (they picked it over 2:3 when the kite park was redrawn; "배경이미지 제작시 세로 비율을 더 길게 해주는 것 잊지말고"). Cut it like scripts/cut-kite-places.py: scale to 1376 wide, a 1376x768 band from TOP is the place, the ground below becomes the floor (ART_FLOOR).

**Why:** 2026-11-18 honey shop: a wide picture's floor had to be faked from a thin strip. 2026-12-01 kite park: even 3:4 was mostly sky, the band had to start low and the floor was still short (mirrored).

**How to apply:** Ask Higgsfield for 9:16 with the scene's things around the middle and empty ground continuing to the bottom edge, little sky; write a cut script per case. Related: [[v2-github-separate]]
