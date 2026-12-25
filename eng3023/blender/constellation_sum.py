"""Video T6-2 (ConstellationSum), 3D layer: 4,408 satellites at 550 km around the Earth, drawn to scale (only the
satellites and the telescope are enlarged). Those above the telescope's horizon turn amber and are joined to
it by a line whose cross-section is proportional to the flux density received, 0.73 Jy (550 km / d)^2. The
overlay shows the running total of exactly these satellites. One unit is 500 km.
Overlay: t6_overlays.py::ConstellationSumOverlay."""

import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bl_common as B  # noqa: E402
import t4_models as P  # noqa: E402
import t6_models as Q  # noqa: E402
from tl_t6 import FPS, Sky as TL, prog  # noqa: E402

U = 1 / 500.0
RE, RS = TL.RE * U, (TL.RE + TL.H) * U
# one satellite: a body and a wing, as two flat boxes (8 corners each)
BOX = np.array([(a, b, c) for a in (-1, 1) for b in (-1, 1) for c in (-1, 1)], float)
FACES = np.array([(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)])
SHAPE = np.vstack([BOX * (0.34, 0.26, 0.1) + (-0.5, 0, 0), BOX * (0.75, 0.4, 0.035) + (0.65, 0, 0)])
AMBER, GREY, CELL = (np.array(B.lin(c)[:3]) for c in ("#EF8F00", "#6E7F88", "#37474F"))


