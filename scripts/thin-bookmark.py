# Usage: python scripts/thin-bookmark.py assets/ui/study/bookmark-off.webp assets/ui/study/bookmark-off-thin.webp 3
# Thin the bookmark's dark outline (user request 2026-12-18: as thin as the round play button's at the same height).
# The line keeps its middle (k px off each side); outside the new line is clear, inside it takes the colour within.
import sys, numpy as np
from PIL import Image
from scipy import ndimage as nd
src, out, k = sys.argv[1], sys.argv[2], int(sys.argv[3])
im = Image.open(src).convert('RGBA'); a = np.asarray(im).astype(float)
dark = (a[..., :3].mean(2) < 120) & (a[..., 3] > 100)
core = nd.binary_erosion(dark, iterations=k)
shape = nd.binary_fill_holes(core)                   # the bookmark inside its new line
inside = (~dark) & (a[..., 3] > 200) & shape
idx = nd.distance_transform_edt(~inside, return_distances=False, return_indices=True)
res = a.copy()
fill = shape & ~core
res[fill, :3] = a[idx[0][fill], idx[1][fill], :3]; res[fill, 3] = 255
res[~shape, 3] = 0
# a soft edge: alpha from the shape blurred by about a pixel
soft = nd.gaussian_filter(shape.astype(float), 0.8) * 255
res[..., 3] = np.where(shape, np.maximum(res[..., 3] * 0 + 255, 0), soft) * (soft > 0)
res[..., 3] = np.minimum(res[..., 3], np.where(shape, 255, soft))
outside_ring = (~shape) & (soft > 0)
res[outside_ring, :3] = a[..., :3].min(axis=(0, 1)) * 0 + np.array([74, 54, 40])   # the line's brown for the soft rim
Image.fromarray(res.clip(0, 255).astype(np.uint8)).save(out, quality=95)
