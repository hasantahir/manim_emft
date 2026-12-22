"""Video T6-4 (DataLoss), 3D layer: one simulated hour of telescope data as a surface over frequency and time, and
its average over time on the back wall (scale enlarged 40 times). Unit of height: the noise of one record.

Satellites raise ridges across all frequencies; the records they spoil are deleted; interference weaker than the
noise of one record cannot be found, and stays in the average. Data: tl_t6.Data (simulated, not measured).
Overlay: t6_overlays.py::DataLossOverlay."""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bl_common as B  # noqa: E402
from tl_t6 import FPS, Data as TL, prog  # noqa: E402

XA, XB, YA, YB = -6.0, 6.0, -5.0, 3.0  # frequency, time (oldest record at the back)
ZN, Z1 = 0.55, 0.10  # height of the mean noise, units per noise unit
ZW, SW = 1.7, 4.0  # base line and scale of the averaged spectrum on the wall
YW = 3.9


def x_of(f):
    return XA + (np.asarray(f) - TL.F0) / (TL.F1 - TL.F0) * (XB - XA)


def squash(v):
    """Compress tall ridges so that they fit: linear below 4, then logarithmic."""
    return np.where(v > 4, 4 + 4 * np.log(np.maximum(v, 4) / 4), v)


class DataLoss(B.Video):
    FPS, END, FADE_OUT = FPS, TL.END, TL.FADE
    DENOISE_QUALITY = ("BALANCED", "FAST")
    FOCAL, DIST, DENOISE, SAMPLES, WORLD = 50.0, 24.0, True, 5, 0.6

    def build(self):
        self.studio(sun=2.7, azimuth=-125.0, elevation=46)
        self.f, self.noise, self.strong, self.keep = TL.arrays()
        self.xs = x_of(self.f)
        self.ff = TL.fine()
        self.xf = x_of(self.ff)
        self.ys = np.linspace(YB, YA, TL.NT)
        self.sheet = B.Sheet("data", B.vertex_coloured("data", rough=0.55, emit=0.12), TL.NF + 2, TL.NT + 2)
        m_wall = B.solid("wall", "#DEDEDB", rough=0.9, emit=0.10)
        V = np.array([(XA - 0.2, YW + 0.12, 0), (XB + 0.2, YW + 0.12, 0), (XB + 0.2, YW + 0.12, 4.9), (XA - 0.2, YW + 0.12, 4.9)], float)
        B.static("wall", [(V, [(0, 1, 2, 3)])], m_wall, smooth=False)
        m_ax = B.solid("axis", "#616161", rough=0.6, emit=0.05)
        parts = [B.arrow((XA - 0.2, YA - 0.5, 0.03), (XB + 0.6, YA - 0.5, 0.03), r=0.03, head_r=0.1, head_len=0.3),
                 B.arrow((XA - 0.6, YB, 0.03), (XA - 0.6, YA - 0.2, 0.03), r=0.03, head_r=0.1, head_len=0.3)]
        for f in (140, 145, 150, 155, 160):
            parts.append(B.tube([(x_of(f), YA - 0.62, 0.03), (x_of(f), YA - 0.38, 0.03)], 0.025, sides=8))
        B.static("axes", parts, m_ax)
        self.m_cur = B.solid("curve", "#263238", rough=0.5, emit=0.05)
        self.cur = B.Dyn("average", self.m_cur)
        self.sig = B.Dyn("signal", B.solid("signal", B.TOTAL, rough=0.5, emit=0.2))
        self.bad = B.Dyn("false", B.solid("false", B.REFLECTED, rough=0.5, emit=0.3))
        for o in (self.cur, self.sig, self.bad):
            B.unlit(o.ob)

    def view(self, t):
        return B.keyed(t, [(0.0, (60, -108, 29.0, 0.1, 0.0, 1.2, 0, -0.05)), (6.8, (64, -96, 28.0, 0.1, 0.0, 1.35, 0, -0.05)),
                           (13.0, (60, -80, 29.5, 0.1, 0.0, 1.4, 0, -0.05)), (18.8, (62, -92, 28.0, 0.1, 0.0, 1.35, 0, -0.05)),
                           (24.0, (70, -92, 27.5, 0.1, 0.2, 1.4, 0, -0.05)), (TL.END + 0.5, (70, -87, 27.0, 0.1, 0.2, 1.4, 0, -0.05))])

    def update(self, t, geometry=True):
        ph, th, d, tx, ty, tz, sx, sy = self.view(t)
        self.camera(ph, th, dist=d, target=(tx, ty, tz), shift=(sx, sy))
        if not geometry:
            return
        fill = np.clip(TL.NT * prog(t, TL.FILL) - np.arange(TL.NT), 0, 1)  # records arrive one after another
        ps = np.clip(prog(t, TL.PASS) * 1.6 - 0.6 * np.arange(TL.NT) / TL.NT, 0, 1)
        gone = np.where(self.keep, 0.0, 1.0) * np.clip(prog(t, TL.CLEAR) * 1.6 - 0.6 * np.arange(TL.NT) / TL.NT, 0, 1)
        v = self.noise + self.strong * ps
        z = (ZN + Z1 * squash(v)) * fill * (1 - gone) + 0.02
        X = np.zeros((TL.NF + 2, TL.NT + 2, 3))
        xx, yy = np.meshgrid(self.xs, self.ys, indexing="ij")
        X[1:-1, 1:-1] = np.stack([xx, yy, z], -1)
        X[0], X[-1] = X[1], X[-2]
        X[:, 0], X[:, -1] = X[:, 1], X[:, -2]
        for e in (X[0], X[-1], X[:, 0], X[:, -1]):
            e[:, 2] = 0.0
        w = np.zeros((TL.NF + 2, TL.NT + 2))
        w[1:-1, 1:-1] = v * fill
        w[0], w[-1], w[:, 0], w[:, -1] = w[1], w[-2], w[:, 1], w[:, -2]
        col = B.colour_ramp(w, [(-2.5, "#78909C"), (0, "#A9B8BF"), (2.0, "#D5DCDF"), (3.5, "#F2C879"), (8, "#EF8F00"), (18, "#B45900")])
        gg = np.zeros(TL.NT + 2)
        gg[1:-1] = gone
        col = col + (np.array(B.lin("#E3E7E9")[:3]) - col) * gg[None, :, None]
        self.sheet.set(X, col)
        # ---- averaged spectrum on the wall
        a = TL.average(t)
        y = np.minimum(ZW + SW * a, 4.6)
        on = prog(t, (0.6, 1.6))
        pts = np.stack([self.xf, 0 * self.xf + YW, y], 1)
        self.cur.set_parts([B.tube(pts, 0.045 * on, sides=8)] if on > 0 else [])
        def piece(f0, k):
            m = np.abs(self.ff - f0) < 0.62
            q = pts[m] - np.array([0, 0.03, 0])
            return [B.tube(q, 0.075 * k, sides=8)]
        s = prog(t, (4.6, 5.8)) * (1 - prog(t, (TL.PASS[0], TL.PASS[0] + 1.0))) + prog(t, (TL.CLEAR[1] - 0.6, TL.CLEAR[1] + 0.6))
        self.sig.set_parts(piece(TL.LINE, s) if s > 0.02 else [])
        b = prog(t, (TL.RESID[0] + 0.5, TL.RESID[1]))
        self.bad.set_parts(piece(TL.RFI, b) if b > 0.02 else [])

    def labels(self, t):
        pk = lambda f0: (float(x_of(f0)), YW, min(ZW + SW * float(np.interp(f0, TL.fine(), TL.average(t))), 4.7) + 0.38)  # noqa: E731
        out = {f"f{f}": (float(x_of(f)), YA - 1.0, 0.0) for f in (140, 145, 150, 155, 160)}
        out.update({"mhz": (XB + 1.15, YA - 0.5, 0.0), "time": (XA - 1.5, 0.5 * (YA + YB), 0.0), "avg": (XA + 1.5, YW, 4.5),
                    "sig": pk(TL.LINE), "rfi": pk(TL.RFI)})
        return out


if __name__ == "__main__":
    B.run(DataLoss)
