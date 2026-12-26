"""Surface textures of the trailer: every material is calculated in the shader (noise, brushing, milling, weave)
or uses a picture drawn by art.py. The only photograph is the Earth (earth.jpg, NASA Blue Marble, free to reuse with credit).

Texture lengths are in scene units of the object itself, so an object that is scaled keeps its texture; `k` is
that scale factor and only corrects the depth of the relief, which Blender measures in world units."""

import os

import art
import bl_common as B
import bpy
import cv2
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))


class Graph:
    """Short notation for shader nodes. Values may be numbers, tuples, colours ("#RRGGBB") or sockets."""

    def __init__(self, name, rough=0.4, metallic=0.0, coat=0.0, spec=None):
        self.m = B.solid(name, "#FFFFFF", rough=rough, metallic=metallic, coat=coat, emit=0)
        self.nt = self.m.node_tree
        self.p = self.nt.nodes["Principled BSDF"]
        if spec is not None:
            self.p.inputs["Specular IOR Level"].default_value = spec
        self.tc = None

    def put(self, sock, v):
        if isinstance(v, bpy.types.NodeSocket):
            self.nt.links.new(v, sock)
        elif isinstance(v, str):
            sock.default_value = B.lin(v)
        else:
            sock.default_value = v

    def node(self, kind, inputs=(), out=0, **props):
        n = self.nt.nodes.new("ShaderNode" + kind)
        for k, v in props.items():
            setattr(n, k, v)
        for k, v in dict(inputs).items():
            self.put(n.inputs[k], v)
        return n.outputs[out]

    def coord(self, which="Object"):
        if self.tc is None:
            self.tc = self.nt.nodes.new("ShaderNodeTexCoord")
        return self.tc.outputs[which]

    def math(self, op, a, b=0.0, c=0.0, clamp=False):
        return self.node("Math", {0: a, 1: b, 2: c}, operation=op, use_clamp=clamp)

    def add(self, a, b):
        return self.math("ADD", a, b)

    def mul(self, a, b):
        return self.math("MULTIPLY", a, b)

    def split(self, v):
        n = self.nt.nodes.new("ShaderNodeSeparateXYZ")
        self.put(n.inputs[0], v)
        return n.outputs

    def join(self, x, y, z):
        return self.node("CombineXYZ", {0: x, 1: y, 2: z})

    def stretch(self, v, s):
        return self.node("VectorMath", {0: v, 1: s}, operation="MULTIPLY")

    def noise(self, v, scale=1.0, detail=3.0, rough=0.55):
        return self.node("TexNoise", {"Vector": v, "Scale": scale, "Detail": detail, "Roughness": rough})

    def ramp(self, v, a, b, lo=0.0, hi=1.0):
        return self.node("MapRange", {0: v, 1: a, 2: b, 3: lo, 4: hi}, interpolation_type="SMOOTHSTEP")

    def lerp(self, f, a, b):
        return self.add(a, self.mul(f, self.math("SUBTRACT", b, a)))

    def mix(self, f, a, b):
        return self.node("Mix", {0: f, 6: a, 7: b}, out=2, data_type="RGBA")

    def scale(self, col, f):
        """Colour times a factor."""
        return self.node("VectorMath", {0: col if isinstance(col, bpy.types.NodeSocket) else B.lin(col)[:3], 3: f}, operation="SCALE")

    def image(self, img, u, v, repeat=False, out=0):
        return self.node("TexImage", {0: self.join(u, v, 0.0)}, out=out, image=img, extension="REPEAT" if repeat else "CLIP")

    def bump(self, h, depth, normal=None):
        d = {"Strength": 1.0, "Distance": depth, "Height": h}
        if normal is not None:
            d["Normal"] = normal
        return self.node("Bump", d)

    def done(self, **inputs):
        for k, v in inputs.items():
            self.put(self.p.inputs[k.replace("_", " ")], v)
        return self.m


def picture(name, a, data=True):
    """numpy picture (grey or BGR, 8 bit, first row at the top) to a Blender image, kept in memory."""
    h, w = a.shape[:2]
    px = np.ones((h, w, 4), np.float32)
    px[..., :3] = (a[..., None] if a.ndim == 2 else a[..., ::-1]).astype(np.float32) / 255
    im = bpy.data.images.new(name, w, h, alpha=False)
    im.colorspace_settings.name = "Non-Color" if data else "sRGB"
    im.pixels.foreach_set(px[::-1].ravel())
    im.update()
    im.pack()
    return im


