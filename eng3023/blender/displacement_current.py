"""Video 13 (DisplacementCurrent), 3D layer: a charging capacitor; Ampere's law round one ring with a flat
surface S1 (the wire crosses it) and with a cup S2 through the gap (only the changing D crosses it).
Overlay: l2_overlays.py::DisplacementCurrentOverlay."""

import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bl_common as B  # noqa: E402
import tl_displacement as TL  # noqa: E402

GX, GAP, PR, RX, RR = TL.GX, TL.GAP, TL.PR, TL.RX, TL.RR


def ring_pts(x, r, n=96, a0=0.0, a1=2 * math.pi):
    a = np.linspace(a0, a1, n)
    return np.stack([np.full_like(a, x), r * np.cos(a), r * np.sin(a)], axis=1)


def disc(x, r, n=64):
    a = np.linspace(0, 2 * math.pi, n, endpoint=False)
    V = np.vstack([np.stack([np.full(n, x), r * np.cos(a), r * np.sin(a)], axis=1), [(x, 0, 0)]])
    return V, [(k, (k + 1) % n, n) for k in range(n)]


def circ_arrows(x, r, n, rad=0.03, sign=1, span=0.5):
    """n arrows along a circle round the x axis (right-hand rule about +x for sign=+1)."""
    parts = []
    for k in range(n):
        a0 = 2 * math.pi * k / n
        pts = ring_pts(x, r, 16, a0, a0 + sign * span)
        parts.append(B.tube(pts[:-3], rad, sides=8))
        parts.append(B.arrow(pts[-4], pts[-1], r=rad, head_r=2.8 * rad, head_len=0.2))
    return parts


class DisplacementCurrent(B.Video):
    FPS, END, FADE_OUT = TL.FPS, TL.END, TL.FADE_OUT
    FOCAL, DIST = 52.0, 20.0

    def build(self):
        self.m_cu = B.solid("copper", B.COPPER, rough=0.4, metallic=0.4, emit=0.12)
        self.m_mark = B.solid("marks", "#212121", rough=0.5, emit=0.0)
        self.mE = B.solid("E", B.E_COLOR, rough=0.4, emit=0.3)
        self.mH = B.solid("H", B.H_COLOR, rough=0.4, emit=0.3)
        self.mHg = B.solid("Hgap", B.H_COLOR, rough=0.4, emit=0.3)
        self.m_ring = B.solid("ring", "#1A1A1A", rough=0.5, emit=0.0)
        self.m_s1 = B.glass("S1", B.TOTAL, face=0.45, edge=0.55, emit=0.2)
        self.m_s2 = B.glass("S2", B.TOTAL, face=0.32, edge=0.6, emit=0.2)
        B.static("wire", [B.tube([(-6.6, 0, 0), (GX - GAP, 0, 0)], 0.07, sides=14),
                          B.tube([(GX + GAP, 0, 0), (6.6, 0, 0)], 0.07, sides=14)], self.m_cu)
        plates = []
        for s in (-1, 1):
            x = GX + s * GAP
            top = disc(x + s * 0.03, PR)
            bot = disc(x - s * 0.03, PR)
            rim = B.tube(ring_pts(x, PR), 0.03, sides=8)
            plates += [top, bot, rim]
        B.static("plates", plates, self.m_cu, smooth=False)
        self.marks, self.E = B.Dyn("marks", self.m_mark), B.Dyn("E", self.mE)
        B.static("ring", [B.tube(ring_pts(RX, RR), 0.035, sides=10)], self.m_ring)
        B.static("Hring", circ_arrows(RX, RR + 0.001, 4, rad=0.05, span=1.0), self.mH)
        B.static("Hgap", [B.tube(ring_pts(GX, PR + 0.75, 97)[:-1], 0.035, sides=8, closed=True)]
                 + circ_arrows(GX, PR + 0.75, 6, rad=0.05, span=0.5), self.mHg)
        B.static("S1", [disc(RX, RR - 0.02)], self.m_s1, smooth=False)
        # S2: a cup from the ring, bulging out, closing between the plates (radius 1.1 < plate radius)
        xs = np.linspace(RX, GX, 40)
        u = (xs - RX) / (GX - RX)
        rs = RR + 0.45 * np.sin(math.pi * u) ** 0.8 + (1.1 - RR) * u
        a = np.linspace(0, 2 * math.pi, 73)
        X = np.stack([np.stack([np.full_like(a, x), r * np.cos(a), r * np.sin(a)], axis=1) for x, r in zip(xs, rs)])
        B.static("S2", [B.grid_surface(X), disc(GX, rs[-1])], self.m_s2)
        self.E_pts = [(y, z) for y in (-0.9, -0.3, 0.3, 0.9) for z in (-0.9, -0.3, 0.3, 0.9) if y * y + z * z < 1.3]

    def update(self, t, geometry=True):
        self.camera(66.0, -68.0, shift=(0.0, 0.035))
        if not geometry:
            return
        B.fade_material(self.m_cu, B.progress(t, TL.WIRE_IN))
        B.fade_material(self.m_mark, B.progress(t, TL.WIRE_IN))
        off = (TL.PH_SPEED * t % 1.0) * 1.2
        marks = []
        for x0 in np.arange(-8.4, 7.6, 1.2):
            x = x0 + off
            if -6.4 < x < GX - GAP - 0.3 or GX + GAP + 0.3 < x < 6.4:
                marks.append(B.arrow((x - 0.14, 0, 0), (x + 0.16, 0, 0), r=0.001, head_r=0.13, head_len=0.3))
        self.marks.set_parts(marks)
        q = TL.pw(t, TL.Q)
        B.fade_material(self.mE, min(1.0, q))
        self.E.set_parts([B.arrow((GX - GAP + 0.05, y, z), (GX + GAP - 0.05, y, z), r=0.03, head_r=0.08,
                                  head_len=0.18) for y, z in self.E_pts])
        r = B.progress(t, TL.RING_IN)
        B.fade_material(self.m_ring, r)
        B.fade_material(self.mH, r)
        sw = B.progress(t, TL.BAG_SWAP)
        B.fade_material(self.m_s1, r * (1 - sw))
        B.fade_material(self.m_s2, sw)
        B.fade_material(self.mHg, B.progress(t, TL.HGAP_IN))

    def labels(self, t):
        return {"plus": (GX - GAP - 0.95, 0, PR - 0.05), "minus": (GX + GAP + 0.65, 0, PR - 0.15),
                "C": (RX, -0.2, -RR - 0.35), "S2": (-0.4, -1.3, -1.0), "I": (-5.5, 0, 0.45)}


if __name__ == "__main__":
    B.run(DisplacementCurrent)
