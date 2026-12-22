"""Video T4-4 (RangeLoss), 3D layer: received signal power around a laptop drawn as a hill,
P(d) = -60 dBm - 20 log10(d / 1 m), with a quarter cut away. The noise floor is a 'sea'. The link works
where the hill stands at least 15 dB above the sea (green). When the sea rises by 20 dB the green region
shrinks from 10 m to 1 m; when it falls by 10 dB the region recovers to 3.2 m.
Overlay: t4_overlays.py::RangeLossOverlay."""

import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bl_common as B  # noqa: E402
import t4_models as P  # noqa: E402
from tl_t4 import FPS, Range as TL, prog  # noqa: E402

U = 0.6  # world units per metre
DB0, ZS = -100.0, 0.075  # bottom of the picture (dBm), world units per dB
D0, D1 = 0.7, 12.5  # flat top inside D0, hill drawn out to D1 (metres)
A0, A1 = 0.0, 1.5 * math.pi  # azimuths that are kept; the quarter in front of +x is cut away
NR, NA, NZ = 150, 220, 14


def power(d):
    return TL.P1 - 20 * np.log10(np.maximum(d, D0))


def z_of(db):
    return (np.asarray(db, float) - DB0) * ZS


def mix(c0, c1, s):
    return c0 + (c1 - c0) * np.asarray(s)[..., None]


