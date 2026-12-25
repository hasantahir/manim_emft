"""Lecture 1 slide clip: magnetic-field (inductive) coupling between two loops, in 3D, looping.

A source loop (radius a, at the origin) carries i1 = I cos(wt), shown by dark arrows on it.
Its B lines (blue) are drawn exactly, as contours of rho A_phi of a circular loop, in the
x-z plane through both loops and, thinner, in the y-z plane. The receptor
loop (radius 0.7 a, centre 2.4 a away, same plane) is shaded; the lines that thread it are drawn
thicker: their flux is the coupling M i1. The receptor's induced current, proportional to
-di1/dt, is shown by dark arrows on it, a quarter period behind the source current.

Frames f000 .. f143:  python clip_coupling.py -- --out /tmp/frames/coupling
"""

import numpy as np
from nb_common import AXIS, COPPER, H_COLOR, Dyn, FrameSet, arrow, concat, run_frames, solid, static, tube
from scipy.special import ellipe, ellipk
from skimage import measure

FRAMES = 144
D, B = 2.4, 0.7  # receptor centre and radius (source radius = 1)
XIN = [0.25, 0.42, 0.55, 0.63, 0.7, 0.85, 0.95]  # where each drawn line crosses the source plane inside the loop
XMAX, ZMAX, N = 4.6, 3.0, 461


def psi(rho, z):
    rho = np.abs(rho) + 1e-9
    m = np.clip(4 * rho / ((1 + rho) ** 2 + z ** 2), 0, 1 - 1e-12)
    return rho * (1 / (np.pi * np.sqrt(m))) * np.sqrt(1 / rho) * ((1 - m / 2) * ellipk(m) - ellipe(m))


def lines():
    """Field lines in the half-plane rho > 0: list of (points (n, 2) as (rho, z), threads receptor?)."""
    r = np.linspace(0.0, XMAX, N)
    z = np.linspace(-ZMAX, ZMAX, N)
    Rg, Zg = np.meshgrid(r, z)
    P = psi(Rg, Zg)
    out = []
    xs = np.linspace(1.001, 12, 20000)
    for xin in XIN:
        lev = psi(xin, 0.0)
        xout = xs[np.argmin(np.abs(psi(xs, 0.0) - lev))]
        thread = D - B < xout < D + B
        for c in measure.find_contours(P, lev):
            pts = np.c_[c[:, 1] * XMAX / (N - 1), -ZMAX + c[:, 0] * 2 * ZMAX / (N - 1)]
            # split where the contour touches the axis (rho = 0 is a contour of psi too)
            ok = pts[:, 0] > 0.04
            runs, cur = [], []
            for q, good in zip(pts, ok):
                if good:
                    cur.append(q)
                elif cur:
                    runs.append(np.array(cur)); cur = []
            if cur:
                runs.append(np.array(cur))
            out += [(q, thread) for q in runs if len(q) > 10]
    return out


class CouplingClip(FrameSet):
    W, H = 1280, 760
    SAMPLES = 16
    FOCAL = 50.0
    DIST = 19.0

    def keys(self):
        return [(f"f{k:03d}", dict(k=k)) for k in range(FRAMES)]

    def build(self):
        m_cu = solid("cu", COPPER, rough=0.35, metallic=0.6, emit=0.05)
        th = np.linspace(0, 2 * np.pi, 145)
        static("src", [tube(np.c_[np.cos(th), np.sin(th), 0 * th], 0.05, closed=True)], m_cu)
        static("rcv", [tube(np.c_[D + B * np.cos(th), B * np.sin(th), 0 * th], 0.04, closed=True)], m_cu)
        disc_r = np.linspace(0, B - 0.02, 12)
        R, T = np.meshgrid(disc_r, th, indexing="ij")
        from nb_common import grid_surface
        static("area", [grid_surface(np.stack([D + R * np.cos(T), R * np.sin(T), 0 * R - 0.005], -1))],
               solid("area", "#D6E4F5", rough=0.7, emit=0.15))
        self.m_h = solid("B", H_COLOR, rough=0.35, emit=0.25)
        self.paths = []  # (3D points, radius) for each drawn line, kept to place the arrowheads
        parts = []
        for pts, thread in lines():
            for ang in (0.0, np.pi, np.pi / 2, -np.pi / 2):
                main = ang in (0.0, np.pi)
                r = (0.04 if thread and ang == 0.0 else 0.024) if main else 0.014
                P3 = np.c_[pts[:, 0] * np.cos(ang), pts[:, 0] * np.sin(ang), pts[:, 1]]
                parts.append(tube(P3, r, sides=8))
                if main:
                    self.paths.append((P3, r))
        static("Blines", parts, self.m_h)
        self.heads = Dyn("heads", self.m_h)
        self.cur = Dyn("cur", solid("cur", AXIS, rough=0.5, emit=0.05))
        self.camera(56, -66, target=(0.9, 0, 0))

    def pose(self, k):
        wt = 2 * np.pi * k / FRAMES
        i1, i2 = np.cos(wt), np.sin(wt)  # receptor current ~ -di1/dt (sign chosen so it opposes the change)
        heads = []
        if abs(i1) > 0.12:
            s = 0.45 + 0.55 * abs(i1)
            for P3, r in self.paths:
                m = len(P3) // 3
                for j in (m, 2 * m):
                    d = P3[j + 1] - P3[j - 1]
                    # along B: the contours of psi run against (B_rho, B_z) = (-dpsi/dz, dpsi/drho) / rho, hence the minus.
                    # A current that is anticlockwise seen from above gives B upwards inside the loop.
                    d = -d / (np.linalg.norm(d) + 1e-9) * np.sign(i1)
                    heads.append(arrow(P3[j] - 0.14 * s * d, P3[j] + 0.16 * s * d, r=0.001, head_r=0.09 * s,
                                       head_len=0.3 * s))
        self.heads.set(*concat(heads) if heads else (np.zeros((0, 3)), []))
        cur = []
        for c0, rad, val in ((np.zeros(3), 1.0, i1), (np.array([D, 0, 0]), B, -i2)):
            if abs(val) < 0.12:
                continue
            s = 0.45 + 0.55 * abs(val)
            for ph0 in np.radians([-90, 90]):
                ph = ph0 + np.sign(val) * np.linspace(0, 0.5, 8)
                P = c0 + np.c_[rad * np.cos(ph), rad * np.sin(ph), 0.0 * ph] + [0, 0, 0.12]
                cur.append(arrow(P[0], P[-1], r=0.03, head_r=0.09 * s + 0.02, head_len=0.25 * s + 0.05))
        self.cur.set(*concat(cur) if cur else (np.zeros((0, 3)), []))


if __name__ == "__main__":
    run_frames(CouplingClip)
