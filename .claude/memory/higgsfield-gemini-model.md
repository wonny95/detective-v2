---
name: higgsfield-gemini-model
description: make Higgsfield pictures with Nano Banana 3 (Gemini), never GPT Image or auto; one picture per request, wait for OK
metadata:
  type: feedback
---

Make Higgsfield pictures with Nano Banana 3 (`nano_banana_3`, Gemini), never `model: "auto"`. Auto picked GPT Image 2.6 on 2026-12-09 and the user was upset ("왜 너멋대로 지피티로 만든거야? 징그러운 이미지").

**Model change (2026-12-10):** the user switched the default from `nano_banana_2_1` to `nano_banana_3` ("네, 바꿔줘"). The reasons:
- Its test (the capsule ending yard, job 21864eeb) matched the game's art.
- It cost 0.75 credits at 2K (any ratio), against 2 for 2.1. It is unknown whether that price is a launch discount.

**Why:** GPT Image gave a creepy look that doesn't match the game's art. Every approved picture is Nano Banana.

**One at a time:** use count 1, not 2 candidates (user 2026-12-09: "아니, 한장만 써" when two were sent).

**Wait for the OK:** say the model, the count and the credits, then stop. Call generate only after the user says yes. On 2026-12-09 I said the cost and generated in the same message, so GPT and 2 candidates went out before the user could stop it.

**How to apply:**
- Pass `model: "nano_banana_3"` and `resolution: "2k"` explicitly for every image.
- Use another model only if the user names it.
- If the price quote rises a lot, mention it before generating.

Related: [[confirm-generated-art]].
