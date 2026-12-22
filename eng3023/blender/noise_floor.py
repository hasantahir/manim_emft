"""Video T4-2 (NoiseFloor), 3D layer: a waterfall of the received spectrum. Frequency runs left to right,
time runs away from the viewer (the front face is 'now'), height is power in dBm. The Wi-Fi channel is a
glass block standing in a 'sea' of noise; a USB 3.0 drive lifts the sea by 20 dB; a channel filter (two
purple walls) drains the sea outside the channel and leaves it unchanged inside.
Overlay: t4_overlays.py::NoiseFloorOverlay."""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bl_common as B  # noqa: E402
import bpy  # noqa: E402
import t4_models as P  # noqa: E402
from scipy.ndimage import gaussian_filter  # noqa: E402
from tl_t4 import FPS, Noise as TL, prog  # noqa: E402

DB0, ZS = -105.0, 3.6 / 50.0  # floor of the picture (dBm), world units per dB
XS = 10.0 / (TL.F1 - TL.F0)  # world units per GHz
YF, YB = -2.3, 2.3  # newest (front) and oldest (back) edge
SPEED = 1.15  # world units of history per second
NX, NY = 280, 130


def x_of(f):
    return (f - TL.F0) * XS - 6.0


def z_of(db):
    return (np.asarray(db) - DB0) * ZS


XA, XB = x_of(TL.FC - TL.HALF), x_of(TL.FC + TL.HALF)
XM = 0.5 * (XA + XB)
ZT = float(z_of(TL.SIG))


def slab(x0, x1, y0, y1, z0, z1):
    V = np.array([(a, b, c) for a in (x0, x1) for b in (y0, y1) for c in (z0, z1)], float)
    return V, [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]