# ------------------------------------------------------------------------------------------------ metals
def aluminium(name, col="#AEB6BD", rough=0.3, k=1.0, front=False, lines=(0.12, 14, 14), depth=0.0035):
    """Aluminium. `front`: the faces towards -y and +y are brushed along x and all others bead blasted; without it
    the whole part has drawing lines along the direction with the small number in `lines`."""
    g = Graph(name, metallic=1.0)
    P = g.coord()
    brush = g.noise(g.stretch(P, (0.14, 0.14, 20) if front else lines), 2.2, 5, 0.72)
    if front:
        nb = g.split(g.coord("Normal"))
        flat = g.ramp(g.math("ABSOLUTE", nb[1]), 0.8, 0.95)
        grain = g.noise(P, 34, 2, 0.6)
        h = g.lerp(flat, grain, brush)
        amount = g.lerp(flat, 0.55, 1.0)
    else:
        h, amount = brush, 1.0
    wear = g.noise(P, 0.9, 4, 0.6)
    tone = g.add(0.62, g.mul(0.76, h))
    tone = g.mul(tone, g.add(0.86, g.mul(0.28, wear)))
    r = g.add(rough - 0.1, g.add(g.mul(0.14, h), g.mul(0.12, wear)))
    return g.done(Base_Color=g.scale(col, tone), Roughness=r, Normal=g.bump(g.mul(h, amount), depth * k))


def turned(name, col="#C5CBD0", rough=0.22, k=1.0, axis=1, pitch=26.0, depth=0.004):
    """Turned metal: fine rings round the axis of the part (0, 1, 2 for x, y, z)."""
    g = Graph(name, metallic=1.0)
    s = g.split(g.coord())
    a, b = [s[i] for i in range(3) if i != axis]
    r = g.math("SQRT", g.add(g.mul(a, a), g.mul(b, b)))
    h = g.noise(g.join(g.mul(r, pitch), 0, 0), 1.0, 4, 0.7)
    return g.done(Base_Color=g.scale(col, g.add(0.65, g.mul(0.7, h))), Roughness=g.add(rough - 0.06, g.mul(0.16, h)), Normal=g.bump(h, depth * k))


def gold(name="gold", col="#E0B050"):
    """Gold-plated copper with the curved marks of a face mill on top and straight ones on the sides."""
    g = Graph(name, metallic=1.0)
    P = g.coord()
    x, y, z = g.split(P)
    R = 1.35  # cutter radius; one pass every 1.9 units
    v = g.math("SUBTRACT", g.math("MODULO", g.add(y, 95.0), 1.9), 0.95)
    arc = g.add(x, g.math("SQRT", g.math("SUBTRACT", R * R, g.mul(v, v))))
    mill = g.noise(g.join(g.mul(arc, 13.0), g.mul(v, 0.25), g.math("FLOOR", g.math("DIVIDE", g.add(y, 95.0), 1.9))), 1.0, 4, 0.7)
    side = g.noise(g.stretch(P, (0.6, 0.6, 22)), 1.5, 4, 0.7)
    top = g.ramp(g.math("ABSOLUTE", g.split(g.coord("Normal"))[2]), 0.8, 0.95)
    h = g.lerp(top, side, mill)
    return g.done(Base_Color=g.scale(col, g.add(0.68, g.mul(0.64, h))), Roughness=g.add(0.16, g.mul(0.2, h)), Normal=g.bump(h, 0.006))


def copper(name="copperm", col="#D08048", strands=0, r=0.12, pitch=1.3):
    """Copper with drawing lines along its length; strands > 0: a bunch of wires twisted together (needs `tube`)."""
    g = Graph(name, metallic=1.0)
    if strands:
        s, a = tube_coords(g)
        ph = g.add(g.mul(a, strands / 2), g.mul(s, np.pi / pitch * strands / 7))
        h = g.math("ABSOLUTE", g.math("SINE", ph))
        lay = g.math("POWER", h, 0.45)
        return g.done(Base_Color=g.scale(col, g.add(0.12, g.mul(0.95, lay))), Roughness=0.24, Normal=g.bump(lay, 0.28 * r))
    h = g.noise(g.stretch(g.coord(), (1.2, 12, 12)), 2.0, 4, 0.7)
    return g.done(Base_Color=g.scale(col, g.add(0.65, g.mul(0.7, h))), Roughness=g.add(0.18, g.mul(0.18, h)), Normal=g.bump(h, 0.003))


