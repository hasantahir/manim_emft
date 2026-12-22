"""Lecture 2 slide clip: Gauss's law in 3D, looping.

A point charge (red, +Q) sends radial red D lines out through a closed surface drawn as a
cage of grey lines. The surface slowly deforms from a sphere into a lumpy shape and back;
every line still crosses it once, outwards, so the flux stays Q. Teal arrows are the outward
surface elements dS at a few points; they tilt as the surface bends.

Frames f000 .. f143:  python clip_gauss.py -- --out /tmp/frames/gauss
"""

import numpy as np
from nb_common import E_COLOR, Dyn, FrameSet, arrow, concat, glass, grid_surface, run_frames, solid, sphere, static, tube

FRAMES = 144
R0, RL = 1.6, 3.5  # sphere radius, length of the drawn D lines
TEAL = "#00897B"


def fib_dirs(n):
    i = np.arange(n) + 0.5
    th = np.arccos(1 - 2 * i / n)
    ph = np.pi * (1 + 5 ** 0.5) * i
    return np.c_[np.sin(th) * np.cos(ph), np.sin(th) * np.sin(ph), np.cos(th)]


def radius(th, ph, s):
    return R0 * (1 + s * (0.50 * np.sin(th) ** 2 * np.cos(3 * ph) + 0.22 * np.cos(2 * th) + 0.12 * np.cos(th)))


def point(th, ph, s):
    r = radius(th, ph, s)
    return np.stack([r * np.sin(th) * np.cos(ph), r * np.sin(th) * np.sin(ph), r * np.cos(th)], -1)


class GaussClip(FrameSet):
    W, H = 1280, 760
    SAMPLES = 16
    FOCAL = 50.0
    DIST = 17.0

    def keys(self):
        return [(f"f{k:03d}", dict(k=k)) for k in range(FRAMES)]

    def build(self):
        m_e = solid("E", E_COLOR, rough=0.35, emit=0.25)
        static("charge", [sphere([0, 0, 0], 0.16)], m_e)
        lines = []
        for d in fib_dirs(22):
            lines.append(tube([0.2 * d, (RL - 0.3) * d], 0.022, sides=8))
            lines.append(arrow((RL - 0.5) * d, RL * d, r=0.001, head_r=0.075, head_len=0.3))
        static("D", lines, m_e)
        self.cage = Dyn("cage", solid("cage", "#546E7A", rough=0.5, metallic=0.2, emit=0.08))
        self.ds = Dyn("dS", solid("dS", TEAL, rough=0.4, emit=0.2))
        self.fill = Dyn("fill", glass("fill", "#90A4AE", face=0.22, edge=0.45))
        self.dots = Dyn("dots", solid("dots", "#1A1A1A", rough=0.5, emit=0.05))
        self.camera(68, -55, target=(0, 0, 0))

    def pose(self, k):
        s = 0.5 * (1 - np.cos(2 * np.pi * k / FRAMES))
        parts = []
        ph = np.linspace(0, 2 * np.pi, 145)
        for th in np.radians(np.arange(30, 151, 30)):
            parts.append(tube(point(th, ph, s), 0.016, sides=6, closed=True))
        th = np.linspace(0.02, np.pi - 0.02, 91)
        for p in np.radians(np.arange(0, 360, 30)):
            parts.append(tube(point(th, p + 0 * th, s), 0.016, sides=6))
        self.cage.set(*concat(parts))
        TH, PH = np.meshgrid(np.linspace(0.01, np.pi - 0.01, 46), np.linspace(0, 2 * np.pi, 73), indexing="ij")
        self.fill.set(*grid_surface(point(TH, PH, s), closed_v=True))
        dots = []
        for d in fib_dirs(22):
            th_d, ph_d = np.arccos(np.clip(d[2], -1, 1)), np.arctan2(d[1], d[0])
            dots.append(sphere(radius(th_d, ph_d, s) * d, 0.06, nu=8, nv=12))
        self.dots.set(*concat(dots))
        arrows = []
        e = 1e-3
        for th0, ph0 in [(1.0, -1.2), (1.9, -0.6), (0.6, 0.4), (1.4, -2.2), (2.3, -1.6)]:
            p0 = point(th0, ph0, s)
            t1 = point(th0 + e, ph0, s) - point(th0 - e, ph0, s)
            t2 = point(th0, ph0 + e, s) - point(th0, ph0 - e, s)
            n = np.cross(t1, t2)
            n /= np.linalg.norm(n)
            if np.dot(n, p0) < 0:
                n = -n
            arrows.append(arrow(p0, p0 + 0.75 * n, r=0.03, head_r=0.08, head_len=0.22))
        self.ds.set(*concat(arrows))


if __name__ == "__main__":
    run_frames(GaussClip)
