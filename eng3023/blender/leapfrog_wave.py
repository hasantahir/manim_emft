"""Video 20 (LeapfrogWave), 3D layer: a genuine 1D FDTD (Yee) run. A burst of E splits into two waves,
then a steadily driven source launches a plane wave. Overlay: l3_overlays.py::LeapfrogWaveOverlay."""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bl_common as B  # noqa: E402
import tl_waves as TW  # noqa: E402
from waves_common import WaveVideo, fdtd  # noqa: E402


class LeapfrogWave(WaveVideo):
    FPS, END, FADE_OUT = TW.FPS, TW.LF_END, TW.LF_FADE

    def build(self):
        super().build()
        N, dz = TW.LF_N, TW.LF_DZ
        self.z = np.linspace(-TW.L, TW.L, N + 1)
        self.idx = np.arange(0, N + 1, 5)
        e0 = 1.5 * np.exp(-(self.z / 0.45) ** 2)
        self.h1 = fdtd(TW.LF_STEPS1, N, init_e=e0)
        lam = 3.0
        src = lambda k: 1.2 * np.sin(2 * np.pi * k * dz / lam) * min(1.0, k * dz / lam)  # noqa: E731
        self.h2 = fdtd(TW.LF_STEPS2, N, source=src)

    def step(self, t):
        if t < TW.LF_SWITCH:
            return 1, int(TW.pw(t, TW.LF_SEG1))
        return 2, int(TW.pw(t, TW.LF_SEG2))

    def update(self, t, geometry=True):
        self.camera(self.PHI, self.THETA, shift=self.SHIFT)
        if not geometry:
            return
        ph, n = self.step(t)
        he, hh = self.h1 if ph == 1 else self.h2
        n = min(n, len(he) - 1)
        self.draw(self.z, he[n], hh[n], stem_idx=self.idx)

    def state(self, t):
        return self.step(t)


if __name__ == "__main__":
    B.run(LeapfrogWave)
