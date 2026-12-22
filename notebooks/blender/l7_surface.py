"""L7 notebook frames: the potential in a trough as a 3D sheet, by relaxation and by series.

Height = V(x, y); red arrows run downhill along the sheet (E = -grad V); ink lines are
equipotentials every 0.1 V0; the lid (copper) is at V0, the other walls (grey) at 0.
Keys: relax_<jacobi|sor>_<N>_<sweeps>  and  series_<nmax>.
"""

import numpy as np
from nb_common import COPPER, E_COLOR, METAL, Dyn, FrameSet, arrow, concat, grid_surface, ramp_colours, \
    run_frames, set_point_colours, solid, static, tube, vertex_colour_material

SWEEPS = [0, 1, 2, 5, 10, 20, 50, 100, 200, 500, 1000, 2000, 5000]
GRIDS = [21, 41, 81]
TERMS = list(range(1, 42, 2))
SIDE, HGT = 4.0, 2.2


def relax(N, n_sweeps, sor):
    V = np.zeros((N, N))
    V[-1, 1:-1] = 1.0
    if not sor:
        for _ in range(n_sweeps):
            V[1:-1, 1:-1] = 0.25 * (V[2:, 1:-1] + V[:-2, 1:-1] + V[1:-1, 2:] + V[1:-1, :-2])
        return V
    w = 2 / (1 + np.sin(np.pi / (N - 1)))
    ii, jj = np.meshgrid(np.arange(N), np.arange(N), indexing="ij")
    masks = [((ii + jj) % 2 == c)[1:-1, 1:-1] for c in (0, 1)]
    for _ in range(n_sweeps):
        for m in masks:
            avg = 0.25 * (V[2:, 1:-1] + V[:-2, 1:-1] + V[1:-1, 2:] + V[1:-1, :-2])
            inner = V[1:-1, 1:-1]
            inner[m] += w * (avg[m] - inner[m])
    return V


def series(N, n_max):
    x = np.linspace(0, 1, N)
    X, Y = np.meshgrid(x, x)
    V = np.zeros_like(X)
    for n in range(1, n_max + 1, 2):
        k = n * np.pi
        V += 4 / (np.pi * n) * np.sin(k * X) * np.exp(k * (Y - 1)) * (1 - np.exp(-2 * k * Y)) / (1 - np.exp(-2 * k))
    V[-1, 1:-1] = 1.0
    V[-1, 0] = V[-1, -1] = 0.0
    return V


def contours(V, levels):
    """Marching squares on V (rows = y, cols = x, unit square): list of segments in (x, y) in [0, 1]."""
    N = V.shape[0]
    h = 1 / (N - 1)
    segs = []
    for lv in levels:
        a, b, c, d = V[:-1, :-1], V[:-1, 1:], V[1:, 1:], V[1:, :-1]  # corners: (i,j) (i,j+1) (i+1,j+1) (i+1,j)
        idx = (a > lv) * 1 + (b > lv) * 2 + (c > lv) * 4 + (d > lv) * 8
        ii, jj = np.nonzero((idx > 0) & (idx < 15))
        for i, j in zip(ii, jj):
            pts = []
            corners = [(V[i, j], j, i), (V[i, j + 1], j + 1, i), (V[i + 1, j + 1], j + 1, i + 1), (V[i + 1, j], j, i + 1)]
            for k in range(4):
                (v1, x1, y1), (v2, x2, y2) = corners[k], corners[(k + 1) % 4]
                if (v1 > lv) != (v2 > lv):
                    t = (lv - v1) / (v2 - v1)
                    pts.append(((x1 + t * (x2 - x1)) * h, (y1 + t * (y2 - y1)) * h))
            if len(pts) == 2:
                segs.append((pts[0], pts[1], lv))
            elif len(pts) == 4:
                segs.append((pts[0], pts[1], lv))
                segs.append((pts[2], pts[3], lv))
    return segs


