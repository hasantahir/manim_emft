"""Realistic circuit boards for Blender: textured materials, components, and a small router for the tracks between them.

One unit is 10 mm and the parts have their real sizes. `board` draws the bare board; `Layout` places parts on it, joins
them with tracks that never cross, and adds vias and printed labels.
House rule: red is E and blue is H, so no part of a board is red or blue.
"""

import heapq
import math
import random

import bl_common as B  # imports bpy
import bpy
import numpy as np
import t4_models as P

MASK, MASK_TRACK, COPPER, GLASS = "#2B7A50", "#4CA675", "#C77F4B", "#CFC890"


# ---------------------------------------------------------------- materials
def _tex(m, scale, detail=3.0, rough=0.55, vec=None):
    """Noise in world coordinates, so that neighbouring parts do not repeat."""
    n, li = m.node_tree.nodes, m.node_tree.links
    t = n.new("ShaderNodeTexNoise")
    t.inputs["Scale"].default_value, t.inputs["Detail"].default_value, t.inputs["Roughness"].default_value = scale, detail, rough
    li.new(vec or n.new("ShaderNodeNewGeometry").outputs["Position"], t.inputs["Vector"])
    return t.outputs["Fac"]


def _math(m, op, a, b=0.0):
    n = m.node_tree.nodes.new("ShaderNodeMath")
    n.operation = op
    for sock, v in zip(n.inputs, (a, b)):
        if isinstance(v, (int, float)):
            sock.default_value = v
        else:
            m.node_tree.links.new(v, sock)
    return n.outputs[0]


def _shade(m, fac, dark, light, emit):
    """Colour between two shades, chosen by `fac` (0 to 1)."""
    n, li = m.node_tree.nodes, m.node_tree.links
    mix = n.new("ShaderNodeMix")
    mix.data_type = "RGBA"
    li.new(fac, mix.inputs["Factor"])
    mix.inputs["A"].default_value, mix.inputs["B"].default_value = B.lin(dark), B.lin(light)
    p = n["Principled BSDF"]
    li.new(mix.outputs["Result"], p.inputs["Base Color"])
    if emit:
        li.new(mix.outputs["Result"], p.inputs["Emission Color"])
        p.inputs["Emission Strength"].default_value = emit


def _bump(m, height, strength, dist=0.01):
    n, li = m.node_tree.nodes, m.node_tree.links
    b = n.new("ShaderNodeBump")
    b.inputs["Strength"].default_value, b.inputs["Distance"].default_value = strength, dist
    li.new(height, b.inputs["Height"])
    li.new(b.outputs["Normal"], n["Principled BSDF"].inputs["Normal"])


def _xyz(m):
    n, li = m.node_tree.nodes, m.node_tree.links
    s = n.new("ShaderNodeSeparateXYZ")
    li.new(n.new("ShaderNodeNewGeometry").outputs["Position"], s.inputs["Vector"])
    return s.outputs


def _spread(m, fac, lo, hi):
    n = m.node_tree.nodes.new("ShaderNodeMapRange")
    n.inputs["From Min"].default_value, n.inputs["From Max"].default_value = lo, hi
    m.node_tree.links.new(fac, n.inputs["Value"])
    return n.outputs["Result"]


