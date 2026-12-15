---
name: magenta-bg-for-cutouts
description: any picture that will be cut out (character, prop, UI part, mouth) is generated on a flat magenta #FF00FF background; put it in the prompt every time
metadata:
  type: feedback
---

Every picture that has to be cut out (누끼) is made on a flat magenta (#FF00FF) background, written into the image prompt each time, without being asked. Characters, props, UI parts, a redrawn mouth or beak, item sheets: all of them.

Said by the user on 2026-12-15, after the poster Flora open-beak picture came back on a cream background and the white gap and cutout were hard to get clean by script ("앞으로 누끼를 따야 하는 이미지 제작시 무조건 누끼따기 쉽게 마젠타 배경 넣어줬던 걸로 이미지 제작 프롬프트에 반영해줘"). The game already did this for the character sheets, item sheets and UI parts (valentine, umbrella, flowerbed cases, `design/ui-art-todo.md`).

**Why:** a flat magenta background can be removed by script without eating the outline or leaving a halo. Cream, white or scene backgrounds need guessing (the Flora gap).
**How to apply:**
- Prompt line: "on a flat solid magenta (#FF00FF) background, no shadow on the background, no magenta inside the figure" (keep the figure's own colours away from pink-magenta).
- Applies to redrawn mouth/beak pictures too: the whole redrawn figure on magenta, so the gap between open beaks is magenta and clears cleanly.
- Does not apply to wide place backgrounds ([[tall-place-backgrounds]]): those keep the floor drawn in.
- Still follow [[higgsfield-gemini-model]] (nano_banana_3 2K, one picture, wait for OK) and [[confirm-generated-art]].
