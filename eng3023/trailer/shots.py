"""3D shots of the course trailer (Blender Cycles through bpy), in one dark studio look.

    /tmp/bvenv/bin/python shots.py SHOT -- --render /tmp/tr/SHOT --samples 12      (see README.md)

Red is E, blue is H and amber is current or power, as in every other picture of the course, in brighter
tones because the background is black. All fields are calculated; the docstring of each shot gives the model.
Titles are added later by edit.py."""

import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.join(HERE, "..", "blender")]
import bl_common as B  # noqa: E402  (imports bpy first)
import t4_models as P  # noqa: E402
import art  # noqa: E402
import bpy  # noqa: E402
import geometry as G  # noqa: E402
import materials as M_  # noqa: E402
import timeline as T  # noqa: E402

E, H, AMBER, GREEN, WHITE = "#FF3524", "#2487FF", "#FF9D0A", "#35D05A", "#F2F5F7"
TAU = 2 * math.pi


def glow(name, col, strength=1.0):
    """Pure emission: the colour does not depend on the lighting."""
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    out, em = nt.nodes.new("ShaderNodeOutputMaterial"), nt.nodes.new("ShaderNodeEmission")
    em.inputs["Color"].default_value = B.lin(col)
    em.inputs["Strength"].default_value = strength
    nt.links.new(em.outputs[0], out.inputs["Surface"])
    m["em"] = strength
    return m


def level(m, k):
    next(n for n in m.node_tree.nodes if n.type == "EMISSION").inputs["Strength"].default_value = k


def glow_sheet(name, strength=1.0):
    """Emission whose colour comes from the vertex attribute `col` (values keep their colour, no shading)."""
    m = glow(name, "#FFFFFF", strength)
    nt = m.node_tree
    at = nt.nodes.new("ShaderNodeAttribute")
    at.attribute_name = "col"
    nt.links.new(at.outputs["Color"], next(n for n in nt.nodes if n.type == "EMISSION").inputs["Color"])
    return m


def ease(t, a, b):
    return B.smooth((t - a) / (b - a))


def circle(c, r, u, v, n=72):
    a = np.linspace(0, TAU, n, endpoint=False)[:, None]
    return np.asarray(c, float) + r * (np.cos(a) * np.asarray(u, float) + np.sin(a) * np.asarray(v, float))


def cylinder(a, b, r, mat, parent=None, sides=48):
    """The origin of the object is on its axis, so that turned metal has its rings round it."""
    ob = B.static("cyl", [B.tube([(0, 0, 0), np.subtract(b, a)], r, sides=sides)], mat)
    ob.location, ob.parent = a, parent
    return ob


class Shot(B.Video):
    FPS, DENOISE, SAMPLES, FOCAL, DIST = T.SHOT_FPS, True, 12, 50.0, 24.0
    NAME = None
    AMBIENT = 0.03

    def __init__(self):
        self.END = T.SHOTS[self.NAME]
        super().__init__()

    def setup(self):
        super().setup()
        for n in self.sc.world.node_tree.nodes:
            if n.type == "BACKGROUND":
                n.inputs["Color"].default_value = (0, 0, 0, 1)
        next(n for n in self.sc.world.node_tree.nodes if n.type == "BACKGROUND").inputs["Color"].default_value = (.8, .87, 1, 1)
        next(n for n in self.sc.world.node_tree.nodes if n.type == "BACKGROUND").inputs["Strength"].default_value = self.AMBIENT
        self.key.data.energy = self.rim.data.energy = 0.0

    def configure(self, samples):
        super().configure(samples)
        c = self.sc.cycles
        c.denoising_quality, c.denoising_prefilter = "BALANCED", "FAST"
        c.max_bounces, c.glossy_bounces = 5, 3
        c.sample_clamp_indirect = 3.0

    def softbox(self, loc, look, size, energy, col="#FFFFFF"):
        ld = bpy.data.lights.new("box", "AREA")
        ld.shape, ld.size, ld.size_y, ld.energy, ld.color = "RECTANGLE", size[0], size[1], energy, B.lin(col)[:3]
        ob = bpy.data.objects.new("box", ld)
        self.sc.collection.objects.link(ob)
        ob.location = loc
        ob.rotation_euler = (B.Vector(loc) - B.Vector(look)).to_track_quat("Z", "Y").to_euler()
        ob.visible_camera = False
        return ob

    def floor(self, z=0.0, rough=0.24, col="#101317", fade=(8, 26), size=1.0):
        return B.static("floor", [(np.array([(-300, -300, z), (300, -300, z), (300, 300, z), (-300, 300, z)], float), [(0, 1, 2, 3)])],
                        M_.stone("floor", col, rough, fade, size), smooth=False)

    def look(self, t, keys, fstop=None):
        """keys: (time, (phi, theta, distance, x, y, z)); constant drift between them."""
        ph, th, d, x, y, z = B.keyed(t, keys) if len(keys) > 2 else np.array(keys[0][1]) + (np.array(keys[1][1]) - np.array(keys[0][1])) * (t - keys[0][0]) / (keys[1][0] - keys[0][0])
        self.camera(ph, th, dist=d, target=(x, y, z))
        self.key.data.energy = self.rim.data.energy = 0.0
        dof = self.cam.data.dof
        dof.use_dof = fstop is not None
        if fstop:
            dof.focus_distance, dof.aperture_fstop = d, fstop


# ------------------------------------------------------------------------------------------------ the product
def metals(k=1.0):
    """k: scale of the object that carries them."""
    return {
        "alu": M_.aluminium("alu", "#AEB6BD", 0.3, k, front=True),
        "alu2": M_.aluminium("alu2", "#8E979F", 0.36, k, lines=(14, 0.12, 14)),
        "steel": M_.aluminium("steel", "#C5CBD0", 0.24, k, lines=(9, 9, 9)),
        "screw": M_.turned("screw", "#B9BFC4", 0.22, k, axis=1),
        "gland": M_.turned("gland", "#C5CBD0", 0.24, k, axis=0, pitch=18),
        "black": M_.plastic("black", "#1A1D20", 0.46, k),
        "grey": M_.plastic("grey", "#4A5259", 0.46, k),
        "jacket": M_.jacket("jacket", "#1C1F22", k),
        "copper": M_.copper(),
        "led": glow("led", GREEN, 4.0),
    }


def cut(ob, size, loc, parent=None):
    c = P.rbox(size, loc, ob.data.materials[0], 0.0, parent)
    c.hide_render = True
    c["hidden"] = True
    md = ob.modifiers.new("cut", "BOOLEAN")
    md.operation, md.object, md.solver = "DIFFERENCE", c, "EXACT"
    return c