def materials():
    M = {}
    # solder mask over glass cloth: the weave shows faintly through the green lacquer
    m = M["mask"] = B.solid("solder_mask", MASK, rough=0.34, emit=0.0, coat=0.35)
    x, y, _ = _xyz(m)
    weave = _math(m, "MULTIPLY", _math(m, "SINE", _math(m, "MULTIPLY", x, 78.0)), _math(m, "SINE", _math(m, "MULTIPLY", y, 78.0)))
    f = _math(m, "ADD", _math(m, "MULTIPLY", weave, 0.16), _spread(m, _tex(m, 2.2), 0.25, 0.75))
    _shade(m, f, "#236A44", "#35905F", 0.07)
    _bump(m, _math(m, "ADD", weave, _tex(m, 60.0)), 0.18, 0.004)

    m = M["mask_track"] = B.solid("mask_over_copper", MASK_TRACK, rough=0.3, coat=0.4)
    _shade(m, _spread(m, _tex(m, 5.0), 0.3, 0.7), "#429A6B", "#5DB585", 0.08)

    # cut face of the board: bundles of glass fibre in epoxy
    m = M["glass"] = B.solid("glass_epoxy", GLASS, rough=0.7)
    x, y, z = _xyz(m)
    along = _math(m, "ADD", x, y)
    waves = _math(m, "SINE", _math(m, "ADD", _math(m, "MULTIPLY", z, 95.0),
                                   _math(m, "MULTIPLY", _math(m, "SINE", _math(m, "MULTIPLY", along, 26.0)), 1.5)))
    f = _math(m, "ADD", _math(m, "MULTIPLY", _spread(m, waves, -1.0, 1.0), 0.65), _math(m, "MULTIPLY", _tex(m, 28.0), 0.45))
    _shade(m, f, "#A79F62", "#E2DCAE", 0.1)
    _bump(m, waves, 0.35, 0.01)

    # rolled copper: fine grain along x and slow changes of tone
    m = M["copper"] = B.solid("copper_sheet", COPPER, rough=0.38, metallic=0.55)
    n = m.node_tree.nodes.new("ShaderNodeMapping")
    n.inputs["Scale"].default_value = (0.7, 26.0, 26.0)
    m.node_tree.links.new(m.node_tree.nodes.new("ShaderNodeNewGeometry").outputs["Position"], n.inputs["Vector"])
    grain = _tex(m, 3.0, 5.0, 0.65, n.outputs["Vector"])
    f = _math(m, "ADD", _math(m, "MULTIPLY", grain, 0.6), _math(m, "MULTIPLY", _spread(m, _tex(m, 0.9), 0.3, 0.7), 0.4))
    _shade(m, f, "#A8602F", "#E2A272", 0.12)
    _bump(m, grain, 0.25, 0.006)

    M["track"] = B.solid("bare_track", "#D98A4E", rough=0.28, metallic=0.6, emit=0.16)
    M["pad"] = B.solid("gold_pad", "#D9B25A", rough=0.3, metallic=0.75, emit=0.1)
    M["tin"] = B.solid("tin", "#C9D0D3", rough=0.3, metallic=0.85, emit=0.05)
    _bump(M["tin"], _tex(M["tin"], 45.0), 0.25, 0.01)
    M["hole"] = B.solid("drill", "#15201B", rough=0.9, emit=0.0)
    M["print"] = B.solid("printed_label", "#F2F4EE", rough=0.7, emit=0.25)
    M["mark"] = B.solid("laser_mark", "#BFC7C6", rough=0.8, emit=0.18)

    m = M["epoxy"] = B.solid("moulded_epoxy", "#2A3033", rough=0.62, emit=0.02)
    _shade(m, _spread(m, _tex(m, 30.0), 0.3, 0.7), "#23292C", "#3A4246", 0.03)
    _bump(m, _tex(m, 85.0), 0.45, 0.006)
    m = M["plastic"] = B.solid("connector_plastic", "#30383B", rough=0.45, emit=0.03)
    _bump(m, _tex(m, 120.0), 0.3, 0.004)
    m = M["cream"] = B.solid("connector_nylon", "#EDE6D2", rough=0.5, emit=0.08)
    _bump(m, _tex(m, 100.0), 0.25, 0.004)
    m = M["ceramic"] = B.solid("ceramic", "#BC8F5C", rough=0.55)
    _shade(m, _spread(m, _tex(m, 22.0), 0.3, 0.7), "#A97C4A", "#CFA573", 0.08)
    M["resistor"] = B.solid("resistor", "#22282A", rough=0.35, emit=0.02, coat=0.3)
    m = M["can"] = B.solid("aluminium", "#BCC6CB", rough=0.32, metallic=0.85, emit=0.06)
    n = m.node_tree.nodes.new("ShaderNodeMapping")
    n.inputs["Scale"].default_value = (1.0, 30.0, 30.0)
    m.node_tree.links.new(m.node_tree.nodes.new("ShaderNodeNewGeometry").outputs["Position"], n.inputs["Vector"])
    brushed = _tex(m, 4.0, 4.0, 0.6, n.outputs["Vector"])
    _shade(m, _spread(m, brushed, 0.3, 0.7), "#A3AFB5", "#D5DDE0", 0.06)
    _bump(m, brushed, 0.2, 0.004)
    M["ferrite"] = B.solid("ferrite", "#4B5153", rough=0.75, emit=0.03)
    _bump(M["ferrite"], _tex(M["ferrite"], 60.0), 0.5, 0.01)
    M["led"] = B.solid("led", "#F4F1DC", rough=0.2, emit=0.3, coat=0.5)
    return M


