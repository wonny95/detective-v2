---
name: test-tab-background
description: AI testing never takes the front of the browser pane; test in a background tab and give the user's tab back at once
metadata:
  type: feedback
---

The browser pane is shared: when I start a server with preview_start or navigate the fronted tab, my test page lands in front of what the user is checking, and they end up clicking my test screen.

**Why:** 2026-12-15 preview_start opened the 5177 test tab in front while the user was checking; their clicks went into my test (and a stuck screen worried them). They asked: "앞으로 안뜨게 해주는 기능은 없어...? 뒤로 뜨게 하거나".
**How to apply:** test in a tab made with tabs_create (opens in the background) and always pass that tabId; never navigate or reload a tab I did not create in this turn. If preview_start has to start a server, call tabs_context first and tabs_select the user's tab back right after (or close the tab it opened if the pane had none). Prefer checks that need no tab (curl, node, file comparison) when they are enough. Related: [[design-server]], [[check-test-port]].
