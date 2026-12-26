"""Video T7-2 (PhotomultiplierGain), 3D layer: one photon frees one electron, ten dynodes multiply it to about
100 000, then the same bead is scanned with a photodiode and a 1 MOhm resistor and with the photomultiplier.

The tube is cut away. Each dynode multiplies by sqrt(10) = 3.16, so the gain is 1e5; at most NMAX electrons are
drawn per stage and the overlay gives the true mean number. Flight times are stretched and shorten along the
tube so that the last stages do not take too long. The two scans show the same 1 um bead with
Gaussian noise smoothed to 0.6 um and the signal-to-noise ratios of 1 nW of light at 560 nm with 0.55 % modulation in
a bandwidth of 100 Hz: 1.1 (thermal noise of the resistor) and 5.7 (shot noise). Both have the same height scale
relative to the signal. Overlay: t7_overlays.py::PhotomultiplierGainOverlay."""

import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bl_common as B  # noqa: E402
import t4_models as P  # noqa: E402
import t7_common as C  # noqa: E402
from tl_t7 import Tube as TL  # noqa: E402

ZT, RT = 2.15, 1.45  # tube axis height and radius
XK, XA = -4.6, 4.75  # photocathode, anode
NMAX = 90
NPT = 14
XS = 21.0  # centre of the scans


def dynode(k):
    """Centre and vertical side (+1 top, -1 bottom) of dynode k = 1..10."""
    return np.array([-3.35 + 0.78 * (k - 1), 0.0, ZT + (-0.62 if k % 2 else 0.62)]), (-1 if k % 2 else 1)