# ------------------------------------------------------------------------------------------------ plastics, rubber, stone
def plastic(name, col="#15181B", rough=0.45, k=1.0, grain=38.0, depth=0.0045, coat=0.0):
    """Moulded plastic with the usual spark-eroded grain."""
    g = Graph(name, coat=coat)
    P = g.coord()
    h = g.noise(P, grain, 2, 0.5)
    h = g.ramp(h, 0.35, 0.68)
    return g.done(Base_Color=g.scale(col, g.add(0.7, g.mul(0.6, h))), Roughness=g.add(rough - 0.06, g.mul(0.16, g.noise(P, 1.4, 3))), Normal=g.bump(h, depth * k))


def tube_coords(g):
    """Distance along the tube and angle round it, from the attribute written by `tube`."""
    s, c, n = g.split(g.node("Attribute", out=1, attribute_name="along"))
    return s, g.math("ARCTAN2", n, c)


def jacket(name="jacket", col="#1A1D20", k=1.0, printed=False, r=0.42, turn=0.0):
    """Cable jacket: matt rubber with extrusion lines, printed or plain (needs `tube`)."""
    g = Graph(name, spec=0.55)
    s, a = tube_coords(g)
    P = g.coord()
    lines = g.noise(g.join(g.mul(s, 0.25), g.mul(g.math("COSINE", a), 5), g.mul(g.math("SINE", a), 5)), 2.4, 3, 0.65)
    grain = g.noise(P, 30, 2, 0.6)
    h = g.add(g.mul(0.6, lines), g.mul(0.4, grain))
    base = g.scale(col, g.add(0.45, g.mul(1.1, h)))
    if printed:
        a_ = g.math("WRAP", g.add(a, turn), np.pi, -np.pi)
        im = picture("print", art.cable_print())
        ink = g.image(im, g.math("FRACT", g.math("DIVIDE", s, 9.0)), g.math("SUBTRACT", 0.5, g.mul(a_, r)))
        worn = g.ramp(g.noise(P, 9, 3, 0.7), 0.3, 0.52, 0.35, 1.0)
        base = g.mix(g.mul(ink, worn), base, "#C9CED2")
    return g.done(Base_Color=base, Roughness=g.add(0.34, g.mul(0.22, h)), Normal=g.bump(h, 0.01 * k))


def tube(name, P, r, mat, sides=48, parent=None):
    """Static tube that also stores the distance along it and the angle round it, for `tube_coords`."""
    P = np.asarray(P, float)
    ob = B.static(name, [B.tube(P, r, sides=sides)], mat)
    s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]
    a = np.linspace(0, 2 * np.pi, sides, endpoint=False)
    A = np.stack([np.repeat(s, sides), np.tile(np.cos(a), len(P)), np.tile(np.sin(a), len(P))], 1)
    A = np.vstack([A, [[s[0], 1, 0], [s[-1], 1, 0]]])  # the two end caps
    at = ob.data.attributes.new("along", "FLOAT_VECTOR", "POINT")
    at.data.foreach_set("vector", A.astype(np.float32).ravel())
    ob.parent = parent
    return ob


def stone(name="floor", col="#101317", rough=0.24, fade=(8, 26), size=1.0, speck=0.5):
    """Dark honed stone floor: fine grain, faint veins and uneven polish. It fades to black with distance from the
    origin, so that no horizon shows."""
    g = Graph(name)
    P = g.coord("Object")
    grain = g.noise(P, 16 / size, 4, 0.75)
    cloud = g.noise(P, 0.45 / size, 5, 0.62)
    vein = g.math("ABSOLUTE", g.math("SUBTRACT", g.node("TexNoise", {"Vector": P, "Scale": 0.32 / size, "Detail": 6.0, "Roughness": 0.6, "Distortion": 0.9}), 0.5))
    vein = g.math("SUBTRACT", 1.0, g.ramp(vein, 0.0, 0.022))
    spot = g.ramp(grain, 0.56, 0.72)
    tone = g.add(g.add(0.35, g.mul(1.1, cloud)), g.mul(spot, speck * 1.6))
    base = g.mix(g.mul(vein, 0.22), g.scale(col, tone), "#4A5159")
    r = g.add(rough - 0.1, g.add(g.mul(0.26, cloud), g.mul(0.08, grain)))
    g.done(Base_Color=base, Roughness=r, Normal=g.bump(grain, 0.0035 * size))
    d = g.node("VectorMath", {0: g.node("NewGeometry")}, out=1, operation="LENGTH")
    black = g.node("Emission", {"Color": (0, 0, 0, 1)})
    out = next(n for n in g.nt.nodes if n.type == "OUTPUT_MATERIAL")
    g.put(out.inputs["Surface"], g.node("MixShader", {0: g.ramp(d, *fade), 1: g.p.outputs[0], 2: black}))
    return g.m


