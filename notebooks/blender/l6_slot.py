"""L6 notebook frames: a plane wave on a shield wall with a slot, in 3D.

Same scene as video 32 (eng3023/blender/slot_leakage.py): incident wavefronts with their
E arrows strike the wall; the slot of length l re-radiates on the far side with relative
amplitude 2 l / lambda (SE_slot = 20 log10(lambda / 2 l)), capped at 1 when l >= lambda / 2.
Keys: noslot_ph<k>  and  l<index>_ph<k>, log10(l / lambda) on LOG_L, phase in 12 steps.
"""

import math
import os
import sys

import numpy as np
from nb_common import E_COLOR, METAL, Dyn, FrameSet, arrow, glass, run_frames, solid, tube

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "eng3023", "blender"))
from slot_leakage import HY, HZ, RMAX, SW, TH, XL, arc, box, rect  # noqa: E402

LOG_L = [round(v, 2) for v in np.arange(-2.5, -0.299, 0.25)]  # 0.003 .. 0.5 (last value is log10 0.5 rounded)
LOG_L[-1] = round(math.log10(0.5), 3)
PHASES = 12
LAM = 3.2


class Slot(FrameSet):
    FOCAL, DIST = 50.0, 19.5
    SAMPLES = 20

    def keys(self):
        out = [(f"noslot_ph{k}", dict(lol=None, k=k)) for k in range(PHASES)]
        out += [(f"l{i}_ph{k}", dict(lol=10 ** v, k=k)) for i, v in enumerate(LOG_L) for k in range(PHASES)]
        return out

    def build(self):
        self.m_wall = solid("wall", METAL, rough=0.45, metallic=0.7, emit=0.04)
        self.m_e = solid("E", E_COLOR, rough=0.5, emit=0.2)
        self.m_front = glass("front", "#424242", face=0.18, edge=0.5, emit=0.05)
        self.m_shell = solid("shell", "#424242", rough=0.6, emit=0.1)
        self.wall = Dyn("wall", self.m_wall, smooth=False)
        self.front, self.e = Dyn("front", self.m_front, smooth=False), Dyn("e", self.m_e)
        self.shell, self.e2 = Dyn("shell", self.m_shell), Dyn("e2", self.m_e)
        self.camera(68.0, -56.0, target=(-1.3, 0, -0.1))

    def pose(self, lol, k):
        ph = k / PHASES
        hl = 0.5 * (lol or 0.0) * LAM
        if lol is None:
            self.wall.set_parts([box((-TH, -HY, -HZ), (TH, HY, HZ))])
        else:
            hl = max(hl, 0.03)
            self.wall.set_parts([box((-TH, -HY, SW), (TH, HY, HZ)), box((-TH, -HY, -HZ), (TH, HY, -SW)),
                                 box((-TH, -HY, -SW), (TH, -hl, SW)), box((-TH, hl, -SW), (TH, HY, SW))])
        sheets, arrows = [], []
        half = LAM / 2
        for j in range(-1, 6):
            x = -TH - 0.05 - (j - 2 * ph) * half
            if not (XL < x < -TH - 0.04):
                continue
            sheets.append(rect(x, HY * 0.95, HZ * 0.95))
            sgn = 1 if (j % 2 == 0) else -1
            for y in (-1.3, 0.0, 1.3):
                arrows.append(arrow((x, y, -0.55 * sgn), (x, y, 0.55 * sgn), r=0.035, head_r=0.1, head_len=0.24))
        self.front.set_parts(sheets)
        self.e.set_parts(arrows)
        amp = 0.0 if lol is None else min(1.0, 2 * lol)
        arcs, e2 = [], []
        if amp > 0.015:
            for j in range(-1, 4):
                r = (j + 2 * ph) * half
                if not (0.2 < r < RMAX):
                    continue
                fall = min(1.0, 1.0 / r)
                w = 0.04 * min(1.0, 3 * amp) * (1 - 0.6 * r / RMAX)
                arcs += [tube(arc(r, "xy"), w, sides=8), tube(arc(r, "xz"), w, sides=8)]
                sgn = 1 if (j % 2 == 0) else -1
                h = 0.55 * amp * fall * sgn
                if abs(h) > 0.06 and r > 0.8:
                    for al in (-0.7, 0.0, 0.7):
                        c = np.array([TH + r * math.cos(al), r * math.sin(al), 0.0])
                        e2.append(arrow(c - (0, 0, h), c + (0, 0, h), r=0.035, head_r=0.1, head_len=min(0.24, abs(h))))
        self.shell.set_parts(arcs)
        self.e2.set_parts(e2)
        self.shell.ob.hide_render = not arcs


if __name__ == "__main__":
    run_frames(Slot)
