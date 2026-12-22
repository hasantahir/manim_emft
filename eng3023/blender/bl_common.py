"""Shared Blender (bpy) helpers for the ENG3023 3D layers.

A video script subclasses `Video`: `build()` creates the objects once, `update(t)` moves them to time t
(camera included), `state(t)` returns something hashable that is equal for identical frames (those are
copied, not rendered), and `labels(t)` returns world points whose screen positions the Manim overlay needs.
`run(VideoClass)` parses the command line:

    python script.py -- --project labels.json         # screen positions of the labels, every frame
    python script.py -- --render outdir [--frames a b] [--samples n]
    python script.py -- --still t1 t2 ... --render outdir   # test stills at those times

Text is never drawn in Blender: captions, labels and equations come from the LaTeX overlay (overlay.py).

Projector palette: deep, saturated colours, mostly opaque surfaces, thick lines, soft but directional key
light, a little emission so shaded faces keep their hue on a washed-out projector.
"""

import argparse
import json
import math
import os
import shutil
import sys
import time

import bpy  # noqa: I001  (bpy must come before bmesh)
import bmesh
import numpy as np
from bpy_extras.object_utils import world_to_camera_view
from mathutils import Vector

# ---------------------------------------------------------------- palette (style.py, tuned for projection)
E_COLOR = "#C62828"
H_COLOR = "#1565C0"
PURPLE = "#6A1B9A"
PURPLE_DARK = "#4A148C"
COPPER = "#A1673F"  # warmer than style.COPPER so metal reads as copper under light
METAL = "#90A4AE"
DIELECTRIC = "#CFD8DC"
AXIS = "#424242"
INCIDENT = "#424242"
REFLECTED = "#EF8F00"
TOTAL = "#2E7D32"
CHARGE = "#8D6E63"

FRAME_W, FRAME_H = 14.222, 8.0  # Manim frame in scene units


def lin(hexcol, a=1.0):
    h = hexcol.lstrip("#")
    out = []
    for i in (0, 2, 4):
        c = int(h[i:i + 2], 16) / 255
        out.append(c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4)
    return (*out, a)


def smooth(x):
    x = min(max(x, 0.0), 1.0)
    return x * x * x * (x * (6 * x - 15) + 10)


def progress(t, span):
    a, b = span
    return smooth((t - a) / (b - a))


def ramp(t, span):
    """Linear 0..1 over span."""
    a, b = span
    return min(max((t - a) / (b - a), 0.0), 1.0)


# ---------------------------------------------------------------- materials
def solid(name, col, rough=0.45, metallic=0.0, emit=0.18, coat=0.0):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    p = m.node_tree.nodes["Principled BSDF"]
    p.inputs["Base Color"].default_value = lin(col)
    p.inputs["Roughness"].default_value = rough
    p.inputs["Metallic"].default_value = metallic
    p.inputs["Coat Weight"].default_value = coat
    if emit:
        p.inputs["Emission Color"].default_value = lin(col)
        p.inputs["Emission Strength"].default_value = emit
    return m


def glass(name, col, face=0.55, edge=0.92, emit=0.12, rough=0.3):
    """Tinted surface: `face` opacity looking straight at it, `edge` at the silhouette."""
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nodes, links = m.node_tree.nodes, m.node_tree.links
    nodes.clear()
    out = nodes.new("ShaderNodeOutputMaterial")
    p = nodes.new("ShaderNodeBsdfPrincipled")
    p.inputs["Base Color"].default_value = lin(col)
    p.inputs["Roughness"].default_value = rough
    p.inputs["Coat Weight"].default_value = 0.3
    p.inputs["Emission Color"].default_value = lin(col)
    p.inputs["Emission Strength"].default_value = emit
    tr = nodes.new("ShaderNodeBsdfTransparent")
    lw = nodes.new("ShaderNodeLayerWeight")
    lw.inputs["Blend"].default_value = 0.35
    mr = nodes.new("ShaderNodeMapRange")
    mr.inputs["To Min"].default_value = face
    mr.inputs["To Max"].default_value = edge
    mix = nodes.new("ShaderNodeMixShader")
    links.new(lw.outputs["Facing"], mr.inputs["Value"])
    links.new(mr.outputs["Result"], mix.inputs["Fac"])
    links.new(tr.outputs["BSDF"], mix.inputs[1])
    links.new(p.outputs["BSDF"], mix.inputs[2])
    links.new(mix.outputs["Shader"], out.inputs["Surface"])
    return m