# ------------------------------------------------------------------------------------------------ boards and chips
def board(art_, name="pcbm"):
    """Printed circuit board seen from above, from the artwork of art.Board: glass weave under green solder mask,
    copper that stands out below it, gold-plated pads and white silkscreen."""
    g = Graph(name)
    x, y, _ = g.split(g.coord())
    u, v = g.add(0.5, g.mul(x, 1 / art_.W)), g.add(0.5, g.mul(y, 1 / art_.H))
    rgb = np.stack([art_.silk, art_.pads, np.maximum(art_.copper, art_.pads)], 2)  # BGR
    im = picture("board", rgb)
    cu, pad, silk = g.split(g.image(im, u, v))
    hole = g.image(picture("holes", cv2.resize(art_.holes, None, fx=0.5, fy=0.5, interpolation=cv2.INTER_AREA)), u, v)
    w = 2 * np.pi / 0.115  # woven glass bundles, 1.15 mm apart
    weave = g.mul(g.math("SINE", g.mul(x, w)), g.math("SINE", g.mul(y, w)))
    weave = g.add(0.5, g.mul(0.5, weave))
    soft = g.noise(g.coord(), 1.1, 4, 0.6)
    mask = g.mix(cu, "#0B4A2E", "#1C7A48")
    mask = g.scale(mask, g.add(g.add(0.62, g.mul(0.3, soft)), g.mul(0.3, weave)))
    base = g.mix(silk, g.mix(pad, mask, "#E3B45C"), "#DDE3E4")
    base = g.mix(hole, base, "#020303")
    metal = g.mul(pad, g.math("SUBTRACT", 1.0, hole))
    rough = g.lerp(metal, g.lerp(silk, g.add(0.24, g.mul(0.14, soft)), 0.6), 0.28)
    h = g.add(g.add(g.mul(cu, 0.8), g.mul(silk, 0.5)), g.mul(weave, 0.12))
    return g.done(Base_Color=base, Metallic=metal, Roughness=rough, Normal=g.bump(g.math("SUBTRACT", h, hole), 0.008))


def laminate(name="edge"):
    """Side and lower faces of a board: bare green-yellow glass laminate."""
    g = Graph(name)
    h = g.noise(g.stretch(g.coord(), (3, 3, 60)), 1.5, 3, 0.6)
    return g.done(Base_Color=g.scale("#4E6A3A", g.add(0.5, g.mul(0.9, h))), Roughness=0.6, Normal=g.bump(h, 0.004))


def epoxy(name="chip", lines=None, size=None):
    """Moulded chip package; lines: laser marking on the top face, size: (x, y) of that face."""
    g = Graph(name)
    P = g.coord()
    h = g.noise(P, 42, 2, 0.6)
    base = g.scale("#16181B", g.add(0.6, g.mul(0.8, h)))
    if lines:
        x, y, z = g.split(P)
        mark = g.image(picture(name, art.label(lines, *size, 260, dot=True)), g.add(0.5, g.mul(x, 1 / size[0])), g.add(0.5, g.mul(y, 1 / size[1])))
        top = g.ramp(g.split(g.coord("Normal"))[2], 0.8, 0.95)
        base = g.mix(g.mul(mark, g.mul(top, 0.8)), base, "#A9AFB3")
    return g.done(Base_Color=base, Roughness=g.add(0.38, g.mul(0.16, h)), Normal=g.bump(h, 0.004))


def quantum_chip(size, name="film"):
    """Superconducting film on silicon: bright film, dark polished silicon in the gaps."""
    g = Graph(name, metallic=1.0)
    x, y, _ = g.split(g.coord())
    f = g.image(picture("film", art.quantum_chip()), g.add(0.5, g.mul(x, 1 / size)), g.add(0.5, g.mul(y, 1 / size)))
    tone = g.add(0.85, g.mul(0.3, g.noise(g.coord(), 0.8, 3)))
    base = g.scale(g.mix(f, "#10141B", "#8E99A6"), tone)
    return g.done(Base_Color=base, Roughness=g.lerp(f, 0.08, 0.3), Normal=g.bump(f, 0.004))


