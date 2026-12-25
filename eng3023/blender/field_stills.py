"""3D field pictures for the slides of Lectures 3, 4, 7 and 10 (transparent PNG, labels added in TikZ).

div       Lecture 3: field lines out of a charge through a closed surface S.
curl      Lecture 3: H inside a conductor with uniform J (|H| = J r / 2, arrow length to scale). The
          paddle wheel on the axis turns, because the curl there is J.
grid-q    Lecture 4: crossed horns with a wire grid at 45 degrees, incident wave only (the question).
grid-a    Lecture 4: the same with the wave behind the grid: E perpendicular to the wires, E cos 45.
image-r   Lecture 7: charge above a grounded plane. Exact field lines, equal flux between neighbours;
image-i   the plane is coloured by the induced charge density (unlit). image-i: charge and image charge.
return    Lecture 7: trace above a plane. The plane is coloured by |J_s| (unlit); exact H lines.
dm, cm    Lecture 10: H lines round a two-wire cable, equal flux between neighbours, the same current
          in each wire in both pictures.

    /tmp/bvenv/bin/python field_stills.py SCENE out.png points.tex [samples] [percent]

points.tex receives the positions of the labels in the cropped picture (picture width 1, origin at the
lower left). `bar-*.png` colour bars are written next to out.png where a surface shows data.
"""

import os
import sys

import bl_common as bl
import numpy as np
from bpy_extras.object_utils import world_to_camera_view
from mathutils import Vector
from PIL import Image
from skimage import measure

INK = "#093867"
GOLD = "#B07D10"
COPPER = "#C98A4B"
TEAL_RAMP = [(0.0, "#F3F6F1"), (0.25, "#B5D6D2"), (0.6, "#4FA3A5"), (1.0, "#0C4144")]
GOLD_RAMP = [(0.0, "#FBF6E6"), (0.25, "#F2D79A"), (0.6, "#D99A2B"), (1.0, "#7A4300")]


def flat_material(name):
    """Pure emission of the vertex colour: the colour on the picture is the data value, with no lighting."""
    m = bl.bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    out, em, at = (nt.nodes.new("ShaderNode" + k) for k in ("OutputMaterial", "Emission", "Attribute"))
    at.attribute_name = "col"
    nt.links.new(at.outputs["Color"], em.inputs["Color"])
    nt.links.new(em.outputs["Emission"], out.inputs["Surface"])
    return m


def data_sheet(name, P, value, ramp):
    """Flat sheet at the grid points P (nu, nv, 3), coloured by value in 0..1 (unlit)."""
    s = bl.Sheet(name, flat_material(name), *P.shape[:2])
    s.set(P, bl.colour_ramp(value, ramp))
    s.ob.visible_shadow = s.ob.visible_diffuse = False
    return s.ob


def colour_bar(path, ramp, n=400, w=24):
    c = bl.colour_ramp(np.linspace(1, 0, n), ramp)
    c = np.where(c <= 0.0031308, 12.92 * c, 1.055 * np.maximum(c, 1e-9) ** (1 / 2.4) - 0.055)
    Image.fromarray(np.repeat((c * 255).round().astype(np.uint8)[:, None], w, 1)).save(path)


def head(p, d, r=0.08, length=0.24):
    """Arrow head with its tip at p, pointing along d."""
    d = np.asarray(d, float) / np.linalg.norm(d)
    p = np.asarray(p, float)
    return bl.arrow(p - length * d, p, r=0.002, head_r=r, head_len=length)


def line_with_head(P, r, at=None, hr=0.08, hl=0.24):
    """Tube along P with an arrow head: at the end of the line, or centred on the fraction `at` of it."""
    P = np.asarray(P, float)
    if at is None:
        s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]
        keep = s < s[-1] - 0.8 * hl
        d = P[-1] - P[keep][-1]
        return [bl.tube(P[keep], r, sides=10), head(P[-1], d, hr, hl)]
    k = int(at * (len(P) - 1))
    d = P[min(k + 1, len(P) - 1)] - P[k - 1]
    d /= np.linalg.norm(d)
    return [bl.tube(P, r, sides=10), head(P[k] + 0.5 * hl * d, d, hr, hl)]


