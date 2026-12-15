---
name: no-push-ask
description: Never ask or offer to push to GitHub; the user asks for it themselves when wrapping up the day
metadata:
  type: feedback
---

Don't ask whether to push to GitHub, and don't end a reply with a push question. The user asks for it themself when the day's work is wrapped up (user, 2026-12-15: "깃허브에 올리는건 오늘 업무 마무리할때 알아서 요청할거니까 물어보지마").

**Why:** the user decides when to push; the question is noise.
**How to apply:** report unpushed commits only as a plain fact if relevant; push only when told. See [[v2-github-separate]].