def decal(text_lines, w, h, loc, rot, parent=None, col="#3A4046", ppu=300, k=1.0, frame=False, name="decal"):
    """Thin plate that carries only printed text; everything else is transparent."""
    g = Graph(name, rough=0.5)
    x, y, _ = g.split(g.coord())
    a = g.image(picture(name, art.label(text_lines, w, h, ppu, frame)), g.add(0.5, g.mul(x, 1 / w)), g.add(0.5, g.mul(y, 1 / h)))
    g.done(Base_Color=col, Alpha=a)
    V = np.array([(-w / 2, -h / 2, 0), (w / 2, -h / 2, 0), (w / 2, h / 2, 0), (-w / 2, h / 2, 0)], float)
    ob = B.static(name, [(V, [(0, 1, 2, 3)])], g.m, smooth=False)
    ob.location, ob.rotation_euler, ob.parent = loc, rot, parent
    ob.visible_shadow = False
    return ob


# ------------------------------------------------------------------------------------------------ field maps on real surfaces
def field_on_metal(name, col, base, metal=True, **kw):
    """Metal surface that glows with the calculated colour in the vertex attribute `col`. The texture belongs to
    the metal only: the glow is not textured, so that no pattern can be mistaken for field."""
    g = Graph(name, metallic=1.0 if metal else 0.0, spec=0.5 if metal else 0.12)
    h, tone, rough = base(g)
    at = g.node("Attribute", attribute_name="col")
    dark = g.node("Attribute", out=3, attribute_name="col")  # alpha: how much of the metal still shows
    return g.done(Base_Color=g.scale(g.scale(col, tone), dark), Roughness=rough, Normal=g.bump(h, kw.get("depth", 0.004)), Emission_Color=at, Emission_Strength=kw.get("glow", 1.0))


def rolled_copper(g):
    """Rolled foil: fine lines along x."""
    h = g.noise(g.stretch(g.coord(), (0.5, 16, 16)), 2.0, 5, 0.72)
    soft = g.noise(g.coord(), 0.5, 4, 0.6)
    return h, g.mul(g.add(0.5, g.mul(1.0, h)), g.add(0.7, g.mul(0.6, soft))), g.add(0.24, g.mul(0.22, h))


def grains(g):
    """Polished and etched section of rolled aluminium: grains drawn 50 um thick and 140 um long along the
    rolling direction y (1 unit = 15.5 um); illustrative, not measured."""
    P = g.stretch(g.coord(), (1 / 3.2, 1 / 9.0, 1.0))
    warp = g.node("TexNoise", {"Vector": g.coord(), "Scale": 0.3, "Detail": 1.0}, out=1)
    P = g.node("VectorMath", {0: P, 1: g.scale(warp, 0.3)}, operation="ADD")
    cell = g.split(g.node("TexVoronoi", {"Vector": P, "Scale": 1.0}, out=1))[0]
    edge = g.node("TexVoronoi", {"Vector": P, "Scale": 1.0}, feature="DISTANCE_TO_EDGE")
    line = g.ramp(edge, 0.004, 0.018)
    fine = g.noise(g.coord(), 3.0, 4, 0.7)
    tone = g.mul(g.add(0.45, g.add(g.mul(0.75, cell), g.mul(0.3, fine))), g.add(0.72, g.mul(0.28, line)))
    return g.add(g.mul(0.5, line), g.mul(0.15, fine)), tone, 0.5


def section(name, col):
    """Etched aluminium section, unlit, with the calculated field colour of `col` on top (alpha: metal that shows)."""
    g = Graph(name)
    _, tone, _ = grains(g)
    at, a = (g.node("Attribute", out=i, attribute_name="col") for i in (0, 3))
    c = g.node("VectorMath", {0: g.scale(g.scale(col, tone), a), 1: at}, operation="ADD")
    out = next(n for n in g.nt.nodes if n.type == "OUTPUT_MATERIAL")
    g.put(out.inputs["Surface"], g.node("Emission", {"Color": c, "Strength": 1.0}))
    return g.m


TILE = 0.6  # units per metre in the Wi-Fi shot