def box(c, s):
    c, s = np.asarray(c, float), np.asarray(s, float) / 2
    V = np.array([c + s * (i, j, k) for i in (-1, 1) for j in (-1, 1) for k in (-1, 1)])
    return V, [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]


class Still(bl.Video):
    WORLD = 0.6
    DENOISE = True
    SIZE = (1400, 900)

    def light(self, direction=(-0.45, -0.6, 1.0), energy=1.5):
        self.sc.render.film_transparent = True
        self.key.data.energy = self.rim.data.energy = 0.0
        ld = bl.bpy.data.lights.new("sun", "SUN")
        ld.energy, ld.angle = energy, np.radians(20)
        ob = bl.bpy.data.objects.new("sun", ld)
        self.sc.collection.objects.link(ob)
        ob.rotation_euler = Vector(direction).to_track_quat("Z", "Y").to_euler()

    def mats(self):
        self.e = bl.solid("E", bl.E_COLOR, rough=0.5, emit=0.16)
        self.h = bl.solid("H", bl.H_COLOR, rough=0.5, emit=0.16)
        self.ink = bl.solid("ink", INK, rough=0.5, emit=0.35)
        self.gold = bl.solid("gold", GOLD, rough=0.5, emit=0.15)
        self.cu = bl.solid("cu", COPPER, rough=0.4, metallic=0.35, emit=0.15)

    def points(self):
        return {}


# ---------------------------------------------------------------- Lecture 3
class Div(Still):
    SIZE = (1000, 900)

    def build(self):
        self.light()
        self.mats()
        n, R0, R1 = 26, 0.17, 1.6
        k = np.arange(n) + 0.5
        z = 1 - 2 * k / n
        ph = np.pi * (1 + 5 ** 0.5) * k
        U = np.c_[np.sqrt(1 - z ** 2) * np.cos(ph), np.sqrt(1 - z ** 2) * np.sin(ph), z]
        parts = []
        for u in U:
            parts += line_with_head(np.linspace(R0, R1, 20)[:, None] * u, 0.02, hr=0.075, hl=0.22)
        bl.static("lines", parts, self.e)
        bl.static("q", [bl.sphere((0, 0, 0), 0.2, 24, 36)], self.e)
        a = 0.68
        bl.static("S", [box((0, 0, 0), (2 * a,) * 3)], bl.glass("S", "#4FA3A5", face=0.16, edge=0.24, emit=0.3), smooth=False)
        c = [(-a, a)] * 3
        edges = []
        for ax in range(3):
            for p in c[0]:
                for q in c[1]:
                    A, B = np.insert([p, q], ax, -a), np.insert([p, q], ax, a)
                    edges.append(bl.tube(np.array([A, B]), 0.014, sides=8))
        bl.static("edges", edges, bl.solid("teal", "#19595B", emit=0.3))
        self.camera(68, -62, dist=16, target=(0, 0, 0))
        self.cam.data.lens = 130

    def points(self):
        a = 0.68
        return {"s": (a, -a, -a), "q": (0, 0, 0), "f": (a, a, a)}