class ConstellationSum(B.Video):
    FPS, END, FADE_OUT = FPS, TL.END, TL.FADE
    DENOISE_QUALITY = ("BALANCED", "FAST")
    FOCAL, DIST, DENOISE, SAMPLES, WORLD = 50.0, 24.0, True, 5, 0.6

    def build(self):
        self.studio(z=-80.0, sun=2.7, azimuth=-120.0, elevation=48)
        M = Q.mats()
        # ---- Earth with a graticule
        m_e = B.solid("earth", "#C9D3C4", rough=0.9, emit=0.10)
        B.static("earth", [B.sphere((0, 0, -RE), RE, 96, 160)], m_e)
        m_g = B.solid("graticule", "#94A58C", rough=0.8, emit=0.08)
        a, parts, rr = np.linspace(0, 2 * np.pi, 120), [], RE + 0.004
        ax = np.array([0.0, math.cos(math.radians(53)), math.sin(math.radians(53))])  # the pole, for a site at 53 N
        e1 = np.array([1.0, 0, 0])
        e2 = np.cross(ax, e1)
        for lat in range(-75, 90, 15):
            c, s = math.cos(math.radians(lat)), math.sin(math.radians(lat))
            parts.append(B.tube(rr * (c * (np.cos(a)[:, None] * e1 + np.sin(a)[:, None] * e2) + s * ax) - (0, 0, RE), 0.014, sides=6))
        for lon in range(0, 180, 15):
            e = math.cos(math.radians(lon)) * e1 + math.sin(math.radians(lon)) * e2
            parts.append(B.tube(rr * (np.cos(a)[:, None] * e + np.sin(a)[:, None] * ax) - (0, 0, RE), 0.014, sides=6))
        B.static("graticule", parts, m_g)
        # ---- telescope, enlarged
        self.tel = P.empty("telescope", loc=(0, 0, 0.42))
        Q.dish(M, self.tel, 0.34)
        # ---- satellites
        n = TL.N
        self.me = B.bpy.data.meshes.new("sats")
        q = (np.arange(2 * n)[:, None, None] * 8 + FACES[None]).reshape(-1, 4)
        self.me.vertices.add(16 * n)
        self.me.loops.add(q.size)
        self.me.polygons.add(len(q))
        self.me.loops.foreach_set("vertex_index", q.ravel().astype(np.int32))
        self.me.polygons.foreach_set("loop_start", np.arange(0, q.size, 4, dtype=np.int32))
        self.me.update(calc_edges=True)
        self.me.materials.append(B.vertex_coloured("sats", rough=0.5, emit=0.25))
        self.me.attributes.new("col", "FLOAT_COLOR", "POINT")
        ob = B.bpy.data.objects.new("sats", self.me)
        B.bpy.context.scene.collection.objects.link(ob)
        B.unlit(ob)
        m_ray = B.solid("rays", "#F2A33A", rough=0.6, emit=0.4)
        self.rays = B.TubeSet("rays", m_ray, 260, 4, 6)
        B.unlit(self.rays.ob)
        # ---- edge of the visible part of the orbit shell: the horizon plane z = 0 cuts it in a circle
        self.m_ring = B.solid("ring", B.TOTAL, rough=0.5, emit=0.2)
        self.rh = math.sqrt(RS ** 2 - RE ** 2)
        self.ring = B.Dyn("ring", self.m_ring)
        B.unlit(self.ring.ob)

    def view(self, t):
        return B.keyed(t, [(0.0, (80, -96, 6.4, 0.0, 0.0, 0.75, 0.10, 0.0)), (TL.PULL[0], (78, -90, 6.8, 0.0, 0.0, 0.75, 0.10, 0.0)),
                           (TL.PULL[1], (72, -84, 44.0, 0.0, 0.0, -6.0, 0.11, 0.01)),
                           (TL.CAP[0] - 0.6, (70, -80, 42.0, 0.0, 0.0, -5.6, 0.11, 0.01)),
                           (TL.CAP[1] + 1.4, (73, -70, 22.5, 0.0, 0.0, -1.0, 0.13, 0.0)),
                           (TL.END + 0.5, (70, -44, 22.5, 0.0, 0.0, -1.0, 0.13, 0.0))])

    def update(self, t, geometry=True):
        ph, th, d, tx, ty, tz, sx, sy = self.view(t)
        self.camera(ph, th, dist=d, target=(tx, ty, tz), shift=(sx, sy))
        if not geometry:
            return
        p, up, s = TL.seen(t)
        n = TL.present(t)
        p2 = TL.positions(t + 0.02)
        fwd = p2 - p
        fwd /= np.linalg.norm(fwd, axis=1, keepdims=True)
        zen = p + np.array([0, 0, TL.RE])
        zen /= np.linalg.norm(zen, axis=1, keepdims=True)
        side = np.cross(zen, fwd)
        size = np.where(up, 0.15, 0.10) * (np.arange(TL.N) < n)
        near = np.clip((d - 6.0) / 30.0, 0, 1)
        size = size * (0.75 + 0.9 * near)
        V = p[:, None] * U + size[:, None, None] * (SHAPE[None, :, :1] * fwd[:, None] + SHAPE[None, :, 1:2] * side[:, None]
                                                    + SHAPE[None, :, 2:] * zen[:, None])
        C = np.ones((TL.N, 16, 4), np.float32)
        body = np.where(up[:, None], AMBER, GREY)
        C[:, :8, :3] = body[:, None]
        C[:, 8:, :3] = np.where(up[:, None], 0.75 * AMBER, CELL)[:, None]
        self.me.vertices.foreach_set("co", V.astype(np.float32).ravel())
        self.me.attributes["col"].data.foreach_set("color", C.ravel())
        self.me.update()
        # ---- lines from the satellites in view to the telescope
        q = np.linspace(0, 1, 4)[:, None]
        w = 0.022 * (0.6 + 0.9 * near)
        tel = np.array([0, 0, 0.62])
        self.rays.set([(tel + (p[i] * U - tel) * q, w * math.sqrt(s[i] / TL.ONE)) for i in np.nonzero(up)[0]])
        g = prog(t, TL.CAP)
        if g > 0:
            a = np.linspace(0, 2 * np.pi, 161)
            self.ring.set_parts([B.tube(np.stack([self.rh * np.cos(a), self.rh * np.sin(a), 0 * a], 1), 0.055 * g, sides=10)])
        B.hide(self.ring.ob, g <= 0)

    def labels(self, t):
        p = TL.positions(t)[0] * U
        return {"tel": (0.0, 0.0, -0.12), "sat": tuple(p), "mid": tuple(0.5 * p), "ring": (0.0, -self.rh, 0.0)}


if __name__ == "__main__":
    B.run(ConstellationSum)
