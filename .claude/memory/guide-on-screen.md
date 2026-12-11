---
name: guide-on-screen
description: Teach new controls on the real screen (dark screen, one lit thing, paw), not with popup tutorial pages
metadata:
  type: feedback
---

New ways of playing are taught on the real game screen: the screen goes dark, only the thing to press is lit, the detective's paw points at it. Not popup pages.

**Why:** on 2026-12-11 the user asked to drop the popup tutorial for walking the street and to guide "on the screen itself, like game tutorials (Mabinogi Mobile)", then picked mockup A (one thing lit).

**How to apply:** for new mechanics reuse `.walk-guide` / `guide` in `walkView` (index.html). The guide must not give the answer away (see [[infer-not-reveal]]). The first case's 7 popup pages are still popups; change them only when the user asks. Keep it simple ([[ui-keep-simple]]).
