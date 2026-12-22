"""Video T7-1 (HotColdPair), 3D layer: a bead is warmed by infrared pulses while its fluorescence is imaged with
the pulses off and on; the difference of the two frames, averaged over many pairs, shows the bead.

Numbers follow the photothermal microscope this tutorial is built on: 1 um beads, pulses at 40 Hz and a camera at
80 frames/s, a fluorescence change of 0.55 % and 500 averaged pairs. Assumed: 13 000 detected photons per pixel and
frame at the bead, shot noise only, 0.4 um pixels, and a background of 25 % of the bead that has the same noise
law. Frames are drawn on the scale of the bead's fluorescence, differences on the scale of its change (about
90 times larger). The difference is off minus on, so the bead, which
dims when it is warm, comes out positive. Each averaged image is
drawn from the running mean of the same random frames, so the noise shrinks as it does in a real measurement.
Overlay: t7_overlays.py::HotColdPairOverlay."""

import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bl_common as B  # noqa: E402
import t4_models as P  # noqa: E402
import t7_common as C  # noqa: E402
from tl_t7 import Pair as TL, prog  # noqa: E402

N = 36  # pixels per side
X2, X3 = 25.0, 52.0  # centres of the frame pair and of the difference
ZB, RB = 2.35, 0.8  # bead centre and radius
BACK = 0.25  # background relative to the bead


class HotColdPair(C.Studio):
    END, FADE_OUT = TL.END, TL.FADE

    def build(self):
        self.studio(sun=2.7, azimuth=-115.0, elevation=55)
        M = P.mats()
        # ---- slide, bead, infrared beam from below, objective above
        self.m_slide = B.glass("slide", "#C9D5DB", face=0.42, edge=0.8, emit=0.12)
        P.rbox((9.0, 4.6, 0.26), (0, 0, ZB - RB - 0.13), self.m_slide, 0.05)
        for x in (-4.1, 4.1):
            P.rbox((0.5, 4.8, ZB - RB - 0.26), (x, 0, (ZB - RB - 0.26) / 2), M["mid"], 0.05)
        self.m_cold = B.solid("bead", C.GREEN, rough=0.35, emit=0.25, coat=0.4)
        B.static("bead", [B.sphere((0, 0, ZB), RB, 40, 60)], self.m_cold)
        u = np.linspace(0, 2 * math.pi, 48, endpoint=False)

        def cone(z0, r0, z1, r1):
            z, r = np.linspace(z0, z1, 12), np.linspace(r0, r1, 12)
            return B.grid_surface(np.stack([np.outer(r, np.cos(u)), np.outer(r, np.sin(u)), np.repeat(z[:, None], 48, 1)], -1), closed_v=True)

        self.m_ir = B.glass("infrared", "#F9B95C", face=0.66, edge=0.8, emit=0.4)
        self.ir = B.static("ir", [cone(0.05, 1.5, ZB - RB - 0.02, 0.45)], self.m_ir)
        self.m_em = B.glass("emission", "#C3E6C5", face=0.72, edge=0.85, emit=0.3)
        B.static("em", [cone(ZB + RB * 0.75, 0.55, 5.35, 1.45)], self.m_em)
        B.static("obj", [B.tube([(0, 0, 5.4), (0, 0, 6.1)], 1.55, sides=60), B.tube([(0, 0, 6.1), (0, 0, 7.6)], 1.9, sides=60)], M["dark"])
        B.static("obj_ring", [B.tube([(0, 0, 6.35), (0, 0, 6.55)], 1.94, sides=60)], M["gold"])
        # ---- the two frames and the difference
        self.r_off = C.Relief(M, "frame_off", (X2 - 4.9, 0, 2.2), 7.6, N, 2.6)
        self.r_on = C.Relief(M, "frame_on", (X2 + 4.9, 0, 2.2), 7.6, N, 2.6)
        self.r_diff = C.Relief(M, "difference", (X3, 0, 4.6), 9.6, N, 1.3)
        bead = C.bead_image(N, 0.4, 1.15)
        self.mean = BACK + (1 - BACK) * bead
        rng = np.random.default_rng(5)
        s = np.sqrt(self.mean / TL.PHOTONS)
        self.n_off, self.n_on = (rng.normal(size=(TL.PAIRS, N, N)) * s for _ in range(2))
        # difference of each pair in units of the bead's change, and its running sum
        d = (TL.CONTRAST * bead + self.n_off - self.n_on) / TL.CONTRAST
        self.cum = np.cumsum(d, 0)
        self.bead = bead
        print("SNR one pair %.2f, %d pairs %.1f" % (TL.snr(1), TL.PAIRS, TL.snr(TL.PAIRS)))

    @staticmethod
    def on(t):
        """Infrared on (1) or off (0), with short edges."""
        x = (t / TL.PULSE) % 1.0
        return min(1.0, max(0.0, (x - 0.5) / 0.05)) * min(1.0, max(0.0, (1.0 - x) / 0.05))

    def state(self, t):
        if TL.PAN1[1] < t < TL.PAN2[0]:
            return "frames"
        if TL.PAN2[1] < t < TL.SUB[0]:
            return "flat"
        if t > TL.SUB[1]:
            return TL.pairs(t)
        return None

    def update(self, t, geometry=True):
        a = np.array((75, -98, 26.0, 0.2, 0, 2.75, 0, 0.0))
        b = np.array((56, -90, 29.5, X2, 0, 2.3, 0, 0.0))
        c = np.array((60, -90, 28.5, X3, 0, 4.1, 0, 0.0))
        p = a + (b - a) * prog(t, TL.PAN1)
        p = p + (c - p) * prog(t, TL.PAN2)
        self.camera(p[0], p[1], dist=p[2], target=tuple(p[3:6]), shift=tuple(p[6:]))
        if not geometry:
            return
        g = self.on(t)
        B.fade_material(self.m_ir, g)
        self.r_off.set(self.mean + self.n_off[0])
        self.r_on.set(self.mean + self.n_on[0] - TL.CONTRAST * self.bead)
        n = TL.pairs(t)
        self.r_diff.set(self.cum[n - 1] / n * prog(t, TL.SUB))

    def labels(self, t):
        return {"ir": (1.55, -0.6, 0.55), "bead": (RB, 0.0, ZB), "obj": (1.9, 0.0, 6.4), "off": (X2 - 4.9, -3.9, 2.2), "on": (X2 + 4.9, -3.9, 2.2),
                "diff": (X3, -4.9, 4.6)}


if __name__ == "__main__":
    B.run(HotColdPair)
