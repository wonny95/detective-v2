---
name: svn-git-first
description: "An outside developer edits the game at the same time via SVN; commit to Git first, then the user runs the SVN update/commit (never Claude)"
metadata:
  node_type: memory
  type: project
  originSessionId: 712f4d61-7167-4820-a183-5a5f5b3f9d36
  modified: 2026-12-22T08:22:04.362Z
---

From 2026-12-22 an outside developer edits the game at the same time as us. The dev folder is an SVN working copy of svn://svnclius.kro.kr/mystery_section, which holds only the game parts (index.html, assets/, audio/, scripts/, server.js, code-exact.json).

The developer's rule: commit to Git first, then the user does the SVN update and commit. Claude never runs SVN commands.

**Why:** if the SVN update clashes with the developer's changes, the Git commit is the point to go back to.

**How to apply:**
- When the user says they will update or commit SVN, run the wrap-up commit first, even if it is not the end of the day.
- Game-file changes in git status that I didn't make can be the developer's, pulled in through SVN. Don't revert them; commit them and note them in CHANGELOG.
- The full procedure is in AGENTS.md under "외부 개발자와 SVN".

Related: [[no-push-ask]], [[memory-repo-copy]]
