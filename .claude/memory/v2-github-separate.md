---
name: v2-github-separate
description: "Detective-v2's origin is wonny95/detective-v2; the old wonny95/detective is a frozen v1 backup, never touched"
metadata:
  type: project
  modified: 2026-11-19T09:29:36.762Z
---

User decision 2026-11-19: Detective-v2 lives at https://github.com/wonny95/detective-v2.git, now the `origin` remote (main/story track it; first push 0f45715). The old repo wonny95/detective is a backup the user will not change any more: never push to, merge from, or otherwise modify it. AGENTS.md and the push-github skill were updated to the new address the same day.

**Why:** v2 restructures cases; the old repo is kept as a frozen backup of v1.
**How to apply:** push `main` and `story` to `origin` only when asked; if a checkout's `origin` still shows wonny95/detective (another computer), switch it to detective-v2 before any push.