def fade_material(m, alpha):
    """Scale a material's opacity (for fade-ins): inserts/updates a mix with transparency."""
    nt = m.node_tree
    out = next(n for n in nt.nodes if n.type == "OUTPUT_MATERIAL")
    mix = nt.nodes.get("fade_mix")
    if mix is None:
        src = out.inputs["Surface"].links[0].from_socket
        tr = nt.nodes.new("ShaderNodeBsdfTransparent")
        mix = nt.nodes.new("ShaderNodeMixShader")
        mix.name = "fade_mix"
        nt.links.new(tr.outputs["BSDF"], mix.inputs[1])
        nt.links.new(src, mix.inputs[2])
        nt.links.new(mix.outputs["Shader"], out.inputs["Surface"])
    mix.inputs["Fac"].default_value = alpha
    m["alpha"] = float(alpha)


# ---------------------------------------------------------------- numpy geometry (V: (n,3), F: list of index tuples)
def _frames(P):
    T = np.gradient(P, axis=0)
    T /= np.linalg.norm(T, axis=1, keepdims=True) + 1e-12
    ref = np.array([0.0, 0.0, 1.0]) if abs(T[0, 2]) < 0.9 else np.array([1.0, 0.0, 0.0])
    N = np.zeros_like(P)
    n = np.cross(T[0], ref)
    n /= np.linalg.norm(n)
    for i in range(len(P)):
        n = n - np.dot(n, T[i]) * T[i]
        n /= np.linalg.norm(n) + 1e-12
        N[i] = n
    B = np.cross(T, N)
    return N, B


def tube(P, r, sides=12, caps=True, closed=False):
    P = np.asarray(P, dtype=float)
    if len(P) < 2:
        return np.zeros((0, 3)), []
    N, B = _frames(P)
    a = np.linspace(0, 2 * np.pi, sides, endpoint=False)
    ring = np.cos(a)[None, :, None] * N[:, None, :] + np.sin(a)[None, :, None] * B[:, None, :]
    rr = np.broadcast_to(np.asarray(r, dtype=float).reshape(-1, 1, 1) if np.ndim(r) else r, (len(P), 1, 1))
    V = (P[:, None, :] + rr * ring).reshape(-1, 3)
    F = []
    n = len(P)
    segs = n if closed else n - 1
    for i in range(segs):
        i2 = (i + 1) % n
        for k in range(sides):
            k2 = (k + 1) % sides
            F.append((i * sides + k, i * sides + k2, i2 * sides + k2, i2 * sides + k))
    if caps and not closed:
        c0, c1 = len(V), len(V) + 1
        V = np.vstack([V, P[0], P[-1]])
        for k in range(sides):
            k2 = (k + 1) % sides
            F.append((c0, k2, k))
            F.append((c1, (n - 1) * sides + k, (n - 1) * sides + k2))
    return V, F


