"""Video T6-3 (BeamCrossing), 3D layer: a 25 m dish at 151 MHz, its gain pattern, and satellites that cross it.

The green surface is the gain in dBi, from -5 dBi at its centre to 30 dBi, computed for a tapered circular
aperture with a 0 dBi floor for radiation from the side; its angles are true (half-power beamwidth 5.4 degrees).
Satellites move at the true angular speed of 0.79 degrees per second, shown four times faster; the pattern and the
satellites are drawn at an arbitrary distance. The line from each satellite is thicker where the gain is higher.
Overlay: t6_overlays.py::BeamCrossingOverlay."""

import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bl_common as B  # noqa: E402
import t4_models as P  # noqa: E402
import t6_models as Q  # noqa: E402
from tl_t6 import FPS, Beam as TL, prog  # noqa: E402

SG = 0.2  # units per dB of gain
G0 = -5.0  # dBi at the centre of the pattern
RS = 8.9  # distance at which the satellites are drawn
TILT = math.radians(16)  # the dish points 16 degrees from the vertical, towards +x
AXIS = np.array([math.sin(TILT), 0, math.cos(TILT)])
E1 = np.array([math.cos(TILT), 0, -math.sin(TILT)])
E2 = np.array([0.0, 1.0, 0.0])
C0 = np.array([0.0, 0.0, 1.9])  # centre of the reflector


def sky(x, y, r=RS):
    """Point at distance r in the direction (x, y) degrees from the beam axis."""
    th, a = math.radians(math.hypot(x, y)), math.atan2(y, x)
    return C0 + r * (math.cos(th) * AXIS + math.sin(th) * (math.cos(a) * E1 + math.sin(a) * E2))


class BeamCrossing(B.Video):
    FPS, END, FADE_OUT = FPS, TL.END, TL.FADE
    DENOISE_QUALITY = ("BALANCED", "ACCURATE")
    FOCAL, DIST, DENOISE, SAMPLES, WORLD = 50.0, 24.0, True, 4, 0.6

    def build(self):
        self.studio(sun=2.7, azimuth=-110.0, elevation=48)
        M = Q.mats()
        tel = P.empty("telescope", loc=tuple(C0))
        refl = Q.dish(M, tel, 1.45)
        refl.rotation_euler = (0, TILT, 0)
        # ---- gain pattern (drawn from the centre of the reflector), opened up to show it is a surface
        th = np.radians(np.r_[np.linspace(0, 40, 260), np.linspace(41, 88, 40)])
        a = np.linspace(0, 2 * np.pi, 97)
        r = SG * np.maximum(TL.gain(np.degrees(th)) - G0, 0.0)
        d = np.cos(th)[:, None, None] * AXIS + np.sin(th)[:, None, None] * (np.cos(a)[None, :, None] * E1 + np.sin(a)[None, :, None] * E2)
        self.X = r[:, None, None] * d
        self.m_pat = B.glass("pattern", B.TOTAL, face=0.6, edge=0.95, emit=0.12)
        self.pat = B.Sheet("pattern", self.m_pat, *self.X.shape[:2])
        B.unlit(self.pat.ob)
        # ---- satellites
        self.sats = []
        for k in range(len(TL.PASSES)):
            e = P.empty(f"sat{k}")
            Q.satellite(M, e, 0.11, cells=(5, 2))
            for c in e.children_recursive:
                B.unlit(c)
            e.rotation_euler = (math.radians(32), 0, math.radians(TL.PASSES[k][2] % 180 - 180 * (TL.PASSES[k][2] % 180 > 90)))
            self.sats.append(e)
        self.rays = B.Dyn("rays", M["amber"])
        B.unlit(self.rays.ob)

    def view(self, t):
        return B.keyed(t, [(0.0, (76, -76, 11.0, 0.5, 0.0, 2.1, 0.0, 0.0)), (4.4, (80, -84, 26.0, 1.4, 0.0, 6.0, 0.15, 0.0)),
                           (16.0, (80, -96, 26.0, 1.4, 0.0, 6.0, 0.15, 0.0)), (TL.END + 0.5, (78, -78, 26.0, 1.4, 0.0, 6.0, 0.15, 0.0))])

    def update(self, t, geometry=True):
        ph, th, d, tx, ty, tz, sx, sy = self.view(t)
        self.camera(ph, th, dist=d, target=(tx, ty, tz), shift=(sx, sy))
        if not geometry:
            return
        g = prog(t, (1.6, 4.0))
        self.pat.set(C0 + 0.35 * AXIS + max(g, 1e-3) * self.X)
        B.hide(self.pat.ob, g <= 0.01)
        parts = []
        for k, e in enumerate(self.sats):
            x, y = TL.offset(k, t)
            a = math.hypot(x, y)
            s = TL.present(k, t)
            on = s > 0.03
            B.hide(e, not on)
            if not on:
                continue
            p = sky(x, y)
            e.location = tuple(p)
            e.scale = (s, s, s)
            db = float(TL.gain(a))
            w = 0.018 + 0.075 * max(db, 0.0) / 30.0
            q = C0 + 0.95 * AXIS
            if s > 0.1:
                parts.append(B.tube([p, q], w * s, sides=10))
        self.rays.set_parts(parts)

    def labels(self, t):
        x, y = TL.offset(0, t)
        return {"dish": tuple(C0 + np.array([-1.9, 0, -1.2])), "peak": tuple(C0 + 0.35 * AXIS + SG * (30 - G0) * AXIS),
                "side": tuple(C0 + 0.35 * AXIS + 1.1 * E1 + 1.0 * AXIS), "sat": tuple(sky(min(max(x, -42), 42), y))}


if __name__ == "__main__":
    B.run(BeamCrossing)
