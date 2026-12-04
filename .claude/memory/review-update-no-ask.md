---
name: review-update-no-ask
description: Push verified work to the 5176 review server without asking first
metadata:
  type: feedback
  modified: 2026-12-02T05:00:06.816Z
---

After a change is verified on 5177, run `node scripts/update-review.js` to update the 5176 review copy right away; don't end with "5176에 올릴까요?".

**Why:** user said (2026-12-02) "5176서버에 업데이트 하는건 일일히 확인받지 않아도 됨" after being asked several times.

**How to apply:** update 5176 as the last step of any verified game change and just mention it was updated. Related: [[check-test-port]], [[design-server]].
