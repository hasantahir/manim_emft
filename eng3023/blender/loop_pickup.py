"""Video T7-3 (LoopPickup), 3D layer: the 100 kHz magnetic field of a wireless charger passes through the loop
between a signal wire and its return; twisting the pair removes almost all of the pickup.

One unit is 2 cm. The charger coil (radius 2.2 cm) is 27 cm from the centre of the loop. Field lines are traced
in the exact field of a circular coil (elliptic integrals); the phone, its ferrite and the desk are assumed not to
change it. The lines alternate with the field: their thickness follows its size and the arrowheads its direction.
The loop is 10 cm long and 1.0 cm wide on average (10 cm^2). Twisted, the wires are 3 mm apart with 8 turns, and
one unpaired half-turn is about 0.1 cm^2. The trace on the digitiser is the induced voltage, a quarter cycle from
the field. Overlay: t7_overlays.py::LoopPickupOverlay."""

import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bl_common as B  # noqa: E402
import t4_models as P  # noqa: E402
import t7_common as C  # noqa: E402
from scipy.special import ellipe, ellipk  # noqa: E402
from tl_t7 import Loop as TL, prog  # noqa: E402

RC, ZC = 1.1, 0.32  # coil radius and height
XC = -9.0
X0, X1 = 2.0, 7.0  # ends of the pair
ZW = 0.62  # height of the pair above the desk
TURNS, SEP = 8, 0.075  # twisted pair: turns, half the wire separation
NL = 70


def coil_field(rho, z):
    """(B_rho, B_z) of a circular coil of radius RC, arbitrary units."""
    rho = max(abs(rho), 1e-6)
    a = RC
    q = (a + rho) ** 2 + z * z
    m = min(4 * a * rho / q, 1 - 1e-9)
    K, E = ellipk(m), ellipe(m)
    d = (a - rho) ** 2 + z * z
    return (z / (rho * math.sqrt(q)) * (-K + (a * a + rho * rho + z * z) / d * E),
            1 / math.sqrt(q) * (K + (a * a - rho * rho - z * z) / d * E))


def half_line(R):
    """Upper half of the field line that crosses the coil plane at distance R > RC: (rho, z) from the inside of
    the coil out to R, resampled to NL points."""
    p, out = np.array([R, 0.0]), [(R, 0.0)]
    for _ in range(4000):
        h = 0.02 + 0.03 * math.hypot(p[0] - RC, p[1]) * 0.5

        def u(q):
            b = np.array(coil_field(*q))
            return -b / np.linalg.norm(b)  # outside the coil the field points down, so go against it: upwards

        k1 = u(p)
        k2 = u(p + 0.5 * h * k1)
        p = p + h * k2
        if p[1] <= 0:
            break
        out.append(tuple(p))
    Q = np.array(out[::-1])
    s = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(Q, axis=0), axis=1))])
    g = np.linspace(0, s[-1], NL)
    return np.stack([np.interp(g, s, Q[:, 0]), np.interp(g, s, Q[:, 1])], 1)


