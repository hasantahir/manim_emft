"""Video T4-1 (DataSpectrum), 3D layer: bits leave a USB 3.0 plug; their spectrum stands on a frequency floor
with the 2.4 GHz band as a green sheet cutting through it; the data rate then sweeps from 5 Gbit/s down to
480 Mbit/s and up to 10 Gbit/s, leaving the whole surface S(f, rate) behind it.
Same voltage swing and square edges at every rate. Overlay: t4_overlays.py::DataSpectrumOverlay."""

import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bl_common as B  # noqa: E402
import t4_models as P  # noqa: E402
from tl_t4 import FPS, Spectrum as TL, prog  # noqa: E402

ZS = 3.0 / 50.0  # world units per dB
Y0, Y1 = -2.6, 2.6
LOGR = math.log(TL.R_NEW / TL.R_USB2)
RIB = np.array([0.0, -13.0, 1.3])  # ribbon of bits: centre line
NF, NR = 900, 340


def y_of(rate):
    return Y0 + (Y1 - Y0) * np.log(np.asarray(rate) / TL.R_USB2) / LOGR


def rate_of(y):
    return TL.R_USB2 * np.exp((np.asarray(y) - Y0) / (Y1 - Y0) * LOGR)


def level(f, rate):
    return np.maximum(10 * np.log10(5.0 / rate * np.sinc(f / rate) ** 2 + 1e-12), TL.DB_MIN)


def z_of(db):
    return (np.asarray(db) - TL.DB_MIN) * ZS