def product(M, parent, slot_glow=None, cables=True, engraved=True):
    """Motor controller: 16 x 10 x 5.4 cm aluminium enclosure with a 10 cm ventilation slot (1 unit = 2 cm)."""
    body = P.rbox((8, 5, 2.3), (0, 0, 1.15), M["alu"], 0.16, parent, seg=5)
    cut(body, (5, 2.4, 0.2), (0, -2.2, 1.35), parent)
    if slot_glow:
        P.rbox((5.0, 0.02, 0.2), (0, -1.6, 1.35), slot_glow, 0, parent)
    for i in range(19):  # cooling fins
        P.rbox((0.13, 4.5, 0.62), (-3.42 + 0.38 * i, 0, 2.55), M["alu2"], 0.03, parent, seg=2)
    for x in (-3.55, 3.55):
        for z in (0.42, 1.9):
            cylinder((x, -2.6, z), (x, -2.47, z), 0.16, M["screw"], parent)
            P.rbox((0.2, 0.05, 0.045), (x, -2.6, z), M["black"], 0, parent)
    for y, r in ((-1.2, 0.5), (0.7, 0.36)):  # cable glands: motor lead and sensor lead
        cylinder((3.9, y, 1.1), (4.35, y, 1.1), r + 0.1, M["gland"], parent, 6)
        cylinder((4.3, y, 1.1), (4.8, y, 1.1), r, M["gland"], parent)
        if cables:
            s = np.linspace(0, 1, 40)[:, None]
            p = np.array([4.6, y, 1.1]) + s * np.array([14.0, 3.0 * (1 if y > 0 else -0.6), 0]) - np.array([0, 0, 1]) * (1.1 - 0.62 * r) * B.np.clip(s * 4, 0, 1) ** 2 * (3 - 2 * np.clip(s * 4, 0, 1))
            M_.tube("lead", p, 0.62 * r, M["jacket"], 48, parent)
    P.rbox((0.12, 1.3, 0.62), (-4.0, -0.9, 1.15), M["steel"], 0.03, parent)  # USB port
    P.rbox((0.06, 1.08, 0.42), (-4.05, -0.9, 1.15), M["black"], 0, parent)
    cylinder((3.0, -2.53, 1.9), (3.0, -2.49, 1.9), 0.07, M["led"], parent, 24)
    flat = (math.pi / 2, 0, 0)  # engraved text on the front
    if engraved:
        M_.decal([("MOTOR CONTROLLER", 0.15, 0.13), ("20 A", 0.11, -0.13)], 2.4, 0.6, (-1.75, -2.503, 0.62), flat, parent, name="engraved")
    M_.decal([("STATUS", 0.09, 0)], 0.7, 0.2, (2.5, -2.503, 1.9), flat, parent, name="status")


class Product(Shot):
    """Opening: light sweeps along the enclosure."""
    NAME = "product"
    AMBIENT = 0.012

    def build(self):
        self.M = metals()
        self.root = P.empty("product")
        product(self.M, self.root)
        self.floor()
        self.strip = self.softbox((-14, -6, 7), (0, 0, 1), (1.2, 12), 0)
        self.back = self.softbox((3, 13, 9), (0, 0, 1.4), (14, 2.5), 0, "#DCE8FF")
        self.front = self.softbox((-3, -16, 3.2), (0, 0, 1.2), (16, 1.6), 0)

    def update(self, t, geometry=True):
        self.look(t, [(0, (82, -128, 15.5, -1.6, -1.6, 1.5)), (4.4, (76, -106, 15.5, 0.2, -1.4, 1.5)), (8, (70, -84, 19.5, 0.6, 0, 1.3))], 0.35)
        x = -15 + 24 * ease(t, 0.0, 5.2)
        self.strip.location = (x, -9, 7.5)
        self.strip.rotation_euler = (B.Vector((x, -9, 7.5)) - B.Vector((0.3 * x, 0, 1))).to_track_quat("Z", "Y").to_euler()
        self.strip.data.energy = 1500 * ease(t, 0.2, 2.6)
        self.back.data.energy = 1100 * ease(t, 1.6, 5.0)
        self.front.data.energy = 420 * ease(t, 3.4, 6.0)
        level(self.M["led"], 0.05 + 6.0 * ease(t, 4.9, 5.1))


class Hero(Shot):
    """End: the whole product, symmetrical, camera moving in."""
    NAME = "hero"
    AMBIENT = 0.012

    def build(self):
        M = metals()
        root = P.empty("product")
        product(M, root)
        self.floor()
        self.back = self.softbox((0, 12, 10), (0, 0, 1.4), (20, 2.5), 1400, "#DCE8FF")
        self.a = self.softbox((-13, -9, 6), (0, 0, 1), (2, 9), 900)
        self.b = self.softbox((13, -9, 8), (0, 0, 1), (2, 9), 500)
        self.front = self.softbox((2, -17, 4), (0, 0, 1.2), (18, 1.6), 0)

    def update(self, t, geometry=True):
        self.look(t, [(0, (78, -112, 27, 0.8, 0, 0.9)), (7.0, (72, -76, 21, 0.4, 0, 0.9))], 0.5)
        k = ease(t, 0, 1.6)
        self.back.data.energy, self.a.data.energy, self.b.data.energy = 1500 * k, 1000 * k, 600 * k
        self.front.data.energy = 600 * ease(t, 1.5, 4.5)


# ------------------------------------------------------------------------------------------------ radiation of a cable
class DipoleField:
    """Wire of length L along x with the same current everywhere (its charge is at the two ends). The electric field
    lines in a plane through the wire are the contours of rho H_phi, integrated over time; H_phi is the exact field
    of the current, summed along the wire. The magnetic field lines are circles round the wire."""

    def __init__(self, lam, rmax, rmin, width, planes, levels, L=1.0):
        self.LEVELS, self.L = levels, L
        self.lam, self.k, self.rmax, self.rmin, self.w, self.planes = lam, TAU / lam, rmax, rmin, width, planes
        self.h_amount = 1.0
        self.me, self.mh = glow("E", E, 1.15), glow("H", H, 1.15)
        self.NP = 200
        self.el, self.hl = B.TubeSet("E", self.me, 60 * len(planes), self.NP, 6), B.TubeSet("H", self.mh, 14, self.NP, 6)

    def set(self, cyc, amount=1.0, extent=None):
        """cyc: cycles since the current was switched on; extent: half width of the region that is calculated."""
        from contourpy import contour_generator

        w = min(self.rmax * 1.05, extent or 1e9)
        q = np.linspace(-1, 1, 1201)
        self.x, self.r = w * (0.5 * q + 0.5 * q ** 3), w * (0.5 * q[600:] + 0.5 * q[600:] ** 3) + 1e-3
        X, R = np.meshgrid(self.x, self.r)
        self.d = np.hypot(X, R) + 1e-6
        # integral of R^2 (1 / q^2 + 1 / (j k q^3)) exp(-j k q) over the wire: the sharp part 1 / q^3 has a closed
        # form, and the smooth remainder needs only a few points
        h, jk = 0.5 * self.L, 1j * self.k
        G = ((X + h) / np.hypot(X + h, R) - (X - h) / np.hypot(X - h, R)) / (self.L * jk)
        for x0, g in zip(*np.polynomial.legendre.leggauss(8)):
            q = np.sqrt((X - h * x0) ** 2 + R ** 2)
            G = G + 0.5 * g * R ** 2 * ((1 / q ** 2 + 1 / (jk * q ** 3)) * np.exp(-jk * q) - 1 / (jk * q ** 3))
        u = cyc - self.d / self.lam
        on = np.clip(u / 0.5, 0, 1)
        on = on * on * (3 - 2 * on)
        psi = (G * np.exp(1j * TAU * cyc)).real * on
        cg = contour_generator(self.x, self.r, psi)
        out = []
        for lev in self.LEVELS:
            for ln in cg.lines(lev):
                s = np.r_[0, np.cumsum(np.hypot(*np.diff(ln, axis=0).T))]
                if s[-1] < 0.12 * self.x[-1]:
                    continue
                turn = np.abs(np.diff(np.unwrap(np.arctan2(*np.diff(ln, axis=0).T)), prepend=0, append=0))[:len(ln)]
                turn[0] = turn[-1] = 0
                u_ = s / s[-1] + np.r_[0, np.cumsum(0.5 * (turn[1:] + turn[:-1]))] / max(turn.sum(), 1e-6)
                q = np.interp(np.linspace(0, u_[-1], self.NP), u_, s)  # more points where the line bends
                x, r = np.interp(q, s, ln[:, 0]), np.interp(q, s, ln[:, 1])
                d = np.hypot(x, r)
                w = self.w * amount * np.clip((self.rmax - d) / (0.3 * self.rmax), 0, 1) * np.clip(d / self.rmin, 0, 1)
                for a in self.planes:
                    c, z = math.cos(math.radians(a)), math.sin(math.radians(a))
                    out.append((np.stack([x, r * c, r * z], 1), w.reshape(-1, 1, 1)))
        self.el.set(out)
        rings = []
        a = np.linspace(0, TAU, self.NP)
        near = self.h_amount
        for m in range(int(2 * cyc) + 1):  # crests of H, which travel outwards at the speed of light
            R = (cyc - m / 2) * self.lam
            if 1.2 < R < self.rmax:
                w = self.w * near * min(1, (self.rmax - R) / (0.3 * self.rmax)) * min(1, m / 1.0 + 0.3)
                rings.append((np.stack([0 * a, R * np.cos(a), R * np.sin(a)], 1), w))
        self.hl.set(rings)