class PhotomultiplierGain(C.Studio):
    END, FADE_OUT = TL.END, TL.FADE

    def build(self):
        self.studio(sun=2.7, azimuth=-115.0, elevation=55)
        M = P.mats()
        # ---- glass envelope, front part cut away
        a = np.radians(np.linspace(-20, 200, 50))
        x = np.linspace(-5.0, 5.3, 2)
        X = np.stack([np.repeat(x[:, None], 50, 1), np.tile(RT * np.sin(a), (2, 1)), ZT + np.tile(RT * np.cos(a), (2, 1))], -1)
        self.m_glass = B.glass("envelope", "#DCE5EA", face=0.5, edge=0.75, emit=0.15)
        B.static("envelope", [B.grid_surface(X)], self.m_glass)
        for xe in (-5.0, 5.3):
            ring = np.linspace(0, 2 * math.pi, 60, endpoint=False)
            B.static("rim", [B.tube(np.stack([0 * ring + xe, RT * np.cos(ring), ZT + RT * np.sin(ring)], 1), 0.06, sides=10, closed=True)], M["shell"])
        B.static("base", [B.tube([(5.3, 0, ZT), (6.3, 0, ZT)], RT + 0.05, sides=60)], M["dark"])
        for xs in (-3.9, 4.2):
            P.rbox((0.5, 1.9, 0.62), (xs, 0, 0.31), M["mid"], 0.05)
        # ---- photocathode, dynodes, anode
        B.static("cathode", [B.tube([(XK - 0.03, 0, ZT), (XK + 0.03, 0, ZT)], 1.18, sides=50)], B.solid("cathode", "#E9D9A6", rough=0.35, emit=0.2, coat=0.3))
        m_d = B.solid("dynode", "#9AA7AE", rough=0.3, metallic=0.45, emit=0.12)
        parts = []
        for k in range(1, 11):
            c, s = dynode(k)
            q = np.radians(np.linspace(-58, 58, 16))
            for r in (0.52, 0.58):
                parts.append(B.grid_surface(np.stack([np.stack([c[0] + r * np.sin(q), 0 * q + y, c[2] + s * (r * np.cos(q) - 0.52)], 1) for y in (-0.8, 0.8)], 0)))
        B.static("dynodes", parts, m_d)
        P.rbox((0.08, 1.5, 1.1), (XA, 0, ZT), M["gold"], 0.02)
        lead = np.array([(XA, 0, ZT), (6.4, 0, ZT), (7.4, 0, ZT), (8.3, -0.3, ZT - 0.5), (9.0, -1.2, ZT - 1.5), (9.2, -3.0, 0.12), (9.0, -6.0, 0.1),
                         (8.0, -16.0, 0.1)], float)
        for _ in range(4):  # Chaikin corner cutting
            q, r = 0.75 * lead[:-1] + 0.25 * lead[1:], 0.25 * lead[:-1] + 0.75 * lead[1:]
            lead = np.vstack([lead[:1], np.stack([q, r], 1).reshape(-1, 3), lead[-1:]])
        B.static("lead", [B.tube(lead, 0.07, sides=12)], M["dark"])
        # ---- electron paths: parents keep their landing points
        rng = np.random.default_rng(3)
        land = [np.array([[XK + 0.05, 0.0, ZT + 0.05]])]
        self.paths = []
        u = np.linspace(0, 1, NPT)[:, None]
        for k in range(1, 12):
            n = min(int(round(TL.DELTA ** (k - 1))), NMAX)
            start = land[-1][(np.arange(n) * len(land[-1])) // n]
            if k <= 10:
                c, s = dynode(k)
                dx, y = rng.uniform(-0.2, 0.2, n), rng.uniform(-0.62, 0.62, n) if k > 2 else rng.uniform(-0.3, 0.3, n)
                end = np.stack([c[0] + dx, y, c[2] + s * (np.sqrt(0.52 ** 2 - dx ** 2) - 0.56)], 1)
                bend = np.array([-0.16 if k > 1 else 0.0, 0, s * 0.10])
            else:
                end = np.stack([np.full(n, XA - 0.05), rng.uniform(-0.6, 0.6, n), ZT + rng.uniform(-0.4, 0.4, n)], 1)
                bend = np.zeros(3)
            self.paths.append([a0 + (b0 - a0) * u + bend * 4 * u * (1 - u) for a0, b0 in zip(start, end)])
            land.append(end)
        amber = B.solid("electron", "#EF8F00", rough=0.4, emit=0.35)
        self.trails = B.Dyn("trails", B.solid("trail", "#F2A93B", rough=0.6, emit=0.35))
        self.balls = B.Dyn("balls", amber)
        self.photon = B.Dyn("photon", B.solid("photon", C.GREEN, rough=0.4, emit=0.4))
        # ---- scans
        self.r1 = C.Relief(M, "scan_pd", (XS - 4.9, 0, 3.7), 7.6, C.NS, 1.1)
        self.r2 = C.Relief(M, "scan_pmt", (XS + 4.9, 0, 3.7), 7.6, C.NS, 1.1)
        bead = C.bead_image()
        noise = C.smooth_noise(np.random.default_rng(12), 2)
        self.v1, self.v2 = bead + noise[0] / TL.SNR_PD, bead + noise[1] / TL.SNR_PMT

    @staticmethod
    def scan(v, t, span):
        """Part already measured: the scan moves from front to back with a soft edge."""
        x = min(max((t - span[0]) / (span[1] - span[0]), 0.0), 1.0) * (C.NS + 8)
        w = np.clip((x - np.arange(C.NS)) / 8, 0, 1)[None, :]
        w = w * w * (3 - 2 * w)
        return v * w

    def state(self, t):
        if TL.SCAN_PD[1] < t < TL.SCAN_PMT[0]:
            return "a"
        return "b" if t > TL.SCAN_PMT[1] else None

    def update(self, t, geometry=True):
        pan = B.progress(t, TL.PAN)
        a = np.array((68, -107, 19.6, -0.4, 0, ZT - 0.5, 0, 0.0))
        b = np.array((72, -84, 18.6, 0.6, 0, ZT - 0.5, 0, 0.0))
        c = np.array((56, -90, 29.5, XS, 0, 2.9, 0, 0.0))
        p = a + (b - a) * B.smooth((t - 3.0) / 14.0)
        self.camera(*(p + (c - p) * pan)[:2], dist=(p + (c - p) * pan)[2], target=tuple((p + (c - p) * pan)[3:6]), shift=tuple((p + (c - p) * pan)[6:]))
        if not geometry:
            return
        # ---- photon: a short green wave packet
        x = -11.0 + (XK + 11.0) * min(max((t - TL.PHOTON[0]) / (TL.PHOTON[1] - TL.PHOTON[0]), 0), 1)
        s = np.linspace(-1.3, 1.3, 130)
        keep = x + s < XK - 0.04
        on = TL.PHOTON[0] < t and keep.sum() > 4 and t < TL.PHOTON[1] + 0.5
        x += max(0.0, t - TL.PHOTON[1]) * 2.6 if on else 0.0
        keep = x + s < XK - 0.04
        on = on and keep.sum() > 4
        B.hide(self.photon.ob, not on)
        if on:
            w = 0.34 * np.exp(-(s / 0.62) ** 2) * np.cos(2 * math.pi * s / 0.42)
            self.photon.set_parts([B.tube(np.stack([x + s, 0 * s, ZT + 0.05 + w], 1)[keep], 0.045, sides=10)])
        # ---- cascade
        times = (TL.FREE,) + TL.HITS
        tr, ba = [], []
        for k, group in enumerate(self.paths):
            t0, t1 = times[k], times[k + 1]
            if t <= t0:
                break
            q = min((t - t0) / (t1 - t0), 1.0)
            q = q * q * 0.45 + q * 0.55  # electrons speed up towards the next dynode
            for path in group:
                f = q * (NPT - 1)
                i = min(int(f), NPT - 2)
                head = path[i] + (path[i + 1] - path[i]) * (f - i)
                if q > 0.02:
                    tr.append(B.tube(np.vstack([path[: i + 1], head]) if f - i > 1e-3 else path[: i + 1], 0.016 if k < 4 else 0.011, sides=5, caps=False))
                if q < 1.0:
                    ba.append(B.sphere(head, 0.085 if k < 4 else 0.06, 8, 10))
        self.trails.set_parts(tr)
        self.balls.set_parts(ba)
        self.r1.set(self.scan(self.v1, t, TL.SCAN_PD))
        self.r2.set(self.scan(self.v2, t, TL.SCAN_PMT))

    def labels(self, t):
        d1, d10 = dynode(1)[0], dynode(10)[0]
        return {"cathode": (XK, 0.0, ZT + 1.45), "dynodes": (0.3, 0.0, ZT + 1.45), "anode": (XA, 0.0, ZT + 1.45), "photon": (-8.0, 0.0, ZT + 0.5),
                "pd": (XS - 4.9, -3.9, 3.7), "pmt": (XS + 4.9, -3.9, 3.7), "d1": tuple(d1), "d10": tuple(d10)}


if __name__ == "__main__":
    B.run(PhotomultiplierGain)
