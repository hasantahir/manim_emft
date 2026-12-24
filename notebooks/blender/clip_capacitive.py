"""Lecture 1 slide clip: electric-field (capacitive) coupling between two traces above a ground plane.

The cross-section (two flat traces on an FR-4 board, relative permittivity 4.3, plane below) is solved by
finite differences with v1 on the left trace and 0 V on the right trace and the plane. The E lines (red)
leave the left trace with equal flux between neighbours; those that end on the right trace are drawn thicker:
their flux is the charge C12 v1. Line thickness follows v1(t). The current arrow on the right trace follows
i2 = C12 dv1/dt: the fall of v1 is three times slower than the rise, so the current is one third.

    python clip_capacitive.py -- --out /tmp/frames/capacitive          # 192 frames, 24 fps
Labels and the two graphs are added from capacitive_overlay.tex (needs pdflatex and pdftocairo).
"""

import os
import shutil
import subprocess

import numpy as np
from nb_common import COPPER, E_COLOR, Dyn, FrameSet, arrow, bpy, concat, run_frames, solid, static  # first: loads bpy
from bl_common import TubeSet
from bpy_extras.object_utils import world_to_camera_view
from mathutils import Vector
from PIL import Image, ImageDraw
from scipy.interpolate import RegularGridInterpolator
from scipy.ndimage import gaussian_filter1d
from scipy.sparse import csr_matrix
from scipy.sparse.linalg import spsolve

FRAMES, FPS = 192, 24
W, H3D, HGT = 1280, 500, 720      # picture, 3D part, whole frame
EPS, W2, GAP, HB, TH = 4.3, 0.5, 0.9, 1.0, 0.12  # board, half width, gap, board thickness, trace thickness
XC = GAP / 2 + W2
YB, XB, XR = 2.4, 4.6, 3.1        # drawn board: half length, left edge at -XB, right edge at XR
D = 0.04
PLOTS = {"v": (115, 548, 470, 140), "i": (760, 548, 470, 140)}  # x, y, width, height in pixels (also in the .tex)


def waveform():
    """v1 (0..1) and dv1/dt (maximum 1) for every frame: rise in 1 s, fall in 3 s; frame 0 is in the rise."""
    n = 40
    t = np.arange(FRAMES * n) / (FPS * n)
    v = np.interp(t, [0, 1.0, 2.0, 3.8, 6.8, 8.0], [0, 0, 1, 1, 0, 0])
    v = gaussian_filter1d(v, 0.09 * FPS * n, mode="wrap")
    dv = np.gradient(v, t)
    s = 1.62  # start of the clip
    return np.roll(v, -int(s * FPS * n)), np.roll(dv, -int(s * FPS * n)), n