class Emission(Shot):
    """30 MHz field of a 1 m cable, to scale (1 unit = 1 m, wavelength 10 m), alone in space, no ground reflection."""
    NAME = "emission"
    AMBIENT = 0.05
    RATE = 0.62
    LINES = ((90, 270), (-2.4, -1.4, -0.72, -0.3, 0.3, 0.72, 1.4, 2.4))

    def build(self):
        M = metals(0.02)
        self.root = P.empty("product", loc=(-0.58, 0, -0.023))
        self.root.scale = (0.02,) * 3
        product(M, self.root, cables=False)
        B.static("cable", [B.tube([(-0.5, 0, 0), (0.5, 0, 0)], 0.006, sides=16)], M["black"])
        self.softbox((-2, -1.5, 2.2), (-0.4, 0, 0), (0.6, 2.5), 110)
        self.softbox((1, 2.5, 2.0), (0, 0, 0), (3, 0.6), 60, "#DCE8FF")
        self.core = B.static("core", [B.tube([(-0.5, 0, 0), (0.5, 0, 0)], 0.012, sides=12)], glow("I", AMBER, 1.0))
        self.f = DipoleField(10.0, 46.0, 1.2, 0.13, *self.LINES)

    KEYS = [(0, (76, -104, 1.35, -0.35, 0, 0.0)), (1.2, (74, -106, 1.7, -0.3, 0, 0.0)), (6.0, (72, -58, 92, 0, 0, 0.0)), (9.2, (68, -44, 100, 0, 0, 0.0))]

    def path(self, t):
        q = B.keyed(t, self.KEYS)
        if 1.2 < t < 6.0:  # zoom at an even rate through the scales
            q[2] = 1.7 * (92 / 1.7) ** B.smooth((t - 1.2) / 4.8)
        return q

    def update(self, t, geometry=True):
        ph, th, d, x, y, z = self.path(t)
        self.camera(ph, th, dist=d, target=(x, y, z))
        self.key.data.energy = self.rim.data.energy = 0.0
        self.core.scale = (1, 0.6 + d / 16, 0.6 + d / 16)
        self.f.w = 0.0016 * d
        self.f.rmin = 0.03 + 0.006 * d
        self.f.h_amount = ease(d, 5, 22)
        self.f.set(max((t - 0.9) * self.RATE, 0.001), extent=1.6 * d)


class Cable(Emission):
    """The same calculated field from the side, near the cable."""
    NAME = "cable"
    LINES = ((90, 270, 0, 180), (-1.5, -0.45, 0.45, 1.5))

    def path(self, t):
        return np.array([82 - 2.2 * t, -70 + 7 * t, 34 - 3.0 * t, 0, 0, 0])

    def update(self, t, geometry=True):
        ph, th, d, x, y, z = self.path(t)
        self.camera(ph, th, dist=d, target=(x, y, z))
        self.core.scale = (1, 6, 6)
        self.f.w, self.f.rmin = 0.065, 0.4
        self.f.set(4 + 0.7 * t)


# ------------------------------------------------------------------------------------------------ Lecture 2
class Coupling(Shot):
    """Motor lead with a current step of 20 A; circles of H = I / (2 pi r) pass through the sensor loop 5 cm away.
    Line width is proportional to H. 1 unit = 2 cm; the 1 cm loop is drawn twice as wide."""
    NAME = "coupling"
    WIRES = (-2.0, -3.0)  # the loop lies in the plane of the motor lead, so that H crosses it at right angles
    STEP = (1.0, 3.5)

    def build(self):
        self.floor(z=-3.6, rough=0.3)
        M_.tube("motor", [(x, 0, 0) for x in np.linspace(-60, 60, 30)], 0.42, M_.jacket("motor", "#202428", printed=True, r=0.42, turn=0.55), 64)
        self.cur = B.static("I", [B.tube(circle((x, 0, 0), 0.44, (0, 1, 0), (0, 0, 1), 40), 0.05, sides=8, closed=True) for x in np.arange(-60, 60, 1.5)], glow("I", AMBER, 1.0))
        self.mI = self.cur.data.materials[0]
        strands = M_.copper("strands", strands=14, r=0.12)
        for y in self.WIRES:
            M_.tube("sensor", [(x, y, 0) for x in np.linspace(-60, 60, 30)], 0.12, strands, 32)
        self.spark = B.Dyn("V", glow("V", E, 1.4))
        self.rings = B.TubeSet("H", glow("H", H, 1.2), 90, 73, 8)
        self.heads = B.Dyn("Hh", glow("Hh", H, 1.2))
        self.softbox((-8, 9, 9), (0, 0, 0), (26, 2), 1500, "#DCE8FF")
        self.softbox((10, -12, 6), (0, -1, 0), (8, 1.5), 260)

    def update(self, t, geometry=True):
        self.look(t, [(0, (68, -62, 17, 0, -1.2, 0)), (4.0, (58, -40, 14, 0, -1.4, 0))], 0.6)
        i = ease(t, *self.STEP)
        level(self.mI, 0.02 + 1.6 * i)
        tubes, heads = [], []
        for x in np.arange(-24, 24.1, 4.0):
            for r in (0.95, 1.6, 2.5, 3.5):
                w = 0.052 * i * 0.95 / r + (0.012 * i)
                if w < 0.003:
                    continue
                c = circle((x, 0, 0), r, (0, 1, 0), (0, 0, 1), 72)
                tubes.append((np.vstack([c, c[:1]]), w))
                for a in (TAU * 0.13 + 1.6 * t / r, TAU * 0.63 + 1.6 * t / r):
                    q, dv = np.array([x, r * math.cos(a), r * math.sin(a)]), np.array([0, -math.sin(a), math.cos(a)])
                    heads.append(B.arrow(q - 4 * w * dv, q + 5 * w * dv, r=w, head_r=2.8 * w, head_len=8.9 * w, sides=18))
        self.rings.set(tubes)
        self.heads.set_parts(heads)
        # induced voltage while the current is changing (Lenz): round the loop, against the motor current on the near wire
        v = max(0.0, (ease(t + 0.02, *self.STEP) - ease(t - 0.02, *self.STEP)) / 0.04) * (self.STEP[1] - self.STEP[0]) / 1.875
        parts = []
        if v > 0.03:
            for x in np.arange(-25, 25, 2.0):
                for y, s in zip(self.WIRES, (-1, 1)):
                    L = 1.5 * v
                    parts.append(B.arrow((x - s * L / 2, y, 0.24), (x + s * L / 2, y, 0.24), r=0.05 * min(1, 2 * v), head_r=0.14 * min(1, 2 * v), head_len=min(.36, .6 * L), sides=12))
        self.spark.set_parts(parts)


