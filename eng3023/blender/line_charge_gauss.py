"""Video 9 (LineChargeGauss), 3D layer: a line charge with radial E, and a Gaussian cylinder whose side
carries all the flux. Overlay: l2_overlays.py::LineChargeGaussOverlay."""

import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bl_common as B  # noqa: E402
import tl_linecharge as TL  # noqa: E402

R, LC = 1.4, 3.2


class LineChargeGauss(B.Video):
    FPS, END, FADE_OUT = TL.FPS, TL.END, TL.FADE_OUT
    FOCAL, DIST = 60.0, 20.0

    def build(self):
        self.m_cu = B.solid("line", B.COPPER, rough=0.35, metallic=0.6, emit=0.05)
        self.mE = B.solid("E", B.E_COLOR, rough=0.4, emit=0.25)
        self.m_side = B.glass("side", B.DIELECTRIC, face=0.35, edge=0.6, emit=0.15)
        self.m_cap = B.glass("cap", B.DIELECTRIC, face=0.35, edge=0.5, emit=0.15)
        self.m_rim = B.solid("rim", "#1A1A1A", rough=0.6, emit=0.0)
        B.static("line", [B.tube([(0, 0, -3.25), (0, 0, 3.25)], 0.06, sides=16)], self.m_cu)
        self.arrows = B.Dyn("E", self.mE)
        a = np.linspace(0, 2 * np.pi, 97)
        side = np.stack([np.stack([R * np.cos(a), R * np.sin(a), np.full_like(a, z)], axis=1)
                         for z in np.linspace(-LC / 2, LC / 2, 2)])
        B.static("side", [B.grid_surface(side)], self.m_side)
        caps = []
        for z in (-LC / 2, LC / 2):
            ring = np.stack([R * np.cos(a[:-1]), R * np.sin(a[:-1]), np.full(96, z)], axis=1)
            V = np.vstack([ring, [(0, 0, z)]])
            caps.append((V, [(k, (k + 1) % 96, 96) for k in range(96)]))
        B.static("caps", caps, self.m_cap, smooth=False)
        B.static("rims", [B.tube([(R * math.cos(t), R * math.sin(t), z) for t in a], 0.016, sides=6)
                          for z in (-LC / 2, LC / 2)], self.m_rim)
        self.dirs = [(z, k * 2 * np.pi / 8) for z in (-1.0, 0.0, 1.0) for k in range(8)]

    def update(self, t, geometry=True):
        az = -35.0 + 55.0 * B.progress(t, TL.CAM)
        self.camera(70.0, az, shift=(-0.15, 0.0))
        if not geometry:
            return
        g = B.progress(t, TL.LINE_IN)
        B.fade_material(self.m_cu, g)
        arr = []
        if g > 0:
            for z, ang in self.dirs:
                d = np.array([math.cos(ang), math.sin(ang), 0])
                p0 = np.array([0, 0, z]) + 0.2 * d
                arr.append(B.arrow(p0, p0 + 2.4 * g * d, r=0.025, head_r=0.075, head_len=0.22))
        self.arrows.set_parts(arr)
        c = B.progress(t, TL.CYL_IN)
        for m in (self.m_side, self.m_cap, self.m_rim):
            B.fade_material(m, c)
        s = B.progress(t, TL.SIDE_GREEN)
        d, gr = np.array(B.lin(B.DIELECTRIC)), np.array(B.lin(B.TOTAL))
        col = tuple(d + (gr - d) * s)
        p = self.m_side.node_tree.nodes["Principled BSDF"]
        p.inputs["Base Color"].default_value = col
        p.inputs["Emission Color"].default_value = col
        mr = self.m_side.node_tree.nodes["Map Range"]
        mr.inputs["To Min"].default_value = 0.35 + 0.1 * s

    def state(self, t):
        return tuple(round(B.progress(t, s), 4) for s in (TL.LINE_IN, TL.CYL_IN, TL.SIDE_GREEN, TL.CAM))


if __name__ == "__main__":
    B.run(LineChargeGauss)
