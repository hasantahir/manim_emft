"""3D pictures for Tutorial 5 (circuit boards). Each is one still image with a list of label positions.

    python t5_pictures.py OUTDIR [name ...]      writes name.webp and labels.json (positions in % of the picture)

One unit is 10 mm. `whole` and `cut` show the return current calculated in eng3023/pcb/return_current.py for the
KiCad boards of the tutorial; the height of their track is drawn larger than it is. `loops` and `fields` are to scale:
the return is 10, 1.6 and 0.2 mm from the track. `fields` draws the exact lines of two line conductors, or of a track
and its image, without the board material. Boards are cut open along the track, so that the loop lies on the cut face. The parts beside the
clock circuit (pcb_models.py) make it a real board; they have their real sizes and play no part in the physics.
"""

import json
import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.join(HERE, "..", "pcb")]
import bl_common as B  # imports bpy, which mathutils and bpy_extras need
import pcb_models as C
import t4_models as P
from bpy_extras.object_utils import world_to_camera_view
from mathutils import Vector
from PIL import Image

CURRENT, LOOP = "#F4FBFF", "#F6B91E"


class Picture(B.Video):
    FOCAL, DENOISE, WORLD, SAMPLES = 60.0, True, 0.62, 12

    def __init__(self, name):
        self.name, self.marks = name, {}
        super().__init__()

    # -- parts
    def build(self):
        self.M = C.materials()
        self.lib = C.Parts(self.M)
        self.copper, self.trk, self.board = self.M["copper"], self.M["track"], self.M["glass"]
        self.cur = B.solid("current", CURRENT, rough=0.4, emit=0.3)
        self.loop = B.solid("loop", LOOP, rough=0.6, emit=0.4)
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

    def fill(self, x0, x1, y0, y1, z, seed, parts=(), keep=(), rows=8, buses=(), links=40, vias=True):
        """Cover a piece of board with parts and tracks. parts: (kind, x, y, quarter turns, name, over the edge)."""
        L = C.Layout(self.lib, x0, x1, y0, y1, z, seed)
        for kind, x, y, *rest in parts:
            rot, name, edge = (*rest, *(0, None, False)[len(rest):])
            L.add(kind, x, y, rot, name, edge=edge)
        for k in keep:
            L.keep_out(*k)
        L.rows(rows)
        for b in buses:
            L.bus(*b)
        L.wire(links, 0.8 if vias else 0.0)
        L.draw(vias)
        return L

    def bare(self, pts, z, w=0.09):
        """A track without solder mask, so that it stands out."""
        B.static("bare", C.ribbons([pts], w, z, 0.02), self.trk, smooth=False)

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
    CONTROLLER = (("qfp64", 2.3, 0.1, 0, "MCU"), ("soic8", -2.9, 0.1, 0, "CLOCK"), ("tssop20", -0.4, -1.7, 0, "RADIO"),
                  ("soic16", 3.3, -1.75, 0, "DRIVER"), ("soic8", -3.1, -1.65, 0, "3V3"), ("tssop20", 0.1, 1.4, 0, "SENSOR"),
                  ("crystal", -3.95, 0.1, 1), ("usb", -4.7, 1.3, 3, None, True), ("jst4", -1.4, 2.62, 2, None, True),
                  ("terminal", 4.55, 0.9, 1, None, True), ("header6", 1.5, 2.6), ("elcap", 3.7, 2.1), ("elcap", -4.2, -1.8),
                  ("choke", -2.0, -2.3), ("button", -3.2, 2.2))

    def draw_parts(self):
        """A two-layer board with its ground plane pulled away below it."""
        self.studio(z=-0.35, sun=2.8)
        zt, zp = 1.75, 0.0
        corners = [(sx * 4.7, sy * 2.7) for sx in (-1, 1) for sy in (-1, 1)]
        C.board(self.M, -5, 5, -3, 3, zt - 0.16, zt, corners)
        keep = [(-2.5, 1.7, -0.12, 0.45), *((x - 0.3, x + 0.3, y - 0.3, y + 0.3) for x, y in corners)]
        L = self.fill(-5, 5, -3, 3, zt, 4, self.CONTROLLER, keep, 44, ((0, 2, 8), (0, 3, 7), (0, 5, 6)), 90)
        self.bare([(-2.71, 0.38), (-2.4, 0.38), (-2.12, 0.1), (1.71, 0.1)], zt)
        self.slab(-5, 5, -3, 3, zp - 0.03, zp + 0.03, self.copper, 0.0)
        ground = L.vias[::3]
        for x, y in ground:
            B.static("via", [B.tube([(x, y, zp), (x, y, zt - 0.16)], 0.045, sides=12)], self.trk)
        self.view = (56, -64, 22.5, (0.1, 0, 0.9))
        front = min(ground, key=lambda v: v[1] - 0.3 * v[0])
        self.marks = {"chip": (2.3, 0.1, zt + 0.2), "track": (0.4, 0.1, zt), "board": (5.0, -3.0, zt - 0.08), "plane": (5.0, -3.0, zp),
                      "via": (*front, 0.8), "cap": (3.7, 2.1, zt + 0.6)}

    def draw_boards(self):
        """The same circuit on one, two and four layers: from above the boards look almost alike."""
        self.studio(z=-0.2, sun=2.8)
        t = 0.16
        parts = (("qfp48", 1.9, 0.1, 0, "MCU"), ("soic8", -1.9, 0.1, 0, "CLOCK"), ("tssop20", 0.0, 1.35, 0, "RADIO"), ("soic16", 1.6, -1.6, 0, "DRIVER"),
                 ("elcap", -2.5, 1.6), ("choke", -2.45, -1.5), ("usb", -0.95, 1.95, 2, None, True), ("jst4", 2.65, 1.4, 1, None, True),
                 ("header6", -0.6, -1.85))
        for n in range(3):
            x = (n - 1) * 6.4
            planes = [t * (1 - i / (n * 2 - 1)) - 0.02 for i in range(1, 2 * n)] if n else []
            C.board(self.M, x - 3, x + 3, -2.2, 2.2, 0, t, planes=[max(z, 0.0) for z in planes])
            keep = [(x - 1.6, x + 1.45, -0.05, 0.45)]
            if n == 0:
                keep.append((x - 1.6, x + 1.7, -0.98, -0.62))
            self.fill(x - 3, x + 3, -2.2, 2.2, t, 7, [(k, u + x, *q) for k, u, *q in parts], keep, 26, ((0, 2, 5), (0, 3, 5)), 40, vias=n > 0)
            self.bare([(x - 1.71, 0.38), (x - 1.5, 0.38), (x - 1.375, 0.255), (x + 1.46, 0.255)], t)
            if n == 0:
                self.bare([(x - 1.71, -0.19), (x - 1.71, -0.8), (x + 1.725, -0.8), (x + 1.725, -0.34)], t, 0.18)
            self.marks[f"b{n}"] = (x, -2.2, 0)
        self.view = (42, -90, 35.0, (0, 0, 0))

    def cut_board(self, x0, x1, yb, h, y=0.0, front=1.3, body=0.0):
        """A board cut open at y: the material fills only the far side, the ground plane reaches forward."""
        self.slab(x0, x1, y - front, yb, -0.05, 0.0, self.copper, 0.0)
        C.board(self.M, x0, x1, y, yb, 0.0, h, mask=min(0.02, 0.4 * h))
        if body:
            self.slab(x0, x1, y - front, yb, -0.05 - body, -0.05, self.board, 0.0)

    def gold(self, x0, x1, y, h):
        self.sheet([(x0, y - 0.012, 0.004), (x1, y - 0.012, 0.004), (x1, y - 0.012, h), (x0, y - 0.012, h)])

    @staticmethod
    def circuit(a, y):
        """Clock and chip with their nearest pins at x = -a and a on the line y."""
        return ("soic8", -a - 0.3, y + 0.19, 1, "CLOCK"), ("qfp64", a + 0.86, y + 0.62, 0, "MCU")

    def draw_loop(self):
        """One circuit: out along the track, back through the plane."""
        self.studio(z=-0.3, sun=2.8)
        h, a = 1.25, 3.3
        self.cut_board(-5.4, 5.4, 3.0, h)
        self.fill(-5.4, 5.4, -0.2, 3.0, h, 3,
                  (*self.circuit(a, 0.12), ("tssop20", -0.8, 1.5, 0, "RADIO"), ("soic16", 1.2, 2.1, 0, "DRIVER"), ("elcap", -4.6, 1.6),
                   ("choke", -2.4, 1.5), ("jst4", -2.2, 2.62, 2, None, True), ("elcap", 2.4, 1.2), ("header6", 3.4, 2.65)),
                  [(-a - 0.05, a, -0.2, 0.45), (-5.4, 5.4, -0.2, 0.0)], 26, ((1, 2, 5), (1, 3, 5)), 40)
        self.gold(-a, a, 0, h)
        self.track([(-a, 0.09), (a, 0.09)], h)
        self.bare([(a, 0.1), (a + 0.24, 0.34)], h)
        for x in (-a, a):
            self.via(x, 0, 0, h, 0.07)
        self.flow([(-a, 0, h + 0.15), (a, 0, h + 0.15)], 0.06)
        self.flow([(a, -0.14, 0.08), (-a, -0.14, 0.08)], 0.06)
        self.view = (68, -80, 22.0, (0, 0.4, 0.6))
        self.marks = {"out": (0.0, 0, h + 0.25), "back": (0.0, -0.3, 0.05), "loop": (0.0, 0, 0.66), "plane": (4.2, -1.3, 0.0),
                      "track": (-2.4, 0, h + 0.1)}

    def draw_loops(self):
        """The loop on one, two and four layers, to scale."""
        self.studio(z=-0.25, sun=2.8)
        a = 3.4
        for n, y in enumerate((3.9, 0.15, -3.3)):
            x0, x1, h = -5.2, 5.2, (0.16, 0.16, 0.02)[n]
            far = (("tssop20", -0.9, y + 1.12, 0, "RADIO"), ("soic16", 1.2, y + 1.15, 0, "DRIVER"), ("elcap", -4.7, y + 1.2), ("choke", -2.4, y + 1.1))
            if n == 0:
                C.board(self.M, x0, x1, y - 1.2, y + 1.65, 0, h)
                self.fill(x0, x1, y - 1.2, y + 1.65, h, 5, (("soic8", -a - 0.3, y + 0.31, 1, "CLOCK"), ("big", a + 0.8, y, 0, "MCU"), *far),
                          [(-a - 0.05, a, y - 0.7, y + 0.65)], 18, (), 30, vias=False)
                self.track([(-a, y + 0.5), (a, y + 0.5)], h, w=0.12, t=0.03)
                self.track([(-a - 0.3, y - 0.5), (a, y - 0.5)], h, w=0.2, t=0.03)
                self.sheet([(-a, y - 0.5, h + 0.012), (a, y - 0.5, h + 0.012), (a, y + 0.5, h + 0.012), (-a, y + 0.5, h + 0.012)])
                self.flow([(-a, y + 0.5, h + 0.08), (a, y + 0.5, h + 0.08)], 0.045)
                self.flow([(a, y - 0.5, h + 0.08), (-a, y - 0.5, h + 0.08)], 0.045)
            else:
                self.cut_board(x0, x1, y + 1.65, h, y=y, front=0.75, body=0.12 if n == 2 else 0.0)
                self.fill(x0, x1, y - 0.2, y + 1.65, h, 5, (*self.circuit(a, y + 0.1), *far),
                          [(-a - 0.05, a, y - 0.2, y + 0.35), (x0, x1, y - 0.2, y)], 16, (), 30)
                self.track([(-a, y + 0.06), (a, y + 0.06)], h, w=0.12, t=0.03)
                self.bare([(a, y + 0.07), (a + 0.24, y + 0.34)], h)
                self.gold(-a, a, y, h)
                self.flow([(-a, y + 0.03, h + 0.09), (a, y + 0.03, h + 0.09)], 0.045)
                self.flow([(a, y - 0.12, 0.05), (-a, y - 0.12, 0.05)], 0.045)
            self.marks[f"b{n}"] = (-5.2, y, h)
        self.view = (60, -90, 30.0, (0, 0.3, 0))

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
        for n, y in enumerate((-1.64, 1.64)):
            C.board(self.M, 0, L, y - 1.5, y + 1.5, 0, t)
            near = (("soic8", 1.3, y + 1.08, 1, "SENSOR"), ("crystal", 0.9, y - 1.05)) if n == 0 else (
                ("tssop20", 1.5, y + 0.8, 1, "SENSOR"), ("soic8", 1.3, y - 0.75, 1, "AMP"))
            half = 0.2 if n else 0.62
            self.fill(0, L, y - 1.5, y + 1.5, t, 11, near, [(0, L, y - half, y + half), (L - 0.35, L, y - 1.5, y + 1.5)], 16 if n else 9, (), 24,
                      vias=n > 0)
            if n == 0:
                self.track([(0.1, y - 0.5), (L - 0.1, y - 0.5)], t, w=0.16, t=0.03)
                self.track([(0.1, y + 0.5), (L - 0.1, y + 0.5)], t, w=0.16, t=0.03)
                e, h = self.lines_pair(L + 0.03, y, t + 0.02, 0.5)
            else:
                self.slab(0, L, y - 1.5, y + 1.5, -0.03, 0.0, self.copper, 0.0)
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
            self.slab(-0.6, 0.6, -2.9, 2.9, -0.12, -0.085, self.M["mask"], 0.0)  # the bare board shows in the gap
            for x0, x1 in ((-9.95, -0.1), (0.1, 9.45)):
                self.slab(x0, x1, -2.95, 2.95, -0.08, 0.0, self.copper, 0.0)
            for s in (-1, 1):
                self.slab(-0.1, 0.1, min(s * 2.75, s * 2.95), max(s * 2.75, s * 2.95), -0.08, 0.0, self.copper, 0.0)
        else:
            self.slab(-9.95, 9.45, -2.95, 2.95, -0.08, 0.0, self.copper, 0.0)
        self.return_lines(cut)
        ends = ((-9.95, -6.5, (("soic8", -7.98, y + 0.19, 1, "CLOCK"), ("usb", -9.65, 1.3, 3, None, True), ("elcap", -9.3, -1.9),
                               ("tssop20", -7.5, -1.7, 0, "3V3"), ("choke", -7.4, 1.9), ("crystal", -8.9, y))),
                (6.4, 9.45, (("big", 8.4, y, 0, "MCU"), ("jst4", 9.1, 1.9, 1, None, True), ("soic16", 7.6, -2.1, 0, "DRIVER"),
                             ("elcap", 7.0, 1.9), ("elcap", 8.95, -1.6))))
        for x0, x1, parts in ends:  # the board material is drawn only at the two ends
            C.board(self.M, x0, x1, -2.95, 2.95, 0.02, h)
            self.fill(x0, x1, -2.95, 2.95, h, 9, parts, [(x0 if x0 > 0 else -7.65, 7.55 if x0 > 0 else x1, y - 0.2, y + 0.25)], 18, (), 40)
        self.track([(-7.65, y), (7.6, y)], h, w=0.16)
        self.flow([(-6.4, y, h + 0.12), (6.6, y, h + 0.12)], 0.05, every=2.6)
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
        for n, (y, L) in enumerate(((2.1, 0.8), (-1.9, 7.2))):
            self.cut_board(-6.0, 5.4, y + 2.2, h, y=y, front=0.8)
            self.fill(-6.0, 5.4, y - 0.2, y + 2.2, h, 6 + n,
                      (("big", x0 - 0.8, y + 0.75, 0, "CHIP"), ("soic16", 2.6, y + 1.5, 0, "DRIVER"), ("tssop20", -1.2, y + 1.35, 0, "RADIO"),
                       ("elcap", 4.6, y + 1.3), ("choke", 0.6, y + 1.4)),
                      [(x0, 5.4, y - 0.2, y + 0.55), (-6.0, 5.4, y - 0.2, y)], 20, (), 40)
            self.track([(x0, y + 0.12), (x0 + L, y + 0.12)], h, w=0.22)
            self.gold(x0, x0 + L + 0.52, y, h)
            self.lib.place("c_big", x0 + L + 0.26, y + 0.26, h, scale=2.3)
            self.via(x0 + L + 0.52, y, 0, h, 0.06)
            self.via(x0, y, 0, h, 0.06)
            self.flow([(x0 + L, y, h + 0.13), (x0 + 0.05, y, h + 0.13)], 0.05, every=min(1.8, 0.8 * L), first=0.3)
            self.flow([(x0, y - 0.13, 0.07), (x0 + L + 0.45, y - 0.13, 0.07)], 0.05, every=min(1.8, 0.8 * L), first=0.5)
            self.marks[f"cap{n}"] = (x0 + L + 0.3, y + 0.2, h + 0.4)
            self.marks[f"loop{n}"] = (x0 + L + 0.52, y, h / 2)
        self.view = (60, -80, 26.0, (-0.3, 0.4, 0.2))

    def draw_can(self):
        """A shield can lifted off its chip; a row of vias joins its frame to the ground plane."""
        self.studio(z=-0.4, sun=2.6)
        h, w, d = 0.6, 2.3, 2.0
        self.cut_board(-4.6, 4.6, 3.2, h, y=-d, front=1.2)
        self.fill(-w + 0.2, w - 0.2, -d + 0.3, d - 0.2, h, 2, (("big", 0, 0, 0, "RADIO"), ("crystal", -1.5, 0.6, 1), ("tssop20", 1.55, -0.6, 1, "AMP")),
                  (), 10, (), 40)
        self.fill(w + 0.2, 4.6, -d, 3.2, h, 8, (("soic16", 3.6, 0.6, 1, "MCU"), ("elcap", 3.4, 2.5)), (), 11, (), 30)
        self.fill(-4.6, -w - 0.2, -d, 3.2, h, 5, (("jst4", -4.3, 1.4, 3, None, True), ("choke", -3.2, -0.6), ("soic8", -3.3, 2.4, 0, "3V3")), (), 11, (), 30)
        for y in (-d + 0.13, d):
            self.track([(-w, y), (w, y)], h, w=0.26)
        for x in (-w, w):
            self.track([(x, -d + 0.39), (x, d - 0.26)], h, w=0.26)
        for k in range(10):
            self.via(-w + 2 * w * k / 9, -d, 0, h, 0.06)
        z = 2.3
        wall = self.M["can"]
        self.slab(-w - 0.06, w + 0.06, -d - 0.06, d + 0.06, z + 1.0, z + 1.08, wall, 0.03)
        for x in (-w, w):
            self.slab(x - 0.04, x + 0.04, -d, d, z, z + 1.02, wall, 0.0)
        for y in (-d, d):
            self.slab(-w, w, y - 0.04, y + 0.04, z, z + 1.02, wall, 0.0)
        self.view = (70, -68, 22.0, (0, 0, 1.4))
        self.marks = {"can": (w, -d, z + 0.6), "vias": (0.77, -d, 0.3), "plane": (4.0, -3.2, 0.0), "chip": (0.6, -1.0, h + 0.4)}

    # -- output
    def outline(self):
        """How much of each pixel the board and its parts cover, 0 to 1: a second, quick render without the floor."""
        sc, png = self.sc, os.path.join("/tmp", f"t5-{self.name}-outline.png")
        B.bpy.data.objects["floor"]["hidden"] = True
        sc.render.film_transparent = True
        sc.render.image_settings.color_mode = "RGBA"
        sc.cycles.samples, sc.cycles.use_denoising, sc.cycles.max_bounces = 8, False, 0
        self.render_frame(0.0, png)
        return np.asarray(Image.open(png).convert("RGBA"))[..., 3].astype(np.float32) / 255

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
        # The parts are opaque. Of the white floor only the shadow stays, so the picture works on light and dark slides.
        shadow = np.clip(((1 - c).max(2) - 0.02) / 0.98, 0, 1)
        al = np.maximum(self.outline()[box[1]:box[3], box[0]:box[2]], shadow)[..., None]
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