# ------------------------------------------------------------------------------------------------ Lectures 3 and 7
TRACE, resample = G.TRACE, G.resample


def board(M):
    """The 19 x 9 cm board of the motor controller (1 unit = 1 cm): drawn artwork and the parts of geometry.py."""
    top, parts = art.motor_board()
    P.rbox((19, 9, 0.16), (0, 0, -0.081), M_.laminate(), 0.02)
    B.static("top", [(np.array([(-9.49, -4.49, 0), (9.49, -4.49, 0), (9.49, 4.49, 0), (-9.49, 4.49, 0)], float), [(0, 1, 2, 3)])], M_.board(top), smooth=False)
    marks = {"U1": "CLOCK 10 MHz", "U2": "LOGIC", "U3": "PROCESSOR", "U4": "SENSOR", "U5": "MOTOR DRIVER", "U6": "2.4 GHz RADIO", "U7": "USB"}
    tin = M["steel"]
    ceramic, body = M_.plastic("ceramic", "#8C6A48", 0.5, grain=60, depth=0.002), M_.plastic("resistor", "#121416", 0.35, grain=60, depth=0.002)
    for x, y, w, h, kind, name in parts:
        if kind == "ic":
            n = min(0.15, 1.5 * 0.86 * w / len(marks[name]))
            chip = M_.epoxy(name, [(marks[name], n, 0.12), ("ENG3023", 0.6 * n, -0.14)], (w, h))
            P.rbox((w, h, 0.2), (x, y, 0.13), chip, 0.03)
            for i in range(pins := int(w / 0.18)):
                for s in (-1, 1):
                    px = x + (i - (pins - 1) / 2) * 0.18
                    P.rbox((0.075, 0.2, 0.025), (px, y + s * (h / 2 + 0.17), 0.018), tin, 0.008, seg=2)
                    P.rbox((0.075, 0.025, 0.11), (px, y + s * (h / 2 + 0.07), 0.07), tin, 0.008, seg=2)
                    P.rbox((0.075, 0.09, 0.025), (px, y + s * (h / 2 + 0.03), 0.125), tin, 0.008, seg=2)
        else:
            t = 0.1 if kind == "r" else 0.17
            P.rbox((w * 0.74, h, t), (x, y, 0.02 + t / 2), body if kind == "r" else ceramic, 0.012, seg=2)
            for s in (-1, 1):
                P.rbox((w * 0.17, h * 1.03, t * 1.04), (x + s * w * 0.44, y, 0.02 + t / 2), tin, 0.014, seg=2)
            if kind == "r":
                M_.decal([(str(100 + 7 * len(name) + int(name[1:])), 0.1, 0)], 0.26, 0.18, (x, y, 0.123), (0, 0, 0), col="#E8ECEE", ppu=400, name="value")


class Trace(Shot):
    """A 15 cm trace seen as an inductance: H lines round it, current drawn as moving light."""
    NAME = "trace"

    def build(self):
        M = metals()
        self.floor(z=-0.9)
        board(M)
        self.p, self.len = resample(np.c_[TRACE, 0 * TRACE[:, :1] + 0.02], 260)
        self.sh = B.Sheet("trace", glow_sheet("tr", 1.0), 260, 2)
        d = np.gradient(self.p, axis=0)
        n = np.stack([-d[:, 1], d[:, 0], 0 * d[:, 0]], 1)
        self.n = n / np.linalg.norm(n, axis=1, keepdims=True)
        self.rings = B.TubeSet("H", glow("H", H, 1.1), 120, 49, 6)
        self.softbox((-4, 9, 7), (0, 0, 0), (22, 2), 900, "#DCE8FF")
        self.softbox((-12, -6, 5), (0, 0, 0), (2, 8), 260)

    def update(self, t, geometry=True):
        self.look(t, [(0, (70, -148, 9.5, -4.4, 0.4, 0.1)), (4, (58, -112, 14.5, 0.6, -0.2, 0.1))], 0.7)
        on = ease(t, 2.0, 2.7)
        u = np.linspace(0, 1, 260)
        run = np.clip((t * 1.0 - u) / 0.05, 0, 1) if t < 2 else np.ones(260)
        w = 0.075
        osc = math.cos(TAU * 1.0 * (t - 2.0)) if t > 2 else 1.0
        base, hot = np.array(B.lin("#B5733F")[:3]), np.array(B.lin(AMBER)[:3])
        a = run * (1 - on + on * (0.35 + 0.65 * abs(osc)))
        C = base * 0.35 + (hot * 1.5 - base * 0.35) * a[:, None]
        self.sh.set(np.stack([self.p + w * self.n, self.p - w * self.n], 1), np.repeat(C[:, None], 2, 1))
        tubes = []
        for i in range(8, 252, 9):
            for r in (0.24, 0.46, 0.74):
                k = on * abs(osc) * 0.03 * (0.24 / r) ** 0.5
                if k > 0.002:
                    # half circles above the ground plane: with the return current below, H crosses the plane surface parallel to it
                    q = np.linspace(0, math.pi, 49)[:, None]
                    tubes.append((self.p[i] + r * (np.cos(q) * self.n[i] + np.sin(q) * np.array([0, 0, 1.0])), k))
        self.rings.set(tubes)


