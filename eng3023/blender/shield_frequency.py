"""Video T7-4 (ShieldFrequency), 3D layer: a hollow aluminium sphere (radius 10 cm, wall 1 mm) in a uniform
alternating magnetic field, cut open to show a detector inside. The frequency sweeps from 50 Hz to 100 kHz and
back to 40 Hz.

Field: exact for a thin spherical shell. Inside, the field is uniform and equals S times the applied field;
outside, the wall currents add a dipole field. With the flux function psi = B0/2 (r^2 - (1 - S) a^3 / r) sin^2,
every field line is a curve of constant psi, so the lines stay continuous through the wall. The lines are drawn
with the amplitude |S|; the number inside the sphere is proportional to the field there. The wall is drawn
thicker than 1 mm so that it can be seen. Overlay: t7_overlays.py::ShieldFrequencyOverlay."""

import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bl_common as B  # noqa: E402
import t4_models as P  # noqa: E402
import t7_common as C  # noqa: E402
from tl_t7 import Shield as TL  # noqa: E402

A = 2.6  # sphere radius in scene units (10 cm)
TH = 0.10  # drawn wall thickness
XMAX = 12.0
FLOOR = -3.55
N = 110
LEVELS = (0.62, 1.32, 2.02, 2.72)  # distance of the lines from the axis far away
AZ = 8  # azimuths about the x axis
CUT = (math.radians(97), math.radians(222))  # azimuth range removed from the wall (facing the camera, at -y)


def az(phi):
    """Unit vector at azimuth phi about the x axis (phi = 0 along +y, 90 deg along +z)."""
    return np.array([0.0, math.cos(phi), math.sin(phi)])


def line(c0, S, x):
    """Distance from the axis at each x for the field line that is c0 away from the axis at infinity."""
    lo, hi = np.zeros_like(x), np.full_like(x, 8.0)
    for _ in range(45):
        m = 0.5 * (lo + hi)
        r = np.sqrt(m * m + x * x)
        g = m * m * np.where(r < A, S, 1 - (1 - S) * (A / np.maximum(r, 1e-6)) ** 3)
        lo, hi = np.where(g < c0 * c0, m, lo), np.where(g < c0 * c0, hi, m)
    return 0.5 * (lo + hi)


class ShieldFrequency(C.Studio):
    END, FADE_OUT = TL.END, TL.FADE

    def build(self):
        self.studio(z=FLOOR, sun=2.7, azimuth=-120.0, elevation=55)
        M = P.mats()
        m_al = B.solid("aluminium", C.ALU, rough=0.32, metallic=0.6, emit=0.12)
        # ---- cut-away wall
        th = np.linspace(0.0, math.pi, 60)
        ph = np.linspace(CUT[1], CUT[0] + 2 * math.pi, 90)
        T, F = np.meshgrid(th, ph, indexing="ij")
        U = np.stack([np.cos(T), np.sin(T) * np.cos(F), np.sin(T) * np.sin(F)], -1)
        parts = [B.grid_surface(U * A), B.grid_surface(U * (A - TH))]
        for k in (0, -1):
            parts.append(B.grid_surface(np.stack([U[:, k] * A, U[:, k] * (A - TH)], 1)))
        B.static("wall", parts, m_al)
        # ---- detector inside, on a short post; stand under the sphere
        self.det = P.empty("detector")
        C.pmt_module(M, self.det, 0.86, B.solid("window", "#E9D9A6", rough=0.2, emit=0.25, coat=0.4))
        B.static("post", [B.tube([(0, 0, -A + 0.05), (0, 0, -0.3)], 0.09, sides=20)], M["mid"])
        B.static("stand", [B.tube([(0, 0, FLOOR), (0, 0, FLOOR + 0.18)], 1.5, sides=60),
                           B.tube([(0, 0, FLOOR + 0.1), (0, 0, -A - 0.02)], 0.28, sides=30)], M["dark"])
        # ---- field lines and wall currents
        self.m_h = C.blue()
        self.lines, self.heads = B.TubeSet("lines", self.m_h, len(LEVELS) * AZ, N, 8), B.Dyn("line_heads", self.m_h)
        self.m_i = B.solid("eddy", C.AMBER, rough=0.4, emit=0.3)
        self.eddy = B.Dyn("eddy", self.m_i)
        for ob in (self.lines.ob, self.heads.ob, self.eddy.ob):
            B.unlit(ob)
        self.x = XMAX * np.sin(np.linspace(-math.pi / 2, math.pi / 2, N)) * 0.35 + 0.65 * np.linspace(-XMAX, XMAX, N)

    def state(self, t):
        return None

    def update(self, t, geometry=True):
        self.look(t, [(0.0, (74, -68, 21.5, 0, 0, 0.0, 0.085, -0.04)), (6.6, (71, -78, 20.5, 0, 0, 0.0, 0.085, -0.04)),
                      (19.6, (68, -100, 20.0, 0, 0, 0.0, 0.085, -0.04)), (26.4, (71, -92, 18.6, 0, 0, 0.0, 0.085, -0.04)),
                      (TL.END, (73, -76, 20.5, 0, 0, 0.0, 0.085, -0.04))])
        if not geometry:
            return
        S = abs(TL.inside(TL.freq(t)))
        tubes, cones = [], []
        for i, c0 in enumerate(LEVELS):
            rho = line(c0, S, self.x)
            for k in range(AZ):
                phi = 2 * math.pi * (k + 0.5 * (i % 2)) / AZ
                if CUT[0] - 0.05 < phi < CUT[1] + 0.05:  # cut-away picture: nothing in front of the opening
                    continue
                Q = self.x[:, None] * np.array([[1.0, 0, 0]]) + rho[:, None] * az(phi)
                if Q[:, 2].min() < FLOOR + 0.15:
                    continue
                tubes.append((Q, 0.034))
                cones += C.heads(Q, 0.15, at=(0.27, 0.76))
                if rho[N // 2] < A - 0.35:  # passes inside
                    cones += C.heads(Q, 0.15, at=(0.455 if i % 2 else 0.565,))  # well clear of the wall
        self.lines.set(tubes)
        self.heads.set_parts(cones)
        # ---- currents in the wall: circles about the field direction, density proportional to sin(theta)
        b = 1 - S
        rings = []
        for q in np.radians([28, 50, 70, 90, 110, 130, 152]):
            r = 0.105 * math.sqrt(max(b, 0.0) * math.sin(q))  # thinner ones stay hidden in the wall
            if r < 0.03:
                continue
            a = np.linspace(CUT[1] + 0.03, CUT[0] + 2 * math.pi - 0.03, 80)  # drawn on the remaining wall only
            R = A - TH / 2
            Q = np.stack([R * math.cos(q) + 0 * a, R * math.sin(q) * np.cos(a), R * math.sin(q) * np.sin(a)], 1)
            rings.append(B.tube(Q, r, sides=10))
            rings += C.heads(Q, 2.4 * r, sign=-1.0, at=(0.1, 0.45, 0.8, 0.93))  # opposes the applied field (+x)
        self.eddy.set_parts(rings)

    def labels(self, t):
        return {"wall": (0.0, 0.0, A + 0.1), "field": (-5.6, 0.0, 2.72), "det": (0.0, 0.0, 0.75)}


if __name__ == "__main__":
    B.run(ShieldFrequency)
