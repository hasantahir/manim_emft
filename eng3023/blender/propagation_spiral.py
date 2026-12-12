"""Video 25 (PropagationSpiral), 3D layer: the phasor exp(-gamma z) at every z as a helix (beta turns it,
alpha shrinks it); its real part, the field, is its shadow on the vertical plane.
Overlay: l3_overlays.py::PropagationSpiralOverlay."""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bl_common as B  # noqa: E402
import tl_spiral as TL  # noqa: E402


def pt(z, re, im):
    return np.array([z, -im, re], dtype=float)  # Re up, Im towards the viewer


class PropagationSpiral(B.Video):
    FPS, END, FADE_OUT = TL.FPS, TL.END, TL.FADE_OUT
    FOCAL, DIST = 51.0, 20.0

    def build(self):
        m_axis = B.solid("axis", B.AXIS, rough=0.7, emit=0.0)
        o = TL.Z0 - 0.3
        B.static("zaxis", [B.arrow(pt(o, 0, 0), pt(TL.Z1 + 0.5, 0, 0), r=0.022, head_r=0.08, head_len=0.3),
                           B.arrow(pt(o, 0, 0), pt(o, 1.6, 0), r=0.018, head_r=0.065, head_len=0.24),
                           B.arrow(pt(o, 0, 0), pt(o, 0, 1.6), r=0.018, head_r=0.065, head_len=0.24)], m_axis)
        self.m_hx = B.solid("helix", B.INCIDENT, rough=0.4, emit=0.15)
        self.m_sp = B.solid("spokes", "#757575", rough=0.6, emit=0.1)
        self.m_sh = B.solid("shadow", B.E_COLOR, rough=0.4, emit=0.25)
        self.m_env = B.solid("env", B.E_COLOR, rough=0.5, emit=0.25)
        self.m_pl = B.glass("plane", B.DIELECTRIC, face=0.3, edge=0.35, emit=0.1)
        self.hx, self.sp = B.Dyn("helix", self.m_hx), B.Dyn("spokes", self.m_sp)
        self.sh, self.env = B.Dyn("shadow", self.m_sh), B.Dyn("env", self.m_env)
        c = [pt(TL.Z0, -1.7, 0), pt(TL.Z1, -1.7, 0), pt(TL.Z1, 1.7, 0), pt(TL.Z0, 1.7, 0)]
        self.plane = B.static("plane", [(np.array(c), [(0, 1, 2, 3)])], self.m_pl, smooth=False)
        self.zs = np.linspace(TL.Z0, TL.Z1, 600)

    def phasor(self, z, tw, al):
        d = z - TL.Z0
        return TL.R * np.exp(-al * d) * np.exp(1j * (2 * np.pi * tw / 2.0 - TL.BETA * d))

    def update(self, t, geometry=True):
        self.camera(72.0, -68.0)
        if not geometry:
            return
        tw, al = TL.pw(t, TL.T), TL.pw(t, TL.ALPHA)
        a_hx = B.progress(t, TL.HELIX_IN)
        a_sh = B.progress(t, TL.SHADOW_IN)
        a_env = B.progress(t, TL.ENV_IN)
        for m, a in ((self.m_hx, a_hx), (self.m_sp, 0.7 * a_hx), (self.m_sh, a_sh), (self.m_pl, a_sh),
                     (self.m_env, a_env)):
            B.fade_material(m, a)
        v = self.phasor(self.zs, tw, al)
        self.hx.set(*B.tube([pt(z, c.real, c.imag) for z, c in zip(self.zs, v)], 0.045, sides=10))
        sp = []
        for z in np.linspace(TL.Z0, TL.Z1, 24):
            c = self.phasor(z, tw, al)
            if abs(c) > 0.05:
                sp.append(B.tube([pt(z, 0, 0), pt(z, c.real, c.imag)], 0.014, sides=6))
        self.sp.set_parts(sp)
        self.sh.set(*(B.tube([pt(z, c.real, 0) for z, c in zip(self.zs, v)], 0.045, sides=10) if a_sh > 0 else ([], [])))
        if a_env > 0:
            env = TL.R * np.exp(-al * (self.zs - TL.Z0))
            parts = []
            for s in (1, -1):
                for k in range(0, len(self.zs) - 8, 16):
                    parts.append(B.tube([pt(z, s * e, 0) for z, e in zip(self.zs[k:k + 9], env[k:k + 9])], 0.02,
                                        sides=6))
            self.env.set_parts(parts)
        else:
            self.env.set([], [])

    def state(self, t):
        return (round(TL.pw(t, TL.T), 6), round(TL.pw(t, TL.ALPHA), 6),
                *(round(B.progress(t, s), 4) for s in (TL.HELIX_IN, TL.SHADOW_IN, TL.ENV_IN)))

    def labels(self, t):
        return {"z": pt(TL.Z1 + 0.85, 0, 0), "re": pt(TL.Z0 - 0.3, 1.85, 0), "im": pt(TL.Z0 - 0.3, 0, 1.95)}


if __name__ == "__main__":
    B.run(PropagationSpiral)
