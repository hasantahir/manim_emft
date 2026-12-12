"""Video 24 (PoyntingVector), 3D layer: S = E x H along +z, drawn at an observation plane z = 0 where it
pulses between 0 and E0^2/eta. Overlay (S(t) trace and its running average): l3_overlays.py::PoyntingVectorOverlay."""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bl_common as B  # noqa: E402
import tl_waves as TW  # noqa: E402
from waves_common import WaveVideo, to3d  # noqa: E402

E0, LAM, T = 1.1, 4.0, 2.0
ZP = 0.0


def e_at(z, tw):
    return E0 * np.cos(2 * np.pi * tw / T - 2 * np.pi * (z + TW.L) / LAM)


class PoyntingVector(WaveVideo):
    FPS, END, FADE_OUT = TW.FPS, TW.PV_END, TW.PV_FADE
    Z1 = 3.0

    def build(self):
        super().build()
        self.zs = np.linspace(-TW.L, 2.0, 141)
        self.idx = np.arange(0, 141, 2)
        m_plane = B.glass("plane", B.DIELECTRIC, face=0.35, edge=0.45, emit=0.1)
        c = [to3d(ZP, ex=a, hy=b) for a, b in ((-1.4, -1.4), (1.4, -1.4), (1.4, 1.4), (-1.4, 1.4))]
        B.static("plane", [(np.array(c), [(0, 1, 2, 3)])], m_plane, smooth=False)
        m_edge = B.solid("edge", "#9E9E9E", rough=0.8, emit=0.1)
        B.static("plane_edge", [B.tube(c + [c[0]], 0.012, sides=6)], m_edge)
        self.mS = B.solid("S", B.PURPLE, rough=0.35, emit=0.3)
        self.dS = B.Dyn("S", self.mS)

    def update(self, t, geometry=True):
        self.camera(self.PHI, self.THETA, shift=self.SHIFT)
        if not geometry:
            return
        tw = TW.pw(t, TW.PV_T)
        ev = e_at(self.zs, tw)
        self.draw(self.zs, ev, 0.8 * ev, stem_idx=self.idx)
        e = e_at(ZP, tw)
        ls = 2.6 * e * e / (E0 * E0)
        self.dS.set(*(B.arrow(to3d(ZP, ex=0.02), to3d(ZP + ls, ex=0.02), r=0.06, head_r=0.16, head_len=0.35)
                      if ls > 0.12 else ([], [])))

    def state(self, t):
        return round(TW.pw(t, TW.PV_T), 6)


if __name__ == "__main__":
    B.run(PoyntingVector)
