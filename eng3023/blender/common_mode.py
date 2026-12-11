"""Video 60 (CommonModeRadiation), 3D layer: a two-wire cable segment with its current arrows, and beside
it the far-field pattern of the pair for equal currents. With differential-mode currents the two fields
nearly cancel (two small lobes in the plane of the pair, size ~ ks); as the second current reverses to
common mode the pattern swells into the doughnut of a single wire carrying 2I.
Overlay (formulas, worked example): l6_overlays.py::CommonModeOverlay."""

import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bl_common as B  # noqa: E402
import tl_common_mode as TL  # noqa: E402

PX, SP, HL = -4.0, 0.35, 1.6  # pair centre x, half spacing, half length
PC, RC = np.array([0.2, 0.0, 0.0]), 2.5  # pattern centre, common-mode peak radius
INK = "#212121"


def field(th, ph, i2):
    a = 0.5 * TL.KS * math.sin(th) * math.cos(ph)
    return 0.5 * math.sin(th) * abs(np.exp(1j * a) + i2 * np.exp(-1j * a))  # 1 for common mode


class CommonMode(B.Video):
    FPS, END, FADE_OUT = TL.FPS, TL.END, TL.FADE
    FOCAL, DIST = 70.0, 28.0

    def build(self):
        self.m_cu = B.solid("copper", B.COPPER, rough=0.35, metallic=0.6, emit=0.05)
        self.m_ink = B.solid("ink", INK, rough=0.5, emit=0.05)
        self.m_grid = B.solid("grid", "#9E9E9E", rough=0.8, emit=0.15)
        self.m_cut = B.solid("cut", B.PURPLE, rough=0.4, emit=0.3)
        self.m_pat = B.glass("pattern", B.PURPLE, face=0.45, edge=0.9)
        B.static("pair", [B.tube([(PX + s * SP, 0, -HL), (PX + s * SP, 0, HL)], 0.055) for s in (1, -1)], self.m_cu)
        a = np.linspace(0, 2 * math.pi, 145)
        grid = [B.tube([PC + r * RC * np.array([math.cos(x), math.sin(x), 0]) for x in a], 0.012, sides=6)
                for r in (0.5, 1.0)]
        for k in range(12):
            x = k * math.pi / 6
            grid.append(B.tube([PC, PC + RC * np.array([math.cos(x), math.sin(x), 0])], 0.009, sides=6))
        self.grid = B.static("grid", grid, self.m_grid)
        self.arr, self.cut, self.pat = B.Dyn("arr", self.m_ink), B.Dyn("cut", self.m_cut), B.Dyn("pat", self.m_pat)

    def update(self, t, geometry=True):
        self.camera(74.0, -90.0, shift=(0.098, 0.03))
        if not geometry:
            return
        B.fade_material(self.m_cu, B.progress(t, TL.PAIR_IN))
        B.fade_material(self.m_ink, B.progress(t, TL.PAIR_IN))
        i2 = TL.i2(t)
        parts = []
        for x, cur in ((PX - SP - 0.28, 1.0), (PX + SP + 0.28, i2)):
            if abs(cur) > 0.04:
                h = 0.6 * cur
                parts.append(B.arrow((x, 0, -h), (x, 0, h), r=0.04, head_r=0.11, head_len=0.26))
        self.arr.set_parts(parts)
        g = B.progress(t, TL.DM_PAT_IN)
        B.fade_material(self.m_grid, g)
        B.fade_material(self.m_pat, g)
        B.fade_material(self.m_cut, g)
        if g > 0:
            ths = np.linspace(0.01, math.pi - 0.01, 61)
            phs = np.linspace(0, 2 * math.pi, 121)
            X = np.array([[PC + g * RC * field(th, p, i2) * np.array([math.sin(th) * math.cos(p),
                                                                    math.sin(th) * math.sin(p), math.cos(th)])
                           for p in phs] for th in ths])
            self.pat.set(*B.grid_surface(X))
            self.cut.set(*B.tube([PC + g * RC * field(math.pi / 2, p, i2) * np.array([math.cos(p), math.sin(p), 0])
                                  for p in phs], 0.035, sides=8, closed=True))
        else:
            self.pat.set([], [])
            self.cut.set([], [])

    def state(self, t):
        return (round(TL.i2(t), 5), round(B.progress(t, TL.PAIR_IN), 4), round(B.progress(t, TL.DM_PAT_IN), 4))

    def labels(self, t):
        return {"i1": (PX - SP - 0.62, 0, 0.0), "i2": (PX + SP + 0.62, 0, 0.0), "s": (PX, 0, -HL - 0.3),
                "pat": (PC[0], 0, -2.0)}


if __name__ == "__main__":
    B.run(CommonMode)
