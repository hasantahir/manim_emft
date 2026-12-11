"""Video 55 (RadiationPattern), 3D layer rendered in Blender (Cycles).

The short-dipole power pattern U ~ sin^2(theta): its E-plane cut grows, then the H-plane cut, then the
E-plane cut is swept round the z axis and fills the doughnut. Captions, the z label and the dB polar plot
come from the LaTeX overlay l6_overlays.py::RadiationPatternOverlay.

    python radiation_pattern.py -- --project /tmp/bl/rp_proj.json
    python radiation_pattern.py -- --render /tmp/bl/rp
"""

import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bl_common as B  # noqa: E402
import timeline_rp as TL  # noqa: E402


def profile(n=480):
    u = np.linspace(0, 2 * np.pi, n + 1)
    r = TL.A * np.sin(u) ** 2
    return np.stack([r * np.sin(u), 0 * u, r * np.cos(u)], axis=1)


def rot_z(P, a):
    c, s = math.cos(a), math.sin(a)
    return P @ np.array([[c, s, 0], [-s, c, 0], [0, 0, 1]])


class RadiationPattern(B.Video):
    FPS, END, FADE_OUT = TL.FPS, TL.END, TL.FADE_OUT
    FOCAL, DIST = TL.FOCAL, TL.DIST
    LINE_R = 0.045

    def build(self):
        m_axis = B.solid("axis", B.AXIS, rough=0.8, emit=0.0)
        m_cu = B.solid("copper", B.COPPER, rough=0.35, metallic=0.7, emit=0.0)
        self.m_line = B.solid("cut", B.PURPLE, rough=0.45, emit=0.3)
        m_pat = B.glass("pattern", B.PURPLE, face=0.6, edge=0.93)
        dashes, z = [], -2.6
        while z < 2.6:
            dashes.append(B.tube([(0, 0, z), (0, 0, min(z + 0.16, 2.6))], 0.018, sides=10))
            z += 0.26
        B.static("axis", dashes, m_axis)
        B.static("dipole", [B.tube([(0, 0, s * 0.06), (0, 0, s * 0.45)], 0.055) for s in (1, -1)], m_cu)
        self.P = profile()
        self.H = np.array([[TL.A * math.cos(a), TL.A * math.sin(a), 0] for a in np.linspace(0, 2 * np.pi, 361)])
        self.ecut = B.Dyn("ecut", self.m_line)
        self.hcut = B.Dyn("hcut", self.m_line)
        self.sweep = B.Dyn("sweep", self.m_line)
        self.pat = B.Dyn("pattern", m_pat)

    def partial(self, P, s):
        k = int(round(s * (len(P) - 1)))
        return P[:k + 1] if k >= 1 else P[:0]

    def update(self, t, geometry=True):
        phi = TL.PHI0 + (TL.PHI1 - TL.PHI0) * B.progress(t, TL.CAM_MOVE)
        self.camera(phi, TL.THETA, shift=(TL.SHIFT_X, 0.0))
        if not geometry:
            return
        self.ecut.set(*B.tube(self.partial(self.P, B.progress(t, TL.E_CUT)), self.LINE_R))
        self.hcut.set(*B.tube(self.partial(self.H, B.progress(t, TL.H_CUT)), self.LINE_R))
        s = B.progress(t, TL.SWEEP)
        sweeping = TL.SWEEP[0] <= t <= TL.SWEEP[1]
        self.sweep.set(*(B.tube(rot_z(self.P, math.pi * s), 0.8 * self.LINE_R) if sweeping and s > 0 else ([], [])))
        if t >= TL.SWEEP[0] and s > 1e-3:
            Q = self.P[::2]
            phis = np.linspace(0, math.pi * s, max(int(90 * s), 2))
            X = np.stack([rot_z(Q, a) for a in phis], axis=1)
            self.pat.set(*B.grid_surface(X))
        else:
            self.pat.set([], [])

    def state(self, t):
        return tuple(round(B.progress(t, sp), 6) for sp in (TL.E_CUT, TL.H_CUT, TL.SWEEP, TL.CAM_MOVE)) + (
            TL.SWEEP[0] <= t <= TL.SWEEP[1],)

    def labels(self, t):
        return {"z": (0.0, 0.0, 2.85)}


if __name__ == "__main__":
    B.run(RadiationPattern)