class Curl(Still):
    SIZE = (1200, 900)

    def build(self):
        self.light()
        self.mats()
        R, D = 1.75, 0.55
        th = np.linspace(0, 2 * np.pi, 121)
        body = bl.solid("body", "#E7BE90", rough=0.6, emit=0.25)
        r = np.linspace(0, R, 3)
        T, Q = np.meshgrid(th, r)
        top = np.stack([Q * np.cos(T), Q * np.sin(T), 0 * Q], -1)
        side = np.stack([np.stack([R * np.cos(th), R * np.sin(th), 0 * th + z], -1) for z in (0, -D)])
        bl.static("body", [bl.grid_surface(top), bl.grid_surface(side)], body)
        bl.static("rim", [bl.tube(np.c_[R * np.cos(th), R * np.sin(th), 0 * th], 0.014, sides=8, closed=True),
                          bl.tube(np.c_[R * np.cos(th), R * np.sin(th), 0 * th - D], 0.014, sides=8, closed=True)],
                  bl.solid("rim", "#9A6230", emit=0.2))
        arrows = []
        for rr, n in ((0.7, 7), (1.08, 10), (1.46, 12)):  # |H| = J r / 2: length proportional to r
            L = 0.46 * rr
            for t in 2 * np.pi * (np.arange(n) + 0.25) / n:
                c, d = np.array([rr * np.cos(t), rr * np.sin(t), 0.06]), np.array([-np.sin(t), np.cos(t), 0])
                arrows.append(bl.arrow(c - d * L / 2, c + d * L / 2, r=0.026, head_r=0.075, head_len=0.2))
        bl.static("H", arrows, self.h)
        c = 0.44
        bl.static("C", [bl.tube(np.c_[c * np.cos(th), c * np.sin(th), 0 * th + 0.02], 0.016, sides=8, closed=True)], self.ink)
        vane = bl.solid("vane", "#5E7896", rough=0.5, emit=0.2)
        vanes = []
        for t in np.radians([-25, 65, 155, 245]):
            u = np.array([np.cos(t), np.sin(t), 0])
            w = np.array([-np.sin(t), np.cos(t), 0]) * 0.012
            P = [0.03 * u, 0.36 * u]
            V = np.array([p + s * w + (0, 0, z) for p in P for s in (-1, 1) for z in (0.12, 0.5)])
            vanes.append((V, [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]))
        bl.static("vanes", vanes, vane, smooth=False)
        bl.static("axle", [bl.tube(np.array([(0, 0, 0), (0, 0, 0.66)]), 0.03)], self.ink)
        bl.static("J", [bl.arrow((0, 0, 0.66), (0, 0, 1.45), r=0.045, head_r=0.115, head_len=0.3)], self.gold)
        a = np.linspace(-2.9, 0.2, 40)
        turn = np.c_[0.32 * np.cos(a), 0.32 * np.sin(a), 0 * a + 0.72]
        bl.static("turn", line_with_head(turn, 0.024, hr=0.075, hl=0.2), self.ink)
        self.camera(48, -70, dist=16, target=(0, 0, 0.12))
        self.cam.data.lens = 112

    def points(self):
        return {"j": (0, 0, 1.45), "rim": (1.75, 0, -0.3), "c": (0.44 * np.cos(-0.5), 0.44 * np.sin(-0.5), 0.02),
                "h": (1.46 * np.cos(0.25), 1.46 * np.sin(0.25), 0.1), "bot": (0, -1.75, -0.55)}


