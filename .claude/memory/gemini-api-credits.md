---
name: gemini-api-credits
description: after every Gemini API picture, tell the user the estimated credits left (prepaid ₩8,000, no auto top-up)
metadata:
  type: feedback
---

Pictures can be made with the Gemini API (`scripts/gemini-image.js`, Nano Banana 3, 2K ≈ ₩90 each by the real bill), paid from prepaid credits the user bought (₩8,000 on 2026-12-10, auto top-up off on purpose: they fear runaway charges). After every picture made this way, tell the user the estimated credits left. The script prints it from a ledger outside the repo (`%USERPROFILE%\.gemini-image-ledger.json`); `--balance` shows it, `--topup <won>` adds credits the user bought, `--sync <won> [--promo <won>]` sets the real balances: prepaid (AI Studio billing) and the monthly Google AI Pro credit (₩13,436/month, Developer Program benefit, shown on the Cloud billing credits page).

**Why:** the user asked (2026-12-10) to see what is left each time; the API key cannot read the real balance, so it is an estimate and the real figure is on the AI Studio billing page.

**How to apply:** say the cost before generating (as with Higgsfield, [[higgsfield-gemini-model]]), then report "남은 크레딧(추정) ₩…" after it. If the user says they topped up, run `--topup`. Never put the API key in files or chat.

**Only for what the user asked (2026-12-10):** use the Gemini API only for the pictures the user asked for. Never for anything else on my own (e.g. transcribing the recordings to audit voice lines: the user asked "제미니가 여기서 왜나와?", "제미니로 음성 만들라고 내가 했어?"). If another use would help, ask first and wait for a yes.
