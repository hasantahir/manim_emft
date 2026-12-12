"""Video 32 (SlotLeakage), 3D layer: a plane wave (wavefronts with their E arrows) strikes a metal shield
wall that has a horizontal slot of length l. The slot re-radiates on the far side; the leaked wavefronts
have amplitude 2l/lambda, so they brighten as the slot lengthens towards lambda/2.
Overlay (SE graph, formula, example): l3_overlays.py::SlotLeakageOverlay."""

import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bl_common as B  # noqa: E402
import tl_slot as TL  # noqa: E402

HY, HZ, TH = 2.2, 1.7, 0.08  # wall half width (y), half height (z), half thickness (x)
SW = 0.07  # slot half height
XL = -6.0  # incident region starts here
RMAX = 3.4  # leaked wavefronts drawn out to this radius


def box(lo, hi):
    (x0, y0, z0), (x1, y1, z1) = lo, hi
    V = np.array([(x, y, z) for x in (x0, x1) for y in (y0, y1) for z in (z0, z1)], float)
    F = [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]
    return V, F


def rect(x, hy, hz):
    return np.array([(x, -hy, -hz), (x, hy, -hz), (x, hy, hz), (x, -hy, hz)], float), [(0, 1, 2, 3)]


def arc(r, plane, n=60):
    """Half circle of radius r on the far side of the wall, in the horizontal (xy) or vertical (xz) plane."""
    a = np.linspace(-math.pi / 2, math.pi / 2, n)
    if plane == "xy":
        return [(TH + r * math.cos(x), r * math.sin(x), 0.0) for x in a]
    return [(TH + r * math.cos(x), 0.0, r * math.sin(x)) for x in a]


class SlotLeakage(B.Video):
    FPS, END, FADE_OUT = TL.FPS, TL.END, TL.FADE
    FOCAL, DIST = 54.0, 24.0

    def build(self):
        self.m_wall = B.solid("wall", B.METAL, rough=0.45, metallic=0.7, emit=0.04)
        self.m_e = B.solid("E", B.E_COLOR, rough=0.5, emit=0.2)
        self.m_front = B.glass("front", B.INCIDENT, face=0.18, edge=0.5, emit=0.05)
        self.m_shell = B.solid("shell", B.INCIDENT, rough=0.6, emit=0.1)
        self.wall = B.Dyn("wall", self.m_wall, smooth=False)
        self.front, self.e = B.Dyn("front", self.m_front, smooth=False), B.Dyn("e", self.m_e)
        self.shell, self.e2 = B.Dyn("shell", self.m_shell), B.Dyn("e2", self.m_e)

    def state(self, t):
        return None  # the wave moves in every frame

    def update(self, t, geometry=True):
        self.camera(70.0, -58.0, shift=(0.17, 0.02), target=(-0.6, 0, 0))
        if not geometry:
            return
        hl = 0.5 * TL.l_over_lambda(t) * TL.LAM  # slot half length
        self.wall.set_parts([box((-TH, -HY, SW), (TH, HY, HZ)), box((-TH, -HY, -HZ), (TH, HY, -SW)),
                             box((-TH, -HY, -SW), (TH, -hl, SW)), box((-TH, hl, -SW), (TH, HY, SW))])
        ph = (t * TL.SPEED) % 1.0
        sheets, arrows = [], []
        half = TL.LAM / 2
        for k in range(-1, 6):
            x = -TH - 0.05 - (k - 2 * ph) * half  # crests and troughs, moving towards +x
            if not (XL < x < -TH - 0.04):
                continue
            sheets.append(rect(x, HY * 0.95, HZ * 0.95))
            sgn = 1 if (k % 2 == 0) else -1
            for y in (-1.3, 0.0, 1.3):
                arrows.append(B.arrow((x, y, -0.55 * sgn), (x, y, 0.55 * sgn), r=0.035, head_r=0.1, head_len=0.24))
        self.front.set_parts(sheets)
        self.e.set_parts(arrows)
        amp = TL.leak_amp(t) * B.progress(t, TL.LEAK_IN)
        arcs, e2 = [], []
        if amp > 0.015:
            for k in range(-1, 4):
                r = (k + 2 * ph) * half  # leaked crests and troughs, one every half wavelength
                if not (0.2 < r < RMAX):
                    continue
                fall = min(1.0, 1.0 / r)
                w = 0.04 * min(1.0, 3 * amp) * (1 - 0.6 * r / RMAX)
                arcs += [B.tube(arc(r, "xy"), w, sides=8), B.tube(arc(r, "xz"), w, sides=8)]
                sgn = 1 if (k % 2 == 0) else -1
                h = 0.55 * amp * fall * sgn
                if abs(h) > 0.06 and r > 0.8:
                    for al in (-0.7, 0.0, 0.7):
                        c = np.array([TH + r * math.cos(al), r * math.sin(al), 0.0])
                        e2.append(B.arrow(c - (0, 0, h), c + (0, 0, h), r=0.035, head_r=0.1,
                                          head_len=min(0.24, abs(h))))
        self.shell.set_parts(arcs)
        self.e2.set_parts(e2)
        B.fade_material(self.m_shell, min(1.0, 0.25 + 2 * amp))

    def labels(self, t):
        return {"l": (TH + 0.02, 0.0, -SW - 0.32), "E": (-2.9, -1.3, 1.2)}


if __name__ == "__main__":
    B.run(SlotLeakage)