def world(x, y, v):
    return np.array([(x - 0.5) * SIDE, (y - 0.5) * SIDE, v * HGT])


class Trough(FrameSet):
    FOCAL = 50.0
    DIST = 11.8

    def keys(self):
        out = [(f"relax_{m}_{N}_{s}", dict(kind="relax", method=m, N=N, sweeps=s))
               for m in ("jacobi", "sor") for N in GRIDS for s in SWEEPS]
        out += [(f"series_{n}", dict(kind="series", n=n)) for n in TERMS]
        return out

    def build(self):
        self.sheet = Dyn("sheet", vertex_colour_material("sheet", rough=0.55, emit=0.12))
        self.lines = Dyn("contours", solid("ink", "#2B2B2B", rough=0.6, emit=0.05), smooth=False)
        self.arrows = Dyn("E", solid("E", E_COLOR, rough=0.35, emit=0.25))
        s = SIDE / 2
        r = 0.07
        grey = solid("wall", METAL, rough=0.35, metallic=0.6, emit=0.05)
        static("walls", [tube([[-s, -s, 0], [s, -s, 0]], r), tube([[-s, -s, 0], [-s, s, 0]], r),
                         tube([[s, -s, 0], [s, s, 0]], r)], grey)
        static("lid", [tube([[-s + 0.08, s, HGT], [s - 0.08, s, HGT]], 0.09)],
               solid("lid", COPPER, rough=0.3, metallic=0.85, emit=0.08))
        # faint floor outline so the sheet reads as height above the base
        static("floor", [tube([[-s, s, 0], [s, s, 0]], 0.025)], solid("floor", "#9E9E9E", emit=0.05))
        self.camera(60, -58, target=(0.05, 0.25, 0.7))

    def pose(self, kind, **p):
        if kind == "relax":
            V = relax(p["N"], p["sweeps"], p["method"] == "sor")
        else:
            V = series(81, p["n"])
        N = V.shape[0]
        x = np.linspace(0, 1, N)
        X, Y = np.meshgrid(x, x)
        P = np.stack([(X - 0.5) * SIDE, (Y - 0.5) * SIDE, V * HGT], axis=-1)
        Vs, Fs = grid_surface(P)
        self.sheet.set(Vs, Fs)
        set_point_colours(self.sheet.me, np.c_[ramp_colours(np.clip(V, 0, 1).ravel(), "#F4F1FA", "#8E7CC3")[:, :3],
                                               np.ones(N * N)])
        # equipotentials, lifted a little
        parts = []
        for (x1, y1), (x2, y2), lv in contours(V, np.arange(0.1, 1.0, 0.1)):
            a, b = world(x1, y1, lv), world(x2, y2, lv)
            a[2] += 0.015
            b[2] += 0.015
            parts.append(tube([a, b], 0.018, sides=5, caps=False))
        self.lines.set(*concat(parts))
        # E arrows downhill along the sheet, on a 9 x 9 grid of interior points
        gy, gx = np.gradient(V, x, x)
        parts = []
        for xi in np.linspace(0.1, 0.9, 9):
            for yi in np.linspace(0.1, 0.9, 9):
                j, i = int(round(xi * (N - 1))), int(round(yi * (N - 1)))
                ex, ey = -gx[i, j], -gy[i, j]
                mag = np.hypot(ex, ey)
                if mag < 0.06:
                    continue
                u = np.array([ex, ey]) / mag
                dz = -(HGT / SIDE) * mag  # height change per unit of horizontal travel (downhill)
                t = np.array([u[0], u[1], dz])
                t /= np.linalg.norm(t)
                L = 0.18 + 0.34 * min(1.0, (mag / 2.0) ** 0.5)
                base = world(xi, yi, V[i, j]) + np.array([0, 0, 0.05])
                parts.append(arrow(base - 0.35 * L * t, base + 0.65 * L * t, r=0.03))
        self.arrows.set(*concat(parts))


if __name__ == "__main__":
    run_frames(Trough)
