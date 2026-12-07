---
name: review-update-no-ask
description: Update the 5176 review copy automatically after verified changes AND after every pull from GitHub; never ask, never wait to be told
metadata:
  type: feedback
---

Run `node scripts/update-review.js` (after the inline-script syntax check) to update the 5176 review copy automatically:
- after a change is verified on 5177;
- right after pulling or merging new work from GitHub (or from the story branch), in the same turn.

Don't end with "5176에 올릴까요?" and don't leave it for the user to request.

**Why:** user said (2026-12-02) "5176서버에 업데이트 하는건 일일히 확인받지 않아도 됨"; then on 2026-12-07, after I pulled from GitHub without updating 5176, they said "5176에는 자동으로 반영해줘야해."

**How to apply:** treat updating 5176 as the last step of any game change or pull, then just say it was updated (refresh when ready). Related: [[check-test-port]], [[design-server]].
