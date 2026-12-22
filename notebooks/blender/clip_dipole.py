"""Lecture 9 slide clip: the fields of a short (Hertzian) dipole in 3D, one period, looping.

Red: E-field lines in the x-z meridian plane. They are contours of
  psi = sin^2(theta) [cos(wt - kr) + sin(wt - kr) / (kr)],
which is r sin(theta) times the time integral of H_phi (E = curl of it / eps), so the lines are
exact; arrowheads give the direction of E from grad psi. Near the wire they
close on it; beyond about lambda / 2 they pinch off into free loops that travel outward.
Blue: H in the equatorial plane, arcs around the wire whose length follows r H_phi.
Copper: the dipole, with a dark arrow for the current I cos(wt).

Frames: f000 .. f143 (wt every 2.5 degrees). Render, then encode:
  python clip_dipole.py -- --out /tmp/frames/dipole
  sh encode_clip.sh /tmp/frames/dipole ../../slides/public/videos3d/lecture9/dipole-fields.mp4
"""

import numpy as np
from nb_common import AXIS, COPPER, E_COLOR, H_COLOR, Dyn, FrameSet, arrow, concat, run_frames, solid, static, tube
from skimage import measure

S = 3.0  # world units per wavelength
RMAX = 1.5  # wavelengths shown
N = 361
LEVELS = [-0.8, -0.35, 0.35, 0.8]
FRAMES = 144
H_RADII = [0.3, 0.55, 0.8, 1.05, 1.3]


def psi_grid(wt):
    u = np.linspace(-RMAX, RMAX, N)
    X, Z = np.meshgrid(u, u)  # X is rho (signed), Z along the wire
    r = np.hypot(X, Z)
    kr = 2 * np.pi * np.maximum(r, 1e-6)
    p = wt - kr
    psi = (X / np.maximum(r, 1e-9)) ** 2 * (np.cos(p) + np.sin(p) / kr)
    return u, psi, r


def h_eq(r, wt):
    """r H_phi at the equator, scaled like psi."""
    kr = 2 * np.pi * r
    return np.cos(wt - kr) / kr - np.sin(wt - kr)


class DipoleClip(FrameSet):
    W, H = 1280, 760
    SAMPLES = 16
    FOCAL = 50.0
    DIST = 22.0

    def keys(self):
        return [(f"f{k:03d}", dict(k=k)) for k in range(FRAMES)]

    def build(self):
        self.Ef = Dyn("E", solid("E", E_COLOR, rough=0.35, emit=0.25))
        self.Hf = Dyn("H", solid("H", H_COLOR, rough=0.35, emit=0.25))
        self.cur = Dyn("I", solid("I", AXIS, rough=0.5, emit=0.05))
        static("wire", [tube([[0, 0, 0.06], [0, 0, 0.45]], 0.05), tube([[0, 0, -0.06], [0, 0, -0.45]], 0.05)],
               solid("cu", COPPER, rough=0.35, metallic=0.6, emit=0.05))
        # faint guide circles for the H rings in the equatorial plane
        th = np.linspace(0, 2 * np.pi, 121)
        static("guides", [tube(np.c_[S * a * np.cos(th), S * a * np.sin(th), 0 * th], 0.008, sides=6)
                          for a in H_RADII], solid("guide", "#B0BEC5", rough=0.6, emit=0.1))
        self.camera(70, -58, target=(0, 0, -0.2))

    def pose(self, k):
        wt = 2 * np.pi * k / FRAMES
        u, psi, r = psi_grid(wt)
        psi = np.where((r < 0.05) | (r > RMAX), np.nan, psi)
        h = u[1] - u[0]
        parts = []
        for lev in LEVELS:
            for c in measure.find_contours(np.nan_to_num(psi, nan=0.0 if abs(lev) > 0 else 1), lev):
                if len(c) < 8:
                    continue
                zz = -RMAX + c[:, 0] * h
                xx = -RMAX + c[:, 1] * h
                rr = np.hypot(xx, zz)
                keep = (rr > 0.06) & (rr < RMAX - 0.01)
                if keep.sum() < 8:
                    continue
                xx, zz = xx[keep], zz[keep]
                P = np.c_[S * xx, 0 * xx, S * zz]
                parts.append(tube(P, 0.026, sides=8))
                # arrowheads give the direction of E: sign(x) (-dpsi/dz, dpsi/dx)
                for m in ([len(P) // 2] if len(P) < 120 else [len(P) // 4, 3 * len(P) // 4]):
                    if m < 2 or m > len(P) - 3:
                        continue
                    d = P[m + 1] - P[m - 1]
                    d /= np.linalg.norm(d) + 1e-9
                    ix = int(np.clip(c[keep][m, 1], 1, N - 2)); iz = int(np.clip(c[keep][m, 0], 1, N - 2))
                    gx = psi[iz, ix + 1] - psi[iz, ix - 1]
                    gz = psi[iz + 1, ix] - psi[iz - 1, ix]
                    ex, ez = np.sign(xx[m]) * -gz, np.sign(xx[m]) * gx
                    if np.isfinite(ex) and d[0] * ex + d[2] * ez < 0:
                        d = -d
                    parts.append(arrow(P[m] - 0.18 * d, P[m] + 0.18 * d, r=0.001, head_r=0.09, head_len=0.36))
        self.Ef.set(*concat(parts))
        hp = []
        for a in H_RADII:
            v = float(np.clip(h_eq(a, wt), -1.3, 1.3))
            if abs(v) < 0.08:
                continue
            span = 0.55 * v / a  # arc angle, longer for stronger H
            for phi0 in np.radians([20, 110, 200, 290]):
                ph = np.linspace(phi0, phi0 + span, 16)
                P = np.c_[S * a * np.cos(ph), S * a * np.sin(ph), 0 * ph]
                hp.append(tube(P[:-3], 0.03, sides=8))
                hp.append(arrow(P[-4], P[-1], r=0.001, head_r=0.085, head_len=0.3))
        self.Hf.set(*concat(hp) if hp else (np.zeros((0, 3)), []))
        i = np.cos(wt)
        if abs(i) > 0.1:
            self.cur.set(*concat([arrow([0.32, 0, -0.35 * i], [0.32, 0, 0.35 * i], r=0.025, head_r=0.07, head_len=0.18)]))
        else:
            self.cur.set(np.zeros((0, 3)), [])


if __name__ == "__main__":
    run_frames(DipoleClip)
