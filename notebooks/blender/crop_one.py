"""Crop single still images to their non-white content plus a margin, and turn the white
background into transparency (colour-to-alpha), so the stills sit on the slide's paper colour.
    python crop_one.py a.webp [b.webp ...]"""
import sys

import numpy as np
from PIL import Image

for f in sys.argv[1:]:
    im = Image.open(f)
    if im.mode == "RGBA":  # already processed: put it back on white first
        bg = Image.new("RGBA", im.size, "white")
        im = Image.alpha_composite(bg, im)
    im = im.convert("RGB")
    ys, xs = np.where(np.asarray(im).min(2) < 246)
    m = 16
    box = (max(xs.min() - m, 0), max(ys.min() - m, 0), min(xs.max() + m, im.width), min(ys.max() + m, im.height))
    c = np.asarray(im.crop(box)).astype(np.float32) / 255
    a = np.clip((1 - c).max(2) * 1.0, 0, 1)  # alpha: how far the pixel is from white
    a = np.where(a < 0.012, 0, a)
    rgb = np.where(a[..., None] > 0, (c - (1 - a[..., None])) / np.maximum(a[..., None], 1e-6), 1)
    out = np.dstack([np.clip(rgb, 0, 1), a])
    Image.fromarray((out * 255 + 0.5).astype(np.uint8), "RGBA").save(f, "WEBP", quality=90, method=4)
    print(f, im.size, "->", (box[2] - box[0], box[3] - box[1]))
