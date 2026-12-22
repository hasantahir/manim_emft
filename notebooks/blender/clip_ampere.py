"""Lecture 2 slide clip: Ampere's law in 3D, looping.

A long straight wire (copper, dark arrow = current I) is ringed by blue H circles in three
horizontal planes. The arrowheads flow round the rings at a speed that falls as 1/r, like
H = I / (2 pi r). A closed path (dark grey, teal dl arrows) wobbles and tilts while it keeps
linking the wire once, so its circulation stays I.

Frames f000 .. f143:  python clip_ampere.py -- --out /tmp/frames/ampere
"""

import numpy as np
from nb_common import AXIS, COPPER, H_COLOR, Dyn, FrameSet, arrow, concat, run_frames, solid, static, tube

FRAMES = 144
RADII = [0.8, 1.5, 2.3]
PLANES = [-1.7, 1.7]
TEAL = "#00897B"
NARROW = 6  # arrowheads per ring


def path(t, tau):
    rho = 1.6 + 0.45 * np.sin(2 * t + tau) + 0.2 * np.cos(3 * t - tau)
    z = 0.55 * np.sin(t + tau) + 0.15 * np.sin(4 * t)
    return np.c_[rho * np.cos(t), rho * np.sin(t), z]


class AmpereClip(FrameSet):
    W, H = 1280, 760
    SAMPLES = 16
    FOCAL = 50.0
    DIST = 17.0

    def keys(self):
        return [(f"f{k:03d}", dict(k=k)) for k in range(FRAMES)]

    def build(self):
        static("wire", [tube([[0, 0, -2.6], [0, 0, 2.6]], 0.07)], solid("cu", COPPER, rough=0.35, metallic=0.6, emit=0.05))
        static("I", [arrow([0.2, 0, 1.9], [0.2, 0, 2.7], r=0.035, head_r=0.09, head_len=0.25),
                     arrow([0.2, 0, -2.7], [0.2, 0, -1.9], r=0.035, head_r=0.09, head_len=0.25)],
               solid("I", AXIS, rough=0.5, emit=0.05))
        th = np.linspace(0, 2 * np.pi, 145)
        rings = []
        for z in PLANES:
            for a in RADII:
                rings.append(tube(np.c_[a * np.cos(th), a * np.sin(th), z + 0 * th], 0.02, sides=8, closed=True))
        self.m_h = solid("H", H_COLOR, rough=0.35, emit=0.25)
        static("rings", rings, self.m_h)
        self.heads = Dyn("heads", self.m_h)
        self.path = Dyn("path", solid("path", "#37474F", rough=0.5, emit=0.05))
        self.dl = Dyn("dl", solid("dl", TEAL, rough=0.4, emit=0.2))
        self.camera(60, -58, target=(0, 0, 0))

    def pose(self, k):
        f = k / FRAMES
        heads = []
        for z in PLANES:
            for a in RADII:
                # one full arrow spacing per loop for the inner ring; outer rings turn more slowly (1/r)
                laps = round(RADII[0] / a * 2) / 2 if a > RADII[0] else 1.0
                for j in range(NARROW):
                    ph = 2 * np.pi * (j + laps * f) / NARROW
                    d = np.array([-np.sin(ph), np.cos(ph), 0.0])
                    p = np.array([a * np.cos(ph), a * np.sin(ph), z])
                    sz = 0.75 + 0.5 * RADII[0] / a
                    heads.append(arrow(p - 0.12 * sz * d, p + 0.14 * sz * d, r=0.001, head_r=0.1 * sz, head_len=0.34 * sz))
        self.heads.set(*concat(heads))
        tau = 2 * np.pi * f
        t = np.linspace(0, 2 * np.pi, 400)
        P = path(t, tau)
        segs = [tube(P[i:i + 9], 0.04, sides=8) for i in range(0, 392, 14)]  # dashed
        self.path.set(*concat(segs))
        dl = []
        for t0 in np.radians([30, 150, 270]):
            p0 = path(np.array([t0]), tau)[0]
            d = path(np.array([t0 + 1e-3]), tau)[0] - path(np.array([t0 - 1e-3]), tau)[0]
            d /= np.linalg.norm(d)
            dl.append(arrow(p0, p0 + 0.85 * d, r=0.045, head_r=0.12, head_len=0.3))
        self.dl.set(*concat(dl))


if __name__ == "__main__":
    run_frames(AmpereClip)
