"""Stills for the slides on the mathematics and its physical meaning (transparent PNG).

film   Lecture 7: the potential between two electrodes and a frame at 0 V, drawn as a height. It has no
       maximum or minimum between the electrodes. The small ring marks points at equal distance from the
       dot: their average equals the value at the dot.
cone   Lecture 9: the same power passes through patches of 1, 4 and 9 cells at the distances r, 2r, 3r.

    /tmp/bvenv/bin/python concept_stills.py film out.png points.tex [samples] [percent]

points.tex receives the positions of the labels (picture width 1, origin at the lower left).
"""

import sys

import bl_common as bl
import numpy as np
from bpy_extras.object_utils import world_to_camera_view
from mathutils import Vector
from scipy.sparse import csr_matrix
from scipy.sparse.linalg import spsolve

SCENE, OUT, POINTS = sys.argv[1:4]
SAMPLES = int(sys.argv[4]) if len(sys.argv) > 4 else 24
INK = "#093867"


def laplace(n=141):
    """V on [-1.5, 1.5]^2: 0 on the frame, 1 on a round electrode, -0.6 on a second one. Finite differences."""
    x = np.linspace(-1.5, 1.5, n)
    X, Y = np.meshgrid(x, x, indexing="ij")
    fixed, V = np.zeros((n, n), bool), np.zeros((n, n))
    fixed[[0, -1], :] = fixed[:, [0, -1]] = True
    for cx, cy, r, v in ((-0.62, -0.15, 0.26, 1.0), (0.72, 0.35, 0.2, -0.6)):
        m = np.hypot(X - cx, Y - cy) <= r
        fixed |= m
        V[m] = v
    idx = np.arange(n * n).reshape(n, n)
    rows, cols, vals, rhs = [idx.ravel()], [idx.ravel()], [np.ones(n * n)], np.where(fixed, V, 0.0).ravel()
    free = ~fixed
    for sh in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        rows.append(idx[free])
        cols.append(np.roll(idx, sh, (0, 1))[free])
        vals.append(np.full(free.sum(), -0.25))
    A = csr_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))))
    return x, spsolve(A, rhs).reshape(n, n)


def sample(x, V, p, q):
    i, k = np.interp(p, x, np.arange(len(x))), np.interp(q, x, np.arange(len(x)))
    i0, k0 = np.clip(i.astype(int), 0, len(x) - 2), np.clip(k.astype(int), 0, len(x) - 2)
    a, b = i - i0, k - k0
    return V[i0, k0] * (1 - a) * (1 - b) + V[i0 + 1, k0] * a * (1 - b) + V[i0, k0 + 1] * (1 - a) * b + V[i0 + 1, k0 + 1] * a * b


class Still(bl.Video):
    WORLD = 0.8
    DENOISE = True
    SIZE = (1300, 760)

    def light(self, direction, energy=1.9):
        self.sc.render.film_transparent = True
        self.key.data.energy = self.rim.data.energy = 0.0
        ld = bl.bpy.data.lights.new("sun", "SUN")
        ld.energy, ld.angle = energy, np.radians(20)
        ob = bl.bpy.data.objects.new("sun", ld)
        self.sc.collection.objects.link(ob)
        ob.rotation_euler = Vector(direction).to_track_quat("Z", "Y").to_euler()


class Film(Still):
    def build(self):
        self.light((-0.5, -0.5, 1.0), 0.95)
        x, V = laplace()
        X, Y = np.meshgrid(x, x, indexing="ij")
        h = 1.05
        P = np.stack([X, Y, h * V], -1)
        m = bl.vertex_coloured("film", rough=0.6, emit=0.12)
        d = bl.Dyn("film", m)
        d.set(*bl.grid_surface(P))
        c = bl.colour_ramp(V.ravel(), [(-0.6, "#7FA8A9"), (0.0, "#F4F1E4"), (0.45, "#F0C567"), (1.0, "#C07A12")])
        at = d.me.color_attributes.new("col", "FLOAT_COLOR", "POINT")
        at.data.foreach_set("color", np.c_[c, np.ones(len(c))].astype(np.float32).ravel())
        ink = bl.solid("ink", INK, rough=0.5, emit=0.35)
        grey = bl.solid("grey", "#7C8896", rough=0.6, emit=0.15)
        lines = []
        for k in range(0, len(x), 10):
            lines += [bl.tube(np.c_[X[k], Y[k], h * V[k] + 0.003], 0.0045, sides=6),
                      bl.tube(np.c_[X[:, k], Y[:, k], h * V[:, k] + 0.003], 0.0045, sides=6)]
        bl.static("lines", lines, grey)
        f = np.array([(-1.5, -1.5, 0), (1.5, -1.5, 0), (1.5, 1.5, 0), (-1.5, 1.5, 0), (-1.5, -1.5, 0)], float)
        th = np.linspace(0, 2 * np.pi, 80)
        rims = [bl.tube(f[i:i + 2], 0.022, sides=10) for i in range(4)]
        for cx, cy, r, v in ((-0.62, -0.15, 0.26, 1.0), (0.72, 0.35, 0.2, -0.6)):
            rims.append(bl.tube(np.c_[cx + r * np.cos(th), cy + r * np.sin(th), np.full(80, h * v)], 0.018, sides=10))
        bl.static("rims", rims, ink)
        c0, r0 = np.array([0.12, -0.75]), 0.34
        p, q = c0[0] + r0 * np.cos(th), c0[1] + r0 * np.sin(th)
        ring = sample(x, V, p, q)
        self.dot = np.array([*c0, h * sample(x, V, c0[:1], c0[1:])[0]])
        print(f"ring average {ring[:-1].mean():.4f}, centre {self.dot[2] / h:.4f}")
        bl.static("ring", [bl.tube(np.c_[p, q, h * ring + 0.012], 0.014, sides=8), bl.sphere(self.dot + [0, 0, 0.02], 0.045)], ink)
        self.camera(60, -62, dist=15, target=(0.0, 0.0, 0.13))
        self.cam.data.lens = 114

    def points(self):
        return {"high": (-0.62, -0.15, 1.05), "low": (0.72, 0.35, -0.63), "frame": (-1.5, -0.9, 0), "dot": self.dot,
                "right": (1.5, -0.6, 0)}


