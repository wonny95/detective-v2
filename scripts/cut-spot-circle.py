# The dashed pencil ring round each spot on the time capsule case's school map (user pick 2026-12-09, A).
# Source: Higgsfield Nano Banana 2.1 1:1 1K, job 63ee6ca3-6e21-4887-ae12-0c7ed53dcd65 (brown pencil dashes on white).
# The white made clear: alpha from how dark each pixel is, the colour the pencil's own brown; trimmed to the ring.
#   python scripts/cut-spot-circle.py
import numpy as np
from PIL import Image

im = np.asarray(Image.open('assets/ui/spot-circle-higgsfield-original.png').convert('RGB')).astype(np.float32)
dark = 255 - im.mean(2)
a = np.clip((dark - 18) / 110, 0, 1)            # paper grain under 18 dropped, the dashes' cores fully solid
ys, xs = np.where(a > .05)
y0, y1, x0, x1 = ys.min() - 6, ys.max() + 7, xs.min() - 6, xs.max() + 7
rgba = np.zeros(im.shape[:2] + (4,), np.uint8)
rgba[..., :3] = (92, 66, 48)                     # the pencil's brown
rgba[..., 3] = (a * 255).astype(np.uint8)
out = Image.fromarray(rgba[y0:y1, x0:x1])
out.save('assets/ui/spot-circle.png')
out.resize((256, round(256 * out.height / out.width)), Image.LANCZOS).save('assets/ui/spot-circle.webp', quality=92)
print(out.size)
