"""Crop every frame of a set to the same box: the union of the non-white pixels of all
frames plus a margin, so the 3D picture fills the notebook panel without jumping between
frames.   python3 notebooks/blender/crop_frames.py notebooks/public/l7 [margin_px]
"""

import sys
from pathlib import Path

import numpy as np
from PIL import Image

d = Path(sys.argv[1])
pad = int(sys.argv[2]) if len(sys.argv) > 2 else 16
files = sorted(d.glob("*.webp"))
box = None
for f in files:
    a = np.asarray(Image.open(f).convert("L"))
    ys, xs = np.nonzero(a < 246)
    if len(xs) == 0:
        continue
    b = [xs.min(), ys.min(), xs.max(), ys.max()]
    box = b if box is None else [min(box[0], b[0]), min(box[1], b[1]), max(box[2], b[2]), max(box[3], b[3])]
im0 = Image.open(files[0])
W, H = im0.size
x0, y0 = max(0, box[0] - pad), max(0, box[1] - pad)
x1, y1 = min(W, box[2] + pad + 1), min(H, box[3] + pad + 1)
if (x0, y0, x1, y1) == (0, 0, W, H):
    print(d, "already tight", W, H)
    sys.exit()
for f in files:
    Image.open(f).crop((x0, y0, x1, y1)).save(f, "WEBP", quality=84, method=4)
print(d, f"{len(files)} frames cropped to {x1 - x0} x {y1 - y0}")