# ---------------------------------------------------------------- flat meshes: tracks, rings, print
def prism(ring, z, t):
    """Flat polygon (n, 2) with thickness t."""
    n = len(ring)
    V = np.vstack([np.column_stack([ring, np.full(n, z)]), np.column_stack([ring, np.full(n, z + t)])])
    return V, [tuple(range(n, 2 * n)), *((i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n))]


def disc(x, y, r, z, t, n=20):
    a = np.arange(n) * 2 * math.pi / n
    return prism(np.column_stack([x + r * np.cos(a), y + r * np.sin(a)]), z, t)


def ribbons(paths, w, z, t):
    """Tracks: a bar for each straight piece and a disc at each corner."""
    out = []
    for q in paths:
        q = np.asarray(q, float)
        for a, b in zip(q[:-1], q[1:]):
            u = b - a
            L = np.hypot(*u)
            if L < 1e-6:
                continue
            v = np.array([-u[1], u[0]]) / L * w / 2
            out.append(prism(np.array([a - v, b - v, b + v, a + v]), z, t))
        out += [disc(*p, w / 2, z, t, 12) for p in q]
    return out


def flat(name, parts, mat):
    return B.static(name, parts, mat, smooth=False) if parts else None


def text(body, x, y, z, size, mat, rot=0.0):
    c = bpy.data.curves.new("text", "FONT")
    c.body, c.size, c.align_x, c.align_y = body, size, "CENTER", "CENTER"
    c.materials.append(mat)
    ob = bpy.data.objects.new("text", c)
    bpy.context.scene.collection.objects.link(ob)
    ob.location, ob.rotation_euler = (x, y, z), (0, 0, rot)
    return ob


# ---------------------------------------------------------------- components
def cylinder(x, y, z, r, h, n=36):
    a = np.arange(n) * 2 * math.pi / n
    return prism(np.column_stack([x + r * np.cos(a), y + r * np.sin(a)]), z, h)