def arrow(a, b, r=0.035, head_r=None, head_len=None, sides=14):
    a, b = np.asarray(a, float), np.asarray(b, float)
    d = b - a
    L = np.linalg.norm(d)
    if L < 1e-4:
        return np.zeros((0, 3)), []
    head_r = head_r or 2.6 * r
    head_len = min(head_len or 7 * r, 0.6 * L)
    u = d / L
    ref = np.array([0.0, 0.0, 1.0]) if abs(u[2]) < 0.9 else np.array([1.0, 0.0, 0.0])
    n1 = np.cross(u, ref)
    n1 /= np.linalg.norm(n1)
    n2 = np.cross(u, n1)
    ang = np.linspace(0, 2 * np.pi, sides, endpoint=False)
    circ = np.cos(ang)[:, None] * n1 + np.sin(ang)[:, None] * n2
    s = L - head_len
    V = np.vstack([a + r * circ, a + s * u + r * circ, a + s * u + head_r * circ, [b], [a], [a + s * u]])
    F = []
    for k in range(sides):
        k2 = (k + 1) % sides
        F.append((k, k2, sides + k2, sides + k))  # shaft
        F.append((2 * sides + k, 2 * sides + k2, 3 * sides))  # cone
        F.append((3 * sides + 1, k2, k))  # base cap
        F.append((3 * sides + 2, sides + k, sides + k2))  # shaft top / cone base
        F.append((3 * sides + 2, 2 * sides + k2, 2 * sides + k))
    return V, F


def sphere(c, r, nu=16, nv=24):
    c = np.asarray(c, float)
    u = np.linspace(0, np.pi, nu)
    v = np.linspace(0, 2 * np.pi, nv, endpoint=False)
    V = np.array([c + r * np.array([np.sin(a) * np.cos(b), np.sin(a) * np.sin(b), np.cos(a)]) for a in u for b in v])
    F = []
    for i in range(nu - 1):
        for k in range(nv):
            k2 = (k + 1) % nv
            F.append((i * nv + k, i * nv + k2, (i + 1) * nv + k2, (i + 1) * nv + k))
    return V, F


def grid_surface(X, closed_v=False):
    """X: (nu, nv, 3) grid of points -> quads."""
    nu, nv, _ = X.shape
    V = X.reshape(-1, 3)
    F = []
    vmax = nv if closed_v else nv - 1
    for i in range(nu - 1):
        for k in range(vmax):
            k2 = (k + 1) % nv
            F.append((i * nv + k, i * nv + k2, (i + 1) * nv + k2, (i + 1) * nv + k))
    return V, F


def concat(parts):
    Vs, Fs, off = [], [], 0
    for V, F in parts:
        if len(V) == 0:
            continue
        Vs.append(np.asarray(V, float))
        Fs.extend(tuple(i + off for i in f) for f in F)
        off += len(V)
    if not Vs:
        return np.zeros((0, 3)), []
    return np.vstack(Vs), Fs


class Dyn:
    """A mesh object whose geometry is replaced every frame."""

    def __init__(self, name, mat, smooth=True):
        self.me = bpy.data.meshes.new(name)
        self.ob = bpy.data.objects.new(name, self.me)
        bpy.context.scene.collection.objects.link(self.ob)
        self.me.materials.append(mat)
        self.smooth = smooth

    def set(self, V, F):
        me = self.me
        me.clear_geometry()
        if len(V) == 0:
            return
        me.from_pydata(np.asarray(V).tolist(), [], [tuple(f) for f in F])
        bm = bmesh.new()
        bm.from_mesh(me)
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        bm.to_mesh(me)
        bm.free()
        if self.smooth:
            me.shade_smooth()
            me.set_sharp_from_angle(angle=math.radians(50))
        me.update()

    def set_parts(self, parts):
        self.set(*concat(parts))


def hide(ob, flag=True):
    """Hide an object (and its children) from the render."""
    ob["hidden"] = bool(flag)
    for c in ob.children:
        hide(c, flag)


def static(name, parts, mat, smooth=True):
    d = Dyn(name, mat, smooth)
    d.set_parts(parts)
    return d.ob


