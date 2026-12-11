"""Video 59 (TwoElementArray), 3D layer: two vertical half-wave dipoles lambda/2 apart along x. The array
factor is traced in the horizontal plane as the observation direction phi sweeps round, then the full 3D
pattern (element pattern x array factor) appears and steers as the feed phase alpha changes.
Overlay (phasors, formulas): l6_overlays.py::TwoElementArrayOverlay."""

import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bl_common as B  # noqa: E402
import tl_dipoles as TL  # noqa: E402

R = 2.6  # pattern radius
D = 0.55  # half spacing drawn (d = lambda/2)
KD = math.pi


def af(phi, alpha, th=math.pi / 2):
    return abs(1 + np.exp(1j * (KD * math.sin(th) * math.cos(phi) + alpha))) / 2


def elem(th):
    s = math.sin(th)
    return 0.0 if abs(s) < 1e-6 else abs(math.cos(math.pi / 2 * math.cos(th)) / s)


def hpt(phi, alpha, scale=1.0):
    return R * scale * af(phi, alpha) * np.array([math.cos(phi), math.sin(phi), 0.0])


class TwoElementArray(B.Video):
    FPS, END, FADE_OUT = TL.FPS, TL.AR_END, TL.AR_FADE
    FOCAL, DIST = 62.0, 20.0

    def build(self):
        self.m_cu = B.solid("copper", B.COPPER, rough=0.35, metallic=0.6, emit=0.05)
        self.m_grid = B.solid("grid", "#9E9E9E", rough=0.8, emit=0.15)
        self.m_ray = B.solid("ray", "#616161", rough=0.6, emit=0.1)
        self.m_cut = B.solid("cut", B.PURPLE, rough=0.4, emit=0.3)
        self.m_pat = B.glass("pattern", B.PURPLE, face=0.45, edge=0.88)
        B.static("dipoles", [B.tube([(s * D, 0, g * 0.06), (s * D, 0, g * 0.75)], 0.05) for s in (1, -1)
                             for g in (1, -1)], self.m_cu)
        a = np.linspace(0, 2 * math.pi, 145)
        grid = [B.tube([(r * R * math.cos(x), r * R * math.sin(x), 0) for x in a], 0.01, sides=6) for r in (0.5, 1.0)]
        for k in range(12):
            x = k * math.pi / 6
            grid.append(B.tube([(0, 0, 0), (R * math.cos(x), R * math.sin(x), 0)], 0.008, sides=6))
        B.static("grid", grid, self.m_grid)
        self.ray, self.cut, self.pat = B.Dyn("ray", self.m_ray), B.Dyn("cut", self.m_cut), B.Dyn("pat", self.m_pat)
        self.tip = B.Dyn("tip", self.m_cut)

    def update(self, t, geometry=True):
        self.camera(58.0, -72.0, shift=(0.22, 0.0))
        if not geometry:
            return
        phi, alpha = TL.ar_phi(t), TL.ar_alpha(t)
        B.fade_material(self.m_ray, B.progress(t, TL.AR_RAY_IN))
        d = np.array([math.cos(phi), math.sin(phi), 0.0])
        self.ray.set_parts([B.tube([d * (0.3 * k), d * (0.3 * k + 0.18)], 0.014, sides=6) for k in range(11)])
        if t < TL.AR_FULL:
            if phi > 0.02:
                ps = np.linspace(0, phi, max(int(200 * phi / (2 * math.pi)), 4))
                self.cut.set(*B.tube([hpt(p, alpha) for p in ps], 0.04, sides=8))
            else:
                self.cut.set([], [])
        else:
            ps = np.linspace(0, 2 * math.pi, 241)
            self.cut.set(*B.tube([hpt(p, alpha) for p in ps], 0.04, sides=8, closed=True))
        self.tip.set(*(B.sphere(hpt(phi, alpha), 0.09) if t >= TL.AR_PH_IN[0] else ([], [])))
        ap = B.progress(t, TL.AR_PAT_IN)
        B.fade_material(self.m_pat, ap)
        if ap > 0:
            ths = np.linspace(0.02, math.pi - 0.02, 50)
            phs = np.linspace(0, 2 * math.pi, 97)
            X = np.array([[0.98 * R * af(p, alpha, th) * elem(th) * np.array([math.sin(th) * math.cos(p),
                                                                            math.sin(th) * math.sin(p), math.cos(th)])
                           for p in phs] for th in ths])
            self.pat.set(*B.grid_surface(X))
        else:
            self.pat.set([], [])

    def state(self, t):
        return (round(TL.ar_phi(t), 5), round(TL.ar_alpha(t), 5), t < TL.AR_FULL,
                *(round(B.progress(t, s), 4) for s in (TL.AR_RAY_IN, TL.AR_PAT_IN)), t >= TL.AR_PH_IN[0])

    def labels(self, t):
        return {"d": (0, -0.9, -1.2)}


if __name__ == "__main__":
    B.run(TwoElementArray)