class Parts:
    """Component library. Each kind is built once and then drawn many times."""

    #        body length, width, height; pads as (x, y, length, width)
    CHIPS = {"qfp48": (0.70, 0.70, 0.14, 12, 0.05, True), "qfp64": (1.0, 1.0, 0.14, 16, 0.05, True),
             "soic8": (0.49, 0.39, 0.15, 4, 0.127, False), "soic16": (0.99, 0.39, 0.15, 8, 0.127, False),
             "tssop20": (0.65, 0.44, 0.1, 10, 0.065, False), "big": (1.4, 1.4, 0.2, 14, 0.08, True)}

    def __init__(self, M):
        self.M, self.lib = M, {}

    def place(self, kind, x, y, z, rot=0.0, scale=1.0):
        if kind not in self.lib:
            before = set(bpy.data.objects)
            getattr(self, "_" + ("chip" if kind in self.CHIPS else kind))(kind)
            col = bpy.data.collections.new(kind)
            for ob in set(bpy.data.objects) - before:
                for c in list(ob.users_collection):
                    c.objects.unlink(ob)
                col.objects.link(ob)
            self.lib[kind] = col
        e = P.empty(kind, loc=(x, y, z))
        e.instance_type, e.instance_collection = "COLLECTION", self.lib[kind]
        e.rotation_euler, e.scale = (0, 0, rot), (scale,) * 3
        return e

    @classmethod
    def pins(cls, kind):
        """Pad centres of a component, in its own axes, and the half size of the area it occupies."""
        if kind in cls.CHIPS:
            L, W, _, n, p, quad = cls.CHIPS[kind]
            s = [((i - (n - 1) / 2) * p, sy * (W / 2 + 0.09)) for sy in (-1, 1) for i in range(n)]
            if quad:
                s += [(sx * (L / 2 + 0.09), (i - (n - 1) / 2) * p) for sx in (-1, 1) for i in range(n)]
            return s, (L / 2 + (0.15 if quad else 0.02), W / 2 + 0.15)
        two = {"r": 0.13, "c": 0.13, "c_big": 0.17, "led": 0.13, "choke": 0.27, "crystal": 0.22, "elcap": 0.24, "diode": 0.17}
        if kind in two:
            a = two[kind]
            half = {"choke": (0.36, 0.34), "elcap": (0.36, 0.34), "crystal": (0.3, 0.19), "c_big": (0.23, 0.12),
                    "diode": (0.23, 0.13)}.get(kind, (0.18, 0.09))
            return [(-a, 0.0), (a, 0.0)], half
        n = {"header6": 6, "header10": 10, "jst4": 4, "usb": 5, "terminal": 3, "button": 4}[kind]
        if kind == "button":
            return [(sx * 0.33, sy * 0.22) for sx in (-1, 1) for sy in (-1, 1)], (0.42, 0.34)
        pitch = {"usb": 0.08, "terminal": 0.5}.get(kind, 0.2 if kind == "jst4" else 0.254)
        yp = {"usb": 0.42, "jst4": 0.33, "terminal": 0.0}.get(kind, 0.0)
        half = {"header6": (0.78, 0.15), "header10": (1.3, 0.15), "jst4": (0.52, 0.38), "usb": (0.48, 0.48),
                "terminal": (0.78, 0.42)}[kind]
        return [((i - (n - 1) / 2) * pitch, yp) for i in range(n)], half

    def _chip(self, kind):
        L, W, h, n, p, _quad = self.CHIPS[kind]
        M, w = self.M, 0.5 * p
        P.rbox((L, W, h), (0, 0, 0.02 + h / 2), M["epoxy"], 0.012)
        flat("dot", [disc(-L / 2 + 0.08, -W / 2 + 0.08, 0.025, 0.02 + h, 0.001)], M["mark"])
        leads, pads = [], []

        def lead(c, d):  # gull wing: shoulder, slope, foot
            d = np.array(d, float)
            e = np.array([-d[1], d[0]]) * w / 2
            c = np.asarray(c, float)
            prof = [(-0.09, 0.09), (-0.05, 0.09), (-0.02, 0.012), (0.04, 0.012)]
            V, F = [], []
            for s, z in prof:
                for side in (-1, 1):
                    for dz in (0.0, 0.016):
                        q = c + d * s + e * side
                        V.append((q[0], q[1], z + dz))
            for i in range(3):
                a, b = 4 * i, 4 * i + 4
                F += [(a + 1, a + 3, b + 3, b + 1), (a, b, b + 2, a + 2), (a, a + 1, b + 1, b), (a + 2, b + 2, b + 3, a + 3)]
            F.append((12, 13, 15, 14))
            leads.append((np.array(V), F))
            f = np.abs(d) * 0.07 + np.abs(e) * 1.3
            pads.append(prism(np.array([c - f, c + f * [1, -1], c + f, c + f * [-1, 1]]), 0.0, 0.01))

        pins, _ = self.pins(kind)
        for i, (x, y) in enumerate(pins):
            lead((x, y), (0, np.sign(y)) if i < 2 * n else (np.sign(x), 0))
        flat("leads", leads, M["tin"])
        flat("pads", pads, M["pad"])

    def _two(self, L, W, h, body, cap=0.22):
        M = self.M
        P.rbox((L * (1 - 2 * cap) + 0.01, W * 0.98, h * 0.97), (0, 0, h / 2 + 0.012), body, 0.004)
        for s in (-1, 1):
            P.rbox((L * cap, W, h), (s * L * (1 - cap) / 2, 0, h / 2 + 0.012), M["tin"], 0.012)
        flat("pads", [prism(np.array([(s * L / 2 - 0.05, -W * 0.6), (s * L / 2 + 0.05, -W * 0.6), (s * L / 2 + 0.05, W * 0.6),
                                      (s * L / 2 - 0.05, W * 0.6)]), 0.0, 0.01) for s in (-1, 1)], M["pad"])

    def _r(self, _):
        self._two(0.22, 0.125, 0.05, self.M["resistor"])
        text("103", 0, 0, 0.0635, 0.07, self.M["print"])

    def _c(self, _):
        self._two(0.22, 0.13, 0.11, self.M["ceramic"])

    def _c_big(self, _):
        self._two(0.32, 0.18, 0.16, self.M["ceramic"])

    def _led(self, _):
        self._two(0.22, 0.13, 0.07, self.M["led"])

    def _diode(self, _):
        self._two(0.32, 0.18, 0.12, self.M["epoxy"], 0.12)
        flat("band", [prism(np.array([(-0.1, -0.085), (-0.06, -0.085), (-0.06, 0.085), (-0.1, 0.085)]), 0.13, 0.002)], self.M["mark"])

    def _crystal(self, _):
        P.rbox((0.5, 0.32, 0.06), (0, 0, 0.03), self.M["ceramic"], 0.01)
        P.rbox((0.46, 0.28, 0.08), (0, 0, 0.09), self.M["can"], 0.03)
        text("20.000", 0, 0, 0.1315, 0.09, self.M["hole"])

    def _choke(self, _):
        P.rbox((0.62, 0.6, 0.28), (0, 0, 0.15), self.M["ferrite"], 0.05)
        text("100", 0, 0, 0.2915, 0.2, self.M["mark"])
        for s in (-1, 1):
            P.rbox((0.08, 0.34, 0.06), (s * 0.3, 0, 0.03), self.M["tin"], 0.01)

    def _elcap(self, _):
        P.rbox((0.62, 0.62, 0.07), (0, 0, 0.035), self.M["plastic"], 0.05)
        ob = B.static("body", [cylinder(0, 0, 0.06, 0.29, 0.56)], self.M["can"], smooth=False)
        md = ob.modifiers.new("bevel", "BEVEL")
        md.width, md.segments, md.limit_method, md.angle_limit = 0.03, 3, "ANGLE", math.radians(40)
        ob.data.shade_smooth()
        ob.modifiers.new("wn", "WEIGHTED_NORMAL")
        a = np.linspace(math.radians(150), math.radians(210), 12)
        seg = np.column_stack([0.275 * np.cos(a), 0.275 * np.sin(a)])
        flat("stripe", [prism(seg, 0.62, 0.003)], self.M["plastic"])
        text("47", 0.06, 0, 0.624, 0.17, self.M["plastic"])

    def _header(self, n):
        M = self.M
        for i in range(n):
            x = (i - (n - 1) / 2) * 0.254
            P.rbox((0.25, 0.25, 0.25), (x, 0, 0.125), M["plastic"], 0.035)
            P.rbox((0.064, 0.064, 0.6), (x, 0, 0.55), M["pad"], 0.012)

    def _header6(self, _):
        self._header(6)

    def _header10(self, _):
        self._header(10)

    def _jst4(self, _):
        M = self.M
        P.rbox((1.0, 0.08, 0.6), (0, 0.18, 0.3), M["cream"], 0.02)
        P.rbox((1.0, 0.5, 0.08), (0, -0.06, 0.04), M["cream"], 0.02)
        for s in (-1, 1):
            P.rbox((0.08, 0.5, 0.6), (s * 0.46, -0.06, 0.3), M["cream"], 0.02)
        P.rbox((1.0, 0.06, 0.32), (0, -0.29, 0.16), M["cream"], 0.02)
        for i in range(4):
            P.rbox((0.06, 0.06, 0.46), ((i - 1.5) * 0.2, -0.06, 0.26), M["pad"], 0.01)
            P.rbox((0.06, 0.14, 0.03), ((i - 1.5) * 0.2, 0.28, 0.02), M["tin"], 0.006)

    def _usb(self, _):
        M = self.M
        P.rbox((0.9, 0.74, 0.32), (0, 0, 0.18), M["can"], 0.12)
        P.rbox((0.74, 0.02, 0.18), (0, -0.372, 0.18), M["hole"], 0.008)
        P.rbox((0.56, 0.02, 0.05), (0, -0.38, 0.18), M["plastic"], 0.006)
        for i in range(5):
            P.rbox((0.035, 0.12, 0.02), ((i - 2) * 0.08, 0.41, 0.012), M["tin"], 0.004)
        for s in (-1, 1):
            P.rbox((0.09, 0.2, 0.05), (s * 0.46, 0.15, 0.03), M["tin"], 0.01)

    def _terminal(self, _):
        M = self.M
        P.rbox((1.5, 0.76, 0.5), (0, 0, 0.25), M["cream"], 0.03)
        P.rbox((1.5, 0.46, 0.34), (0, 0.05, 0.62), M["cream"], 0.04)
        for i in range(3):
            x = (i - 1) * 0.5
            flat("screw", [cylinder(x, 0.05, 0.78, 0.15, 0.025, 28)], M["tin"])
            P.rbox((0.25, 0.035, 0.02), (x, 0.05, 0.803), M["hole"], 0.0, rot=(0, 0, 0.5 + i))
            P.rbox((0.3, 0.02, 0.28), (x, -0.375, 0.24), M["hole"], 0.0)

    def _button(self, _):
        M = self.M
        P.rbox((0.6, 0.6, 0.2), (0, 0, 0.11), M["plastic"], 0.02)
        P.rbox((0.56, 0.56, 0.03), (0, 0, 0.215), M["can"], 0.01)
        flat("cap", [cylinder(0, 0, 0.22, 0.17, 0.13, 32)], M["plastic"])
        for sx in (-1, 1):
            for sy in (-1, 1):
                P.rbox((0.12, 0.08, 0.02), (sx * 0.34, sy * 0.22, 0.012), M["tin"], 0.004)


