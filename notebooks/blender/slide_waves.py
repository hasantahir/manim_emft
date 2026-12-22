"""Still 3D pictures for the lecture slides, built from the L5 notebook scene (l5_lossy.py).

  lecture4/plane-wave-3d.webp   lossless plane wave: E, H and the direction of travel at right
                                angles, with square outlines marking two wavefronts (planes of
                                constant phase) at the E crests
  lecture5/lossy-wave-3d.webp   the same wave in a medium with loss tangent 0.3: two wavelengths decaying to 16 %,
                                envelope, z = delta marker, H lagging E by 8 degrees

Run:  python slide_waves.py -- --out ../../slides/public/figures3d
"""

import os

import numpy as np
from l5_lossy import LEN, LOG_P, Lossy
from nb_common import Dyn, concat, run_frames, solid, tube

LOSSLESS = -9.0  # log10 of the loss tangent used for the lossless picture


class SlideWaves(Lossy):
    W, H = 1600, 1000
    SAMPLES = 48

    def keys(self):
        return [("lecture4/plane-wave-3d", dict(logp=LOSSLESS, t=0)),
                ("lecture5/lossy-wave-3d", dict(logp=-0.5, t=0))]

    def build(self):
        super().build()
        self.fronts = Dyn("fronts", solid("fronts", "#8A8A8A", rough=0.6, emit=0.1))
        self.lossy_parts = [o for o in self.sc.objects if o.name.startswith(("floor", "face"))]

    def pose(self, logp, t):
        LOG_P.append(logp)  # Lossy.pose looks the loss tangent up by index
        try:
            super().pose(len(LOG_P) - 1, t)
        finally:
            LOG_P.pop()
        lossless = logp < -5
        for o in self.lossy_parts:
            o.hide_render = lossless
        if lossless:
            self.env.set(np.zeros((0, 3)), [])
            s = 1.45
            rings = []
            for z in (0.0, LEN / 2):  # E crests at omega t = 0: beta z = 0 and 2 pi (two wavelengths shown)
                z = z + 0.001
                c = [[z, -s, -s], [z, s, -s], [z, s, s], [z, -s, s], [z, -s, -s]]
                rings.append(tube(c, 0.02, sides=8))
            self.fronts.set(*concat(rings))
        else:
            self.fronts.set(np.zeros((0, 3)), [])

    def render_all(self, outdir, only=None, samples=None):
        for name, _ in self.keys():
            os.makedirs(os.path.join(outdir, os.path.dirname(name)), exist_ok=True)
        super().render_all(outdir, only, samples)


if __name__ == "__main__":
    run_frames(SlideWaves)
