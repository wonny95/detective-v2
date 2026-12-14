---
name: app-release-plan
description: the game will be released as an app; choose assets, licences and audio with the app in mind
metadata:
  type: project
---

The user plans to make the web game into an app (said 2026-12-14 while choosing word-recording voices: "앱으로 만들예정인점 참고해줘").

**Why:** what works in a browser on this computer may not in an app: browser voices (speechSynthesis) differ by phone or are missing in a WebView, file size counts, and every bundled picture, sound and font must be allowed in a sold app.
**How to apply:**
- Bundle recordings in the app; never rely on runtime TTS or online APIs for things the player hears. Every word in the word book needs a recording.
- When picking a tool or asset, check its licence allows commercial use in an app and say so (e.g. Kokoro TTS Apache 2.0: outputs free to ship; espeak-ng GPL only as a tool on this computer, never shipped).
- Keep app size in mind (compress audio to m4a/opus for the app build; WAV is fine while developing).
Related: [[higgsfield-gemini-model]], [[gemini-api-credits]].
