"""Lectures 1 and 6 still: radiated emissions test in a semi-anechoic chamber, to scale (1 unit = 1 m).

The product stands on a table 0.8 m high in the centre of a turntable. A biconical antenna on a mast 3 m
away moves from 1 m to 4 m. The walls (and the ceiling, cut away here) carry pyramidal absorbers; the
floor is metal, so the antenna receives a direct and a reflected wave. Two walls are cut away.

    /tmp/bvenv/bin/python emissions_chamber.py out.png points.tex [samples] [percent]

points.tex receives \\coordinate lines (picture width 1, origin at the lower left) for the labels of
figures/lecture1/chamber.tex.
"""

import sys

import bl_common as bl
import numpy as np
from bpy_extras.object_utils import world_to_camera_view
from mathutils import Vector

OUT, POINTS = sys.argv[1:3]
SAMPLES = int(sys.argv[3]) if len(sys.argv) > 3 else 40
W, H = 1700, 1300
PRODUCT, ANTENNA = np.array([0.0, 0.0, 0.92]), np.array([3.0, 0.0, 2.05])
X0, X1, Y0, Y1, TOP = -1.75, 4.35, -1.5, 1.9, 4.35


def box(a, b):
    (x0, y0, z0), (x1, y1, z1) = a, b
    v = np.array([(x, y, z) for z in (z0, z1) for x, y in ((x0, y0), (x1, y0), (x1, y1), (x0, y1))], float)
    return v, [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]


def pyramids(origin, u, v, n, nu, nv, base, height):
    """nu x nv pyramids on the plane through `origin` spanned by u and v, pointing along n."""
    parts = []
    for i in range(nu):
        for k in range(nv):
            c = origin + u * (i * base) + v * (k * base)
            corners = [c, c + u * base, c + u * base + v * base, c + v * base]
            tip = c + (u + v) * base / 2 + n * height
            parts.append((np.array([*corners, tip]), [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4)]))
    return parts


def disc(c, r, h, n=96):
    th = np.linspace(0, 2 * np.pi, n, endpoint=False)
    rim = [np.stack([c[0] + r * np.cos(th), c[1] + r * np.sin(th), np.full(n, z)], -1) for z in (c[2], c[2] + h)]
    return np.vstack(rim), [tuple(range(n, 2 * n)), *[(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)]]


def dashed(a, b, r=0.016, dash=0.11, gap=0.07):
    a, b = np.asarray(a, float), np.asarray(b, float)
    d = np.linalg.norm(b - a)
    s = np.arange(0, d, dash + gap)
    return [bl.tube(np.array([a + (b - a) * t / d, a + (b - a) * min(t + dash, d) / d]), r, sides=8) for t in s]


def spline(points, n=60):
    """Catmull-Rom curve through the points."""
    p = np.asarray(points, float)
    p = np.vstack([2 * p[0] - p[1], p, 2 * p[-1] - p[-2]])
    out = []
    for i in range(1, len(p) - 2):
        t = np.linspace(0, 1, n, endpoint=False)[:, None]
        a, b, c, d = p[i - 1:i + 3]
        out.append(0.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t**2 + (3 * b - a - 3 * c + d) * t**3))
    return np.vstack([*out, p[-2:-1]])