def solve():
    x, z = np.arange(-7, 7 + D / 2, D), np.arange(0, 7 + D / 2, D)
    nx, nz = len(x), len(z)
    Xg, Zg = np.meshgrid(x, z, indexing="ij")
    fixed, V = np.zeros((nx, nz), bool), np.zeros((nx, nz))
    fixed[[0, -1], :] = fixed[:, [0, -1]] = True
    metal = {}
    for s, val in ((-1, 1.0), (1, 0.0)):
        m = (np.abs(Xg - s * XC) <= W2 + 1e-6) & (Zg >= HB - 1e-6) & (Zg <= HB + TH + 1e-6)
        metal[s] = m
        fixed |= m
        V[m] = val
    # permittivity of the four cells round a node, averaged on each link
    cell = np.where(z[:-1] + D / 2 < HB, EPS, 1.0)
    ex = np.zeros((nx, nz))   # link to the right neighbour, at height z
    ex[:, 1:-1] = 0.5 * (cell[:-1] + cell[1:])
    ez = np.zeros((nx, nz))   # link to the upper neighbour
    ez[:, :-1] = cell
    idx = np.arange(nx * nz).reshape(nx, nz)
    i, k = np.nonzero(~fixed)
    w = [(ex[i, k], idx[i + 1, k]), (ex[i - 1, k], idx[i - 1, k]), (ez[i, k], idx[i, k + 1]), (ez[i, k - 1], idx[i, k - 1])]
    me = idx[i, k]
    rows = [me] + [me] * 4 + [idx[fixed]]
    cols = [me] + [c for _, c in w] + [idx[fixed]]
    vals = [sum(a for a, _ in w)] + [-a for a, _ in w] + [np.ones(fixed.sum())]
    A = csr_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))))
    V = spsolve(A, np.where(fixed, V, 0).ravel()).reshape(nx, nz)

    def flux(m):  # charge on the metal region m, from the links that leave it
        q = 0.0
        for a, b, e in ((np.s_[:-1, :], np.s_[1:, :], ex[:-1, :]), (np.s_[:, :-1], np.s_[:, 1:], ez[:, :-1])):
            q += np.sum(e * (V[a] - V[b]) * (m[a].astype(float) - m[b].astype(float)))
        return q
    q1, q2 = flux(metal[-1]), flux(metal[1])
    print(f"C11 = {q1:.2f} eps0, C12 = {-q2:.2f} eps0, share of the flux that ends on the second trace {-q2 / q1:.1%}")
    return x, z, V, -q2 / q1


def field_lines(x, z, V, n=30):
    """Lines that leave the left trace with equal flux between them; the last value says where each one ends."""
    Ex, Ez = -np.gradient(V, D, axis=0), -np.gradient(V, D, axis=1)
    fE = [RegularGridInterpolator((x, z), g, bounds_error=False, fill_value=0.0) for g in (Ex, Ez)]
    E = lambda p: np.array([f(p)[0] for f in fE])
    # closed rectangle a little outside the trace, clockwise from the lower left corner
    g = 0.1
    a, b, c, d = -XC - W2 - g, -XC + W2 + g, HB - g, HB + TH + g
    m = 400
    side = [np.c_[np.full(m, a), np.linspace(c, d, m)], np.c_[np.linspace(a, b, m), np.full(m, d)],
            np.c_[np.full(m, b), np.linspace(d, c, m)], np.c_[np.linspace(b, a, m), np.full(m, c)]]
    nrm = [(-1, 0), (0, 1), (1, 0), (0, -1)]
    P, q = [], []
    for S, u in zip(side, nrm):
        F = np.c_[fE[0](S), fE[1](S)] @ np.array(u) * np.where(S[:, 1] < HB, EPS, 1.0)
        P.append(S)
        q.append(np.maximum(F, 0) * np.linalg.norm(S[1] - S[0]))
    P, q = np.vstack(P), np.cumsum(np.concatenate(q))
    seeds = [P[np.searchsorted(q, (j + 0.5) / n * q[-1])] for j in range(n)]
    out = []
    for s in seeds:
        path, end = [], None
        for sign in (-1, 1):
            p, pts = s.copy(), []
            for _ in range(2500):
                v = float(RegularGridInterpolator((x, z), V)(np.clip(p, [x[0], z[0]], [x[-1], z[-1]]))[0]) if _ % 5 == 0 else v
                k1 = E(p)
                if np.linalg.norm(k1) < 1e-6:
                    break
                k2 = E(p + 0.01 * sign * k1 / np.linalg.norm(k1))
                if np.linalg.norm(k2) < 1e-6:
                    break
                p = p + 0.02 * sign * k2 / np.linalg.norm(k2)
                pts.append(p)
                if sign < 0 and v > 0.985:
                    break
                if sign > 0 and (p[1] < 0.01 or abs(p[0]) > 5.5 or p[1] > 5.5):
                    break
                if sign > 0 and abs(p[0] - XC) < W2 + 0.012 and HB - 0.012 < p[1] < HB + TH + 0.012:
                    end = "trace"
                    break
            if sign < 0:
                path = pts[::-1] + [s]
            else:
                path += pts
        path = np.array(path)
        L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(path, axis=0), axis=1))]
        u = np.linspace(0, L[-1], 70)
        out.append((np.c_[np.interp(u, L, path[:, 0]), np.interp(u, L, path[:, 1])], end == "trace"))
    print(f"{sum(e for _, e in out)} of {n} lines end on the second trace")
    return out


