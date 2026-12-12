"""Video 7 (FluxIntegral), 3D layer: a uniform E crossing a flat surface split into patches with unit
normals; tilting the surface by theta scales every contribution by cos(theta).
Overlay: l2_overlays.py::FluxIntegralOverlay."""

import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bl_common as B  # noqa: E402
import tl_flux as TL  # noqa: E402

N, SIDE = 4, 3.0
H = SIDE / N


def rot(p, th):
    x, y, z = p
    return np.array([x, y * math.cos(th) - z * math.sin(th), y * math.sin(th) + z * math.cos(th)])


class FluxIntegral(B.Video):
    FPS, END, FADE_OUT = TL.FPS, TL.END, TL.FADE_OUT
    FOCAL, DIST = 57.0, 20.0

    def build(self):
        self.mE = B.solid("E", B.E_COLOR, rough=0.4, emit=0.25)
        self.m_patch = B.glass("patch", B.TOTAL, face=0.5, edge=0.6, emit=0.2)
        self.m_edge = B.solid("edge", "#1A1A1A", rough=0.6, emit=0.0)
        self.m_n = B.solid("normal", "#1A1A1A", rough=0.5, emit=0.0)
        self.field, self.patch = B.Dyn("field", self.mE), B.Dyn("patch", self.m_patch, smooth=False)
        self.edge, self.nrm = B.Dyn("edge", self.m_edge), B.Dyn("normals", self.m_n)
        self.xy = [(x + 0.2, y + 0.2) for x in np.linspace(-1.5, 1.5, 4) for y in np.linspace(-1.5, 1.5, 4)]

    def update(self, t, geometry=True):
        self.camera(64.0, -50.0, shift=(-0.12, 0.0))
        if not geometry:
            return
        th = math.radians(TL.theta(t))
        g = B.progress(t, TL.FIELD_IN)
        if g > 0:
            z1 = -1.75 + 3.95 * g
            self.field.set_parts([B.arrow((x, y, -1.75), (x, y, z1), r=0.025, head_r=0.075, head_len=0.22)
                                  for x, y in self.xy])
        a_s, a_n = B.progress(t, TL.SURF_IN), B.progress(t, TL.NORM_IN)
        c = max(math.cos(th), 0.0)
        mr = self.m_patch.node_tree.nodes["Map Range"]
        op = (0.25 + 0.55 * c) * a_s
        mr.inputs["To Min"].default_value, mr.inputs["To Max"].default_value = op, min(op + 0.1, 1.0)
        B.fade_material(self.m_edge, a_s)
        B.fade_material(self.m_n, a_n)
        quads, edges, arrows = [], [], []
        nvec = rot([0, 0, 1], th)
        for i in range(N):
            for j in range(N):
                x0, y0 = -SIDE / 2 + i * H, -SIDE / 2 + j * H
                cs = [rot(p, th) for p in ([x0, y0, 0], [x0 + H, y0, 0], [x0 + H, y0 + H, 0], [x0, y0 + H, 0])]
                quads.append((np.array(cs), [(0, 1, 2, 3)]))
                edges.append(B.tube(cs + [cs[0]], 0.014, sides=6))
                p = rot([x0 + H / 2, y0 + H / 2, 0], th)
                arrows.append(B.arrow(p, p + 0.7 * nvec, r=0.022, head_r=0.065, head_len=0.18))
        self.patch.set_parts(quads if a_s > 0 else [])
        self.edge.set_parts(edges if a_s > 0 else [])
        self.nrm.set_parts(arrows if a_n > 0 else [])

    def state(self, t):
        return (round(TL.theta(t), 5),
                *(round(B.progress(t, s), 4) for s in (TL.FIELD_IN, TL.SURF_IN, TL.NORM_IN)))


if __name__ == "__main__":
    B.run(FluxIntegral)