class Cone(Still):
    SIZE = (1500, 800)

    def build(self):
        self.light((-0.35, -0.8, 0.9))
        ink = bl.solid("ink", INK, rough=0.5, emit=0.35)
        rod = bl.solid("rod", "#B4703C", rough=0.4, metallic=0.4, emit=0.15)
        w, self.r = 0.205, 1.35  # half opening angle in both directions, distance r
        gold = [("#E39A12", 0.92), ("#EFC062", 0.9), ("#F7DFAE", 0.9)]
        self.mid = []
        for n, (col, face) in enumerate(gold, 1):
            m = bl.glass(f"gold{n}", col, face=face, edge=0.96, emit=0.25)
            R = n * self.r
            a = np.linspace(-w, w, 8 * n + 1)
            E, A = np.meshgrid(a, a, indexing="ij")
            S = R * np.stack([np.cos(E) * np.cos(A), np.cos(E) * np.sin(A), np.sin(E)], -1)
            bl.static(f"patch{n}", [bl.grid_surface(S)], m)
            grid = []
            for g in np.linspace(-w, w, n + 1):
                s = np.linspace(-w, w, 30)
                c, o = np.full(30, g), 1.002 * R
                grid += [bl.tube(o * np.stack([np.cos(c) * np.cos(s), np.cos(c) * np.sin(s), np.sin(c)], -1), 0.011, sides=8),
                         bl.tube(o * np.stack([np.cos(s) * np.cos(c), np.cos(s) * np.sin(c), np.sin(s)], -1), 0.011, sides=8)]
            bl.static(f"grid{n}", grid, ink)
        edges = []
        for se in (-1, 1):
            for sa in (-1, 1):
                u = np.array([np.cos(se * w) * np.cos(sa * w), np.cos(se * w) * np.sin(sa * w), np.sin(se * w)])
                edges.append(bl.tube(np.array([0.10 * u, 3 * self.r * u]), 0.008, sides=8))
        bl.unlit(bl.static("edges", edges, ink))
        bl.static("dipole", [bl.tube(np.array([(0, 0, 0.03), (0, 0, 0.36)]), 0.035, sides=14),
                             bl.tube(np.array([(0, 0, -0.03), (0, 0, -0.36)]), 0.035, sides=14)], rod)
        self.camera(72, -58, dist=22, target=(2.14, 0, -0.24))
        self.cam.data.lens = 172

    def points(self):
        w = 0.205
        top = lambda n: n * self.r * np.array([np.cos(w), 0, np.sin(w)])
        bot = lambda n: n * self.r * np.array([np.cos(w), 0, -np.sin(w)])
        return {"src": (0, 0, -0.36), "srct": (0, 0, 0.36), **{f"t{n}": top(n) for n in (1, 2, 3)}, **{f"b{n}": bot(n) for n in (1, 2, 3)}}


v = {"film": Film, "cone": Cone}[SCENE]()
v.configure(SAMPLES)
W, H = v.sc.render.resolution_x, v.sc.render.resolution_y = v.SIZE
v.sc.render.resolution_percentage = int(sys.argv[5]) if len(sys.argv) > 5 else 100
v.sc.render.image_settings.color_mode = "RGBA"
bl.bpy.context.view_layer.update()
with open(POINTS, "w") as fh:
    fh.write("% written by eng3023/blender/concept_stills.py\n")
    for name, p in v.points().items():
        s = world_to_camera_view(v.sc, v.cam, Vector(tuple(float(c) for c in p)))
        fh.write(f"\\coordinate ({name}) at ({s.x:.4f},{s.y * H / W:.4f});\n")
v.render_frame(0.0, OUT)
