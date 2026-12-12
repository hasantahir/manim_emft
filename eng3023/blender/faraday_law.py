"""Video 12 (FaradayLaw), 3D layer: a wire loop in an oscillating uniform B; the induced E circulates
round the loop (Lenz), and doubling the loop area doubles the emf. Overlay (graph, law):
l2_overlays.py::FaradayLawOverlay."""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bl_common as B  # noqa: E402
import tl_faraday as TL  # noqa: E402

X0 = -2.2
Y0, Y1 = -TL.HGT / 2, TL.HGT / 2


class FaradayLaw(B.Video):
    FPS, END, FADE_OUT = TL.FPS, TL.END, TL.FADE_OUT
    FOCAL, DIST = 62.0, 20.0

    def build(self):
        self.m_cu = B.solid("loop", B.COPPER, rough=0.35, metallic=0.6, emit=0.05)
        self.mB = B.solid("B", B.H_COLOR, rough=0.4, emit=0.25)
        self.mE = B.solid("E", B.E_COLOR, rough=0.4, emit=0.3)
        self.m_fill = B.glass("flux", B.H_COLOR, face=0.2, edge=0.25, emit=0.2)
        self.loop, self.fill = B.Dyn("loop", self.m_cu), B.Dyn("fill", self.m_fill, smooth=False)
        self.bf, self.ea = B.Dyn("B", self.mB), B.Dyn("E", self.mE)
        self.grid = [(x, y) for x in np.arange(-2.9, 2.1, 0.7) for y in np.arange(-1.75, 1.8, 0.7)]

    def update(self, t, geometry=True):
        self.camera(56.0, -70.0, shift=(0.15, 0.02))
        if not geometry:
            return
        x, w = TL.tt(t), TL.width(t)
        b = TL.bval(x)
        a = B.progress(t, TL.LOOP_IN)
        B.fade_material(self.m_cu, a)
        x1 = X0 + w
        cs = [(X0, Y0, 0), (x1, Y0, 0), (x1, Y1, 0), (X0, Y1, 0)]
        self.loop.set(*B.tube(cs + [cs[0], cs[1]], 0.055, sides=12))
        mr = self.m_fill.node_tree.nodes["Map Range"]
        op = 0.08 + 0.3 * abs(b)
        mr.inputs["To Min"].default_value, mr.inputs["To Max"].default_value = op * a, op * a
        self.fill.set(np.array(cs, float), [(0, 1, 2, 3)])
        arrows = []
        if abs(b) > 0.04:
            L = 1.1 * abs(b)
            s = np.sign(b)
            for gx, gy in self.grid:
                arrows.append(B.arrow((gx, gy, -s * L / 2), (gx, gy, s * L / 2), r=0.022, head_r=0.07,
                                      head_len=0.2))
        self.bf.set_parts(arrows)
        ea = []
        e = TL.emf(x, w)
        if t >= TL.E_ON and abs(e) > 0.08:
            L = 0.45 * min(abs(e), 2.0) / (w / 1.8) ** 0.0
            mids = [((X0 + x1) / 2, Y0 - 0.2, (1, 0)), (x1 + 0.2, 0.0, (0, 1)), ((X0 + x1) / 2, Y1 + 0.2, (-1, 0)),
                    (X0 - 0.2, 0.0, (0, -1))]
            for mx, my, d in mids:
                d = np.array([d[0], d[1], 0.0]) * np.sign(e)  # positive emf: anticlockwise seen from +z
                p = np.array([mx, my, 0.0])
                ea.append(B.arrow(p - L * d, p + L * d, r=0.045, head_r=0.12, head_len=0.3))
        self.ea.set_parts(ea)

    def state(self, t):
        return round(TL.tt(t), 6), round(TL.width(t), 6), round(B.progress(t, TL.LOOP_IN), 4), t >= TL.E_ON

    def labels(self, t):
        return {"B": (-2.9, 1.75, 0.85)}


if __name__ == "__main__":
    B.run(FaradayLaw)