class Sheet:
    """Height surface on a fixed grid of quads: vertices (and optional colours) are replaced each frame
    without rebuilding the mesh, which keeps large animated surfaces fast."""

    def __init__(self, name, mat, nu, nv):
        idx = np.arange(nu * nv).reshape(nu, nv)
        q = np.stack([idx[:-1, :-1], idx[1:, :-1], idx[1:, 1:], idx[:-1, 1:]], -1).reshape(-1, 4)
        self.me = bpy.data.meshes.new(name)
        self.me.vertices.add(nu * nv)
        self.me.loops.add(q.size)
        self.me.polygons.add(len(q))
        self.me.loops.foreach_set("vertex_index", q.ravel().astype(np.int32))
        self.me.polygons.foreach_set("loop_start", np.arange(0, q.size, 4, dtype=np.int32))
        self.me.polygons.foreach_set("use_smooth", np.ones(len(q), dtype=bool))
        self.me.update(calc_edges=True)
        self.me.materials.append(mat)
        self.ob = bpy.data.objects.new(name, self.me)
        bpy.context.scene.collection.objects.link(self.ob)

    def set(self, X, colors=None):
        """X: (nu, nv, 3) points; colors: (nu, nv, 3) linear RGB stored in the vertex attribute `col`."""
        self.me.vertices.foreach_set("co", np.asarray(X, dtype=np.float32).ravel())
        if colors is not None:
            at = self.me.attributes.get("col") or self.me.attributes.new("col", "FLOAT_COLOR", "POINT")
            c = np.ones((*colors.shape[:2], 4), dtype=np.float32)
            c[..., :colors.shape[2]] = colors  # RGB or RGBA
            at.data.foreach_set("color", c.ravel())
        self.me.update()


