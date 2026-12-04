---
name: check-test-port
description: Curl ports before testing — which port serves the working index.html changes; check with a grep of the served file
metadata:
  type: feedback
  modified: 2026-11-30T03:02:05.776Z
---

Before browser testing, check which port serves the edited working file (curl each port's /index.html and grep for a fresh change). As of 2026-11-30 the test server is 5177 again (matches CLAUDE.md); 5178 served an older copy. Ports have moved before (on 2026-11-26 test was 5178).

**Why:** testing on the wrong port showed old code and wasted a round.
**How to apply:** `curl -s localhost:<port>/index.html | grep -c "<new text>"` for 5176–5178, use the one that returns 1, never 5176 (user's review).