class RangeLoss(B.Video):
    FPS, END, FADE_OUT = FPS, TL.END, TL.FADE
    FOCAL, DIST, DENOISE, SAMPLES, WORLD = 50.0, 26.0, True, 8, 0.55

    def build(self):
        self.studio(sun=2.7, azimuth=-105.0)
        M = P.mats()
        m_hill = B.vertex_coloured("hill", rough=0.5, emit=0.10)
        m_sea = B.vertex_coloured("sea", rough=0.3, emit=0.10, coat=0.15)
        self.d = np.concatenate([[0.0], np.geomspace(D0 * 0.6, D1, NR - 1)])
        self.az = np.linspace(A0, A1, NA)
        self.hill = B.Sheet("hill", m_hill, NR + 1, NA)
        self.cuts = [B.Sheet(f"cut{i}", m_hill, NR, NZ) for i in range(2)]
        self.sea = B.Sheet("sea", m_sea, 71, NA)
        self.scut = [B.Sheet(f"scut{i}", m_sea, NR, 3) for i in range(2)]
        rng = np.random.default_rng(4)
        k = rng.uniform(2.2, 6.0, 26)
        a = rng.uniform(0, 2 * np.pi, 26)
        self.wk = np.stack([k * np.cos(a), k * np.sin(a)], 1)
        self.wp, self.ww = rng.uniform(0, 2 * np.pi, 26), rng.uniform(1.2, 3.0, 26) * rng.choice([-1, 1], 26)
        # ---- distance rings on the hill, distance axis and power axis
        m_ring = B.solid("rings", "#607D8B", rough=0.6, emit=0.05)
        rings = []
        for d in (1.0, 5.0, 10.0):
            th = np.linspace(A0, A1, 160)
            rings.append(B.tube(np.stack([d * U * np.cos(th), d * U * np.sin(th), 0 * th + z_of(power(d)) + 0.008], 1), 0.018, sides=8))
        B.static("rings", rings, m_ring)
        m_ax = B.solid("axis", "#616161", rough=0.6, emit=0.05)
        ya = self.ya = -0.45
        xe = self.xe = D1 * U + 0.35
        parts = [B.arrow((0.0, ya, 0.04), (xe + 0.75, ya, 0.04), r=0.03, head_r=0.1, head_len=0.3),
                 B.arrow((xe, 0.0, 0.0), (xe, 0.0, 3.75), r=0.03, head_r=0.1, head_len=0.3)]
        for d in (0, 1, 5, 10):
            parts.append(B.tube([(d * U, ya - 0.13, 0.04), (d * U, ya + 0.13, 0.04)], 0.025, sides=8))
        for p in (-95, -80, -60):
            parts.append(B.tube([(xe - 0.13, 0, float(z_of(p))), (xe + 0.13, 0, float(z_of(p)))], 0.025, sides=8))
        B.static("axes", parts, m_ax)
        # ---- range ring, range bar on the axis, 15 dB arrow, 'connected' arcs
        self.m_green = B.solid("green", B.TOTAL, rough=0.4, emit=0.25)
        self.ring, self.bar = B.Dyn("ring", self.m_green), B.Dyn("bar", self.m_green)
        self.arcs = B.Dyn("arcs", B.solid("arcs", "#1B5E20", rough=0.5, emit=0.1))
        # ---- laptop at the centre and wireless mice around it
        self.lap = P.empty("laptop", loc=(-0.05, 0.05, float(z_of(power(0.0)))))
        self.lap.rotation_euler = (0, 0, math.radians(-75))
        P.laptop(M, self.lap, 0.52)
        self.mice = []
        for d, az in ((1.6, 4.0), (3.0, 236.0), (5.5, 205.0), (7.5, 252.0), (11.3, 226.0), (10.9, 20.0), (4.5, 150.0)):
            e = P.empty("mouse")
            P.mouse(M, e, 0.62)
            self.mice.append((e, d, math.radians(az)))

    def view(self, t):
        return B.keyed(t, [(0.0, (62, -56, 25.5, 0.4, 0.0, 0.8, 0, -0.045)),
                           (6.4, (63, -66, 26.5, 0.5, 0.0, 0.7, 0, -0.045)),
                           (13.0, (63, -72, 26.5, 0.5, 0.0, 0.7, 0, -0.045)),
                           (17.8, (61, -67, 23.0, 1.5, 0.0, 1.0, 0, -0.045)),
                           (20.4, (61, -65, 22.3, 1.6, 0.0, 1.1, 0, -0.045)),
                           (25.0, (61, -70, 24.8, 1.0, 0.0, 0.8, 0, -0.045)),
                           (32.6, (61, -78, 25.5, 0.8, 0.0, 0.8, 0, -0.045))])

    def ripple(self, x, y, t):
        out = np.zeros(np.shape(x))
        for (kx, ky), p, w in zip(self.wk, self.wp, self.ww):
            out += np.sin(kx * x + ky * y + w * t + p)
        return np.clip(out * 0.9 / math.sqrt(13), -1.8, 1.8)  # dB

    def update(self, t, geometry=True):
        ph, th, dist, tx, ty, tz, sx, sy = self.view(t)
        self.camera(ph, th, dist=dist, target=(tx, ty, tz), shift=(sx, sy))
        if not geometry:
            return
        d, az = self.d, self.az
        r = d * U
        zp = z_of(power(d))
        cap = prog(t, TL.CAP)
        rng = TL.reach(t)
        rcap = rng * cap  # green spreads from the laptop when it is introduced
        up = prog(t, TL.SEA)
        noise = TL.noise(t)
        zn = float(z_of(noise)) * up
        grey, green = np.array(B.lin("#C3CFD5")[:3]), np.array(B.lin("#4CAF50")[:3])
        inside = np.clip((rcap - d) / 0.06 + 0.5, 0, 1) * min(1.0, 20 * cap)
        col = mix(grey, green, inside)
        # ---- hill: top surface and outer wall
        X = np.empty((NR + 1, NA, 3))
        X[:NR, :, 0], X[:NR, :, 1] = r[:, None] * np.cos(az), r[:, None] * np.sin(az)
        X[:NR, :, 2] = zp[:, None]
        X[NR] = X[NR - 1]
        X[NR, :, 2] = 0.0
        C = np.empty((NR + 1, NA, 3))
        C[:NR] = col[:, None]
        C[NR] = col[-1]
        self.hill.set(X, C)
        # ---- cut faces of the hill
        s = np.linspace(0, 1, NZ)
        for i, sh in enumerate(self.cuts):
            X = np.zeros((NR, NZ, 3))
            X[..., 0 if i == 0 else 1] = r[:, None] * (1 if i == 0 else -1)
            X[..., 2] = zp[:, None] * s
            sh.set(X, np.repeat((0.92 * col)[:, None], NZ, 1))
        # ---- sea of noise: top, outer wall and cut faces
        amber = np.array(B.lin("#F0980F")[:3])
        deep = np.array(B.lin("#D97A00")[:3])
        ca = mix(amber, deep, np.clip((noise + 95) / 20, 0, 1))
        rs = np.linspace(0, D1 * U + 0.015, 70)
        X = np.empty((71, NA, 3))
        X[:70, :, 0], X[:70, :, 1] = rs[:, None] * np.cos(az), rs[:, None] * np.sin(az)
        X[:70, :, 2] = np.maximum(zn + ZS * up * self.ripple(X[:70, :, 0], X[:70, :, 1], t), 0.0)
        X[70] = X[69]
        X[70, :, 2] = 0.0
        self.sea.set(X, np.broadcast_to(ca, (71, NA, 3)))
        for i, sh in enumerate(self.scut):
            q = r * (1 if i == 0 else -1)
            x_, y_ = (q, 0 * q) if i == 0 else (0 * q, q)
            top = np.maximum(zn + ZS * up * self.ripple(x_, y_, t), 0.0)
            X = np.zeros((NR, 3, 3))
            X[..., 0] = x_[:, None] + (0.012 if i else 0.0)
            X[..., 1] = y_[:, None] - (0.0 if i else 0.012)
            X[..., 2] = top[:, None] * np.linspace(0, 1, 3)
            sh.set(X, np.broadcast_to(ca, (NR, 3, 3)))
        for ob in [self.sea.ob] + [q.ob for q in self.scut]:
            B.hide(ob, up <= 0.0)
        # ---- range ring, range bar and 15 dB arrow
        if cap > 0.02:
            a = np.linspace(0, 2 * np.pi, 140, endpoint=False)
            R, zc = rcap * U, float(z_of(power(rcap)))
            self.ring.set_parts([B.tube(np.stack([R * np.cos(a), R * np.sin(a), 0 * a + zc + 0.02], 1), 0.045, sides=10, closed=True)])
            parts = [B.tube([(0, self.ya, 0.05), (max(R, 0.05), self.ya, 0.05)], 0.075, sides=12)]
            g = prog(t, (TL.CAP[1] - 0.6, TL.CAP[1] + 0.6))
            if g > 0.02:
                za, zb = float(z_of(noise)), float(z_of(noise + TL.NEED))
                zm, h = 0.5 * (za + zb), 0.5 * (zb - za) * g
                for sg in (1, -1):
                    parts.append(B.arrow((R, -0.09, zm), (R, -0.09, zm + sg * h), r=0.05, head_r=0.13, head_len=0.24))
            self.bar.set_parts(parts)
        else:
            self.ring.set_parts([])
            self.bar.set_parts([])
        # ---- mice: resting on the slope, with arcs while the link works
        arcs = []
        thc = math.radians(th)
        side = np.array([-math.sin(thc), math.cos(thc), 0.0])
        for n, (e, dm, az_) in enumerate(self.mice):
            if n == 0:
                dm = TL.walker(t)
            zm = float(z_of(power(dm)))
            slope = math.atan(8.686 / dm * ZS / U)
            y_off = 0.42 if n == 0 else 0.0  # the walking mouse follows the edge of the cut
            x, y = (dm * U, y_off) if n == 0 else (dm * U * math.cos(az_), dm * U * math.sin(az_))
            e.location = (x, y, zm)
            e.rotation_euler = (0, slope, 0.0 if n == 0 else az_)
            on = 1.0 if t < TL.CAP[0] else B.progress(rng * (cap if t < TL.CAP[1] else 1.0) - dm, (-0.05, 0.25))
            if t < TL.CAP[0]:
                on = 1.0 - prog(t, (TL.CAP[0] - 0.6, TL.CAP[0])) if n == 0 else 0.0
            if on > 0.03:
                c = np.array([x, y, zm + 0.42])
                for j in range(3):
                    q = np.linspace(-0.75, 0.75, 14)
                    rr = (0.16 + 0.15 * j) * on
                    arcs.append(B.tube([c + rr * (math.sin(b) * side + math.cos(b) * np.array([0, 0, 1.0])) for b in q], 0.034 * on, sides=8))
        self.arcs.set_parts(arcs)

    def labels(self, t):
        rcap = TL.reach(t) * max(prog(t, TL.CAP), 0.02)
        zn = float(z_of(TL.noise(t)))
        R = rcap * U
        w = TL.walker(t)
        out = {f"m{d}": (d * U, self.ya - 0.45, 0.0) for d in (0, 1, 5, 10)}
        out.update({f"p{abs(p)}": (self.xe + 0.65, 0.0, float(z_of(p))) for p in (-95, -80, -60)})
        out.update({"d": (self.xe + 1.1, self.ya, 0.0), "dbm": (self.xe, 0.0, 4.05),
                    "walk": (w * U, 0.42, float(z_of(power(w))) + 1.15),
                    "need": (R + 0.12, -0.09, zn + 0.5 * TL.NEED * ZS),
                    "noise": (7.4 * U, -0.02, 0.5 * zn),
                    "range": (R, 0.0, float(z_of(power(rcap))) + 0.1)})
        return out


if __name__ == "__main__":
    B.run(RangeLoss)