class DataSpectrum(B.Video):
    FPS, END, FADE_OUT = FPS, TL.END, TL.FADE
    FOCAL, DIST, DENOISE, SAMPLES, WORLD = 50.0, 19.0, True, 8, 0.55

    def build(self):
        self.studio(sun=2.7, azimuth=-150.0)
        M = P.mats()
        # ---- plug and ribbon of bits
        root = P.empty("plug", loc=(-5.4, RIB[1], RIB[2]))
        th = np.linspace(0, 1, 40)
        cable = np.stack([-4.6 - 9 * th, 0 * th, -0.9 * th ** 2], 1)
        P.usb_plug(M, root, 1.25, cable)
        rng = np.random.default_rng(4)
        self.bits = rng.integers(0, 2, 400) * 2 - 1
        self.bits[:14] = [1, -1, 1, 1, -1, 1, -1, -1, 1, -1, 1, 1, -1, 1]
        self.m_rib = B.vertex_coloured("ribbon", rough=0.35, emit=0.12, coat=0.3)
        self.rib = B.Sheet("ribbon", self.m_rib, 700, 5)
        # ---- spectrum surface
        self.m_s = B.vertex_coloured("surface", rough=0.42, emit=0.08, coat=0.12)
        self.s = B.Sheet("surface", self.m_s, NF + 2, NR + 2)
        self.f = np.linspace(0.0, TL.F_MAX, NF)
        self.y = np.linspace(Y0, Y1, NR)
        self.m_line = B.solid("line", "#1A1A1A", rough=0.5, emit=0.0)
        self.line = B.Dyn("line", self.m_line)
        # ---- bands
        self.m24 = B.glass("band24", B.TOTAL, face=0.42, edge=0.75, emit=0.3)
        self.m5 = B.glass("band5", B.TOTAL, face=0.20, edge=0.5, emit=0.3)
        self.b24, self.b5 = B.Dyn("b24", self.m24, smooth=False), B.Dyn("b5", self.m5, smooth=False)
        self.ball = B.Dyn("ball", self.m_line)
        # ---- floor scale
        m_ax = B.solid("axis", "#616161", rough=0.6, emit=0.05)
        yf = Y0 - 0.45
        parts = [B.arrow((-5.0, yf, 0.03), (5.9, yf, 0.03), r=0.03, head_r=0.1, head_len=0.3)]
        for v in (0, 2.45, 5, 7.5, 10):
            parts.append(B.tube([(v - 5, yf - 0.14, 0.03), (v - 5, yf + 0.14, 0.03)], 0.025, sides=8))
        yz = float(y_of(5.0))
        parts.append(B.arrow((-5.25, yz, 0.0), (-5.25, yz, 3.35), r=0.03, head_r=0.1, head_len=0.3))
        for db in (-40, -20, 0):
            parts.append(B.tube([(-5.37, yz, float(z_of(db)) + 0.01), (-5.13, yz, float(z_of(db)) + 0.01)], 0.025, sides=8))
        self.scale = [B.static("axes", parts, m_ax)]
        m_gr = B.solid("grid", "#BDBDBD", rough=0.8, emit=0.1)
        self.scale.append(B.static("grid", [B.tube([(v - 5, yf, 0.0), (v - 5, Y1 + 0.3, 0.0)], 0.014, sides=6) for v in (0, 2.45, 5, 7.5, 10)]
                 + [B.tube([(-5, float(y_of(r)), 0.0), (5.25, float(y_of(r)), 0.0)], 0.014, sides=6)
                    for r in (0.48, 5, 10)], m_gr))
        self.m_scale = [m_ax, m_gr]

    def rates(self, t):
        """(lowest rate shown, highest rate shown, rate of the bold profile)."""
        lo = 5.0 * (TL.R_USB2 / 5.0) ** prog(t, TL.DOWN)
        hi = 5.0 * (TL.R_NEW / 5.0) ** prog(t, TL.UP)
        act = lo if t < TL.DOWN[1] + 1.0 else 5.0 * (TL.R_USB2 / 5.0) ** (1 - prog(t, (TL.DOWN[1] + 1.0, TL.UP[0]))) \
            if t < TL.UP[0] else hi
        return lo, hi, act

    def view(self, t):
        # (phi, theta, dist, target x y z, shift x y)
        return B.keyed(t, [(0.0, (74, -58, 16.5, -1.9, RIB[1], 0.9, 0, -0.02)),
                           (4.8, (72, -74, 18.0, -0.3, RIB[1], 0.9, 0, -0.02)),
                           (7.2, (69, -86, 24.6, 0.3, 0.0, 0.8, 0, -0.025)),
                           (17.6, (64, -70, 24.6, 0.3, 0.0, 0.8, 0, -0.025)),
                           (23.4, (57, -62, 24.8, 0.3, -0.3, 0.6, 0, -0.015)),
                           (29.6, (55, -106, 24.8, 0.3, -0.3, 0.6, 0, -0.015)),
                           (36.0, (53, -113, 24.8, 0.3, -0.3, 0.6, 0, -0.015))])

    def ribbon(self, t):
        n, vel, bit, tr = 700, 1.5, 0.78, 0.2
        x0, x1 = -5.3, min(10.5, -5.3 + 0.3 + 5.5 * max(t, 0.0))
        x = np.linspace(x0, x1, n)
        s = t * vel + 40.0 - (x - x0)  # emission time (length units) of each point
        k = np.floor(s / bit).astype(int)
        fr = s / bit - k
        a, b = self.bits[k % 400], self.bits[(k + 1) % 400]
        w = np.clip((fr - (1 - tr)) / tr, 0, 1)
        w = w * w * (3 - 2 * w)
        v = a + (b - a) * w
        grow = np.clip((x - x0) / 0.8, 0, 1)
        z = RIB[2] + 0.62 * v * grow
        X = np.zeros((n, 5, 3))
        for j, (dy, dz) in enumerate(((-0.45, 0.06), (0.45, 0.06), (0.45, -0.06), (-0.45, -0.06), (-0.45, 0.06))):
            X[:, j] = np.stack([x, RIB[1] + dy + 0 * x, z + dz], 1)
        col = B.colour_ramp(np.repeat((v * grow)[:, None], 5, 1), [(-1, "#546E7A"), (1, B.REFLECTED)])
        self.rib.set(X, col)

    def update(self, t, geometry=True):
        ph, th, d, tx, ty, tz, sx, sy = self.view(t)
        self.camera(ph, th, dist=d, target=(tx, ty, tz), shift=(sx, sy))
        if not geometry:
            return
        B.fade_material(self.m_rib, 1.0 - prog(t, (5.6, 6.9)))  # the ribbon gives way to the axes
        for m in self.m_scale:
            B.fade_material(m, prog(t, (5.0, 6.4)))
        if t <= 7.6:
            self.ribbon(t)
        # ---- surface: rows outside the revealed rates collapse onto its edge, columns onto the drawn front
        lo, hi, act = self.rates(t)
        e = 0.13
        ylo, yhi = min(float(y_of(lo)), float(y_of(5.0)) - e), max(float(y_of(hi)), float(y_of(5.0)) + e)
        ylo = max(ylo, Y0)
        y = np.clip(self.y, ylo, yhi)
        fr = TL.F_MAX * prog(t, TL.PROFILE)
        f = np.minimum(self.f, max(fr, 1e-3))
        F, Y = np.meshgrid(f, y, indexing="ij")
        R = np.where(np.abs(Y - y_of(5.0)) <= e + 1e-6, 5.0, rate_of(Y)) if t < TL.DOWN[0] else rate_of(Y)
        db = level(F, R)
        X = np.zeros((NF + 2, NR + 2, 3))
        X[1:-1, 1:-1] = np.stack([F - 5, Y, z_of(db)], -1)
        X[0], X[-1] = X[1], X[-2]
        X[:, 0], X[:, -1] = X[:, 1], X[:, -2]
        for edge in (X[0], X[-1], X[:, 0], X[:, -1]):
            edge[:, 2] = 0.0
        C = np.zeros((NF + 2, NR + 2))
        C[1:-1, 1:-1] = db
        C[0], C[-1], C[:, 0], C[:, -1] = C[1], C[-2], C[:, 1], C[:, -2]
        self.s.set(X, B.colour_ramp(C, [(-40, "#F7C877"), (-22, "#F2A233"), (-4, "#E07B00"), (10, "#963F00")]))
        B.hide(self.s.ob, fr < 0.02)
        # ---- bold profile at the active rate
        if fr > 0.05:
            ya = float(np.clip(y_of(act), ylo, yhi)) if t >= TL.DOWN[0] else ylo
            rr = float(rate_of(ya)) if t >= TL.DOWN[0] else 5.0
            ff = np.linspace(0, fr, 1000)
            zz = z_of(level(ff, rr))
            self.line.set_parts([B.tube(np.stack([ff - 5, 0 * ff + ya, zz + 0.02], 1), 0.034, sides=8)])
        B.hide(self.line.ob, fr <= 0.05)
        # ---- bands
        a, h = prog(t, TL.BAND), 3.35
        self.b24.set_parts([P_box(2.4 - 5, 2.5 - 5, Y0 - 0.45, Y1 + 0.3, h * a)] if a > 0.01 else [])
        a5 = prog(t, TL.BAND5)
        self.b5.set_parts([P_box(5.15 - 5, 5.85 - 5, Y0 - 0.45, Y1 + 0.3, h * a5)] if a5 > 0.01 else [])
        k = prog(t, TL.MARK) * (1 - prog(t, (TL.DOWN[0] - 0.6, TL.DOWN[0])))
        self.ball.set_parts([B.sphere(self.mark, 0.13 * k)] if k > 0.02 else [])

    mark = (2.45 - 5, float(y_of(5.0)) - 0.16, float(z_of(TL.level(2.45, 5.0))))

    def labels(self, t):
        yf = Y0 - 0.45
        out = {f"f{i}": (v - 5, yf - 0.42, 0.0) for i, v in enumerate((0, 2.45, 5, 7.5, 10))}
        yz = float(y_of(5.0))
        out.update({f"d{i}": (-5.62, yz, float(z_of(v))) for i, v in enumerate((-40, -20, 0))})
        out.update({"ghz": (6.35, yf, 0.0), "db": (-5.25, yz, 3.65), "mark": self.mark,
                    "b24": (2.45 - 5, Y1 + 0.3, 3.65), "b5": (5.5 - 5, Y1 + 0.3, 3.65),
                    "r0": (5.9, float(y_of(0.48)), 0.0), "r1": (5.9, float(y_of(5.0)), 0.0),
                    "r2": (5.9, float(y_of(10.0)), 0.0),
                    "v": (-0.4, RIB[1], RIB[2] + 1.5)})
        return out


def P_box(x0, x1, y0, y1, h):
    V = np.array([(a, b, c) for a in (x0, x1) for b in (y0, y1) for c in (0.0, h)], float)
    return V, [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]


if __name__ == "__main__":
    B.run(DataSpectrum)
