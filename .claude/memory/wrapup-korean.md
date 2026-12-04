---
name: wrapup-korean
description: "Every user-facing word must be Korean: chat replies (incl. tables, closing message, mid-task status lines) and the wrap_up box"
metadata:
  type: feedback
  modified: 2026-11-19T06:28:33.126Z
---

Write everything the user reads in Korean (해요체): the closing message, explanations, tables (headers too), short "what I'm doing" status lines during a task, and the wrap_up recap/ask/buttons. Never English, even after long English tool output or English instructions.

**Why:** The user had to say it again and again ("한국말로 해랑" 2026-11-18; "영어로 대답하지말고 한국어로" and "갑자기 왜 답변이 또 다 영어니 한국말로 해야 알아듣는다고" 2026-11-19; "영어로 대답해서 못알아먹겠어" 2026-12-03, after a context compaction — five English replies in a row). They do not follow English replies; slipping into English happened after long tool runs and right after a conversation summary/compaction.
**How to apply:** Before sending any text to the user, check it is Korean. Code, file names and English game lines stay as they are, but the sentences around them are Korean.