# ---------------------------------------------------------------- layout
class Layout:
    """Parts and tracks on the top face (height z) of the rectangle x0..x1, y0..y1."""

    G = 0.05  # routing grid

    def __init__(self, parts, x0, x1, y0, y1, z, seed=1):
        self.parts, self.M, self.z = parts, parts.M, z
        self.x0, self.y0, self.x1, self.y1 = x0, y0, x1, y1
        self.nx, self.ny = round((x1 - x0) / self.G) + 1, round((y1 - y0) / self.G) + 1
        self.busy = np.zeros((self.nx, self.ny), bool)  # copper or a part is here
        self.busy[:3], self.busy[-3:], self.busy[:, :3], self.busy[:, -3:] = True, True, True, True
        self.taken = []  # rectangles used by parts
        self.pads, self.free = [], []
        self.tracks, self.vias, self.print = {}, [], []
        self.rng, self.count = random.Random(seed), {}

    # -- helpers
    def cell(self, x, y):
        return min(max(round((x - self.x0) / self.G), 0), self.nx - 1), min(max(round((y - self.y0) / self.G), 0), self.ny - 1)

    def point(self, i, j):
        return self.x0 + i * self.G, self.y0 + j * self.G

    def clear(self, x, y, a, b, gap=0.06, edge=False):
        if edge:  # connectors may stand over the edge
            pass
        elif x - a < self.x0 + 0.1 or x + a > self.x1 - 0.1 or y - b < self.y0 + 0.1 or y + b > self.y1 - 0.1:
            return False
        return all(abs(x - u) >= a + c + gap or abs(y - v) >= b + d + gap for u, v, c, d in self.taken)

    def keep_out(self, x0, x1, y0, y1):
        """No parts, tracks or vias here."""
        self.taken.append(((x0 + x1) / 2, (y0 + y1) / 2, (x1 - x0) / 2, (y1 - y0) / 2))
        (i0, j0), (i1, j1) = self.cell(x0, y0), self.cell(x1, y1)
        self.busy[i0:i1 + 1, j0:j1 + 1] = True

    # -- parts
    PREFIX = {"r": "R", "c": "C", "c_big": "C", "elcap": "C", "led": "D", "diode": "D", "choke": "L", "crystal": "X",
              "usb": "J", "jst4": "J", "header6": "J", "header10": "J", "terminal": "J", "button": "S"}

    def add(self, kind, x, y, rot=0, name=None, label=True, must=True, pads=True, edge=False):
        """Place a part; rot in quarter turns; edge=True for a connector that stands over the edge of the board."""
        pins, (a, b) = Parts.pins(kind)
        if rot % 2:
            a, b = b, a
        if not self.clear(x, y, a, b, edge=edge):
            if must:
                raise ValueError(f"no room for {kind} at {x}, {y}")
            return False
        self.taken.append((x, y, a, b))
        c, s = (1, 0, -1, 0)[rot % 4], (0, 1, 0, -1)[rot % 4]
        world = [(x + c * u - s * v, y + s * u + c * v) for u, v in pins]
        (i0, j0), (i1, j1) = self.cell(x - a, y - b), self.cell(x + a, y + b)
        self.busy[i0:i1 + 1, j0:j1 + 1] = True
        if pads:
            chip = kind in Parts.CHIPS
            self.pads.append((kind, x, y, world))
            if chip:
                self.free += [(p, len(self.pads)) for p in world]
        self.parts.place(kind, x, y, self.z + 0.004, rot * math.pi / 2)
        letter = "U" if kind in Parts.CHIPS else self.PREFIX[kind]
        self.count[letter] = self.count.get(letter, 0) + 1
        if name and kind in Parts.CHIPS:
            L, W, h = Parts.CHIPS[kind][:3]
            text(name, x, y, self.z + 0.027 + h, min(1.5 * L / max(len(name), 3), 0.42 * W), self.M["mark"], (rot % 2) * math.pi / 2)
        if label:
            size = 0.15 if a * b > 0.05 else 0.1
            self.print.append((f"{letter}{self.count[letter]}", x, y + b + (0.05 if a * b > 0.05 else 0.0) + 0.65 * size, size))
        if a * b > 0.05 and not edge:
            g = 0.03
            self.outline(x - a - g, x + a + g, y - b - g, y + b + g)
        return True

    def outline(self, x0, x1, y0, y1):
        self.lines = [*getattr(self, "lines", []), [(x0, y0), (x1, y0), (x1, y1), (x0, y1), (x0, y0)]]

    def rows(self, n, tries=60):
        """Groups of small parts in line, as on a real board."""
        done = 0
        for _ in range(tries * n):
            if done >= n:
                return
            rot, k = self.rng.randrange(2), self.rng.randint(2, 5)
            kinds = self.rng.choices(["r", "c", "c", "r", "c_big", "led", "diode"], [6, 6, 5, 4, 2, 1, 1], k=1) * k
            x, y = self.rng.uniform(self.x0, self.x1), self.rng.uniform(self.y0, self.y1)
            pitch = 0.3 if kinds[0] in ("c_big", "diode") else 0.24
            a, b = Parts.pins(kinds[0])[1]
            run = (k - 1) * pitch / 2
            if rot:  # long axis along y, the row runs along x
                if not self.clear(x, y, b + run, a + 0.03, 0.08):
                    continue
                spots = [(x - run + i * pitch, y) for i in range(k)]
            else:
                if not self.clear(x, y, a + 0.03, b + run, 0.08):
                    continue
                spots = [(x, y - run + i * pitch) for i in range(k)]
            taken = len(self.taken)
            for kind, (u, v) in zip(kinds, spots):
                _, (a, b) = Parts.pins(kind)
                self.taken.append((-99, -99, 0, 0))
                self.place_small(kind, u, v, rot)
            del self.taken[taken:]
            self.taken.append((x, y, (b + run) if rot else (a + 0.03), (a + 0.03) if rot else (b + run)))
            done += 1

    def place_small(self, kind, x, y, rot):
        pins, (a, b) = Parts.pins(kind)
        if rot:
            pins, a, b = [(-v, u) for u, v in pins], b, a
        (i0, j0), (i1, j1) = self.cell(x - a, y - b), self.cell(x + a, y + b)
        self.busy[i0:i1 + 1, j0:j1 + 1] = True
        self.pads.append((kind, x, y, [(x + u, y + v) for u, v in pins]))
        self.parts.place(kind, x, y, self.z + 0.004, rot * math.pi / 2)
        self.count[self.PREFIX[kind]] = self.count.get(self.PREFIX[kind], 0) + 1

    # -- tracks
    STEPS = [(1, 0), (1, 1), (0, 1), (-1, 1), (-1, 0), (-1, -1), (0, -1), (1, -1)]

    def route(self, a, b, w=0.045, reach=4000):
        """Shortest path on the grid with 45 degree corners that touches nothing else, or None."""
        s, g = self.cell(*a), self.cell(*b)
        open_ = {s, g}
        for c in (s, g):  # leave the pad through its own part
            for di in range(-2, 3):
                for dj in range(-2, 3):
                    if abs(di) + abs(dj) <= 2:
                        open_.add((c[0] + di, c[1] + dj))
        h = lambda c: max(abs(c[0] - g[0]), abs(c[1] - g[1])) + 0.41 * min(abs(c[0] - g[0]), abs(c[1] - g[1]))
        heap, best, back, seen = [(h(s), 0.0, s, -1)], {(s, -1): 0.0}, {}, 0
        while heap:
            _, cost, c, d = heapq.heappop(heap)
            seen += 1
            if seen > reach:
                return None
            if c == g:
                path, key = [c], (c, d)
                while key in back:
                    key = back[key]
                    path.append(key[0])
                path.reverse()
                q = [path[0]] + [p for o, p, n in zip(path, path[1:], path[2:])
                                 if (p[0] - o[0], p[1] - o[1]) != (n[0] - p[0], n[1] - p[1])] + [path[-1]]
                for i, j in path:
                    self.busy[max(i - 1, 0):i + 2, max(j - 1, 0):j + 2] = True
                pts = [self.point(*p) for p in q]
                pts[0], pts[-1] = a, b
                self.tracks.setdefault(w, []).append(pts)
                return pts
            for k, (di, dj) in enumerate(self.STEPS):
                turn = 0 if d < 0 else min((k - d) % 8, (d - k) % 8)
                if turn > 1:
                    continue
                n = (c[0] + di, c[1] + dj)
                if not (0 <= n[0] < self.nx and 0 <= n[1] < self.ny) or (self.busy[n] and n not in open_):
                    continue
                new = cost + math.hypot(di, dj) + 0.6 * turn
                if new < best.get((n, k), 1e9):
                    best[(n, k)], back[(n, k)] = new, (c, d)
                    heapq.heappush(heap, (new + h(n), new, n, k))
        return None

    def via(self, x, y):
        self.vias.append((x, y))
        i, j = self.cell(x, y)
        self.busy[max(i - 1, 0):i + 2, max(j - 1, 0):j + 2] = True

    def wire(self, links=40, stubs=1.0):
        """Join the parts: each small part to a chip or a neighbour, and the rest of its pads to vias."""
        ends = [(p, n) for n, (_, _, _, world) in enumerate(self.pads) for p in world]
        used = set()
        rng = self.rng
        order = list(range(len(self.pads)))
        rng.shuffle(order)
        for n in order[:links]:
            _kind, _x, _y, world = self.pads[n]
            p = rng.choice(world)
            near = sorted((q for q in ends if q[1] != n and q[0] not in used), key=lambda q: math.dist(q[0], p))
            near = [q for q in near if 0.3 < math.dist(q[0], p) < 4.0][:14]
            if not near or p in used:
                continue
            q = rng.choice(near)
            if self.route(p, q[0], rng.choice([0.035, 0.035, 0.05])):
                used |= {p, q[0]}
        for p, _ in ends:  # the other pads go down through a via
            if p in used or rng.random() > stubs:
                continue
            for _ in range(5):
                r, a = rng.uniform(0.16, 0.42), rng.randrange(8) * math.pi / 4
                v = (p[0] + r * math.cos(a), p[1] + r * math.sin(a))
                c = self.cell(*v)
                if not (2 < c[0] < self.nx - 3 and 2 < c[1] < self.ny - 3) or self.busy[c[0] - 1:c[0] + 2, c[1] - 1:c[1] + 2].any():
                    continue
                if self.route(p, v, 0.035, 300):
                    self.via(*v)
                    break

    def bus(self, a, b, n, w=0.035):
        """n neighbouring pins of part number a to n of part number b, nearest pins first."""
        pa, pb = self.pads[a][3], self.pads[b][3]
        pairs = sorted(((math.dist(p, q), p, q) for p in pa for q in pb))
        done, ua, ub = 0, set(), set()
        for _, p, q in pairs:
            if done >= n:
                break
            if p in ua or q in ub:
                continue
            if self.route(p, q, w, 9000):
                ua.add(p)
                ub.add(q)
                done += 1

    def draw(self, vias=True):
        z, M = self.z, self.M
        for w, paths in self.tracks.items():
            flat("tracks", ribbons(paths, w, z, 0.007), M["mask_track"])
        if vias:
            flat("via_rings", [disc(x, y, 0.042, z, 0.009, 16) for x, y in self.vias], M["pad"])
            flat("via_holes", [disc(x, y, 0.02, z, 0.0105, 12) for x, y in self.vias], M["hole"])
        flat("print_lines", ribbons(getattr(self, "lines", []), 0.018, z, 0.0085), M["print"])
        for body, x, y, size in self.print:
            if self.y0 + 0.05 < y < self.y1 - 0.08:
                text(body, x, y, z + 0.0095, size, M["print"])


# ---------------------------------------------------------------- bare board
def board(M, x0, x1, y0, y1, z0, z1, holes=(), planes=(), top="mask", mask=0.01):
    """Glass and epoxy from z0 to z1 with solder mask on top. `planes`: heights of copper sheets, seen at the edges."""
    c = ((x0 + x1) / 2, (y0 + y1) / 2)
    P.rbox((x1 - x0, y1 - y0, z1 - z0 - mask), (*c, (z0 + z1 - mask) / 2), M["glass"], 0.0)
    P.rbox((x1 - x0, y1 - y0, mask), (*c, z1 - mask / 2), M[top], 0.0)
    for z in planes:
        P.rbox((x1 - x0 + 0.012, y1 - y0 + 0.012, 0.016), (*c, z), M["copper"], 0.0)
    for x, y in holes:
        flat("hole_ring", [disc(x, y, 0.26, z1, 0.008, 40)], M["pad"])
        flat("hole", [disc(x, y, 0.16, z1, 0.0095, 40)], M["hole"])