class Return(Shot):
    """Return current in the ground plane, seen through a lifted trace.
    1 kHz: resistive sheet, J from two point contacts. 30 MHz: perfect conductor, J = 2 H of the trace at 1.6 mm
    (finite straight pieces, Biot-Savart, with the image). Colour is |J|, each picture on its own scale."""
    NAME = "ret"

    def build(self):
        M = metals()
        self.floor(z=-0.9)
        P.rbox((19, 9, 0.12), (0, 0, -0.08), M_.laminate(), 0.02)
        nx, ny = 380, 180
        self.x, self.y = np.linspace(-9.3, 9.3, nx), np.linspace(-4.3, 4.3, ny)
        X, Y = np.meshgrid(self.x, self.y, indexing="ij")
        a, b = TRACE[0], TRACE[-1]
        ra, rb = (X - a[0]) ** 2 + (Y - a[1]) ** 2 + 0.09, (X - b[0]) ** 2 + (Y - b[1]) ** 2 + 0.09
        jl = np.hypot((X - a[0]) / ra - (X - b[0]) / rb, (Y - a[1]) / ra - (Y - b[1]) / rb) / TAU
        h = 0.16
        jx = np.zeros_like(X)
        jy = np.zeros_like(X)
        for p, q in zip(TRACE, TRACE[1:]):
            L = np.linalg.norm(q - p)
            if L < 1e-9:
                continue
            u = (q - p) / L
            s = (X - p[0]) * u[0] + (Y - p[1]) * u[1]
            perp2 = np.maximum((X - p[0]) ** 2 + (Y - p[1]) ** 2 - s ** 2, 0) + h * h
            g = h / (TAU * perp2) * ((L - s) / np.sqrt((L - s) ** 2 + perp2) + s / np.sqrt(s ** 2 + perp2))
            jx += u[0] * g
            jy += u[1] * g
        jh = np.hypot(jx, jy)
        self.lo, self.hi = np.clip(jl / 0.16, 0, 1) ** 0.75, np.clip(jh / (1 / (math.pi * h)), 0, 1) ** 0.75
        self.pts = np.stack([X, Y, 0 * X], -1)
        self.sheet = B.Sheet("J", M_.field_on_metal("J", "#54301C", M_.rolled_copper), nx, ny)
        self.wire = B.static("trace", [B.tube(np.c_[TRACE, 0 * TRACE[:, :1]], 0.055, sides=12)], M["copper"])
        for q in (a, b):  # vias
            cylinder((q[0], q[1], -0.95), (q[0], q[1], 0.03), 0.13, M["copper"]).parent = self.wire
        self.softbox((-4, 9, 7), (0, 0, 0), (22, 2), 700, "#DCE8FF")
        self.softbox((-12, -6, 5), (0, 0, 0), (2, 8), 260)

    def update(self, t, geometry=True):
        self.look(t, [(0, (50, -106, 26, 0, -0.6, 0)), (4, (38, -80, 23.5, 0, -0.6, 0))])
        self.wire.location = (0, 0, 0.9)
        k = ease(t, 1.75, 2.5)
        v = self.lo * (1 - k) + self.hi * k
        v = v * ease(t, 0.0, 0.6)
        C = B.colour_ramp(v, [(0, "#000000"), (0.25, "#6A2E05"), (0.6, "#F08A00"), (1, "#FFE9B0")])
        self.sheet.set(self.pts, np.concatenate([C, 1 - np.clip(1.6 * v, 0, 1)[..., None]], -1))


# ------------------------------------------------------------------------------------------------ Lecture 4
class Wave(Shot):
    """Plane wave in free space: E along z, H along -y, in phase, E x H along x."""
    NAME = "wave"

    def build(self):
        self.x = np.linspace(-14, 46, 600)
        self.e, self.h = B.TubeSet("E", glow("E", E, 1.2), 1, 600, 10), B.TubeSet("H", glow("H", H, 1.2), 1, 600, 10)
        xa = self.xa = np.arange(-14, 46, 0.5)
        self.es, self.hs = B.TubeSet("Es", glow("Es", E, 0.8), len(xa), 5, 8), B.TubeSet("Hs", glow("Hs", H, 0.8), len(xa), 5, 8)
        B.static("axis", [B.tube([(-14, 0, 0), (46, 0, 0)], 0.018, sides=8)], glow("ax", "#8A949C", 0.6))
        self.floor(z=-3.4, rough=0.2, fade=(9, 26))
        self.softbox((8, 15, 6), (4, 0, -3.4), (30, 5), 700, "#DCE8FF")
        self.softbox((-10, -8, 6), (0, 0, -3.4), (2, 10), 500)

    def update(self, t, geometry=True):
        self.look(t, [(0, (80, -152, 15, 3.0, 0, 0.2)), (4, (70, -118, 17, 4.6, 0, 0))])
        f = lambda x: np.cos(TAU * (x / 8.0 - 0.42 * t))
        z = 0 * self.x
        self.e.set([(np.stack([self.x, z, 2.3 * f(self.x)], 1), 0.065)])
        self.h.set([(np.stack([self.x, -2.3 * f(self.x), z], 1), 0.065)])
        s = np.linspace(0, 1, 5)
        taper = np.array([1, 1, 1, 2.6, 0.05]).reshape(-1, 1, 1)
        es, hs = [], []
        for x in self.xa:
            v = 2.26 * f(x)
            q = np.array([0, .3, max(0, 1 - 0.3 / max(abs(v), .31)), max(0, 1 - 0.3 / max(abs(v), .31)) + 1e-3, 1]) * v
            w = 0.028 * min(1, abs(v) / 0.4) * taper
            es.append((np.stack([0 * s + x, 0 * s, q], 1), w))
            hs.append((np.stack([0 * s + x, -q, 0 * s], 1), w))
        self.es.set(es)
        self.hs.set(hs)


# ------------------------------------------------------------------------------------------------ Lecture 5
class Skin(Shot):
    """Field inside aluminium at 30 MHz: E = exp(-z/d) cos(wt - z/d), d = 15.5 um. Colour is |E| envelope and
    phase on a flat cut face. The camera starts six skin depths wide and ends on the whole 1 mm wall.
    1 unit = 1 skin depth; the wall is 64.5 units thick."""
    NAME = "skin"

    def build(self):
        M = metals()
        self.D = 64.5
        P.rbox((self.D, 400, 60), (self.D / 2, 0, -30.05), M["steel"], 0.0)
        self.z = np.r_[np.linspace(0, 8, 240), np.linspace(8.05, self.D, 60)]
        self.sh = B.Sheet("E", M_.section("E", "#4C555D"), len(self.z), 2)
        self.xs, self.ys = np.arange(0.06, 6.2, 0.42), np.arange(-26, 26.1, 1.7)
        self.arr = B.TubeSet("Ez", glow("w", E, 1.25), len(self.xs) * len(self.ys), 5, 8)
        self.mark = B.Dyn("mark", glow("mk", WHITE, 1.0))
        self.softbox((30, 90, 60), (30, 0, 0), (160, 20), 60000, "#DCE8FF")

    def update(self, t, geometry=True):
        k = ease(t, 1.7, 3.1)
        d = 15.0 * (175 / 15.0) ** k
        self.camera(63 - 17 * k, -80 - 4 * k + 2 * t, dist=d * (1 - 0.02 * t), target=(2.6 + 27 * k, 0.0, 0.4))
        self.key.data.energy = self.rim.data.energy = 0.0
        ph = TAU * 0.9 * t
        v = np.exp(-self.z) * (0.62 + 0.38 * np.cos(ph - self.z))
        C = np.c_[np.array(B.lin(E)[:3]) * 1.3 * np.clip(v, 0, 1)[:, None], 1 - np.clip(v, 0, 1)]
        X = np.zeros((len(self.z), 2, 3))
        X[:, :, 0] = self.z[:, None]
        X[:, 0, 1], X[:, 1, 1] = -190, 190
        self.sh.set(X, np.repeat(C[:, None], 2, 1))
        taper, tubes = np.array([1, 1, 1, 2.6, 0.05]).reshape(-1, 1, 1), []
        for x in self.xs:
            A = 2.4 * math.exp(-x) * math.cos(ph - x)
            hd = max(0, 1 - 0.34 / max(abs(A), 0.35))
            z = A * np.array([0, 0.3, hd, hd + 1e-3, 1])
            z = z if A > 0 else z - A  # drawn above the cut face, pointing down
            w = 0.045 * min(1, abs(A) / 0.5) * taper
            tubes += [(np.stack([0 * z + x, 0 * z + y, z], 1), w) for y in self.ys]
        self.arr.set(tubes)
        m = ease(t, 0.3, 1.0) * (1 - ease(t, 1.7, 2.1))
        self.mark.set_parts([B.tube([(1, -26 * m, 0.03), (1, 26 * m, 0.03)], 0.03, sides=8)] if m > 0.02 else [])


