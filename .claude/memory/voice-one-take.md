---
name: voice-one-take
description: Make a voice line once and put it in; no 3 takes for the user to pick from
metadata:
  type: feedback
---

When remaking a voice line, make ONE take and put it in the game; don't offer several takes to choose from (user, 2026-12-15: "3번 만든다는게 뭐야? 그냥 하나 만들어서 넣으면 되잖아..").

**Why:** picking between takes is extra work and credits the user doesn't want.
**How to apply:** batch size 1 on the Higgsfield audio page; check emotion with show_generations, swap the file, then tell the user to listen. Same spirit as one picture per request in [[higgsfield-gemini-model]].