def tiles(g):
    """Stone floor tiles, exactly 1 m wide, so that the floor shows the scale."""
    P = g.coord()
    x, y, _ = g.split(P)
    grain, cloud = g.noise(P, 12, 4, 0.75), g.noise(P, 0.9, 5, 0.65)
    cell = [g.math("FLOOR", g.math("DIVIDE", q, TILE)) for q in (x, y)]
    own = g.node("TexWhiteNoise", {"Vector": g.join(*cell, 0.0)})
    joint = [g.math("ABSOLUTE", g.math("SUBTRACT", g.math("FRACT", g.math("DIVIDE", q, TILE)), 0.5)) for q in (x, y)]
    joint = g.ramp(g.math("MAXIMUM", *joint), 0.478, 0.49)
    tone = g.mul(g.add(g.add(0.25, g.mul(0.35, own)), g.add(g.mul(0.7, cloud), g.mul(0.8, g.ramp(grain, 0.45, 0.7)))), g.math("SUBTRACT", 1.0, g.mul(0.9, joint)))
    return g.math("SUBTRACT", g.mul(0.3, grain), joint), tone, g.add(0.3, g.mul(0.25, cloud))


def screen(size, name="screen"):
    """Laptop screen in the local y-z plane, facing +x."""
    g = Graph(name)
    _, y, z = g.split(g.coord())
    c = g.node("TexImage", {0: g.join(g.add(0.5, g.mul(y, 1 / size[0])), g.add(0.5, g.mul(z, 1 / size[1])), 0.0)}, image=picture(name, art.screen(), data=False), extension="EXTEND")
    out = next(n for n in g.nt.nodes if n.type == "OUTPUT_MATERIAL")
    g.put(out.inputs["Surface"], g.node("Emission", {"Color": c, "Strength": 0.95}))
    return g.m


# ------------------------------------------------------------------------------------------------ Earth
def earth(R, centre, name="earth"):
    """NASA Blue Marble on the globe. R: rows are the scene axes in Earth coordinates (z through the north pole)."""
    a = cv2.imread(os.path.join(HERE, "earth.jpg"))
    im = picture("earth", a, data=False)
    g = Graph(name)
    q = g.node("VectorMath", {0: g.node("NewGeometry"), 1: tuple(-np.array(centre, float))}, operation="ADD")
    q = g.node("VectorMath", {0: q}, operation="NORMALIZE")
    e = [g.node("VectorMath", {0: q, 1: tuple(R[:, i])}, out=1, operation="DOT_PRODUCT") for i in range(3)]
    u = g.add(0.5, g.math("DIVIDE", g.math("ARCTAN2", e[1], e[0]), 2 * np.pi))
    v = g.add(0.5, g.math("DIVIDE", g.math("ARCSINE", e[2]), np.pi))
    c = g.node("TexImage", {0: g.join(u, v, 0.0)}, image=im, extension="REPEAT", interpolation="Cubic")
    r, gr, b = g.split(c)
    sea = g.ramp(g.math("SUBTRACT", b, g.math("MAXIMUM", r, gr)), 0.0, 0.03)  # blue only over water
    lum = g.add(g.mul(0.35, r), g.mul(0.65, gr))
    fine = g.noise(q, 260, 4, 0.7)
    col = g.scale(c, g.add(0.7, g.mul(0.6, fine)))
    n = g.bump(g.add(lum, g.mul(0.08, fine)), 0.06)
    return g.done(Base_Color=col, Roughness=g.lerp(sea, 0.9, 0.5), Specular_IOR_Level=g.lerp(sea, 0.1, 0.2), Normal=n)


def air(edge, name="air", col="#5AA9FF", strength=0.5):
    """Thin shell round the Earth, brightest at the edge of the disc. edge: 1 - cos of the angle at which the line of
    sight that just touches the ground meets the shell."""
    g = Graph(name)
    f = g.node("LayerWeight", {"Blend": 0.5}, out=1)
    k = g.mul(g.math("POWER", g.ramp(f, 0.3, edge), 4.5), g.math("SUBTRACT", 1.0, g.math("POWER", g.node("MapRange", {0: f, 1: edge, 2: 1.0}), 0.7)))
    out = next(n for n in g.nt.nodes if n.type == "OUTPUT_MATERIAL")
    em = g.node("Emission", {"Color": col, "Strength": g.mul(k, strength)})
    g.put(out.inputs["Surface"], g.node("AddShader", {0: g.node("BsdfTransparent"), 1: em}))
    return g.m
