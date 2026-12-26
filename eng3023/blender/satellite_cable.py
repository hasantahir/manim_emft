"""Video T6-1 (SatelliteCable), 3D layer: noise current on a 1 m cable between a satellite's body and its solar
array. At 150 MHz the cable is half a wavelength long, and it radiates.

Field: the exact solution for a thin half-wave wire with I = I0 cos(kx) cos(wt). With R1, R2 the distances to
its two ends, the electric field lines are the contours of
    cos(wt - k (R1 + R2) / 2) cos(k (R1 - R2) / 2)
in every plane through the wire, and the magnetic field lines are circles around it. The satellite's own metal
is left out of the field calculation. One unit is 0.5 m, so the wavelength is 4 units.
Overlay: t6_overlays.py::SatelliteCableOverlay."""

import math
import os
import sys

import numpy as np
from contourpy import contour_generator

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bl_common as B  # noqa: E402
import t6_models as Q  # noqa: E402
import t4_models as P  # noqa: E402
from tl_t6 import FPS, Cable as TL, prog  # noqa: E402

LAM, K = 4.0, 2 * math.pi / 4.0
RMAX = 8.6
NP = 90  # points per field line
LEVELS = (-0.68, -0.25, 0.25, 0.68)
PLANES = (90, 270, 0, 180)  # azimuth about the wire: up, down, away from the camera, towards it


