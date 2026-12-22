"""L5 notebook frames: a plane wave inside a lossy medium, in 3D.

E (red, vertical) and |eta| H (blue, horizontal) over two wavelengths of the medium, or five
skin depths when that is shorter (span() gives the length shown, in wavelengths).
The picture depends only on the loss tangent p = sigma / (omega eps): it sets the decay
per wavelength (alpha / beta) and the lag of H behind E (angle of eta = atan(p) / 2).
Keys: p<index>_t<deg>, p on LOG_P, omega t every 15 degrees.
"""

import numpy as np
from nb_common import AXIS, E_COLOR, H_COLOR, Dyn, FrameSet, arrow, concat, run_frames, solid, static, tube

LOG_P = [round(v, 2) for v in np.arange(-2.0, 3.01, 0.5)]  # 11 values, 0.01 .. 1000
PHASES = list(range(0, 360, 15))
LEN, AMP, NARROW = 9.0, 1.25, 36  # world length of two wavelengths, field scale, arrows per field


def span(a_over_b):
    """Length shown, in wavelengths: two wavelengths, or five skin depths if shorter."""
    if a_over_b <= 0:
        return 2.0
    return min(2.0, 5.0 / (2 * np.pi * a_over_b))


def wave(logp):
    p = 10.0 ** logp
    k = np.sqrt(1 - 1j * p)  # gamma / (j omega sqrt(mu eps)) = k  ->  gamma = j k (normalised)
    beta, alpha = k.real, -k.imag
    theta = 0.5 * np.arctan(p)
    return alpha / beta, theta  # decay per radian of phase, H lag


class Lossy(FrameSet):
    FOCAL = 62.0
    DIST = 19.0

    def keys(self):
        return [(f"p{i}_t{t:03d}", dict(i=i, t=t)) for i in range(len(LOG_P)) for t in PHASES]

    def build(self):
        self.Ef = Dyn("E", solid("E", E_COLOR, rough=0.35, emit=0.25))
        self.Hf = Dyn("H", solid("H", H_COLOR, rough=0.35, emit=0.25))
        self.env = Dyn("env", solid("env", "#9E9E9E", rough=0.6, emit=0.1))
        self.skin = Dyn("skin", solid("skin", "#2B2B2B", rough=0.6, emit=0.05))
        # medium: a pale floor plate under the wave and the propagation axis
        static("axis", [arrow([-0.3, 0, 0], [LEN + 0.6, 0, 0], r=0.035, head_r=0.1, head_len=0.3)],
               solid("axis", AXIS, rough=0.5, emit=0.05))
        static("floor", [(np.array([[0, -1.6, -1.55], [LEN, -1.6, -1.55], [LEN, 1.6, -1.55], [0, 1.6, -1.55]]),
                          [(0, 1, 2, 3)])], solid("floor", "#E3EEF0", rough=0.8, emit=0.15))
        static("face", [tube([[0, -1.6, -1.55], [0, 1.6, -1.55]], 0.03), tube([[0, -1.6, -1.55], [0, -1.6, 1.55]], 0.03),
                        tube([[0, 1.6, -1.55], [0, 1.6, 1.55]], 0.03), tube([[0, -1.6, 1.55], [0, 1.6, 1.55]], 0.03)],
               solid("face", "#607D8B", rough=0.4, metallic=0.4, emit=0.05))
        self.camera(70, -60, target=(LEN / 2, 0.0, -0.2))

    def pose(self, i, t):
        a_over_b, theta = wave(LOG_P[i])
        wt = np.radians(t)
        lam = span(a_over_b)  # wavelengths across the picture
        zs = np.linspace(0, LEN, 400)
        ph = 2 * np.pi * lam * zs / LEN  # beta z
        env = np.exp(-a_over_b * ph)
        e = AMP * env * np.cos(wt - ph)
        h = AMP * env * np.cos(wt - ph - theta)
        za = np.linspace(0, LEN, NARROW, endpoint=False) + LEN / NARROW / 2
        pa = 2 * np.pi * lam * za / LEN
        ea = AMP * np.exp(-a_over_b * pa) * np.cos(wt - pa)
        ha = AMP * np.exp(-a_over_b * pa) * np.cos(wt - pa - theta)
        epar = [tube(np.c_[zs, 0 * zs, e], 0.03, sides=8)]
        hpar = [tube(np.c_[zs, h, 0 * zs], 0.03, sides=8)]
        for z, v in zip(za, ea):
            if abs(v) > 0.06:
                epar.append(arrow([z, 0, 0], [z, 0, v], r=0.028))
        for z, v in zip(za, ha):
            if abs(v) > 0.06:
                hpar.append(arrow([z, 0, 0], [z, v, 0], r=0.028))
        self.Ef.set(*concat(epar))
        self.Hf.set(*concat(hpar))
        self.env.set(*concat([tube(np.c_[zs, 0 * zs, s * AMP * env], 0.014, sides=6) for s in (1, -1)]))
        # skin depth z = delta, where alpha z = 1, if it falls inside the picture
        z_d = (1 / a_over_b) / (2 * np.pi * lam) * LEN if a_over_b > 0 else np.inf
        if z_d < LEN:
            ring = [tube([[z_d, -1.6, -1.55], [z_d, 1.6, -1.55]], 0.022), tube([[z_d, 0, -1.55], [z_d, 0, 1.4]], 0.016)]
            self.skin.set(*concat(ring))
        else:
            self.skin.set(np.zeros((0, 3)), [])


if __name__ == "__main__":
    run_frames(Lossy)