# ---------------------------------------------------------------- Lecture 4
class Grid(Still):
    SIZE = (1800, 900)
    ANSWER = False
    AMP, LAM, X0 = 0.8, 1.5, 3.7

    def horn(self, x, s, rot, m):
        """Pyramidal horn with its aperture at x, body on the side s. E lies along the narrow side of the guide."""
        def ring(px, b, a):  # b along H plane (y), a along E plane (z)
            P = np.array([(px, b, a), (px, -b, a), (px, -b, -a), (px, b, -a)], float)
            return P if not rot else np.c_[P[:, 0], P[:, 2], P[:, 1]]
        rings = np.array([ring(x, 0.92, 0.55), ring(x + s * 1.15, 0.3, 0.12), ring(x + s * 1.75, 0.3, 0.12)])
        ob = bl.static(f"horn{x}", [bl.grid_surface(rings, closed_v=True),
                                    (rings[2], [(0, 1, 2, 3)])], m, smooth=False)
        md = ob.modifiers.new("t", "SOLIDIFY")
        md.thickness = 0.05
        rim = np.vstack([rings[0], rings[0][:1]])
        bl.static(f"rim{x}", [bl.tube(rim[i:i + 2], 0.028, sides=8) for i in range(4)], self.ink)

    def wave(self, xa, xb, u, amp, name, r=0.026):
        """E(x) = amp u cos(2 pi x / lambda), arrows every eighth of a wavelength and the envelope."""
        u = np.asarray(u, float)
        f = lambda x: amp * np.cos(2 * np.pi * x / self.LAM)
        x = np.linspace(xa, xb, 160)
        parts = [bl.tube(np.c_[x, 0 * x, 0 * x] + f(x)[:, None] * u, r, sides=10)]
        for k in range(int(np.ceil(xa / (self.LAM / 8))), int(np.floor(xb / (self.LAM / 8))) + 1):
            xx = k * self.LAM / 8
            if abs(f(xx)) > 0.1:
                parts.append(bl.arrow((xx, 0, 0), np.array([xx, 0, 0]) + f(xx) * u, r=0.02, head_r=0.06, head_len=0.17))
        bl.static(name, parts, self.e)

    def build(self):
        self.light((-0.5, -0.8, 1.0))
        self.mats()
        metal = bl.solid("horn", "#C9D2DB", rough=0.4, metallic=0.2, emit=0.2)
        self.horn(-self.X0, -1, False, metal)
        self.horn(self.X0, 1, True, metal)
        bl.static("axis", [bl.tube(np.array([(-self.X0, 0, 0), (self.X0, 0, 0)]), 0.011, sides=8)], self.ink)
        # wire grid in the plane x = 0, wires along (y, z) = (-1, 1)/sqrt(2)
        R, th = 1.25, np.linspace(0, 2 * np.pi, 121)
        bl.static("frame", [bl.tube(np.c_[0 * th, R * np.cos(th), R * np.sin(th)], 0.06, sides=12, closed=True)], self.ink)
        w, p = np.array([0, -1, 1]) / 2 ** 0.5, np.array([0, 1, 1]) / 2 ** 0.5
        wires = [bl.tube(np.array([o * p - np.sqrt(R * R - o * o) * w, o * p + np.sqrt(R * R - o * o) * w]), 0.018, sides=8)
                 for o in np.arange(-1.1, 1.11, 0.157)]
        bl.static("wires", wires, bl.solid("wire", "#B4703C", rough=0.4, metallic=0.3, emit=0.2))
        self.p = p
        self.wave(-self.X0 + 0.1, -0.03, (0, 0, 1), self.AMP, "inc")
        if self.ANSWER:
            self.wave(0.03, self.X0 - 0.1, p, self.AMP / 2 ** 0.5, "trans")
        # direction of E that the receiver accepts
        c = np.array([self.X0 - 0.4, 0, 0])
        bl.static("accept", [bl.arrow(c, c + (0, s * 0.95, 0), r=0.03, head_r=0.085, head_len=0.2) for s in (-1, 1)], self.ink)
        self.camera(70, -48, dist=30, target=(0, 0, 0))
        self.cam.data.lens = 114

    def points(self):
        a = self.AMP
        return {"tx": (-self.X0 - 0.6, 0, -0.55), "rx": (self.X0 + 0.6, 0, -0.92), "acc": (self.X0 - 0.4, -0.95, 0), "grid": (0, 0, 1.31), "gridb": (0, 0, -1.31),
                "ei": (-self.LAM, 0, a), "et": np.array([self.LAM, 0, 0]) + a / 2 ** 0.5 * self.p,
                "ap": (self.X0, 0.6, 0.78), "eim": (-self.LAM / 2 * 3, 0, -a)}


class GridAnswer(Grid):
    ANSWER = True