class SatelliteCable(B.Video):
    FPS, END, FADE_OUT = FPS, TL.END, TL.FADE
    DENOISE_QUALITY = ("BALANCED", "FAST")
    FOCAL, DIST, DENOISE, SAMPLES, WORLD = 50.0, 24.0, True, 5, 0.62

    def build(self):
        self.studio(z=-60.0, sun=2.5, azimuth=-110.0, elevation=50)
        M = Q.mats()
        self.sat = P.empty("satellite")
        Q.satellite(M, self.sat)
        self.m_cable = B.solid("cable", B.COPPER, rough=0.35, metallic=0.5, emit=0.12)
        B.static("cable", [B.tube([(x, 0, 0.0) for x in np.linspace(-1.02, 1.02, 12)], 0.075, sides=16)], self.m_cable)
        for x in (-1.05, 1.05):
            P.rbox((0.16, 0.42, 0.3), (x, 0, 0.0), M["dark"], 0.03)
        self.cur = B.Dyn("current", M["amber"])
        m_e = B.solid("E", B.E_COLOR, rough=0.45, emit=0.25)
        m_h = B.solid("H", B.H_COLOR, rough=0.45, emit=0.15)
        self.el, self.eh = B.TubeSet("E", m_e, 190, NP, 8), B.Dyn("E_heads", m_e)
        self.hl, self.hh = B.TubeSet("H", m_h, 24, NP, 8), B.Dyn("H_heads", m_h)
        for o in (self.el, self.eh, self.hl, self.hh, self.cur):
            B.unlit(o.ob)
        self.x = np.linspace(-RMAX - 1.5, RMAX + 1.5, 281)
        self.r = np.linspace(0.03, RMAX + 1.5, 141)
        X, R = np.meshgrid(self.x, self.r)
        R1, R2 = np.hypot(X - 1.0, R), np.hypot(X + 1.0, R)
        self.mean, self.shape = 0.5 * (R1 + R2), np.cos(0.5 * K * (R1 - R2))

    def view(self, t):
        return B.keyed(t, [(0.0, (62, -62, 33.0, 2.6, 0.0, 0.0, 0, 0.0)), (5.0, (58, -56, 19.0, 1.4, 0.0, -0.6, 0, 0.0)),
                           (TL.PULL[0], (60, -50, 12.0, 0.0, 0.0, 0.0, 0, 0.0)),
                           (TL.PULL[1], (68, -52, 42.0, 1.6, 0.0, 0.9, 0, -0.03)),
                           (TL.END + 0.5, (70, -28, 42.0, 1.2, 0.0, 0.9, 0, -0.03))])

    def env(self, w):
        """Amplitude of the wave that left the cable when the phase was w (cycles since START)."""
        s = np.clip(w / 0.5, 0, 1)
        return s * s * (3 - 2 * s)

    def update(self, t, geometry=True):
        ph, th, d, tx, ty, tz, sx, sy = self.view(t)
        self.camera(ph, th, dist=d, target=(tx, ty, tz), shift=(sx, sy))
        if not geometry:
            return
        cyc = (t - TL.START) / TL.PERIOD
        wt = 2 * math.pi * cyc
        # ---- noise current: arrows beside the cable, longest in the middle
        on = prog(t, TL.CURRENT)
        i, parts = math.cos(wt) * on, []
        if abs(i) > 0.05:
            for x in (-0.62, 0.0, 0.62):
                L = 0.5 * i * math.cos(K * x)
                rr = 0.05 * min(1.0, abs(L) / 0.25)
                for z in (0.2,):
                    parts.append(B.arrow((x - L / 2, 0, z), (x + L / 2, 0, z), r=rr, head_r=2.5 * rr, head_len=min(0.2, 0.6 * abs(L))))
        self.cur.set_parts(parts)
        # ---- field
        el, eh, hl, hh = [], [], [], []
        if cyc > 0.05:
            u = cyc - self.mean / LAM  # cycles since START at which the wave now at each point left the cable
            psi = np.cos(2 * math.pi * u) * self.shape * self.env(u)
            cg = contour_generator(self.x, self.r, psi)
            for lev in LEVELS:
                for ln in cg.lines(lev):
                    s = np.r_[0, np.cumsum(np.hypot(*np.diff(ln, axis=0).T))]
                    if s[-1] < 0.9:
                        continue
                    q = np.linspace(0, s[-1], NP)
                    xx, rr = np.interp(q, s, ln[:, 0]), np.interp(q, s, ln[:, 1])
                    dist = np.hypot(xx, rr)
                    w = 0.05 * np.clip((RMAX - dist) / 2.0, 0, 1) * np.clip((dist - 0.25) / 0.5, 0.35, 1)
                    # direction: E_r = -(1/r) dpsi/dx, E_x = (1/r) dpsi/dr
                    heads = []
                    for j in range(1, NP - 1):
                        if xx[j - 1] * xx[j] <= 0 and 0.9 < rr[j] < RMAX - 1.2:
                            heads.append(j)
                    for a in PLANES:
                        ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a))
                        A = np.stack([xx, rr * ca, rr * sa], 1)
                        el.append((A, w.reshape(-1, 1, 1)))
                        for j in heads:
                            u0 = cyc - 0.5 * (math.hypot(xx[j] - 1, rr[j]) + math.hypot(xx[j] + 1, rr[j])) / LAM
                            sg = 1.0 if math.sin(2 * math.pi * u0) > 0 else -1.0  # sign of E_x on the mid-plane
                            c, hs = A[j], 3.4 * w[j]
                            dv = np.array([sg, 0, 0])
                            eh.append(B.arrow(c - 1.5 * hs * dv, c + 1.5 * hs * dv, r=w[j], head_r=hs, head_len=2.6 * hs, sides=10))
            # H on the mid-plane x = 0: rho H = -sin(...), circles at the crests and half-way to the nodes
            a = np.linspace(0, 2 * math.pi, NP)
            for m in range(0, 2 * int(cyc + 2) + 2):
                for dm, k in ((0.0, 1.0),):
                    R = (cyc - (m + 0.5 + dm) / 2) * LAM  # sin = +-1
                    if R <= 1.02 or R > RMAX:
                        continue
                    rho = math.sqrt(R * R - 1.0)
                    e = float(self.env(cyc - R / LAM)) * k
                    w = 0.055 * e * min(1.0, (RMAX - R) / 2.2) * min(1.0, rho / 0.6)
                    if w < 0.008:
                        continue
                    A = np.stack([0 * a, rho * np.cos(a), rho * np.sin(a)], 1)
                    hl.append((A, w))
                    s_ = -1.0 if math.sin(2 * math.pi * (cyc - R / LAM)) > 0 else 1.0
                    for q in (0.75 * math.pi, 1.25 * math.pi, 1.75 * math.pi, 0.25 * math.pi):
                        c = np.array([0, rho * math.cos(q), rho * math.sin(q)])
                        dv = s_ * np.array([0, -math.sin(q), math.cos(q)])
                        hs = 3.2 * w
                        hh.append(B.arrow(c - 1.5 * hs * dv, c + 1.5 * hs * dv, r=w, head_r=hs, head_len=2.6 * hs, sides=10))
        self.el.set(el)
        self.hl.set(hl)
        self.eh.set_parts(eh)
        self.hh.set_parts(hh)
        for o, q in ((self.el, el), (self.eh, eh), (self.hl, hl), (self.hh, hh)):
            B.hide(o.ob, not q)

    def labels(self, t):
        return {"body": (-4.4, -1.5, 0.2), "wing": (4.0, -0.6, 0.06), "cable": (0.0, 0.0, 0.0), "cur": (0.0, 0.0, 0.42),
                "a": (-1.0, -0.62, 0.0), "b": (1.0, -0.62, 0.0), "ab": (0.0, -0.62, 0.0)}


if __name__ == "__main__":
    B.run(SatelliteCable)
