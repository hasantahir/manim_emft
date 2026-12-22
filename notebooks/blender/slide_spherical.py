"""Lecture 4 slide still: spherical wavefronts become plane waves far from the source.

A point source (dark sphere) at the origin. Five wavefronts, one wavelength apart, are drawn as
grey caps of spheres over the same cone of directions (only its back half, so the axis stays in view): near the source they are strongly
curved, far away they are almost flat. A teal box on the outer two wavefronts marks a patch
of the wave that is, to a good approximation, a uniform plane wave, with E (red), H (blue) and
the direction of travel at right angles.

  python slide_spherical.py -- --out ../../slides/public/figures3d --only lecture4/plane-spherical-3d
"""

import os

import numpy as np
from nb_common import AXIS, E_COLOR, H_COLOR, FrameSet, arrow, concat, grid_surface, run_frames, solid, sphere, static, \
    tube

TEAL = "#00897B"
RADII = [1.3, 2.6, 3.9, 5.2, 6.5]


def cap(r, th0, th1, ph0, ph1, n=40):
    th, ph = np.meshgrid(np.linspace(th0, th1, n), np.linspace(ph0, ph1, n), indexing="ij")
    return np.stack([r * np.sin(th) * np.cos(ph), r * np.sin(th) * np.sin(ph), r * np.cos(th)], -1)


class Spherical(FrameSet):
    W, H = 1700, 900
    SAMPLES = 48
    FOCAL = 50.0
    DIST = 24.0

    def keys(self):
        return [("lecture4/plane-spherical-3d", {})]

    def build(self):
        static("src", [sphere([0, 0, 0], 0.16)], solid("src", "#263238", rough=0.4, emit=0.05))
        m_wf = solid("wf", "#CFD8DC", rough=0.7, emit=0.2)
        m_edge = solid("edge", "#78909C", rough=0.5, emit=0.05)
        th0, th1, ph0, ph1 = np.radians([60, 120, 0, 38])  # back half of the cone only, so the axis is in view
        for i, r in enumerate(RADII):
            X = cap(r, th0, th1, ph0, ph1)
            static(f"wf{i}", [grid_surface(X)], m_wf)
            static(f"edge{i}", [tube(X[0], 0.02, sides=6), tube(X[-1], 0.02, sides=6),
                                tube(X[:, 0], 0.02, sides=6), tube(X[:, -1], 0.02, sides=6)], m_edge)
        # cone edges from the source
        static("rays", [tube([[0, 0, 0], cap(RADII[-1] + 0.4, t, t, p, p, 2)[0, 0]], 0.012, sides=6)
                        for t in (th0, th1) for p in (ph0, ph1)], solid("rays", "#B0BEC5", rough=0.6, emit=0.1))
        # the nearly plane patch on the outer wavefronts, centred on the x axis
        r0, r1, h = RADII[-2] - 0.12, RADII[-1] + 0.12, 0.7
        box = []
        for x in (r0, r1):
            box.append(tube([[x, -h, -h], [x, h, -h], [x, h, h], [x, -h, h], [x, -h, -h]], 0.025, sides=6))
        for y in (-h, h):
            for z in (-h, h):
                box.append(tube([[r0, y, z], [r1, y, z]], 0.025, sides=6))
        static("box", box, solid("box", TEAL, rough=0.4, emit=0.2))
        x = 0.5 * (RADII[-2] + RADII[-1])
        static("E", [arrow([x, 0, -0.05], [x, 0, 0.85], r=0.045, head_r=0.11, head_len=0.28)], solid("E", E_COLOR, emit=0.25))
        static("H", [arrow([x, -0.05, 0], [x, -0.85, 0], r=0.045, head_r=0.11, head_len=0.28)], solid("H", H_COLOR, emit=0.25))
        static("k", [arrow([x, 0, 0], [x + 1.5, 0, 0], r=0.045, head_r=0.11, head_len=0.3)], solid("k", AXIS, emit=0.05))
        self.camera(66, -122, target=(3.4, 0.6, 0))

    def render_all(self, outdir, only=None, samples=None):
        for name, _ in self.keys():
            os.makedirs(os.path.join(outdir, os.path.dirname(name)), exist_ok=True)
        super().render_all(outdir, only, samples)


if __name__ == "__main__":
    run_frames(Spherical)