class TubeSet:
    """Many tubes with the same number of points: fixed mesh, vertices replaced each frame (fast).
    Unused tubes collapse to a point."""

    def __init__(self, name, mat, count, n, sides=8):
        self.count, self.n, self.sides = count, n, sides
        base = np.arange(count)[:, None, None] * n * sides
        i, k = np.meshgrid(np.arange(n - 1), np.arange(sides), indexing="ij")
        k2 = (k + 1) % sides
        q = np.stack([i * sides + k, i * sides + k2, (i + 1) * sides + k2, (i + 1) * sides + k], -1).reshape(1, -1, 4)
        q = (base + q).reshape(-1, 4)
        self.me = bpy.data.meshes.new(name)
        self.me.vertices.add(count * n * sides)
        self.me.loops.add(q.size)
        self.me.polygons.add(len(q))
        self.me.loops.foreach_set("vertex_index", q.ravel().astype(np.int32))
        self.me.polygons.foreach_set("loop_start", np.arange(0, q.size, 4, dtype=np.int32))
        self.me.polygons.foreach_set("use_smooth", np.ones(len(q), dtype=bool))
        self.me.update(calc_edges=True)
        self.me.materials.append(mat)
        self.ob = bpy.data.objects.new(name, self.me)
        bpy.context.scene.collection.objects.link(self.ob)

    def set(self, tubes):
        """tubes: list of (points (n, 3), radius) for planar curves."""
        X = np.zeros((self.count, self.n, self.sides, 3), dtype=np.float32)
        a = np.linspace(0, 2 * np.pi, self.sides, endpoint=False)
        for m, (Q, rad) in enumerate(tubes[:self.count]):
            T = np.gradient(Q, axis=0)
            T /= np.linalg.norm(T, axis=1, keepdims=True) + 1e-12
            b = np.cross(T[0], T[self.n // 3])  # the plane of the curve
            b = b / np.linalg.norm(b) if np.linalg.norm(b) > 1e-6 else np.cross(T[0], (0.3, 0.5, 0.8))
            N = np.cross(T, b)
            X[m] = Q[:, None] + rad * (np.cos(a)[None, :, None] * N[:, None] + np.sin(a)[None, :, None] * b)
        self.me.vertices.foreach_set("co", X.ravel())
        self.me.update()


def unlit(ob):
    """Field graphics are not material objects: no shadows, no bounce light, no reflections."""
    ob.visible_shadow = ob.visible_diffuse = ob.visible_glossy = False
    return ob


def vertex_coloured(name, rough=0.4, emit=0.15, coat=0.0):
    """Material whose colour comes from the vertex attribute `col` (see Sheet)."""
    m = solid(name, "#FFFFFF", rough=rough, emit=emit, coat=coat)
    nt = m.node_tree
    at = nt.nodes.new("ShaderNodeAttribute")
    at.attribute_name = "col"
    p = nt.nodes["Principled BSDF"]
    nt.links.new(at.outputs["Color"], p.inputs["Base Color"])
    nt.links.new(at.outputs["Color"], p.inputs["Emission Color"])
    return m


def field_sheet(name, emit=0.55):
    """Flat glowing sheet whose colour and opacity come from the RGBA vertex attribute `col`."""
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nodes, links = m.node_tree.nodes, m.node_tree.links
    nodes.clear()
    out, at = nodes.new("ShaderNodeOutputMaterial"), nodes.new("ShaderNodeAttribute")
    at.attribute_name = "col"
    tr, em, df = nodes.new("ShaderNodeBsdfTransparent"), nodes.new("ShaderNodeEmission"), nodes.new("ShaderNodeBsdfDiffuse")
    add, mix = nodes.new("ShaderNodeAddShader"), nodes.new("ShaderNodeMixShader")
    em.inputs["Strength"].default_value = emit
    links.new(at.outputs["Color"], em.inputs["Color"])
    links.new(at.outputs["Color"], df.inputs["Color"])
    links.new(em.outputs["Emission"], add.inputs[0])
    links.new(df.outputs["BSDF"], add.inputs[1])
    links.new(at.outputs["Alpha"], mix.inputs["Fac"])
    links.new(tr.outputs["BSDF"], mix.inputs[1])
    links.new(add.outputs["Shader"], mix.inputs[2])
    links.new(mix.outputs["Shader"], out.inputs["Surface"])
    return m


def colour_ramp(v, stops):
    """Linear-RGB colours for the array v from [(value, hex), ...] with increasing values."""
    xs = [a for a, _ in stops]
    cs = np.array([lin(c)[:3] for _, c in stops])
    return np.stack([np.interp(v, xs, cs[:, k]) for k in range(3)], -1)


def keyed(t, keys):
    """Smoothly interpolate [(time, tuple of numbers), ...]."""
    if t <= keys[0][0]:
        return np.array(keys[0][1], float)
    for (t0, a), (t1, b) in zip(keys, keys[1:]):
        if t <= t1:
            return np.array(a, float) + (np.array(b, float) - np.array(a, float)) * smooth((t - t0) / (t1 - t0))
    return np.array(keys[-1][1], float)


# ---------------------------------------------------------------- scene
class Video:
    FPS = 30
    END = 30.0
    FADE_OUT = None  # (start, end): composite fades the 3D layer to white
    FOCAL = 50.0
    DIST = 20.0
    SAMPLES = 32
    WORLD = 0.5  # strength of the soft grey environment light
    KEY = 1700.0
    RIM = 800.0
    DENOISE = False  # Open Image Denoise: lets opaque studio scenes render at 6 to 10 samples
    DENOISE_QUALITY = None  # e.g. ("BALANCED", "FAST"), about 2.5 times faster than the default; use "ACCURATE" with glass

    def __init__(self):
        self.setup()
        self.build()

    # -- to override
    def build(self):
        pass

    def update(self, t, geometry=True):
        pass

    def state(self, t):
        return None  # None: always render

    def labels(self, t):
        return {}

    # -- setup
    def setup(self):
        bpy.ops.wm.read_factory_settings(use_empty=True)
        sc = self.sc = bpy.context.scene
        sc.render.engine = "CYCLES"
        sc.cycles.device = "CPU"
        sc.render.resolution_x, sc.render.resolution_y = 1920, 1080
        sc.render.fps = self.FPS
        sc.frame_start, sc.frame_end = 0, int(round(self.END * self.FPS)) - 1
        sc.view_settings.view_transform = "Standard"
        sc.view_settings.look = "None"
        w = bpy.data.worlds.new("world")
        sc.world = w
        w.use_nodes = True
        nt = w.node_tree
        nt.nodes.clear()
        out = nt.nodes.new("ShaderNodeOutputWorld")
        lp = nt.nodes.new("ShaderNodeLightPath")
        bl = nt.nodes.new("ShaderNodeBackground")
        bl.inputs["Color"].default_value = (0.8, 0.8, 0.82, 1)
        bl.inputs["Strength"].default_value = self.WORLD
        bc = nt.nodes.new("ShaderNodeBackground")
        bc.inputs["Color"].default_value = (1, 1, 1, 1)
        mix = nt.nodes.new("ShaderNodeMixShader")
        nt.links.new(lp.outputs["Is Camera Ray"], mix.inputs["Fac"])
        nt.links.new(bl.outputs["Background"], mix.inputs[1])
        nt.links.new(bc.outputs["Background"], mix.inputs[2])
        nt.links.new(mix.outputs["Shader"], out.inputs["Surface"])

        self.target = bpy.data.objects.new("target", None)
        sc.collection.objects.link(self.target)
        cd = bpy.data.cameras.new("cam")
        cd.lens, cd.sensor_width, cd.sensor_fit = self.FOCAL, 36.0, "HORIZONTAL"
        self.cam = bpy.data.objects.new("cam", cd)
        sc.collection.objects.link(self.cam)
        tc = self.cam.constraints.new("TRACK_TO")
        tc.target, tc.track_axis, tc.up_axis = self.target, "TRACK_NEGATIVE_Z", "UP_Y"
        sc.camera = self.cam
        self.key = self.area("key", (-6.0, -9.0, 9.0), 7.0, self.KEY)
        self.rim = self.area("rim", (7.0, 8.0, 4.0), 6.0, self.RIM)

    def area(self, name, loc, size, energy):
        ld = bpy.data.lights.new(name, "AREA")
        ld.size, ld.energy = size, energy
        ob = bpy.data.objects.new(name, ld)
        self.sc.collection.objects.link(ob)
        ob.location = loc
        tc = ob.constraints.new("TRACK_TO")
        tc.target = self.target
        return ob

    def studio(self, z=0.0, size=400.0, sun=3.0, elevation=52.0, azimuth=-120.0, soft=14.0):
        """White studio floor with soft contact shadows: the lit floor clips to the page white, so only the
        shadows show. Replaces the key and rim area lights with one soft sun."""
        self.key.data.energy = self.rim.data.energy = 0.0
        ld = bpy.data.lights.new("sun", "SUN")
        ld.energy, ld.angle = sun, math.radians(soft)
        ob = bpy.data.objects.new("sun", ld)
        self.sc.collection.objects.link(ob)
        el, az = math.radians(elevation), math.radians(azimuth)
        d = Vector((math.cos(el) * math.cos(az), math.cos(el) * math.sin(az), math.sin(el)))
        ob.rotation_euler = d.to_track_quat("Z", "Y").to_euler()
        self.sun = ob
        m = solid("floor", "#FFFFFF", rough=1.0, emit=0.28)
        m.node_tree.nodes["Principled BSDF"].inputs["Specular IOR Level"].default_value = 0.0
        h = size / 2
        return static("floor", [(np.array([(-h, -h, z), (h, -h, z), (h, h, z), (-h, h, z)], float), [(0, 1, 2, 3)])],
                      m, smooth=False)

    def camera(self, phi_deg, theta_deg, dist=None, target=(0, 0, 0), shift=(0.0, 0.0)):
        """Manim-style orientation: phi from +z, theta azimuth; lens shift moves the picture."""
        dist = dist or self.DIST
        ph, th = math.radians(phi_deg), math.radians(theta_deg)
        tg = np.asarray(target, float)
        self.target.location = tuple(tg)
        self.cam.location = tuple(tg + dist * np.array([math.sin(ph) * math.cos(th), math.sin(ph) * math.sin(th),
                                                        math.cos(ph)]))
        self.cam.data.shift_x, self.cam.data.shift_y = shift
        # keep the key light over the camera's left shoulder
        right = np.array([-math.sin(th), math.cos(th), 0.0])
        back = np.array([math.cos(th), math.sin(th), 0.0])
        self.key.location = tuple(tg + 11 * back - 7 * right + np.array([0, 0, 9.0]))
        self.rim.location = tuple(tg - 9 * back + 6 * right + np.array([0, 0, 4.0]))

    # -- running
    def screen(self, p):
        v = world_to_camera_view(self.sc, self.cam, Vector(tuple(p)))
        return [(v.x - 0.5) * FRAME_W, (v.y - 0.5) * FRAME_H]

    def project(self, path):
        out = {}
        n = int(round(self.END * self.FPS))
        for f in range(n):
            t = f / self.FPS
            self.update(t, geometry=False)
            bpy.context.view_layer.update()
            for k, p in self.labels(t).items():
                out.setdefault(k, []).append(self.screen(p))
        with open(path, "w") as fh:
            json.dump({"fps": self.FPS, "labels": out}, fh)

    def configure(self, samples):
        sc = self.sc
        sc.cycles.samples = samples
        sc.render.resolution_percentage = int(os.environ.get("RES", "100"))
        sc.cycles.use_adaptive_sampling = True
        sc.cycles.adaptive_threshold = float(os.environ.get("ADAPTIVE", "0.04"))
        sc.cycles.use_denoising = self.DENOISE
        if self.DENOISE:
            sc.cycles.denoiser = "OPENIMAGEDENOISE"
            sc.cycles.denoising_input_passes = "RGB_ALBEDO_NORMAL"
            if self.DENOISE_QUALITY:
                sc.cycles.denoising_quality, sc.cycles.denoising_prefilter = self.DENOISE_QUALITY
        sc.cycles.max_bounces = 4
        sc.cycles.diffuse_bounces = 1
        sc.cycles.glossy_bounces = 1
        sc.cycles.transmission_bounces = 2
        sc.cycles.transparent_max_bounces = 24
        sc.render.use_persistent_data = True
        sc.render.image_settings.file_format = "PNG"

    def render_frame(self, t, path):
        clock = time.time()
        self.update(t)
        built = time.time() - clock
        # hide objects whose materials are all faded out: many stacked transparent surfaces otherwise
        # exhaust Cycles' transparent bounces and render as a black speck
        for ob in self.sc.objects:
            mats = [s.material for s in getattr(ob, "material_slots", []) if s.material]
            faded = bool(mats) and all(m.get("alpha", 1.0) <= 0.0 for m in mats)
            ob.hide_render = faded or bool(ob.get("hidden", False))
        bpy.context.view_layer.update()
        self.sc.render.filepath = path
        bpy.ops.render.render(write_still=True)
        print(f"FRAME t={t:.2f} geometry {built:.2f} s, total {time.time() - clock:.2f} s", flush=True)

    def render(self, outdir, frames=None, samples=None):
        self.configure(samples or self.SAMPLES)
        os.makedirs(outdir, exist_ok=True)
        fps = float(os.environ.get("RENDER_FPS", self.FPS))
        n = int(round(self.END * fps))
        a, b = frames if frames else (0, n - 1)
        prev, prev_path = object(), None
        for f in range(a, b + 1):
            t = f / fps
            path = os.path.join(outdir, f"{f:04d}.png")
            st = self.state(t)
            if st is not None and st == prev and prev_path:
                shutil.copyfile(prev_path, path)
                continue
            if os.path.exists(path) and os.environ.get("RESUME"):
                prev, prev_path = st, path
                continue
            self.render_frame(t, path)
            prev, prev_path = st, path

    def stills(self, times, outdir, samples=None):
        self.configure(samples or self.SAMPLES)
        os.makedirs(outdir, exist_ok=True)
        for t in times:
            self.render_frame(t, os.path.join(outdir, f"still_{t:05.2f}.png"))


def run(cls):
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    ap = argparse.ArgumentParser()
    ap.add_argument("--project")
    ap.add_argument("--render")
    ap.add_argument("--frames", type=int, nargs=2)
    ap.add_argument("--samples", type=int)
    ap.add_argument("--still", type=float, nargs="+")
    a = ap.parse_args(argv)
    v = cls()
    if a.project:
        v.project(a.project)
    if a.still:
        v.stills(a.still, a.render or "/tmp/bl/stills", a.samples)
    elif a.render:
        v.render(a.render, a.frames, a.samples)