# ---------------------------------------------------------------- Lecture 7
class ImageReal(Still):
    SIZE = (1500, 900)
    IMAGE = False
    L = 2.9

    def build(self):
        self.light((-0.4, -0.7, 1.0))
        self.mats()
        L, h = self.L, 1.0
        # field lines of +q at (0, h) and -q at (0, -h): cos(t1) - cos(t2) is constant along a line
        frac = [0.07, 0.2, 0.35, 0.5, 0.65]  # share of the flux of +q that lands inside the line
        rho, z = np.linspace(0, 3.4, 681), np.linspace(-2.2, 2.2, 881)
        Rg, Zg = np.meshgrid(rho, z, indexing="ij")
        psi = 0.5 * (2 + (Zg - h) / np.hypot(Rg, Zg - h) - (Zg + h) / np.hypot(Rg, Zg + h))
        up, low = [], []
        for i, f in enumerate(frac):
            c = max(measure.find_contours(psi, 1.0 * f, mask=np.hypot(Rg, np.abs(Zg) - h) > 0.1), key=len)
            P = np.c_[np.interp(c[:, 0], np.arange(681), rho), np.interp(c[:, 1], np.arange(881), z)]
            P = P[::-1] if P[0, 1] < P[-1, 1] else P
            land = np.interp(0, -P[:, 1], P[:, 0])
            print(f"flux {f:.2f}: lands at {land:.3f} h, theory {np.sqrt(1 / (1 - f) ** 2 - 1):.3f} h")
            U = np.vstack([[0.06 * P[0, 0] / 0.1, h + 0.6 * (P[0, 1] - h)], P[P[:, 1] > 0.004], [land, 0.0]])
            for a in 2 * np.pi * (np.arange(8) + 0.5 * (i % 2) + 0.12) / 8:
                to3 = lambda Q, s=1: np.c_[Q[:, 0] * np.cos(a), Q[:, 0] * np.sin(a), s * Q[:, 1]]
                up += line_with_head(to3(U), 0.017, hr=0.055, hl=0.17)
                low += line_with_head(to3(U, -1)[::-1], 0.013, at=0.45, hr=0.045, hl=0.15)
        bl.static("up", up, self.e)
        bl.static("q", [bl.sphere((0, 0, h), 0.13, 24, 36)], self.e)
        f = np.array([(-L, -L, 0), (L, -L, 0), (L, L, 0), (-L, L, 0), (-L, -L, 0)], float)
        if self.IMAGE:
            pale = bl.solid("pale", "#E9A19C", rough=0.5, emit=0.45)
            bl.static("low", low, pale)
            bl.static("mq", [bl.sphere((0, 0, -h), 0.13, 24, 36)], pale)
            dash = [bl.tube(f[i] + (f[i + 1] - f[i]) * np.array([[t], [t + 0.022]]), 0.016, sides=8)
                    for i in range(4) for t in np.arange(0, 0.985, 0.041)]
            bl.static("dash", dash, self.ink)
        else:
            x = np.linspace(-L, L, 241)
            X, Y = np.meshgrid(x, x, indexing="ij")
            sig = (1 + X ** 2 + Y ** 2) ** -1.5  # |sigma| / maximum, h = 1
            data_sheet("plane", np.stack([X, Y, 0 * X], -1), sig, TEAL_RAMP)
            bl.static("slab", [box((0, 0, -0.09), (2 * L, 2 * L, 0.17))], bl.solid("slab", "#AEB9C4", rough=0.6, emit=0.2), smooth=False)
            colour_bar(os.path.join(os.path.dirname(OUT), "bar-sigma.png"), TEAL_RAMP)
        self.camera(69, -66, dist=24, target=(0, 0, 0))
        self.cam.data.lens = 108

    def points(self):
        L = self.L
        return {"q": (0, 0, 1), "mq": (0, 0, -1), "o": (0, 0, 0), "left": (-L, -L, 0), "right": (L, L, 0), "front": (L, -L, 0),
                "back": (-L, L, 0)}


class ImageBoth(ImageReal):
    IMAGE = True


