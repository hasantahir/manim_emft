"""3D pictures for Tutorial 5 (circuit boards). Each is one still image with a list of label positions.

    python t5_pictures.py OUTDIR [name ...]      writes name.webp and labels.json (positions in % of the picture)

One unit is 10 mm. `whole` and `cut` show the return current calculated in eng3023/pcb/return_current.py for the
KiCad boards of the tutorial; the height of their track is drawn larger than it is. `loops` and `fields` are to scale:
the return is 10, 1.6 and 0.2 mm from the track. `fields` draws the exact lines of two line conductors, or of a track
and its image, without the board material. Boards are cut open along the track, so that the loop lies on the cut face.
"""

import json
import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.join(HERE, "..", "pcb")]
import bl_common as B  # imports bpy, which mathutils and bpy_extras need
import t4_models as P
from bpy_extras.object_utils import world_to_camera_view
from mathutils import Vector
from PIL import Image

TEAL, LOOP, BOARD, TRACK = "#0F6B6E", "#F2B21B", "#A9C6A0", "#B8743A"


class Picture(B.Video):
    FOCAL, DENOISE, WORLD, SAMPLES = 60.0, True, 0.62, 12

    def __init__(self, name):
        self.name, self.marks = name, {}
        super().__init__()

    # -- parts
    def build(self):
        self.M = P.mats()
        self.copper = B.solid("copper", "#C98B5A", rough=0.42, metallic=0.25, emit=0.12)
        self.trk = B.solid("track", TRACK, rough=0.35, metallic=0.45, emit=0.1)
        self.board = B.solid("board", BOARD, rough=0.6, emit=0.1)
        self.cur = B.solid("current", TEAL, rough=0.5, emit=0.25)
        self.loop = B.glass("loop", LOOP, face=0.6, edge=0.75, emit=0.45)
        self.supply = B.solid("supply", B.PURPLE, rough=0.45, emit=0.15)
        self.e, self.h = B.solid("E", B.E_COLOR, rough=0.45, emit=0.3), B.solid("H", B.H_COLOR, rough=0.45, emit=0.2)
        getattr(self, "draw_" + self.name)()

    def update(self, t, geometry=True):
        self.camera(*self.view[:2], dist=self.view[2], target=self.view[3])

    def slab(self, x0, x1, y0, y1, z0, z1, mat, bevel=0.03):
        P.rbox((x1 - x0, y1 - y0, z1 - z0), ((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2), mat, bevel)

    def track(self, pts, z, w=0.16, mat=None, t=0.05):
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            L = math.hypot(x1 - x0, y1 - y0) + w
            P.rbox((L, w, t), ((x0 + x1) / 2, (y0 + y1) / 2, z + t / 2), mat or self.trk, 0.012,
                   rot=(0, 0, math.atan2(y1 - y0, x1 - x0)))

    def via(self, x, y, z0, z1, r=0.1):
        B.static("via", [B.tube([(x, y, z0), (x, y, z1)], r, sides=24)], self.trk)

    def chip(self, x, y, z, w=1.5, d=1.5, h=0.42, legs=4):
        P.rbox((w, d, h), (x, y, z + 0.1 + h / 2), self.M["dark"], 0.06)
        for s in (-1, 1):
            for k in range(legs):
                P.rbox((0.34, 0.14, 0.06), (x + s * (w / 2 + 0.1), y + (k - (legs - 1) / 2) * d / legs, z + 0.05), self.M["shell"], 0.01)

    def capacitor(self, x, y, z, s=1.0, rot=0.0):
        P.rbox((0.36 * s, 0.4 * s, 0.36 * s), (x, y, z + 0.2 * s), B.solid("cap", "#C7A06B", rough=0.5, emit=0.12), 0.03, rot=(0, 0, rot))
        for k in (-1, 1):
            P.rbox((0.16 * s, 0.42 * s, 0.38 * s), (x + k * 0.26 * s * math.cos(rot), y + k * 0.26 * s * math.sin(rot), z + 0.2 * s),
                   self.M["shell"], 0.03, rot=(0, 0, rot))

    def flow(self, pts, r=0.05, every=1.8, mat=None, first=0.5, head=2.6):
        """Current along a path: a tube with arrow heads."""
        q = np.asarray(pts, float)
        B.static("flow", [B.tube(q, r, sides=12)], mat or self.cur)
        s = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(q, axis=0), axis=1))])
        parts = []
        for d in np.arange(first * every, s[-1] - 0.3, every):
            a, b = (np.array([np.interp(v, s, q[:, i]) for i in range(3)]) for v in (d, min(d + 0.12, s[-1])))
            u = (b - a) / np.linalg.norm(b - a)
            parts.append(B.arrow(a - 0.02 * u, a + 2.4 * head * r * u, r=r, head_r=head * r, head_len=2.2 * head * r))
        if parts:
            B.static("heads", parts, mat or self.cur)

    def sheet(self, corners):
        B.static("sheet", [(np.array(corners, float), [(0, 1, 2, 3)])], self.loop, smooth=False)

    # -- pictures
    def draw_parts(self):
        """The layers of a two-layer board, lifted apart."""
        self.studio(z=-0.35, sun=2.6)
        zt, zb, zp = 3.1, 1.5, 0.0
        self.slab(-5, 5, -3, 3, zp - 0.05, zp + 0.05, self.copper)
        self.slab(-5, 5, -3, 3, zb - 0.16, zb + 0.16, self.board, 0.05)
        self.chip(-3.6, 0, zt)
        self.chip(3.6, 0, zt)
        self.track([(-2.7, 0.55), (2.7, 0.55)], zt)
        for x in (-2.7, 2.7):
            self.track([(x, -0.55), (x + (0.5 if x < 0 else -0.5), -0.55)], zt)
            self.via(x + (0.5 if x < 0 else -0.5), -0.55, zp, zt + 0.03)
        self.track([(-4.5, 2.4), (4.5, 2.4)], zt, w=0.24)
        for x in (-3.6, 3.6):
            self.track([(x, 2.4), (x, 0.9)], zt)
        self.view = (62, -62, 24.0, (0.2, 0, 1.45))
        self.marks = {"chip": (3.6, 0, zt + 0.55), "track": (0.0, 0.55, zt + 0.05), "board": (5.0, -3.0, zb), "plane": (5.0, -3.0, zp),
                      "via": (-2.2, -0.55, 0.75)}

    def cut_board(self, x0, x1, yb, h, y=0.0, front=1.3, body=0.0):
        """A board cut open at y: the material fills only the far side, the ground plane reaches forward."""
        self.slab(x0, x1, y - front, yb, -0.05, 0.0, self.copper, 0.0)
        self.slab(x0, x1, y, yb, 0.0, h, self.board, 0.0)
        if body:
            self.slab(x0, x1, y - front, yb, -0.05 - body, -0.05, self.board, 0.0)

    def gold(self, x0, x1, y, h):
        self.sheet([(x0, y - 0.012, 0.004), (x1, y - 0.012, 0.004), (x1, y - 0.012, h), (x0, y - 0.012, h)])

    def draw_loop(self):
        """One circuit: out along the track, back through the plane."""
        self.studio(z=-0.3, sun=2.6)
        h, a = 1.25, 3.3
        self.cut_board(-5.2, 5.2, 1.9, h)
        self.chip(-a - 0.75, 0.62, h)
        self.chip(a + 0.75, 0.62, h)
        self.gold(-a, a, 0, h)
        self.track([(-a, 0.09), (a, 0.09)], h)
        for x in (-a, a):
            self.via(x, 0, 0, h, 0.07)
        self.flow([(-a, 0, h + 0.15), (a, 0, h + 0.15)], 0.06)
        self.flow([(a, -0.14, 0.08), (-a, -0.14, 0.08)], 0.06)
        self.view = (72, -80, 21.0, (0, 0, 0.6))
        self.marks = {"out": (0.0, 0, h + 0.25), "back": (0.0, -0.3, 0.05), "loop": (0.0, 0, 0.66), "plane": (4.2, -1.3, 0.0),
                      "track": (-2.4, 0, h + 0.1), "chip": (a + 0.75, 0.62, h + 0.5)}

    def draw_boards(self):
        """The same circuit on one, two and four layers: from above the boards look almost alike."""
        self.studio(z=-0.2, sun=2.6)
        a, t = 1.75, 0.16
        for n in range(3):
            x, y = (n - 1) * 6.4, 0.0
            if n == 0:
                self.slab(x - 3, x + 3, -2.3, 2.3, 0, t, self.board)
                self.track([(x - a, y - 0.75), (x + a, y - 0.75)], t, w=0.2, t=0.03, mat=self.copper)
            else:
                k = 2 if n == 1 else 4  # layers of copper, seen at the edge
                for i in range(1, k):
                    z = t * (1 - i / (k - 1))
                    self.slab(x - 3, x + 3, -2.3, 2.3, z - 0.012, z + 0.004, self.copper, 0.0)
                self.slab(x - 2.99, x + 2.99, -2.29, 2.29, 0.0, t, self.board, 0.0)
            self.track([(x - a, y + 0.25), (x + a, y + 0.25)], t, w=0.12, t=0.03)
            for s in (-1, 1):
                self.chip(x + s * (a + 0.5), y, t, w=0.95, d=1.3, h=0.3)
                self.capacitor(x + s * (a + 0.5), y + 1.15, t, 0.8)
            self.marks[f"b{n}"] = (x, -2.3, 0)
        self.view = (42, -90, 35.0, (0, 0, 0))

    def draw_loops(self):
        """The loop on one, two and four layers, to scale."""
        self.studio(z=-0.25, sun=2.6)
        a = 3.4
        for n, y in enumerate((3.9, 0.35, -3.0)):
            x0, x1, h = -5.2, 5.2, (0.16, 0.16, 0.02)[n]
            if n == 0:
                self.slab(x0, x1, y - 1.1, y + 1.1, 0, h, self.board, 0.0)
                self.track([(-a, y + 0.5), (a, y + 0.5)], h, w=0.12, t=0.03)
                self.track([(-a, y - 0.5), (a, y - 0.5)], h, w=0.2, t=0.03, mat=self.copper)
                self.sheet([(-a, y - 0.5, h + 0.012), (a, y - 0.5, h + 0.012), (a, y + 0.5, h + 0.012), (-a, y + 0.5, h + 0.012)])
                self.flow([(-a, y + 0.5, h + 0.08), (a, y + 0.5, h + 0.08)], 0.045)
                self.flow([(a, y - 0.5, h + 0.08), (-a, y - 0.5, h + 0.08)], 0.045)
            else:
                self.cut_board(x0, x1, y + 1.35, h, y=y, front=0.75, body=0.12 if n == 2 else 0.0)
                self.track([(-a, y + 0.06), (a, y + 0.06)], h, w=0.12, t=0.03)
                self.gold(-a, a, y, h)
                self.flow([(-a, y + 0.03, h + 0.09), (a, y + 0.03, h + 0.09)], 0.045)
                self.flow([(a, y - 0.12, 0.05), (-a, y - 0.12, 0.05)], 0.045)
            for x in (-a - 0.7, a + 0.7):
                self.chip(x, y + (0.0 if n == 0 else 0.62), h, w=1.2, d=1.2, h=0.3)
            self.marks[f"b{n}"] = (-5.2, y, h)
        self.view = (62, -90, 30.0, (0, 0, 0))

    def lines_pair(self, x, y, z, a, scale=1.0):
        """E and H lines of two opposite line conductors at y +- a, in the plane at x."""
        e, h, heads_e, heads_h = [], [], [], []
        r = 0.026
        for deg in (24, 55, 88):
            for s in (1, -1):
                rr, c = a / math.sin(math.radians(deg)), a / math.tan(math.radians(deg))
                th = np.radians(np.linspace(90 + deg, 90 - deg, 48))
                q = np.stack([x + 0 * th, y - rr * np.cos(th), z + s * (rr * np.sin(th) - c)], 1)
                e.append(B.tube(q, r))
                heads_e.append(self.head(q, 24, 0.085))
        for rad in (0.36 * a, 0.75 * a):
            for s in (1, -1):
                c = math.hypot(a, rad)
                th = np.linspace(0, 2 * np.pi, 64, endpoint=False)
                q = np.stack([x + 0 * th, y + s * (c + rad * np.cos(th)), z + rad * np.sin(th)], 1)
                h.append(B.tube(q, r, closed=True))
                if rad > 0.5 * a:
                    heads_h.append(self.head(q, 16, 0.085))  # opposite currents: the rings turn opposite ways
        return e + heads_e, h + heads_h

    def lines_image(self, x, y, z, d):
        """E and H lines of a line conductor at height d above the plane."""
        e, h = [], []
        r = 0.018
        for deg in (30, 65, 100):
            for s in (1, -1):
                rr, c = d / math.sin(math.radians(deg)), d / math.tan(math.radians(deg))
                th = np.radians(np.linspace(deg, 0, 30))
                q = np.stack([x + 0 * th, y + s * (rr * np.cos(th) - c), z - d + rr * np.sin(th)], 1)
                e.append(B.tube(q, r))
                if deg == 100:
                    e.append(self.head(q, 16, 0.055))
        for rad in (0.4 * d, 0.95 * d):
            c = math.hypot(d, rad)
            th = np.linspace(0, 2 * np.pi, 48, endpoint=False)
            q = np.stack([x + 0 * th, y + rad * np.cos(th), z - d + c + rad * np.sin(th)], 1)
            h.append(B.tube(q, r, closed=True))
        return e, h + [self.head(q, 12, 0.06)]

    @staticmethod
    def head(q, j, s):
        u = q[j + 1] - q[j]
        u = u / np.linalg.norm(u)
        return B.arrow(q[j] - s * u, q[j] + 1.2 * s * u, r=0.02, head_r=s, head_len=2.1 * s)

    def draw_fields(self):
        """Fields across the track on a one-layer and a two-layer board, to scale, on the cut face of the board."""
        self.studio(z=-0.52, sun=1.2)
        t, L = 0.16, 3.0
        E, H = [], []
        for n, y in enumerate((-1.45, 1.45)):
            self.slab(0, L, y - 1.3, y + 1.3, 0, t, self.board, 0.0)
            if n == 0:
                self.track([(0.1, y - 0.5), (L - 0.1, y - 0.5)], t, w=0.16, t=0.03)
                self.track([(0.1, y + 0.5), (L - 0.1, y + 0.5)], t, w=0.16, t=0.03)
                e, h = self.lines_pair(L + 0.03, y, t + 0.02, 0.5)
            else:
                self.slab(0, L, y - 1.3, y + 1.3, -0.03, 0.0, self.copper, 0.0)
                self.track([(0.1, y), (L - 0.1, y)], t, w=0.16, t=0.03)
                e, h = self.lines_image(L + 0.03, y, t + 0.02, 0.18)
            E, H = E + e, H + h
            self.marks[("one", "two")[n]] = (L, y, 0)
        B.unlit(B.static("E", E, self.e))
        B.unlit(B.static("H", H, self.h))
        self.view = (74, 7, 13.0, (2.2, 0, 0.1))

    def return_lines(self, cut):
        import current_lines
        paths = current_lines.cut_plane_paths(1e8, 10) if cut else current_lines.whole_plane_paths(1e8, 10)
        xy = lambda q: np.stack([(q[:, 0] - 100) / 10, (30 - q[:, 1]) / 10, 0 * q[:, 0] + 0.03], 1)
        long = sorted((xy(np.asarray(q)) for q in paths if abs(q[0][0] - q[-1][0]) > 100), key=lambda q: np.interp(-4, *zip(*sorted(zip(q[:, 0], q[:, 1])))))
        for k, q in enumerate(long):
            self.flow(q, 0.026, every=4.1, first=0.35 + 0.3 * (k % 3), head=3.0)

    def draw_plane(self, cut):
        """Return current in the ground plane; the clock track above it."""
        self.studio(z=-0.4, sun=2.6)
        h, y = 0.75, 0.2
        if cut:
            for x0, x1 in ((-9.95, -0.1), (0.1, 9.45)):
                self.slab(x0, x1, -2.95, 2.95, -0.08, 0.0, self.copper, 0.0)
            for s in (-1, 1):
                self.slab(-0.1, 0.1, min(s * 2.75, s * 2.95), max(s * 2.75, s * 2.95), -0.08, 0.0, self.copper, 0.0)
        else:
            self.slab(-9.95, 9.45, -2.95, 2.95, -0.08, 0.0, self.copper, 0.0)
        self.return_lines(cut)
        self.chip(-8.2, y, h, w=1.2, d=1.2, h=0.36)
        self.chip(8.4, y, h, w=1.2, d=1.2, h=0.36)
        self.track([(-7.6, y), (7.8, y)], h, w=0.16)
        self.flow([(-7.4, y, h + 0.12), (7.6, y, h + 0.12)], 0.05, every=2.6)
        for x in (-7.9, 7.6):
            self.via(x, y - 0.35, 0, h, 0.06)
        self.view = (52, -72, 35.0, (-0.1, 0, 0.1))
        self.marks = {"track": (3.6, y, h + 0.1), "plane": (6.6, -2.95, 0), "gap": (0.0, -2.0, 0.0), "ret": (-4.4, 0.0, 0.0)}

    def draw_whole(self):
        self.draw_plane(False)

    def draw_cut(self):
        self.draw_plane(True)

    def draw_capacitor(self):
        """The current loop from a capacitor beside the chip and from one far away."""
        self.studio(z=-0.3, sun=2.6)
        h, x0 = 0.62, -3.6
        for n, (y, L) in enumerate(((1.9, 0.8), (-1.9, 7.2))):
            self.cut_board(-6.0, 5.4, y + 1.7, h, y=y, front=0.8)
            self.chip(x0 - 0.9, y + 0.85, h, w=1.6, d=1.6)
            self.track([(x0, y + 0.12), (x0 + L, y + 0.12)], h, w=0.22)
            self.gold(x0, x0 + L + 0.52, y, h)
            self.capacitor(x0 + L + 0.26, y + 0.2, h)
            self.via(x0 + L + 0.52, y, 0, h, 0.06)
            self.via(x0, y, 0, h, 0.06)
            self.flow([(x0 + L, y, h + 0.13), (x0 + 0.05, y, h + 0.13)], 0.05, every=min(1.8, 0.8 * L), first=0.3)
            self.flow([(x0, y - 0.13, 0.07), (x0 + L + 0.45, y - 0.13, 0.07)], 0.05, every=min(1.8, 0.8 * L), first=0.5)
            self.marks[f"cap{n}"] = (x0 + L + 0.3, y + 0.2, h + 0.4)
            self.marks[f"chip{n}"] = (x0 - 0.9, y + 0.85, h + 0.5)
            self.marks[f"loop{n}"] = (x0 + L + 0.52, y, h / 2)
        self.view = (62, -80, 26.0, (-0.3, 0, 0.2))

    def draw_can(self):
        """A shield can lifted off its chip; a row of vias joins its frame to the ground plane."""
        self.studio(z=-0.4, sun=2.6)
        h, w, d = 0.6, 2.3, 2.0
        self.cut_board(-4.6, 4.6, 3.2, h, y=-d, front=1.2)
        self.chip(0, 0, h, w=2.0, d=2.0)
        for y in (-d + 0.13, d):
            self.track([(-w, y), (w, y)], h, w=0.26)
        for x in (-w, w):
            self.track([(x, -d + 0.39), (x, d - 0.26)], h, w=0.26)
        for k in range(10):
            self.via(-w + 2 * w * k / 9, -d, 0, h, 0.06)
        z = 2.3
        wall = B.solid("can", "#B7C3C9", rough=0.3, metallic=0.75, emit=0.08)
        self.slab(-w - 0.06, w + 0.06, -d - 0.06, d + 0.06, z + 1.0, z + 1.08, wall, 0.03)
        for x in (-w, w):
            self.slab(x - 0.04, x + 0.04, -d, d, z, z + 1.02, wall, 0.0)
        for y in (-d, d):
            self.slab(-w, w, y - 0.04, y + 0.04, z, z + 1.02, wall, 0.0)
        self.view = (70, -68, 22.0, (0, 0, 1.4))
        self.marks = {"can": (w, -d, z + 0.6), "vias": (0.77, -d, 0.3), "plane": (4.0, -3.2, 0.0), "chip": (0.6, -1.0, h + 0.4)}

    # -- output
    def save(self, out, width=1600, height=1000):
        self.configure(int(os.environ.get("SAMPLES", self.SAMPLES)))
        self.sc.render.resolution_x, self.sc.render.resolution_y = width, height
        png = os.path.join("/tmp", f"t5-{self.name}.png")
        self.render_frame(0.0, png)
        im = Image.open(png).convert("RGB")
        width, height = im.size
        a = np.asarray(im)
        dark = a.min(2) < 238
        ys, xs = np.where(dark.sum(1) > 4)[0], np.where(dark.sum(0) > 4)[0]  # rows and columns with more than stray pixels
        m = 14
        box = (max(xs.min() - m, 0), max(ys.min() - m, 0), min(xs.max() + m, im.width), min(ys.max() + m, im.height))
        c = np.asarray(im.crop(box)).astype(np.float32) / 255
        al = (1 - c).max(2)
        al = np.clip((al - 0.02) / 0.98, 0, 1)[..., None]  # white becomes transparent, so the picture sits on the slide's paper
        rgb = np.where(al > 0, (c - (1 - al)) / np.maximum(al, 1e-6), 1)
        rgba = (np.dstack([np.clip(rgb, 0, 1), al]) * 255 + 0.5).astype(np.uint8)
        Image.fromarray(rgba, "RGBA").save(os.path.join(out, self.name + ".webp"), "WEBP", quality=88, method=4)
        pos = {}  # % of the picture from its left and top edges
        for k, p in self.marks.items():
            v = world_to_camera_view(self.sc, self.cam, Vector(p))
            pos[k] = [round(float(100 * (v.x * width - box[0]) / (box[2] - box[0])), 1),
                      round(float(100 * ((1 - v.y) * height - box[1]) / (box[3] - box[1])), 1)]
        print(self.name, box[2] - box[0], "x", box[3] - box[1], pos, flush=True)
        return pos


NAMES = ("parts", "boards", "loop", "loops", "fields", "whole", "cut", "capacitor", "can")

if __name__ == "__main__":
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    f = os.path.join(out, "labels.json")
    for name in sys.argv[2:] or NAMES:
        pos = Picture(name).save(out)
        old = json.load(open(f)) if os.path.exists(f) else {}
        json.dump({**old, name: pos}, open(f, "w"), indent=1)
