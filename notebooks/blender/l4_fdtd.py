"""L4 notebook frames: a 1D FDTD pulse meeting a dielectric slab, drawn in 3D.

E_x (red, vertical) and eta0 H_y (blue, horizontal) along z; the slab (eps_r) fills the
right part of the grid and is drawn as a tinted floor with an outlined face.
Uses the same normalised FDTD as the notebook (400 cells, soft source at 60, slab from 230).
Keys: e<eps index>_s<S tag>_n<step>.
"""

import numpy as np
from nb_common import AXIS, E_COLOR, H_COLOR, Dyn, FrameSet, arrow, concat, run_frames, solid, static, tube

N, K_SRC, K_SLAB, WIDTH = 400, 60, 230, 20
K_VIEW = 90  # first cell drawn: the source region is left out of the picture
EPS = [2.0, 4.0, 6.25, 9.0]
STEPS = list(range(130, 551, 15))
LEN, AMP = 13.0, 2.4
SX = LEN / (N - K_VIEW)  # world units per cell


def fdtd(n_steps, S, er, w=WIDTH):
    eps = np.ones(N)
    eps[K_SLAB:] = er
    E, H = np.zeros(N), np.zeros(N - 1)
    t0 = 3 * w
    ml, mr = (S - 1) / (S + 1), (S / np.sqrt(er) - 1) / (S / np.sqrt(er) + 1)
    for n in range(n_steps):
        H += S * (E[1:] - E[:-1])
        e1, em2, e0, em1 = E[1], E[-2], E[0], E[-1]
        E[1:-1] += S / eps[1:-1] * (H[1:] - H[:-1])
        E[K_SRC] += np.exp(-(((n - t0) / w) ** 2))
        E[0] = e1 + ml * (E[1] - e0)
        E[-1] = em2 + mr * (E[-2] - em1)
        if np.abs(E).max() > 1e6:
            break
    return E, H


def launched_amplitude(S):
    Eref, _ = fdtd(6 * WIDTH + 40, min(S, 1.0), 1.0)
    return np.abs(Eref[K_SRC + 10:]).max()


class Slab(FrameSet):
    FOCAL = 45.0
    DIST = 19.0

    def keys(self):
        out = [(f"e{i}_s100_n{n}", dict(i=i, S=1.0, n=n)) for i in range(len(EPS)) for n in STEPS]
        out += [(f"e1_s102_n{n}", dict(i=1, S=1.02, n=n)) for n in STEPS]
        return out

    def build(self):
        self.Ef = Dyn("E", solid("E", E_COLOR, rough=0.35, emit=0.25))
        self.Hf = Dyn("H", solid("H", H_COLOR, rough=0.35, emit=0.25))
        x0 = (K_SLAB - K_VIEW) * SX
        static("axis", [arrow([-0.2, 0, 0], [LEN + 0.6, 0, 0], r=0.035, head_r=0.1, head_len=0.3)],
               solid("axis", AXIS, rough=0.5, emit=0.05))
        y, zf = 2.6, -2.6
        static("slabfloor", [(np.array([[x0, -y, zf], [LEN, -y, zf], [LEN, y, zf], [x0, y, zf]]), [(0, 1, 2, 3)])],
               solid("slab", "#B9DCE3", rough=0.7, emit=0.2))
        static("airfloor", [(np.array([[0, -y, zf], [x0, -y, zf], [x0, y, zf], [0, y, zf]]), [(0, 1, 2, 3)])],
               solid("air", "#E9ECEE", rough=0.8, emit=0.15))
        static("face", [tube([[x0, -y, zf], [x0, y, zf]], 0.03), tube([[x0, -y, zf], [x0, -y, -zf]], 0.03),
                        tube([[x0, y, zf], [x0, y, -zf]], 0.03), tube([[x0, -y, -zf], [x0, y, -zf]], 0.03)],
               solid("face", "#4F7F8A", rough=0.4, metallic=0.3, emit=0.08))
        self.amp = {}
        self.camera(72, -62, target=(LEN / 2 + 0.2, 0.0, 0.3))

    def pose(self, i, S, n):
        er = EPS[i]
        a0 = self.amp.setdefault(S, launched_amplitude(S))
        E, H = fdtd(n, S, er)
        e = np.clip(E / a0, -1.6, 1.6) * AMP
        h = np.clip(-H / a0, -1.6, 1.6) * AMP  # eta0 H on the same scale as E (equal in air)
        e, h = e[K_VIEW:], h[K_VIEW:]
        xe = np.arange(len(e)) * SX
        xh = (np.arange(len(h)) + 0.5) * SX
        ep = [tube(np.c_[xe, 0 * xe, e], 0.035, sides=8)]
        hp = [tube(np.c_[xh, h, 0 * xh], 0.035, sides=8)]
        for k in range(0, len(e), 3):
            if abs(e[k]) > 0.08:
                ep.append(arrow([xe[k], 0, 0], [xe[k], 0, e[k]], r=0.03))
            if k < len(h) and abs(h[k]) > 0.08:
                hp.append(arrow([xh[k], 0, 0], [xh[k], h[k], 0], r=0.03))
        self.Ef.set(*concat(ep))
        self.Hf.set(*concat(hp))


if __name__ == "__main__":
    run_frames(Slab)
