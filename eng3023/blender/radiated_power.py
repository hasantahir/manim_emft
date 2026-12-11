"""Video 56 (RadiatedPower), 3D layer: a sphere round the dipole is cut into strips of constant theta; each
strip lights up with a shade proportional to S ~ sin^2(theta), and a Poynting arrow of that length.
Overlay: l6_overlays.py::RadiatedPowerOverlay (running sum, 8 pi / 3, P and R_rad)."""

import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bl_common as B  # noqa: E402
import tl_radiated_power as TL  # noqa: E402

LIGHT = np.array([0.92, 0.88, 0.95])  # sRGB of the faintest strip (still visible on a projector)
DEEP = np.array([0x6A, 0x1B, 0x9A]) / 255


def mix_hex(w):
    c = LIGHT + (DEEP - LIGHT) * w
    return "#" + "".join(f"{int(round(255 * v)):02X}" for v in c)


def sph(r, th, ph):
    return np.array([r * math.sin(th) * math.cos(ph), r * math.sin(th) * math.sin(ph), r * math.cos(th)])


class RadiatedPower(B.Video):
    FPS, END, FADE_OUT = TL.FPS, TL.END, TL.FADE_OUT
    FOCAL = 55.0
    PHI, THETA, SHIFT = 70.0, -50.0, (0.2, 0.0)
    ARROW_PHI = math.radians(-140.0)  # left silhouette of the sphere as seen by the camera

    def build(self):
        Rs, nb = TL.RS, TL.NB
        self.edges = np.linspace(0, math.pi, nb + 1)
        self.mids = 0.5 * (self.edges[1:] + self.edges[:-1])
        m_grid = B.solid("grid", "#8A8A8A", rough=0.8, emit=0.1)
        m_cu = B.solid("copper", B.COPPER, rough=0.35, metallic=0.7, emit=0.0)
        self.m_arrow = B.solid("arrow", B.PURPLE, rough=0.4, emit=0.3)
        parts = []
        for th in self.edges[1:-1]:
            parts.append(B.tube([sph(Rs * 1.004, th, p) for p in np.linspace(0, 2 * math.pi, 97)], 0.009, sides=6,
                                closed=False))
        for p in np.linspace(0, 2 * math.pi, 12, endpoint=False):
            parts.append(B.tube([sph(Rs * 1.004, th, p) for th in np.linspace(0, math.pi, 61)], 0.009, sides=6))
        B.static("grid", parts, m_grid)
        B.static("dipole", [B.tube([(0, 0, s * 0.06), (0, 0, s * 0.42)], 0.055) for s in (1, -1)], m_cu)
        self.bands = []
        for i, m in enumerate(self.mids):
            mat = B.glass(f"band{i}", mix_hex(math.sin(m) ** 2), face=0.92, edge=0.97, emit=0.2)
            self.bands.append(B.Dyn(f"band{i}", mat))
        self.arrows = B.Dyn("arrows", self.m_arrow)

    def band_progress(self, t):
        a, b = TL.BANDS
        slot = (b - a) / TL.NB
        return [B.progress(t, (a + i * slot, a + (i + 1) * slot)) for i in range(TL.NB)]

    def update(self, t, geometry=True):
        self.camera(self.PHI, self.THETA, shift=self.SHIFT)
        if not geometry:
            return
        Rs = TL.RS
        arrows = []
        for i, (s, a, b) in enumerate(zip(self.band_progress(t), self.edges[:-1], self.edges[1:])):
            if s <= 1e-3:
                self.bands[i].set([], [])
                continue
            ths = np.linspace(a, b, 5)
            phs = np.linspace(self.ARROW_PHI, self.ARROW_PHI + 2 * math.pi * s, max(int(64 * s), 2))
            X = np.array([[sph(Rs, th, p) for p in phs] for th in ths])
            self.bands[i].set(*B.grid_surface(X))
            m = self.mids[i]
            L = 1.0 * math.sin(m) ** 2 * s
            if L > 0.05:
                arrows.append(B.arrow(sph(Rs + 0.01, m, self.ARROW_PHI), sph(Rs + 0.01 + L, m, self.ARROW_PHI),
                                      r=0.03, head_r=0.08, head_len=0.18))
        self.arrows.set_parts(arrows)

    def state(self, t):
        return tuple(round(s, 6) for s in self.band_progress(t))


if __name__ == "__main__":
    B.run(RadiatedPower)
