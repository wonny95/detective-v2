---
name: memory-repo-copy
description: memories are mirrored in the repo at .claude/memory/ so other computers get them; keep the copy in step and commit it
metadata:
  type: feedback
---

The user works on more than one computer. On 2026-12-04 they asked to move the memories into the repo ("응, 옮겨줘"). The copy is in `.claude/memory/`, and CLAUDE.md loads its MEMORY.md.

**Why:** memories in ~/.claude stay on one computer, so a session on another computer started without the user's rules (Korean only, 5176 without asking, and so on).
**How to apply:** whenever you write, change or delete a memory here, do the same in `.claude/memory/` and commit it with the work. On a new computer whose memory folder is empty, copy `.claude/memory/*` into it. Related: [[v2-github-separate]], [[wrapup-korean]].
