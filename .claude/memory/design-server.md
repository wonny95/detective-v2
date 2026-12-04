---
name: design-server
description: "UI mockups open in their own server (detective-design, 5179) in a new tab — never in the review or test tab"
metadata:
  type: feedback
  modified: 2026-11-26T03:14:47.218Z
---

Show the user UI mockups (`design/*.html`) on the dedicated mockup server `detective-design` (`node server.js --design`, port 5179, its home page lists mockups newest first), in a new browser-pane tab.

**Why:** 2026-11-26 I navigated a pane tab the user used for the game to a mockup URL on the review server (it 404s there: the review snapshot has no `design/`), and the user said "시안서버를 저렇게 띄워주면 내가 앱을 어떻게 봄? 앞으로 시안 서버는 따로 만들어".

**How to apply:** start it with preview_start `detective-design` if not running, open mockups at `http://localhost:5179/design/<file>.html` in its own tab; leave the review tab (game) and the AI test tab alone. Related: [[wrapup-korean]].
