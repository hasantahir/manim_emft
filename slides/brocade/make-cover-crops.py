"""Cut the quiet-cover assets out of the woven brocade backgrounds.

cover-motif-blockN.png : the block's EMC motif, cream ground and weft lines made transparent
cover-band.png         : one slim woven band, used along the foot of cover and end slides

Run from slides/ after rebuilding the brocade PNGs:  python3 brocade/make-cover-crops.py
"""
import numpy as np
from PIL import Image

A = 'public/assets/'


def clean(a):
    rgb = a.astype(int)[..., :3]
    sat = rgb.max(2) - rgb.min(2)
    lum = rgb.sum(2)
    score = np.maximum(sat - 45, 430 - lum)  # keep coloured or dark threads only
    alpha = np.clip(score * 255 / 50, 0, 255).astype(np.uint8)
    im = Image.fromarray(np.dstack([rgb.astype(np.uint8), alpha]), 'RGBA')
    x0, y0, x1, y1 = im.getchannel('A').getbbox()
    return im.crop((max(x0 - 4, 0), max(y0 - 4, 0), x1 + 4, y1 + 4))


for n in range(1, 7):
    src = np.asarray(Image.open(f'{A}brocade-block{n}.png').convert('RGB'))
    clean(src[395:690, 1490:1800]).save(f'{A}cover-motif-block{n}.png', optimize=True)

src = np.asarray(Image.open(f'{A}brocade-block1.png').convert('RGB'))
clean(src[800:858, 60:1876]).save(f'{A}cover-band.png', optimize=True)
