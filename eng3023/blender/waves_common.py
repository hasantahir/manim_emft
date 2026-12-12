"""Shared pieces of the Blender plane-wave videos: axes, E and H stems, envelopes and translucent sheets.

Scene axes as in l3_waves.py: physical z (propagation) along Blender +X, physical x (E) up (+Z), physical y
(H) towards the camera (-Y), so x, y, z stay right-handed."""

import numpy as np

import bl_common as B
import tl_waves as TW


def to3d(z, ex=0.0, hy=0.0):
    return np.array([z, -hy, ex], dtype=float)


def fdtd(n_steps, N, init_e=None, source=None):
    """1D Yee scheme at Courant number 1 (as l3_waves.fdtd); H stored as eta*H."""
    E = np.zeros(N + 1) if init_e is None else init_e.copy()
    H = np.zeros(N)
    out_e, out_h = [E.copy()], [np.concatenate([H, [0]])]
    for n in range(n_steps):
        e1, eN = E[1], E[-2]
        H -= E[1:] - E[:-1]
        E[1:-1] -= H[1:] - H[:-1]
        E[0], E[-1] = e1, eN
        if source is not None:
            E[0] = source(n + 1)
        out_e.append(E.copy())
        out_h.append(np.concatenate([H, [H[-1]]]))
    return np.array(out_e), np.array(out_h)


def runs(on):
    """Index ranges [a, b) where `on` is true, padded by one sample each side."""
    out, k, n = [], 0, len(on)
    while k < n:
        if not on[k]:
            k += 1
            continue
        j = k
        while j < n and on[j]:
            j += 1
        out.append((max(k - 1, 0), min(j + 1, n)))
        k = j
    return out


class WaveVideo(B.Video):
    FOCAL, DIST = 48.0, 20.0
    PHI, THETA = 68.0, -72.0
    Z0, Z1 = -TW.L, TW.L
    STEM_EVERY = 1
    AX = 1.4  # length of the short x and y axis arrows at the start of the z axis
    SHIFT = (0.0, 0.035)  # lens shift: moves the picture down, away from the legend

    def build(self):
        m_axis = B.solid("axis", B.AXIS, rough=0.7, emit=0.0)
        o = self.Z0 - 0.3
        B.static("zaxis", [B.arrow(to3d(o), to3d(self.Z1 + 0.5), r=0.022, head_r=0.08, head_len=0.3),
                           B.arrow(to3d(o), to3d(o, ex=self.AX), r=0.018, head_r=0.065, head_len=0.24),
                           B.arrow(to3d(o), to3d(o, hy=self.AX), r=0.018, head_r=0.065, head_len=0.24)], m_axis)
        self.mE = B.solid("E", B.E_COLOR, rough=0.4, emit=0.25)
        self.mH = B.solid("H", B.H_COLOR, rough=0.4, emit=0.25)
        self.sE = B.glass("sheetE", B.E_COLOR, face=0.22, edge=0.3, emit=0.3)
        self.sH = B.glass("sheetH", B.H_COLOR, face=0.22, edge=0.3, emit=0.3)
        self.dE, self.dH = B.Dyn("Efield", self.mE), B.Dyn("Hfield", self.mH)
        self.rE, self.rH = B.Dyn("Esheet", self.sE, smooth=False), B.Dyn("Hsheet", self.sH, smooth=False)

    def draw(self, zs, ev, hv, stem_idx=None, eps=2e-3):
        zs, ev, hv = map(np.asarray, (zs, ev, hv))
        stem_idx = range(0, len(zs), self.STEM_EVERY) if stem_idx is None else stem_idx
        for vals, key, dyn, sheet in ((ev, "ex", self.dE, self.rE), (hv, "hy", self.dH, self.rH)):
            parts, sV, sF = [], [], []
            for i in stem_idx:
                if abs(vals[i]) > 0.03:
                    parts.append(B.tube([to3d(zs[i]), to3d(zs[i], **{key: vals[i]})], 0.015, sides=6, caps=False))
            for a, b in runs(np.abs(vals) > eps):
                if b - a < 2:
                    continue
                pts = np.array([to3d(z, **{key: v}) for z, v in zip(zs[a:b], vals[a:b])])
                parts.append(B.tube(pts, 0.05, sides=10))
                base = np.array([to3d(z) for z in zs[a:b]])
                off = len(sV) * 0
                V = np.vstack([base, pts])
                n = b - a
                F = [(i, i + 1, n + i + 1, n + i) for i in range(n - 1)]
                sV.append((V, F))
            dyn.set_parts(parts)
            sheet.set_parts(sV)

    def labels(self, t):
        o = self.Z0 - 0.3
        return {"z": to3d(self.Z1 + 0.85), "x": to3d(o, ex=self.AX + 0.3), "y": to3d(o, hy=self.AX + 0.35)}
