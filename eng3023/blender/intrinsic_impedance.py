"""Video 23 (IntrinsicImpedance), 3D layer: E and H in phase with E/H = eta everywhere; raising eps_r to 4
halves eta (H doubles for the same E) and halves the wavelength. Overlay: l3_overlays.py::IntrinsicImpedanceOverlay."""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bl_common as B  # noqa: E402
import tl_waves as TW  # noqa: E402
from waves_common import WaveVideo  # noqa: E402

E0, LAM0, T = 1.1, 4.0, 2.0


class IntrinsicImpedance(WaveVideo):
    FPS, END, FADE_OUT = TW.FPS, TW.II_END, TW.II_FADE

    def build(self):
        super().build()
        self.zs = np.linspace(-TW.L, TW.L, 193)
        self.idx = np.arange(0, 193, 2)

    def update(self, t, geometry=True):
        self.camera(self.PHI, self.THETA, shift=self.SHIFT)
        if not geometry:
            return
        tw, er = TW.pw(t, TW.II_T), TW.pw(t, TW.II_ER)
        k = 2 * np.pi * np.sqrt(er) / LAM0
        ev = E0 * np.cos(2 * np.pi * tw / T - k * (self.zs + TW.L))
        hv = ev * np.sqrt(er) * 0.75  # H to scale: H = E / eta, eta = eta0 / sqrt(eps_r)
        self.draw(self.zs, ev, hv, stem_idx=self.idx)

    def state(self, t):
        return round(TW.pw(t, TW.II_T), 6), round(TW.pw(t, TW.II_ER), 6)


if __name__ == "__main__":
    B.run(IntrinsicImpedance)