class Return(Still):
    SIZE = (1300, 1000)
    X, Y = 3.6, 2.5

    def build(self):
        self.light((-0.4, -0.7, 1.0))
        self.mats()
        X, Y, h = self.X, self.Y, 1.0
        x, y = np.linspace(-X, X, 301), np.linspace(-Y, Y, 5)
        Xg, Yg = np.meshgrid(x, y, indexing="ij")
        data_sheet("plane", np.stack([Xg, Yg, 0 * Xg], -1), 1 / (1 + Xg ** 2), GOLD_RAMP)
        bl.static("slab", [box((0, 0, -0.08), (2 * X, 2 * Y, 0.15))], bl.solid("slab", "#C9A36A", rough=0.6, emit=0.2), smooth=False)
        colour_bar(os.path.join(os.path.dirname(OUT), "bar-js.png"), GOLD_RAMP)
        bl.static("trace", [box((0, 0, h), (0.3, 2 * Y, 0.06))], self.cu, smooth=False)
        brown = bl.solid("brown", "#4A2600", rough=0.5, emit=0.3)
        bl.unlit(bl.static("I", [bl.arrow((0, -0.95, h + 0.06), (0, 0.75, h + 0.06), r=0.05, head_r=0.14, head_len=0.36)], brown))
        arrows = []
        for px in (0, 0.55, -0.55, 1.1, -1.1, 1.8, -1.8):  # length proportional to |J_s|
            L = 1.7 / (1 + px ** 2)
            for y0 in (-1.55, 0.55):
                arrows.append(bl.arrow((px, y0 + L / 2, 0.03), (px, y0 - L / 2, 0.03), r=0.024, head_r=0.075, head_len=min(0.22, 0.5 * L)))
        bl.unlit(bl.static("J", arrows, brown))
        mark = [bl.tube(np.array([(s * h, a, 0.012), (s * h, a + 0.12, 0.012)]), 0.014, sides=6)
                for s in (-1, 1) for a in np.arange(-Y, Y - 0.05, 0.215)]
        bl.unlit(bl.static("mark", mark, self.ink))
        # H lines of +I at z = h and -I at z = -h: circles r2/r1 = k, equal steps of ln k (equal flux)
        lines, th = [], np.linspace(0, 2 * np.pi, 140)
        for yp in (-1.9, 1.9):
            for lk in (0.75, 1.15, 1.55, 1.95):
                k = np.exp(lk)
                c, R = h * (k * k + 1) / (k * k - 1), 2 * h * k / (k * k - 1)
                P = np.c_[R * np.sin(th), 0 * th + yp, c + R * np.cos(th)]  # clockwise seen along +y: current +y
                lines.append(bl.tube(P[:-1], 0.021, sides=8, closed=True))
                for j in ((0, 70) if R > 0.6 else (0,)):
                    lines.append(head(P[j] + (P[j + 1] - P[j]) * 2, P[j + 1] - P[j], 0.07, 0.2))
        bl.static("H", lines, self.h)
        self.camera(64, -68, dist=24, target=(0, 0, 0.7))
        self.cam.data.lens = 98

    def points(self):
        X, Y = self.X, self.Y
        return {"m": (-1, -Y, 0), "p": (1, -Y, 0), "o": (0, -Y, 0), "t": (0, -Y, 1), "fl": (-X, -Y, 0), "fr": (X, -Y, 0),
                "br": (X, Y, 0), "h": (0, -1.9, 2.79), "i": (0, Y, 1), "z": (0, -Y, 0)}


