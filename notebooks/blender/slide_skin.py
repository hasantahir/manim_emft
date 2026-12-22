"""Lecture 5 slide still: current crowding in a round copper wire, at four frequencies.

Four stubs of 2 mm diameter copper wire (radius a = 1 mm). The top of each is a relief of the
current density |J(r)| / |J(a)| = |J0(k r) / J0(k a)|, k = (1 - j) / delta: the higher the
frequency, the deeper the crater, and the current lives in a skin a few delta thick. The black
ring sits at r = a - delta. Frequencies 1 kHz, 10 kHz, 100 kHz, 1 MHz (delta = 2.06, 0.65,
0.21, 0.065 mm); the slide labels them.

  python slide_skin.py -- --out ../../slides/public/figures3d --only lecture5/skin-depth-wires
"""

import os

import numpy as np
from nb_common import COPPER, Dyn, FrameSet, concat, grid_surface, ramp_colours, run_frames, set_point_colours, solid, \
    static, tube, vertex_colour_material
from scipy.special import jv

SIGMA, MU0 = 5.8e7, 4e-7 * np.pi
A_MM = 1.0
FREQS = [1e3, 1e4, 1e5, 1e6]
SPACING, BODY, RELIEF = 2.9, 1.3, 1.1  # world units (wire radius = 1)


def delta_mm(f):
    return 1e3 / np.sqrt(np.pi * f * MU0 * SIGMA)


def j_profile(f, r):
    k = (1 - 1j) / delta_mm(f)
    return np.abs(jv(0, k * r * A_MM) / jv(0, k * A_MM))


class SkinWires(FrameSet):
    W, H = 1700, 820
    SAMPLES = 48
    FOCAL = 55.0
    DIST = 27.0

    def keys(self):
        return [("lecture5/skin-depth-wires", {})]

    def build(self):
        m_cu = solid("cu", COPPER, rough=0.35, metallic=0.6, emit=0.05)
        m_ring = solid("ring", "#1A1A1A", rough=0.5, emit=0.0)
        m_cut = solid("cut", "#C98B5E", rough=0.6, emit=0.1)
        th = np.linspace(0, np.pi, 61)  # back half: the front half is cut away to show the profile
        r = np.linspace(0, 1, 61)
        R, TH = np.meshgrid(r, th, indexing="ij")
        for n, f in enumerate(FREQS):
            x0 = (n - 1.5) * SPACING
            jr = j_profile(f, R)
            Z = BODY + RELIEF * jr
            P = np.stack([x0 + R * np.cos(TH), R * np.sin(TH), Z], -1)
            top = Dyn(f"top{n}", vertex_colour_material(f"top{n}", rough=0.45, emit=0.12))
            top.set(*grid_surface(P))
            set_point_colours(top.me, np.c_[ramp_colours(jr.ravel(), "#F6EEE8", "#B4501E")[:, :3], np.ones(jr.size)])
            # wire body up to the rim of the relief (the rim carries the largest current, |J(a)|)
            S = np.stack([np.stack([x0 + np.cos(th), np.sin(th), np.full_like(th, z)], -1) for z in (0.0, BODY + RELIEF)])
            static(f"body{n}", [grid_surface(S)], m_cu)
            # the cut face at y = 0: its top edge is the current-density profile |J(r)| across the diameter
            xs = np.linspace(-1, 1, 121)
            C = np.stack([np.c_[x0 + xs, 0 * xs, 0 * xs], np.c_[x0 + xs, 0 * xs, BODY + RELIEF * j_profile(f, np.abs(xs))]])
            static(f"cut{n}", [grid_surface(C)], m_cut)
            d = delta_mm(f) / A_MM
            if d < 0.9:
                rr = 1 - d
                zr = BODY + RELIEF * j_profile(f, rr) + 0.02
                static(f"ring{n}", [tube(np.c_[x0 + rr * np.cos(th), rr * np.sin(th), np.full_like(th, zr)], 0.022,
                                         sides=8)], m_ring)
        self.camera(58, -90, target=(0, 0, 1.1))

    def render_all(self, outdir, only=None, samples=None):
        for name, _ in self.keys():
            os.makedirs(os.path.join(outdir, os.path.dirname(name)), exist_ok=True)
        super().render_all(outdir, only, samples)


if __name__ == "__main__":
    run_frames(SkinWires)