class NoiseFloor(B.Video):
    FPS, END, FADE_OUT = FPS, TL.END, TL.FADE
    FOCAL, DIST, DENOISE, SAMPLES, WORLD = 50.0, 21.0, True, 8, 0.55

    def build(self):
        self.studio(sun=2.7, azimuth=-140.0)
        M = P.mats()
        self.m_sea = B.vertex_coloured("sea", rough=0.25, emit=0.08, coat=0.35)
        self.sea = B.Sheet("sea", self.m_sea, NX + 2, NY + 2)
        rng = np.random.default_rng(7)
        ny_long = int(NY / (YB - YF) * (YB - YF + SPEED * (TL.END + 6)))
        n = gaussian_filter(rng.normal(size=(NX, ny_long)), (2.2, 2.0), mode="wrap")
        self.n = 1.7 * n / n.std()  # dB, scatter of an averaged spectrum
        self.xs = np.linspace(-6.0, 4.0, NX)
        # ---- the Wi-Fi channel: glass block with dark edges
        self.m_blk = B.glass("block", "#546E7A", face=0.20, edge=0.42, emit=0.1, rough=0.15)
        self.m_edge = B.solid("edge", "#37474F", rough=0.5, emit=0.03)
        B.static("block", [slab(XA, XB, YF - 0.02, YB, 0.0, ZT)], self.m_blk, smooth=False)
        c = [(x, y, z) for x in (XA, XB) for y in (YF - 0.02, YB) for z in (0.0, ZT)]
        ed = [(0, 1), (2, 3), (4, 5), (6, 7), (1, 5), (3, 7), (1, 3), (5, 7), (0, 4)]
        B.static("edges", [B.tube([c[i], c[j]], 0.03, sides=10) for i, j in ed], self.m_edge)
        # ---- signal-to-noise arrow in front of the block
        self.m_snr = B.solid("snr", B.TOTAL, rough=0.4, emit=0.2)
        self.snr = B.Dyn("snr", self.m_snr)
        # ---- channel filter
        self.m_fil = B.glass("filter", B.PURPLE, face=0.5, edge=0.85, emit=0.25)
        self.m_file = B.solid("filter_edge", B.PURPLE, rough=0.4, emit=0.2)
        self.fil, self.file = B.Dyn("filter", self.m_fil, smooth=False), B.Dyn("filter_edges", self.m_file)
        # ---- axes
        m_ax = B.solid("axis", "#616161", rough=0.6, emit=0.05)
        yf = YF - 0.55
        parts = [B.arrow((-6.0, yf, 0.03), (4.9, yf, 0.03), r=0.03, head_r=0.1, head_len=0.3),
                 B.arrow((-6.3, YF, 0.0), (-6.3, YF, 4.3), r=0.03, head_r=0.1, head_len=0.3),
                 B.arrow((4.45, YF, 0.03), (4.45, YB + 0.6, 0.03), r=0.03, head_r=0.1, head_len=0.3)]
        for f in (2.40, 2.42, 2.437, 2.46):
            parts.append(B.tube([(x_of(f), yf - 0.13, 0.03), (x_of(f), yf + 0.13, 0.03)], 0.025, sides=8))
        for d in (-100, -80, -60):
            parts.append(B.tube([(-6.42, YF, float(z_of(d))), (-6.18, YF, float(z_of(d)))], 0.025, sides=8))
        B.static("axes", parts, m_ax)
        # ---- laptop with a USB 3.0 drive that slides in from the right
        self.led = B.solid("led", B.REFLECTED, rough=0.4, emit=2.5)
        self.lap = P.empty("laptop", loc=(7.7, 1.6, 0.0))
        self.lap.rotation_euler = (0, 0, np.radians(-62))
        P.laptop(M, self.lap, 1.15)
        self.drv = P.empty("drive")
        P.drive(M, self.drv, 0.62, self.led)
        self.m_cab = M["dark"]
        self.cab = B.Dyn("lead", self.m_cab)

    def view(self, t):
        return B.keyed(t, [(0.0, (73, -97, 25.5, 0.9, 0.0, 1.4, 0, -0.02)),
                           (5.4, (69, -84, 25.8, 0.9, 0.0, 1.4, 0, -0.02)),
                           (10.2, (66, -76, 26.2, 0.9, 0.0, 1.4, 0, -0.02)),
                           (17.4, (64, -84, 26.2, 0.9, 0.0, 1.4, 0, -0.02)),
                           (22.6, (69, -104, 26.5, 0.9, 0.0, 1.4, 0, -0.02)),
                           (27.8, (73, -98, 26.0, 0.9, 0.0, 1.4, 0, -0.02)),
                           (34.5, (71, -90, 25.8, 0.9, 0.0, 1.4, 0, -0.02))])

    def update(self, t, geometry=True):
        ph, th, d, tx, ty, tz, sx, sy = self.view(t)
        self.camera(ph, th, dist=d, target=(tx, ty, tz), shift=(sx, sy))
        if not geometry:
            return
        # ---- noise: every row is the spectrum received `age` seconds ago
        dy = (YB - YF) / (NY - 1)
        s = SPEED * t / dy
        k, w = int(np.floor(s)), s - np.floor(s)
        L = self.n.shape[1]
        y = YF + np.arange(NY) * dy
        ix = (L - 1 - np.arange(NY) + k) % L  # newest row at the front
        a = self.n[:, ix] * (1 - w) + self.n[:, (ix + 1) % L] * w
        age = (y - YF) / SPEED
        lev = np.array([TL.floor(t - g) for g in age])
        db = lev[None, :] + a
        drain = np.array([prog(t - g * 0.35, TL.DRAIN) for g in age])
        out = (self.xs < XA - 0.03) | (self.xs > XB + 0.03)
        db = np.where(out[:, None], db + (DB0 + 1.3 + 0.25 * a - db) * drain[None, :], db)
        db = np.maximum(db, DB0 + 0.25)
        X = np.zeros((NX + 2, NY + 2, 3))
        xx, yy = np.meshgrid(self.xs, y, indexing="ij")
        X[1:-1, 1:-1] = np.stack([xx, yy, z_of(db)], -1)
        X[0], X[-1] = X[1], X[-2]
        X[:, 0], X[:, -1] = X[:, 1], X[:, -2]
        for edge in (X[0], X[-1], X[:, 0], X[:, -1]):
            edge[:, 2] = 0.0
        C = np.zeros((NX + 2, NY + 2))
        C[1:-1, 1:-1] = db
        C[0], C[-1], C[:, 0], C[:, -1] = C[1], C[-2], C[:, 1], C[:, -2]
        self.sea.set(X, B.colour_ramp(C, [(-104, "#F9D699"), (-97, "#F2AE4A"), (-92, "#E98C12"), (-78, "#E07B00"), (-70, "#B45900")]))
        # ---- signal-to-noise arrow
        g = prog(t, TL.SNR_IN)
        zn = float(z_of(TL.floor(t)))
        if g > 0.02:
            ya = YF - 0.28
            zm = 0.5 * (zn + ZT)
            h = 0.5 * (ZT - zn) * g
            self.snr.set_parts([B.arrow((XM, ya, zm), (XM, ya, zm + h), r=0.07, head_r=0.19, head_len=0.34),
                                B.arrow((XM, ya, zm), (XM, ya, zm - h), r=0.07, head_r=0.19, head_len=0.34),
                                B.tube([(XM - 0.45, ya, zm + h), (XM + 0.45, ya, zm + h)], 0.03, sides=8),
                                B.tube([(XM - 0.45, ya, zm - h), (XM + 0.45, ya, zm - h)], 0.03, sides=8)])
        else:
            self.snr.set_parts([])
        # ---- filter walls come down on the channel edges
        g = prog(t, TL.FILTER)
        if g > 0.0:
            z0 = 6.5 * (1 - g)
            H, w = ZT + 0.75, 0.05
            y0, y1 = YF - 0.12, YB + 0.12
            self.fil.set_parts([slab(XA - 0.10 - w, XA - 0.10, y0, y1, z0, z0 + H),
                                slab(XB + 0.10, XB + 0.10 + w, y0, y1, z0, z0 + H)])
            e = []
            for x in (XA - 0.125, XB + 0.125):
                e.append(B.tube([(x, y0, z0), (x, y0, z0 + H), (x, y1, z0 + H), (x, y1, z0)], 0.045, sides=10))
            for yy_ in (y0, y1):
                e.append(B.tube([(XA - 0.125, yy_, z0 + H), (XB + 0.125, yy_, z0 + H)], 0.045, sides=10))
            self.file.set_parts(e)
        else:
            self.fil.set_parts([])
            self.file.set_parts([])
        B.hide(self.fil.ob, g <= 0.0)
        B.hide(self.file.ob, g <= 0.0)
        # ---- drive
        g = prog(t, TL.USB_IN)
        p0, p1 = np.array([13.0, -11.0, 0.0]), np.array([7.3, -1.8, 0.0])  # starts outside the picture
        p = p0 + (p1 - p0) * g
        self.drv.location = tuple(p)
        self.drv.rotation_euler = (0, 0, np.radians(200 - 30 * g))
        on = t > TL.RISE_AT[0] - 0.2
        self.led.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = \
            (1.2 + 1.2 * (np.sin(t * 17.0) > -0.2)) if on else 0.0
        port = np.array([7.35, 0.45, 0.12])
        a0 = p + np.array([-0.35, 0.72, 0.1])
        u = np.linspace(0, 1, 30)[:, None]
        q = port + (a0 - port) * (1 - g) * 0.8
        mid = 0.5 * (a0 + q) + np.array([0.55, 0.0, 0.0])
        for ob in [self.cab.ob] + list(self.drv.children_recursive):
            B.hide(ob, g <= 0.0)
        self.cab.set_parts([B.tube((1 - u) ** 2 * a0 + 2 * u * (1 - u) * mid + u ** 2 * q, 0.06, sides=12)])

    def labels(self, t):
        yf = YF - 0.55
        out = {f"f{i}": (x_of(f), yf - 0.42, 0.0) for i, f in enumerate((2.40, 2.42, 2.437, 2.46))}
        out.update({f"d{i}": (-6.85, YF, float(z_of(d))) for i, d in enumerate((-100, -80, -60))})
        out.update({"ghz": (5.35, yf, 0.0), "dbm": (-6.3, YF, 4.6), "time": (4.75, YB + 0.9, 0.0),
                    "wifi": (XM, YB, ZT + 0.35), "snr": (XM, YF - 0.28, 0.5 * (float(z_of(TL.floor(t))) + ZT)),
                    "usb": (7.3, -3.0, 0.0), "filter": (XM, YB, ZT + 1.15)})
        return out


if __name__ == "__main__":
    B.run(NoiseFloor)