# ------------------------------------------------------------------------------------------------ Lecture 6
class Slot(Shot):
    """The 10 cm slot from outside. E lines of a voltage across a long slot in a conducting plane are half ellipses
    with foci on its two edges; along the slot the voltage falls to zero at the ends. Extent follows cos(wt)."""
    NAME = "slot"
    AMBIENT = 0.015

    def build(self):
        M = metals()
        self.g = glow("inside", E, 1.0)
        root = P.empty("product")
        product(M, root, slot_glow=self.g, cables=False, engraved=False)
        self.floor()
        self.softbox((2, 12, 10), (0, 0, 1.4), (16, 2.5), 900, "#DCE8FF")
        self.a = self.softbox((-12, -12, 7), (0, -2, 1), (2, 9), 420)
        self.softbox((-3, -16, 3.2), (0, 0, 1.2), (16, 1.6), 150)
        self.el = B.TubeSet("E", glow("E", E, 1.25), 200, 61, 8)

    def update(self, t, geometry=True):
        self.look(t, [(0, (80, -142, 14.5, -0.4, -2.4, 1.4)), (1.9, (77, -126, 13, -0.2, -2.6, 1.4)), (4.0, (70, -108, 17, 0.0, -3.2, 1.5))], 0.9)
        on = ease(t, 1.5, 2.1)
        level(self.g, 0.02 + on * (2.2 + 0.8 * math.cos(TAU * 0.8 * t)))
        a, y0, z0, top = 0.1, -2.5, 1.35, 2.9
        tubes = []
        for x in np.linspace(-2.2, 2.2, 10):
            v = math.sqrt(max(0, 1 - (x / 2.5) ** 2))
            for j in range(4):
                f = (j + (0.8 * (t - 1.5)) % 1.0) / 4  # lines leave the slot
                b = 0.1 + 2.7 * f * on * v  # extent of the line outwards
                c = math.sqrt(a * a + b * b)
                w = 0.034 * on * v * math.sin(math.pi * min(1, f * 1.02)) ** 0.7 * (1 - 0.5 * f)
                if w > 0.002:
                    # a line that is taller than the front panel ends on the top of the enclosure
                    q = np.linspace(-math.acos((top - z0) / c) if c > top - z0 else 0, math.pi, 90)
                    line = np.stack([0 * q + x, y0 - b * np.sin(q), z0 + c * np.cos(q)], 1)
                    line = line[line[:, 2] > 0.02]
                    tubes.append((resample(line, 61)[0], w))
        self.el.set(tubes)


# ------------------------------------------------------------------------------------------------ Lecture 8
class Smith(Shot):
    """Smith chart, 50 ohm, 2.4 GHz: load 20 + j40, then 1.99 pF in parallel and 3.32 nH in series.
    The height of the bar is the reflected power |Gamma|^2 (38% to 0)."""
    NAME = "smith"

    @staticmethod
    def gamma(s):
        """s from 0 to 2: capacitor, then inductor."""
        w = TAU * 2.4e9
        y = 1 / (0.4 + 0.8j) + 1j * w * 1.99e-12 * 50 * min(s, 1)
        z = 1 / y + 1j * w * 3.32e-9 / 50 * max(s - 1, 0)
        return (z - 1) / (z + 1)

    R = 5.0

    def build(self):
        self.floor(z=-0.5, rough=0.2)
        plate = M_.turned("plate", "#3A4249", 0.26, axis=2, pitch=9, depth=0.006)
        cylinder((0, 0, -0.42), (0, 0, -0.012), self.R + 0.45, plate, sides=160)
        self.softbox((0, 12, 9), (0, 0, 0), (9, 3), 700, "#DCE8FF")
        self.softbox((-13, -5, 7), (0, 0, 0), (2, 8), 420)
        parts, faint = [], []
        for r in (0, 0.2, 0.5, 1, 2, 5):
            c, a = r / (1 + r), 1 / (1 + r)
            p = circle((c * self.R, 0, 0), a * self.R, (1, 0, 0), (0, 1, 0), 160)
            (parts if r in (0, 1) else faint).append(B.tube(p, 0.03 if r in (0, 1) else 0.014, sides=8, closed=True))
        for x in (0.2, 0.5, 1, 2, 5):
            for s in (1, -1):
                r = np.geomspace(1e-3, 400, 200) - 1e-3
                z = r + 1j * s * x
                g = (z - 1) / (z + 1) * self.R
                faint.append(B.tube(np.stack([g.real, g.imag, 0 * r], 1), 0.014, sides=8))
        faint.append(B.tube([(-self.R, 0, 0), (self.R, 0, 0)], 0.014, sides=8))
        B.static("major", parts, glow("major", "#C9D2D8", 0.8))
        B.static("minor", faint, glow("minor", "#7C8890", 0.5))
        self.path = B.Dyn("path", glow("path", AMBER, 1.3))
        self.pt = B.Dyn("pt", glow("pt", "#FFD089", 1.5))
        self.bar = B.Dyn("bar", glow("bar", AMBER, 0.8))
        self.done = B.Dyn("done", glow("done", GREEN, 1.4))

    def update(self, t, geometry=True):
        self.look(t, [(0, (68, -128, 18.5, 0, 0, 0.6)), (4, (52, -96, 16, 0, -0.4, 0.2))])
        s = ease(t, 1.7, 2.45) + ease(t, 2.5, 3.2)
        q = np.linspace(0, max(s, 1e-3), 120)
        g = np.array([self.gamma(a) for a in q]) * self.R
        c = np.array([g[-1].real, g[-1].imag, 0])
        self.path.set_parts([B.tube(np.stack([g.real, g.imag, 0 * q + 0.03], 1), 0.06, sides=10)])
        h = 6.0 * abs(self.gamma(s)) ** 2 * ease(t, 0.1, 0.9)
        self.bar.set_parts([B.tube([c, c + (0, 0, max(h, 0.02))], 0.13, sides=24)])
        self.pt.set_parts([B.sphere(c + (0, 0, max(h, 0.05)), 0.22)])
        k = ease(t, 3.15, 3.9)
        self.done.set_parts([B.tube(circle((0, 0, 0.04), 0.3 + r * k, (1, 0, 0), (0, 1, 0), 90), 0.05 * (1 - k) + 0.012, sides=8, closed=True) for r in (0.5, 1.6)] if k > 0 else [])