class Chamber(bl.Video):
    WORLD = 1.05
    DENOISE = True

    def build(self):
        self.sc.render.film_transparent = True
        self.key.data.energy = self.rim.data.energy = 0.0
        ld = bl.bpy.data.lights.new("sun", "SUN")
        ld.energy, ld.angle = 2.1, np.radians(18)
        ob = bl.bpy.data.objects.new("sun", ld)
        self.sc.collection.objects.link(ob)
        ob.rotation_euler = Vector((-0.45, -0.75, 1.1)).to_track_quat("Z", "Y").to_euler()

        foam = bl.solid("foam", "#BFC6CD", rough=0.95, emit=0.05)
        shell = bl.solid("shell", "#D3D8DD", rough=0.6, emit=0.05)
        floor = bl.solid("floor", "#C3C9CF", rough=0.32, metallic=0.35, emit=0.08)
        table = bl.solid("table", "#D9B98A", rough=0.7, emit=0.06)
        turn = bl.solid("turn", "#98A2AC", rough=0.4, metallic=0.3, emit=0.05)
        case = bl.solid("case", "#9AA5B1", rough=0.3, metallic=0.7, emit=0.08)
        dark = bl.solid("dark", "#1E2B3A", rough=0.5, emit=0.03)
        cable = bl.solid("cable", "#22303F", rough=0.5, emit=0.02)
        mast = bl.solid("mast", "#F3EFE4", rough=0.6, emit=0.08)
        rod = bl.solid("rod", "#C79A3B", rough=0.35, metallic=0.6, emit=0.12)
        ink = bl.solid("ink", "#093867", rough=0.5, emit=0.6)
        red = bl.solid("red", bl.E_COLOR, rough=0.4, emit=0.5)
        wave = bl.glass("wave", bl.E_COLOR, face=0.13, edge=0.28, emit=0.5)

        ex, ey, ez = np.eye(3)
        b = 0.24
        nx, ny, nz = round((X1 - X0) / b), round((Y1 - Y0) / b), int(TOP / b)
        bl.static("floor", [box((X0, Y0, -0.08), (X1, Y1, 0.0))], floor, smooth=False)
        bl.static("shell", [box((X0 - 0.1, Y1, -0.08), (X1 + 0.1, Y1 + 0.1, TOP)), box((X0 - 0.1, Y0, -0.08), (X0, Y1, TOP)),
                            box((X1, Y0, -0.08), (X1 + 0.1, Y1, 0.34))], shell, smooth=False)
        bx, by = (X1 - X0) / nx, (Y1 - Y0) / ny
        bl.static("foam1", pyramids(np.array([X0, Y1, 0.02]), ex * bx / b, ez, -ey, nx, nz, b, 0.34), foam, smooth=False)
        bl.static("foam2", pyramids(np.array([X0, Y0, 0.02]), ey * by / b, ez, ex, ny, nz, b, 0.34), foam, smooth=False)

        bl.static("turn", [disc((0, 0, 0.0), 1.05, 0.025)], turn, smooth=False)
        legs = [box((x - 0.03, y - 0.03, 0.025), (x + 0.03, y + 0.03, 0.76)) for x in (-0.52, 0.52) for y in (-0.33, 0.33)]
        bl.static("table", [box((-0.62, -0.42, 0.76), (0.62, 0.42, 0.80)), *legs], table, smooth=False)
        bl.static("case", [box((-0.24, -0.16, 0.80), (0.24, 0.16, 1.02))], case, smooth=False)
        bl.static("slot", [box((-0.10, -0.03, 1.02), (0.10, 0.0, 1.024)), box((0.24, -0.05, 0.86), (0.243, 0.03, 0.92))], dark,
                  smooth=False)
        usb = spline([(0.24, -0.01, 0.89), (0.42, -0.10, 0.84), (0.56, -0.30, 0.83), (0.60, -0.47, 0.72), (0.60, -0.50, 0.40),
                      (0.55, -0.52, 0.06)])
        lead = spline([(-0.24, 0.0, 0.9), (-0.36, -0.06, 0.83), (-0.42, -0.12, 0.83)])
        bl.static("cables", [bl.tube(usb, 0.017, sides=8), bl.tube(lead, 0.014, sides=8)], cable)
        bl.static("motor", [box((-0.56, -0.20, 0.80), (-0.40, -0.06, 0.92))], dark, smooth=False)

        # turntable arrow
        th = np.linspace(np.radians(205), np.radians(318), 60)
        arc = np.stack([0.88 * np.cos(th), 0.88 * np.sin(th), np.full_like(th, 0.05)], -1)
        bl.static("turn_arrow", [bl.tube(arc, 0.018, sides=8), bl.arrow(arc[-1], arc[-1] + 0.2 * (arc[-1] - arc[-4]) /
                  np.linalg.norm(arc[-1] - arc[-4]), r=0.018, head_r=0.06, head_len=0.17)], ink)

        # mast and biconical antenna (vertical polarisation)
        ax, _, az = ANTENNA
        mx = ax + 0.42
        bl.static("mast", [box((mx - 0.045, -0.045, 0.05), (mx + 0.045, 0.045, 4.1)), box((mx - 0.35, -0.3, 0.0), (mx + 0.35, 0.3, 0.06)),
                           box((ax + 0.02, -0.03, az - 0.03), (mx + 0.05, 0.03, az + 0.03))], mast, smooth=False)
        bl.static("clamp", [box((mx - 0.08, -0.08, az - 0.09), (mx + 0.08, 0.08, az + 0.09)), box((ax - 0.05, -0.05, az - 0.06),
                            (ax + 0.07, 0.05, az + 0.06))], dark, smooth=False)
        cage = []
        for s in (1, -1):
            for p in np.arange(6) * np.pi / 3:
                d = np.array([np.cos(p), np.sin(p), 0.0])
                pts = [ANTENNA + s * ez * 0.05, ANTENNA + s * ez * 0.50 + 0.26 * d, ANTENNA + s * ez * 0.68]
                cage += [bl.tube(np.array(pts[:2]), 0.012, sides=8), bl.tube(np.array(pts[1:]), 0.012, sides=8)]
            cage.append(bl.tube(np.array([ANTENNA, ANTENNA + s * ez * 0.69]), 0.014, sides=8))
        bl.static("antenna", cage, rod)
        coax = spline([(mx, -0.09, az), (mx + 0.10, -0.12, az - 0.5), (mx + 0.07, -0.10, 0.9), (mx + 0.12, -0.2, 0.06),
                       (mx + 0.5, -0.45, 0.03), (X1 + 0.02, -0.55, 0.16)])
        bl.static("coax", [bl.tube(coax, 0.02, sides=8)], cable)
        bl.static("height", [bl.arrow((mx + 0.42, 0, 2.5), (mx + 0.42, 0, 4.0), r=0.016, head_r=0.06, head_len=0.16),
                             bl.arrow((mx + 0.42, 0, 2.5), (mx + 0.42, 0, 1.0), r=0.016, head_r=0.06, head_len=0.16)], ink)

        # direct and reflected path; the reflection point follows from the image below the floor
        a = PRODUCT + np.array([0.25, 0, 0.0])
        q = ANTENNA - np.array([0.06, 0, 0])
        g = a + (q - a) * a[2] / (a[2] + q[2])
        g[2] = 0.02
        self.g = g
        u1, u2 = (q - a) / np.linalg.norm(q - a), (q - g) / np.linalg.norm(q - g)
        lo = q - ez * 0.04
        bl.unlit(bl.static("paths", [*dashed(a, q - 0.24 * u1), bl.arrow(q - 0.25 * u1, q, r=0.016, head_r=0.055, head_len=0.16),
                                     *dashed(a, g), *dashed(g, lo - 0.24 * u2), bl.arrow(lo - 0.25 * u2, lo, r=0.016,
                                                                                         head_r=0.055, head_len=0.16)], ink))
        # wavefronts: patches of spheres round the product
        el0 = np.arctan2(u1[2], u1[0])
        for n, r in enumerate((0.75, 1.25, 1.75, 2.25)):
            e, p = np.linspace(el0 - 0.42, el0 + 0.42, 25), np.linspace(-0.42, 0.42, 25)
            E, P = np.meshgrid(e, p, indexing="ij")
            S = PRODUCT + r * np.stack([np.cos(E) * np.cos(P), np.cos(E) * np.sin(P), np.sin(E)], -1)
            bl.unlit(bl.static(f"front{n}", [bl.grid_surface(S)], wave))
            rim = np.vstack([S[0], S[1:, -1], S[-1, ::-1][1:], S[::-1, 0][1:]])
            bl.unlit(bl.static(f"rim{n}", [bl.tube(rim, 0.011, sides=6)], red))
        self.camera(68, -68, dist=17.5, target=(1.27, 0.15, 1.74))
        self.cam.data.lens = 74

    def points(self):
        mx = ANTENNA[0] + 0.42
        return {"product": PRODUCT + [0, 0, 0.12], "table": (-0.62, -0.42, 0.78), "turntable": (-0.55, -0.9, 0.03),
                "antenna": ANTENNA + [0, 0, 0.7], "masttop": (mx + 0.42, 0, 3.9), "mastmid": (mx + 0.42, 0, 3.1),
                "direct": PRODUCT + 0.55 * (ANTENNA - PRODUCT), "ground": self.g, "foam": (0.9, Y1 - 0.2, 3.7),
                "floor": (1.6, -1.2, 0.0), "coax": (X1 + 0.05, -0.55, 0.18), "zero": (0, -1.28, 0.0), "three": (3.0, -1.28, 0.0),
                "zeroc": (0, -1.05, 0.0), "threec": (3.0, -0.3, 0.0), "wave": PRODUCT + 1.25 * np.array([0.72, 0.0, 0.69]),
                "corner": (X0, Y0, TOP)}


v = Chamber()
v.configure(SAMPLES)
v.sc.render.resolution_x, v.sc.render.resolution_y = W, H
v.sc.render.resolution_percentage = int(sys.argv[4]) if len(sys.argv) > 4 else 100
v.sc.render.image_settings.color_mode = "RGBA"
bl.bpy.context.view_layer.update()
with open(POINTS, "w") as fh:
    fh.write("% written by eng3023/blender/emissions_chamber.py\n")
    for name, p in v.points().items():
        s = world_to_camera_view(v.sc, v.cam, Vector(tuple(float(c) for c in p)))
        fh.write(f"\\coordinate ({name}) at ({s.x:.4f},{s.y * H / W:.4f});\n")
v.render_frame(0.0, OUT)