class LoopPickup(C.Studio):
    END, FADE_OUT = TL.END, TL.FADE

    def build(self):
        self.studio(sun=2.7, azimuth=-115.0, elevation=55)
        M = P.mats()
        cop = B.solid("copper", B.COPPER, rough=0.35, metallic=0.5, emit=0.1)
        # ---- charger: puck with its coil, phone drawn as a clear outline
        a = np.linspace(0, 2 * math.pi, 60, endpoint=False)
        B.static("puck", [B.tube([(XC, 0, 0.02), (XC, 0, 0.26)], 1.6, sides=70)], M["pale"])
        B.static("rim", [B.tube(np.stack([XC + 1.6 * np.cos(a), 1.6 * np.sin(a), 0 * a + 0.14], 1), 0.13, sides=12, closed=True)], M["dark"])
        s = np.linspace(0, 2 * math.pi * 7, 500)
        r = RC + 0.28 - 0.56 * s / s[-1]
        B.static("coil", [B.tube(np.stack([XC + r * np.cos(s), r * np.sin(s), 0 * s + 0.29], 1), 0.034, sides=8)], cop)
        lead = np.linspace(0, 1, 30)[:, None]
        B.static("lead", [B.tube(np.array([[XC - 1.6, 0.3, 0.12]]) * (1 - lead) + np.array([[XC - 9, 6.0, 0.12]]) * lead, 0.09)], M["dark"])
        px, py, q = 1.75, 3.7, 0.45
        ph = []
        for cx, cy, a0 in ((px - q, py - q, 0), (-px + q, py - q, 90), (-px + q, -py + q, 180), (px - q, -py + q, 270)):
            for d in np.radians(np.linspace(a0, a0 + 90, 8)):
                ph.append((XC + cx + q * math.cos(d), cy + q * math.sin(d), 0.62))
        B.static("phone_rim", [B.tube(ph, 0.075, sides=10, closed=True)], M["key"])
        self.m_glass = B.glass("phone", "#78909C", face=0.22, edge=0.4, emit=0.1)
        B.static("phone_glass", [(np.array(ph), [tuple(range(len(ph)))])], self.m_glass, smooth=False)
        # ---- detector and digitiser
        det = P.empty("det", loc=(X0 - 1.25, 0, ZW))
        C.pmt_module(M, det, 1.0, B.solid("window", "#E9D9A6", rough=0.2, emit=0.25, coat=0.4))
        P.rbox((1.0, 0.7, 0.24), (X0 - 1.3, 0, 0.12), M["mid"], 0.04)
        P.rbox((2.7, 1.7, 2.05), (X1 + 1.55, 0.1, 1.06), M["mid"], 0.12)
        self.scr = (X1 + 1.55, -0.79, 1.18)
        P.rbox((2.2, 0.06, 1.35), self.scr, M["screen"], 0.03)
        P.rbox((2.36, 0.04, 1.51), (self.scr[0], -0.765, self.scr[2]), M["key"], 0.03)
        for k in range(3):
            B.static("knob", [B.tube([(X1 + 0.85 + 0.35 * k, -0.76, 0.27), (X1 + 0.85 + 0.35 * k, -0.9, 0.27)], 0.09, sides=20)], M["dark"])
        for y in (-0.3, 0.3):
            B.static("jack", [B.tube([(X1 - 0.02, y, ZW), (X1 + 0.25, y, ZW)], 0.12, sides=20)], M["gold"])
        # ---- pair, loop area, screen trace
        self.w1 = B.Dyn("wire1", B.solid("wire1", "#37474F", rough=0.45, emit=0.04, coat=0.3))
        self.w2 = B.Dyn("wire2", B.solid("wire2", "#8D6E63", rough=0.45, emit=0.05, coat=0.3))
        self.m_area = B.glass("area", C.AMBER, face=0.6, edge=0.7, emit=0.2)
        self.area = B.Dyn("area", self.m_area, smooth=False)
        self.trace = B.Dyn("trace", B.solid("trace", "#D97900", rough=0.5, emit=0.35))
        # ---- field lines
        m_h = C.blue()
        prof = {R: half_line(R) for R in (1.7, 2.6, 4.2, 7.0, 11.3, 12.3, 13.3, 14.3, 15.5)}
        self.fl = []
        for R in (1.7, 2.6, 4.2, 7.0):
            for k in range(8):
                self.fl.append((prof[R], 2 * math.pi * (k + 0.5) / 8, 0.055, 0.0))
        for j, R in enumerate((11.3, 12.3, 13.3, 14.3, 15.5)):  # these land in and around the loop
            for y in ((-0.28, 0.28) if j % 2 else (-1.35, 0.0, 1.35)):
                self.fl.append((prof[R], math.asin(y / R), 0.05, ZW))
        self.pts = []
        for Q, phi, w, z0 in self.fl:
            self.pts.append((np.stack([XC + Q[:, 0] * math.cos(phi), Q[:, 0] * math.sin(phi), ZC + Q[:, 1]], 1), w, z0))
        self.lines, self.heads = B.TubeSet("lines", m_h, len(self.pts), NL, 8), B.Dyn("heads", m_h)
        for ob in (self.lines.ob, self.heads.ob):
            B.unlit(ob)

    def wires(self, t):
        g = prog(t, TL.TWIST)
        x = np.linspace(X0, X1, 220)
        u = (x - X0) / (X1 - X0)
        open_ = 0.72 * np.minimum(1, 9 * u * (1 - u)) ** 0.8 * 0.55 + 0.12  # half width: mean 0.25 units = 0.5 cm
        half = open_ * (0.25 / open_.mean())
        end = np.minimum(1, np.minimum(u, 1 - u) / 0.05)
        half = (half * (1 - g) + SEP * g) * end + 0.3 * (1 - end)
        th = 2 * math.pi * TURNS * g * u
        d = np.stack([0 * x, half * np.cos(th), half * np.sin(th)], 1)
        c = np.stack([x, 0 * x, 0 * x + ZW], 1)
        return c + d, c - d

    def update(self, t, geometry=True):
        self.look(t, [(0.0, (62, -106, 26.5, -5.0, 0, 1.3, 0, -0.03)), (TL.TO_LOOP[0], (67, -93, 31.0, -1.2, 0, 1.9, 0, -0.03)),
                      (TL.TO_LOOP[1] + 1.2, (53, -80, 16.4, 4.6, 0, 1.0, 0, 0.015)), (19.6, (49, -88, 16.0, 4.6, 0, 1.0, 0, 0.015)),
                      (25.6, (56, -84, 15.4, 4.6, 0, 1.0, 0, 0.015)), (TL.END, (58, -76, 16.0, 4.6, 0, 1.0, 0, 0.015))])
        if not geometry:
            return
        wt = 2 * math.pi * t / TL.PERIOD
        b = math.cos(wt)
        k = math.sqrt(abs(b))
        tubes, cones = [], []
        near = B.progress(t, TL.TO_LOOP)
        for Q, w, z0 in self.pts:
            w = w * (1 - 0.45 * near)
            tubes.append((Q, w * k))
            if k > 0.2:
                cones += C.heads(Q, 6.0 * w * k, sign=1.0 if b > 0 else -1.0, at=(0.5,) if z0 == 0 else (0.35, 0.7, 0.955 if near > 0.3 else 0.9))
        self.lines.set(tubes)
        self.heads.set_parts(cones)
        P1, P2 = self.wires(t)
        self.w1.set_parts([B.tube(P1, 0.05, sides=12)])
        self.w2.set_parts([B.tube(P2, 0.05, sides=12)])
        g = B.progress(t, TL.AREA_IN) * (1 - B.progress(t, (TL.TWIST[1] - 1.6, TL.TWIST[1])))
        B.hide(self.area.ob, g <= 0.01)
        if g > 0.01:
            self.area.set(*B.grid_surface(np.stack([P1, P2], 1)))
            B.fade_material(self.m_area, g)
        # ---- trace: induced voltage against time, newest at the right
        n = 90
        s = np.linspace(-1, 0, n)
        amp = TL.volts(t) / TL.volts(0) * min(1.0, 0.0 + B.progress(t, (0.0, 1.5)))
        v = amp * np.sin(wt + 2 * math.pi * 2.0 * s)
        x, y, z = self.scr
        self.trace.set_parts([B.tube(np.stack([x + (s + 0.5) * 2.0, 0 * s + y - 0.05, z + 0.52 * v], 1), 0.028, sides=8)])

    def labels(self, t):
        return {"charger": (XC, 0.0, 0.0), "det": (X0 - 1.25, 0.0, 1.35), "dig": (X1 + 1.55, 0.0, 2.35), "loop": (4.5, -0.9, ZW),
                "field": (XC + 5.0, 0.0, 3.9)}


if __name__ == "__main__":
    B.run(LoopPickup)