# ------------------------------------------------------------------------------------------------ tutorials
class Wifi(Shot):
    """Range of a 2.4 GHz link (free space, needs 15 dB above the noise): noise up by 20 dB, range 10 m to 1 m.
    0.6 units = 1 m; the devices are enlarged."""
    NAME = "wifi"
    AMBIENT = 0.05

    def build(self):
        M = metals()
        M |= {"mid": M_.plastic("blasted", "#A9B1B8", 0.34, grain=130, depth=0.0008), "key": M["black"], "pale": M["grey"], "dark": M_.plastic("soft", "#22262A", 0.42, grain=130, depth=0.0008), "screen": M_.screen((1.94 * 0.55, 1.18 * 0.55)), "shell": M["steel"], "hole": M["black"]}
        self.floor(z=-0.02, rough=0.35, fade=(5, 13))
        self.r, a = np.linspace(0, 1, 90), np.linspace(0, TAU, 220)
        self.c, self.s = np.cos(a), np.sin(a)
        self.rr = np.linspace(0, 11, 240)
        self.sh = B.Sheet("cover", M_.field_on_metal("cov", "#20252A", M_.tiles, metal=False), 240, 220)
        self.edge = B.Dyn("edge", glow("edge", GREEN, 1.4))
        lap = P.empty("laptop", loc=(0, 0, 0.0))
        lap.rotation_euler = (0, 0, math.radians(-60))
        P.laptop(M, lap, 0.55)
        self.drv = P.empty("drive")
        self.led = glow("dl", AMBER, 1)
        P.drive(M, self.drv, 0.3, self.led)
        self.mice = []
        for d, az in ((1.9, 210), (3.4, 300), (4.6, 248), (5.6, 20), (3.0, 60), (5.2, 150), (5.3, 285)):
            e = P.empty("mouse", loc=(d * math.cos(math.radians(az)), d * math.sin(math.radians(az)), 0))
            e.rotation_euler = (0, 0, math.radians(az + 25))
            led = glow("ml", GREEN, 3)
            P.mouse(M, e, 0.55, led)
            self.mice.append((d, led))
        self.softbox((-3, 9, 8), (0, 0, 0), (18, 2), 1100, "#DCE8FF")
        self.softbox((-9, -8, 7), (0, 0, 0), (2, 8), 500)

    def update(self, t, geometry=True):
        self.look(t, [(0, (63, -112, 21, 0, -0.5, 0.1)), (4, (54, -78, 14, 0, -0.5, 0.1))])
        k = ease(t, 0.5, 1.1)
        self.drv.location = (1.3 + 1.6 * (1 - k), -0.62 - 1.2 * (1 - k), 0)
        rise = ease(t, 1.3, 2.7)
        rng = 10 ** (1 - rise)
        level(self.led, 6 if k > 0.98 else 0.05)
        d = self.rr / 0.6
        n = np.exp(-self.rr / 6) * rise
        ripple = 0.75 + 0.25 * np.cos(TAU * (self.rr / 1.1 - 1.4 * t))
        g = np.clip((rng - d) / 0.08, 0, 1)
        C = g[:, None] * np.array(B.lin("#0F6B2C")[:3]) * (0.22 + 0.9 * np.exp(-d / 3.5))[:, None] + (1 - g)[:, None] * (n * ripple)[:, None] * np.array(B.lin("#B45A00")[:3]) * 0.9
        fade = np.clip((11 - self.rr) / 5, 0, 1)[:, None]
        X = np.stack([self.rr[:, None] * self.c, self.rr[:, None] * self.s, 0 * self.rr[:, None] * self.c], -1)
        show = 1 - 0.75 * np.clip((C * fade).max(1) / 0.15, 0, 1)[:, None]  # less of the floor where the map is bright
        self.sh.set(X, np.repeat(np.concatenate([C * fade, show], 1)[:, None], 220, 1))
        self.edge.set_parts([B.tube(circle((0, 0, 0.02), rng * 0.6, (1, 0, 0), (0, 1, 0), 160), 0.035, sides=8, closed=True)])
        for dd, led in self.mice:
            level(led, 4 if dd / 0.6 < rng else 0.03)


class Quantum(Shot):
    """Lowest mode of a 30 x 30 mm metal package: E vertical, sin(pi x / a) sin(pi y / b) cos(wt); H circles the
    centre a quarter period later. 1 unit = 5 mm; the height is exaggerated."""
    NAME = "quantum"

    def build(self):
        M = metals()
        self.floor(z=-0.35)
        a = 6.0
        self.a = a
        M["gold"] = M_.gold()
        P.rbox((a + 1.2, a + 1.2, 0.3), (0, 0, -0.15), M["gold"], 0.08)
        for x, y, sx, sy in ((a / 2 + .3, 0, .6, a + 1.2), (-a / 2 - .3, 0, .6, a + 1.2), (0, a / 2 + .3, a, .6), (0, -a / 2 - .3, a, .6)):
            P.rbox((sx, sy, 0.75), (x, y, 0.37), M["gold"], 0.05)
        self.lid = P.rbox((a + 1.2, a + 1.2, 0.24), (0, 0, 0.9), M["gold"], 0.08)
        P.rbox((3.9, 3.9, 0.1), (0, 0, 0.05), M_.quantum_chip(3.9), 0.01)
        bonds, q = [], np.linspace(0, 1, 14)
        for i in np.linspace(-1.75, 1.75, 23):  # bond wires from the edge of the chip to the package
            for u, v in (((1, 0), (0, 1)), ((-1, 0), (0, 1)), ((0, 1), (1, 0)), ((0, -1), (1, 0))):
                r = 1.86 + 0.52 * q
                h = 0.1 - 0.1 * q + 0.26 * np.sin(np.pi * q) ** 0.8
                bonds.append(B.tube(np.outer(r, (*u, 0)) + i * np.array((*v, 0)) + np.outer(h, (0, 0, 1)), 0.011, sides=6))
        B.static("bonds", bonds, B.solid("bondm", "#D9DEE2", rough=0.25, metallic=1.0, emit=0))
        for x in (-1, 1):  # screws of the lid
            for y in (-1, 1):
                p = np.array((x * (a / 2 + 0.3), y * (a / 2 + 0.3), 0))
                cylinder(p + (0, 0, 0.7), p + (0, 0, 0.752), 0.17, M["black"])
                cylinder((*p[:2], 0.1), (*p[:2], 0.2), 0.2, M_.turned("lidscrew", axis=2), self.lid)
                cylinder((*p[:2], 0.2), (*p[:2], 0.205), 0.09, M["black"], self.lid, 6)
        n = self.n = 11
        self.q = (np.arange(n) + 0.5) / n
        self.arr = B.TubeSet("E", glow("E", E, 1.2), n * n, 5, 8)
        self.hl = B.TubeSet("H", glow("H", H, 1.1), 5, 121, 8)
        self.softbox((-3, 9, 8), (0, 0, 0), (18, 2), 1300, "#FFF0D8")
        self.softbox((-9, -8, 7), (0, 0, 0), (2, 8), 600)

    def update(self, t, geometry=True):
        self.look(t, [(0, (66, -125, 19, 0, 0, 0.7)), (4, (55, -82, 15.5, 0, 0, 0.9))])
        k = ease(t, 0.1, 1.3)
        self.lid.location = (0, 5.5 * k ** 1.5, 0.9 + 6.5 * k)
        on = ease(t, 0.9, 1.7)
        ph = TAU * 0.75 * (t - 0.9)
        tubes = []
        taper = np.array([1, 1, 1, 2.6, 0.05]).reshape(-1, 1, 1)
        for u in self.q:
            for v in self.q:
                A = 1.9 * math.sin(math.pi * u) * math.sin(math.pi * v) * math.cos(ph) * on
                w = 0.05 * min(1, abs(A) / 0.5)
                hd = max(0, 1 - 0.32 / max(abs(A), 0.33))
                z = 1.15 + 0.5 * A * (2 * np.array([0, .3, hd, hd + 1e-3, 1]) - 1)
                x, y = (u - .5) * self.a, (v - .5) * self.a
                tubes.append((np.stack([0 * z + x, 0 * z + y, z], 1), w * taper))
        self.arr.set(tubes)
        # H lines are the contours of the same product of sines
        hl, amp = [], abs(math.sin(ph)) * on
        th = np.linspace(0, TAU, 121)
        for lev in (0.9, 0.7, 0.48, 0.26, 0.09):
            lo, hi = np.zeros_like(th), np.full_like(th, 0.4999) / np.maximum(np.abs(np.cos(th)), np.abs(np.sin(th)))
            for _ in range(40):
                m = (lo + hi) / 2
                f = np.cos(math.pi * m * np.cos(th)) * np.cos(math.pi * m * np.sin(th))
                lo, hi = np.where(f > lev, m, lo), np.where(f > lev, hi, m)
            hl.append((np.stack([lo * np.cos(th) * self.a, lo * np.sin(th) * self.a, 0 * th + 1.15], 1), 0.045 * amp * math.sqrt(1 - lev * lev) + 1e-4))
        self.hl.set(hl)