# ---------------------------------------------------------------- Lecture 10
class Cable(Still):
    SIZE = (1500, 900)
    MODE = 1  # +1 common mode, -1 differential mode

    def build(self):
        self.light((-0.2, -0.8, 1.0))
        self.mats()
        d, X = 0.42, 3.1  # half spacing, half length
        for s in (-1, 1):
            bl.static(f"wire{s}", [bl.tube(np.array([(-X, 0, s * d), (X, 0, s * d)]), 0.065, sides=16)], self.cu)
        g = np.linspace(-2.1, 2.1, 1051)
        Yg, Zg = np.meshgrid(g, g, indexing="ij")
        r1, r2 = np.hypot(Yg, Zg - d) + 1e-9, np.hypot(Yg, Zg + d) + 1e-9
        A = -np.log(r1) - self.MODE * np.log(r2)  # vector potential of +1 (top) and MODE (bottom)
        STEP = 0.6  # the same flux between neighbouring lines in both pictures
        levels = [k * STEP for k in range(-9, 10) if k or self.MODE > 0]
        lines = []
        for xp in (-1.4, 1.4):
            for lev in levels:
                for c in measure.find_contours(A, lev):
                    P = np.c_[0 * c[:, 0] + xp, np.interp(c, np.arange(len(g)), g)]
                    size = np.ptp(P[:, 1:], axis=0).max()
                    if np.linalg.norm(P[0] - P[-1]) > 1e-6 or size < 0.3 or size > 2.9:
                        continue  # open at the edge of the window, or inside the wire
                    lines.append(bl.tube(P[:-1:max(1, len(P) // 160)], 0.02, sides=8, closed=True))
                    for j in (np.argmin(P[:, 1]), np.argmax(P[:, 1])):  # heads on both sides of the loop
                        a, b = [P[j, 1:] - (0, s * d) for s in (1, -1)]  # from the top and from the bottom wire
                        H = np.array([-a[1], a[0]]) / (a @ a) + self.MODE * np.array([-b[1], b[0]]) / (b @ b)
                        lines.append(head(P[j] + 0.09 * np.r_[0, H / np.linalg.norm(H)], np.r_[0, H], 0.062, 0.18))
        bl.static("H", lines, self.h)
        arrows = []
        for s in (1, -1):
            dirn = 1 if s > 0 else self.MODE
            for x0 in (-2.4, 0.0, 2.4):
                arrows.append(bl.arrow((x0 - dirn * 0.33, 0, s * d), (x0 + dirn * 0.33, 0, s * d), r=0.09, head_r=0.19, head_len=0.34))
        bl.static("I", arrows, self.gold)
        chip = bl.solid("chip", "#3F5A78", rough=0.6, emit=0.15)
        bl.static("ends", [box((-X - 0.3, 0, 0), (0.6, 0.7, 1.5)), box((X + 0.3, 0, 0), (0.6, 0.7, 1.5))], chip, smooth=False)
        self.camera(72, -52, dist=26, target=(0, 0, 0))
        self.cam.data.lens = 112

    def points(self):
        return {"src": (-3.4, -0.35, -0.75), "load": (3.4, -0.35, -0.75), "mid": (0, 0, -1.5), "top": (0, 0, 1.5), "w1": (3.1, 0, 0.42)}


class Differential(Cable):
    MODE = -1


SCENES = {"div": Div, "curl": Curl, "grid-q": Grid, "grid-a": GridAnswer, "image-r": ImageReal, "image-i": ImageBoth,
          "return": Return, "dm": Differential, "cm": Cable}


def main():
    v = SCENES[SCENE]()
    v.configure(int(sys.argv[4]) if len(sys.argv) > 4 else 24)
    W, H = v.sc.render.resolution_x, v.sc.render.resolution_y = v.SIZE
    v.sc.render.resolution_percentage = int(sys.argv[5]) if len(sys.argv) > 5 else 100
    v.sc.render.image_settings.color_mode = "RGBA"
    bl.bpy.context.view_layer.update()
    v.render_frame(0.0, OUT)
    im = Image.open(OUT)
    x0, y0, x1, y1 = im.getchannel("A").point(lambda a: 255 * (a > 8)).getbbox()
    w, h = im.size
    im.crop((x0, y0, x1, y1)).save(OUT)
    with open(POINTS, "w") as fh:
        fh.write("% written by eng3023/blender/field_stills.py\n")
        fh.write(f"\\coordinate (size) at (1,{(y1 - y0) / (x1 - x0):.4f});\n")
        for name, p in v.points().items():
            s = world_to_camera_view(v.sc, v.cam, Vector(tuple(float(c) for c in p)))
            fh.write(f"\\coordinate ({name}) at ({(s.x * w - x0) / (x1 - x0):.4f},{(s.y * h - (h - y1)) / (x1 - x0):.4f});\n")


if __name__ == "__main__":
    SCENE, OUT, POINTS = sys.argv[1:4]
    main()