def box(lo, hi):
    V = np.array([(x, y, z) for x in (lo[0], hi[0]) for y in (lo[1], hi[1]) for z in (lo[2], hi[2])], float)
    return V, [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]


class CapacitiveClip(FrameSet):
    W, H = W, H3D
    SAMPLES = 10
    WORLD = 0.6
    DENOISE = True
    DIST = 26.0

    def keys(self):
        return [(f"f{k:03d}", dict(k=k)) for k in range(FRAMES)]

    def build(self):
        self.v, self.dv, self.n = waveform()
        x, z, V, _ = solve()
        self.lines = [(P, c) for P, c in field_lines(x, z, V) if np.abs(P[:, 0]).max() < XB and P[:, 1].max() < 3]  # longer ones leave the picture
        static("board", [box((-XB, -YB, 0), (XR, YB, HB))], solid("board", "#DDE8DC", rough=0.8, emit=0.12), smooth=False)
        cu = solid("cu", COPPER, rough=0.4, metallic=0.35, emit=0.15)
        static("plane", [box((-XB, -YB, -0.14), (XR, YB, 0))], cu, smooth=False)
        static("traces", [box((s * XC - W2, -YB, HB), (s * XC + W2, YB, HB + TH)) for s in (-1, 1)], cu, smooth=False)
        strong = solid("E", E_COLOR, rough=0.5, emit=0.18)
        weak = solid("Ew", "#E39A92", rough=0.5, emit=0.3)
        ys = [-YB - 0.05, -0.8, 0.8, YB]
        self.sets = []
        for coupled, m in ((True, strong), (False, weak)):
            Q = [np.c_[P[:, 0], 0 * P[:, 0] + y, P[:, 1]] for y in ys for P, c in self.lines if c == coupled
                 if y < -YB or P[:, 1].max() > HB + 0.25]  # inside the board only the front section is visible
            self.sets.append((TubeSet(f"t{coupled}", m, len(Q), 70), Dyn(f"h{coupled}", m), Q, 0.034 if coupled else 0.02))
        self.i2 = Dyn("i2", solid("i2", "#7A4E00", rough=0.5, emit=0.2))
        self.camera(66, -76, target=(-0.75, 0, 0.72))
        self.cam.data.lens = 79
        self.cache = {}

    def pose(self, k):
        v, dv = self.v[k * self.n], self.dv[k * self.n]
        for ts, heads, Q, r in self.sets:
            s = 0.25 + 0.75 * v if v > 0.03 else 0.0
            ts.set([(P, r * s) for P in Q] if s else [])
            H = []
            for P in Q if s else []:
                d = P[36] - P[34]
                d = d / np.linalg.norm(d)
                a = 2.0 * r + 0.03
                H.append(arrow(P[35] - 1.6 * a * s * d, P[35] + 1.6 * a * s * d, r=0.001, head_r=a * s, head_len=3.2 * a * s))
            heads.set(*concat(H) if H else (np.zeros((0, 3)), []))
        L = 3.0 * dv
        self.i2.set(*arrow((XC, -L / 2 - 0.4, HB + TH + 0.1), (XC, L / 2 - 0.4, HB + TH + 0.1), r=0.07, head_r=0.18, head_len=0.42)
                    if abs(dv) > 0.04 else (np.zeros((0, 3)), []))

    # -- labels and graphs
    def overlay(self, folder):
        pts = {"s1": (-XC, YB, HB + TH), "s2": (XC + W2, 1.1, HB), "gnd": (-XB, -YB, -0.07), "e": (0.05, YB, HB + 0.85), "i2": (XC + W2, -0.9, HB)}
        here = os.path.dirname(os.path.abspath(__file__))
        with open(os.path.join(folder, "capacitive-points.tex"), "w") as fh:
            for name, p in pts.items():
                q = world_to_camera_view(self.sc, self.cam, Vector(p))
                fh.write(f"\\coordinate ({name}) at ({q.x * W:.1f},{(1 - q.y) * H3D:.1f});\n")
        m = np.arange(0, FRAMES * self.n + 1, self.n // 4)
        for name, y in (("v", self.v), ("i", self.dv)):
            with open(os.path.join(folder, f"capacitive-{name}.dat"), "w") as fh:
                _, _, w, h = PLOTS[name]
                fh.writelines(f"{w * a / len(y):.2f} {h * (1 - y[a % len(y)]) / (1 if name == 'v' else 1.4):.2f}\n" for a in m)
        shutil.copy(os.path.join(here, "capacitive_overlay.tex"), folder)
        layers = {}
        for part in ("base", "E", "i"):  # the labels of E and i2 only show while these are not zero
            name = f"overlay_{part}"
            subprocess.run(["pdflatex", "-interaction=nonstopmode", "-halt-on-error", f"-jobname={name}",
                            rf"\def\layer{{{part}}}\input{{capacitive_overlay.tex}}"], cwd=folder, check=True,
                           stdout=subprocess.DEVNULL)
            subprocess.run(["pdftocairo", "-png", "-transp", "-singlefile", "-scale-to-x", str(W), "-scale-to-y", str(HGT),
                            f"{name}.pdf", name], cwd=folder, check=True)
            layers[part] = Image.open(os.path.join(folder, f"{name}.png")).convert("RGBA")
        return layers

    def render_all(self, outdir, only=None, samples=None):
        self.configure(samples or self.SAMPLES)
        self.sc.cycles.denoising_quality = "BALANCED"
        self.sc.cycles.denoising_prefilter = "FAST"
        self.sc.render.resolution_x, self.sc.render.resolution_y = W, H3D
        os.makedirs(outdir, exist_ok=True)
        tmp = outdir.rstrip("/") + "_work"
        os.makedirs(tmp, exist_ok=True)
        bpy.context.view_layer.update()
        hud = self.overlay(tmp)
        for name, p in self.keys():
            if only and name not in only:
                continue
            k = p["k"]
            state = f"{self.v[k * self.n]:.3f}_{self.dv[k * self.n]:.2f}"
            pic = os.path.join(tmp, f"{state}_{self.sc.cycles.samples}.png")
            if not os.path.exists(pic):
                self.pose(**p)
                bpy.context.view_layer.update()
                self.sc.render.filepath = pic
                bpy.ops.render.render(write_still=True)
            im = Image.new("RGB", (W, HGT), "white")
            im.paste(Image.open(pic).convert("RGB"), (0, 0))
            for part, on in (("base", True), ("E", self.v[k * self.n] > 0.03), ("i", abs(self.dv[k * self.n]) > 0.04)):
                if on:
                    im.paste(hud[part], (0, 0), hud[part])
            d = ImageDraw.Draw(im)
            for key, y in (("v", self.v), ("i", self.dv)):
                x0, y0, w, h = PLOTS[key]
                val = y[k * self.n]
                px, py = x0 + w * k / FRAMES, y0 + h * ((1 - val) if key == "v" else (1 - val) / 1.4)
                d.line([(px, y0), (px, y0 + h)], fill="#7C8896", width=2)
                d.ellipse([px - 10, py - 10, px + 10, py + 10], fill="#19595B" if key == "v" else "#7A4E00")
            im.save(os.path.join(outdir, f"{name}.webp"), "WEBP", quality=88, method=4)
        print("frames written to", outdir)


if __name__ == "__main__":
    run_frames(CapacitiveClip)