class Sky(Shot):
    """4,408 satellites at 550 km, evenly spread, around the Earth to scale (1 unit = 500 km; satellites enlarged),
    time 25 times faster. Those above the telescope's horizon are amber and joined to it. The telescope is at 53 N."""
    NAME = "sky"
    AMBIENT = 0.02
    N, RE, H = 4408, 12.742, 1.1

    def build(self):
        rng = np.random.default_rng(12)
        site = np.radians((53.0, 7.0))  # telescope: turn this point to +z with north towards +y
        z = np.array([math.cos(site[0]) * math.cos(site[1]), math.cos(site[0]) * math.sin(site[1]), math.sin(site[0])])
        x = np.cross((0, 0, 1), z)
        x /= np.linalg.norm(x)
        R = np.stack([x, np.cross(z, x), z])
        B.static("earth", [B.sphere((0, 0, -self.RE), self.RE, 160, 240)], M_.earth(R, (0, 0, -self.RE)))
        B.unlit(B.static("air", [B.sphere((0, 0, -self.RE), self.RE + 0.17, 160, 240)], M_.air(1 - math.sqrt(1 - (self.RE / (self.RE + 0.17)) ** 2))))
        n = rng.normal(size=(self.N, 3))
        n /= np.linalg.norm(n, axis=1, keepdims=True)
        a = np.cross(n, rng.normal(size=(self.N, 3)))
        self.oa = a / np.linalg.norm(a, axis=1, keepdims=True)
        self.ob_ = np.cross(n, self.oa)
        self.ph = rng.uniform(0, TAU, self.N)
        self.w = TAU / (95.6 * 60) * 25
        self.oa[0], self.ob_[0], self.ph[0] = (0, 0, 1), (1, 0, 0), -self.w * 1.6
        S = B.sphere((0, 0, 0), 1.0, 5, 6)
        self.S, F = np.array(S[0]), np.array(S[1])
        k = len(self.S)
        self.me = bpy.data.meshes.new("sats")
        q = (np.arange(self.N)[:, None, None] * k + F[None]).reshape(-1, 4)
        self.me.vertices.add(k * self.N)
        self.me.loops.add(q.size)
        self.me.polygons.add(len(q))
        self.me.loops.foreach_set("vertex_index", q.ravel().astype(np.int32))
        self.me.polygons.foreach_set("loop_start", np.arange(0, q.size, 4, dtype=np.int32))
        self.me.update(calc_edges=True)
        self.me.materials.append(glow_sheet("sat", 1.2))
        self.me.attributes.new("col", "FLOAT_COLOR", "POINT")
        self.sc.collection.objects.link(B.unlit(bpy.data.objects.new("sats", self.me)))  # enlarged, so no shadows
        self.rays = B.TubeSet("rays", glow("ray", AMBER, 0.75), 260, 4, 6)
        self.site = B.static("site", [B.sphere((0, 0, 0), 1.0)], glow("site", WHITE, 1.5))
        ld = bpy.data.lights.new("sun", "SUN")
        ld.energy, ld.angle = 2.0, 0.02
        s = bpy.data.objects.new("sun", ld)
        s.rotation_euler = B.Vector((-0.9, -0.25, 0.5)).to_track_quat("Z", "Y").to_euler()
        self.sc.collection.objects.link(s)

    def update(self, t, geometry=True):
        k = ease(t, 2.2, 5.0)
        d = 7.0 * (50 / 7.0) ** k
        self.camera(82 - 16 * k, -92 + 5 * t, dist=d, target=(0, 0, 0.75 + 0.5 * math.sin(math.pi * k) - 6.6 * k))
        q = (self.ph + self.w * t)[:, None]
        p = (self.RE + self.H) * (np.cos(q) * self.oa + np.sin(q) * self.ob_) - (0, 0, self.RE)
        n = 1 if t < 2.4 else int(round(self.N ** ease(t, 2.4, 4.6)))
        here = np.arange(self.N) < n
        up = (p[:, 2] > 0) & here
        r = (0.0017 * d + 0.012) * here * np.where(up, 1.25, 1.0)
        V = p[:, None] + r[:, None, None] * self.S[None]
        C = np.ones((self.N, len(self.S), 4), np.float32)
        C[..., :3] = np.where(up[:, None], np.array(B.lin(AMBER)[:3]) * 1.3, np.array(B.lin("#C4D3DE")[:3]) * 0.8)[:, None]
        self.me.vertices.foreach_set("co", V.astype(np.float32).ravel())
        self.me.attributes["col"].data.foreach_set("color", C.ravel())
        self.me.update()
        s = np.linspace(0, 1, 4)[:, None]
        self.rays.set([(p[i] * s, 0.00085 * d * self.H / np.linalg.norm(p[i])) for i in np.nonzero(up)[0]])
        self.site.scale = (0.0035 * d + 0.02,) * 3


SHOTS = {c.NAME: c for c in (Product, Emission, Coupling, Trace, Wave, Skin, Slot, Return, Smith, Cable, Wifi, Quantum, Sky, Hero)}

if __name__ == "__main__":
    B.run(SHOTS[sys.argv[1]])
