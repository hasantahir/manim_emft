"""Video 57 (HalfWaveDipole), 3D layer: the standing-wave current on a lambda/2 wire, and the 3D power
pattern built from N elements, sharper than the short dipole's. Overlay: l6_overlays.py::HalfWaveDipoleOverlay."""

import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bl_common as B  # noqa: E402
import tl_dipoles as TL  # noqa: E402

WX, HL = -4.4, 2.3  # wire position and half length (scene units)
PC, PR = np.array([2.5, 0.0, 0.0]), 2.5  # pattern centre and radius


def cut(fn, n=361):
    th = np.linspace(0, 2 * math.pi, n)
    return np.array([PC + PR * fn(t) * np.array([math.sin(t), 0, math.cos(t)]) for t in th])


class HalfWaveDipole(B.Video):
    FPS, END, FADE_OUT = TL.FPS, TL.HW_END, TL.HW_FADE
    FOCAL, DIST = 48.0, 20.0

    def build(self):
        self.m_cu = B.solid("copper", B.COPPER, rough=0.35, metallic=0.6, emit=0.05)
        self.m_bar = B.solid("bars", "#1A1A1A", rough=0.5, emit=0.0)
        self.m_env = B.solid("env", "#616161", rough=0.6, emit=0.1)
        self.m_short = B.solid("short", "#616161", rough=0.6, emit=0.1)
        self.m_cut = B.solid("cut", B.PURPLE, rough=0.4, emit=0.3)
        self.m_pat = B.glass("pattern", B.PURPLE, face=0.5, edge=0.9)
        self.m_hp = B.solid("hp", B.REFLECTED, rough=0.5, emit=0.3)
        B.static("wire", [B.tube([(WX, 0, s * 0.07), (WX, 0, s * HL)], 0.05) for s in (1, -1)], self.m_cu)
        zs = np.linspace(-HL, HL, 41)
        env = []
        for sg in (1, -1):
            P = np.array([(WX + sg * 1.1 * math.cos(math.pi / 2 * z / HL), 0, z) for z in zs])
            for k in range(0, 40, 2):
                env.append(B.tube(P[k:k + 2], 0.014, sides=6))
        B.static("env", env, self.m_env)
        P = cut(lambda t: math.sin(t) ** 2)
        B.static("short", [B.tube(P[k:k + 4], 0.018, sides=6) for k in range(0, 360, 7)], self.m_short)
        hp = []
        for a in (51, 129, -51, -129):
            d = np.array([math.sin(math.radians(a)), 0, math.cos(math.radians(a))])
            for k in range(10):
                hp.append(B.tube([PC + d * (0.27 * k), PC + d * (0.27 * k + 0.15)], 0.018, sides=6))
        B.static("hp", hp, self.m_hp)
        self.bars, self.cutd, self.pat = B.Dyn("bars", self.m_bar), B.Dyn("cut", self.m_cut), B.Dyn("pat", self.m_pat)
        self._cache = {}

    def pattern(self, N):
        if N not in self._cache:
            F = TL.halfwave_field(N)
            th = np.linspace(0.01, math.pi - 0.01, 60)
            f = np.array([F(t) ** 2 for t in th])
            ph = np.linspace(0, 2 * math.pi, 73)
            X = np.array([[PC + PR * fi * np.array([math.sin(t) * math.cos(p), math.sin(t) * math.sin(p), math.cos(t)])
                           for p in ph] for t, fi in zip(th, f)])
            self._cache[N] = (B.grid_surface(X), cut(lambda t: F(t) ** 2))
        return self._cache[N]

    def update(self, t, geometry=True):
        self.camera(80.0, -90.0)
        if not geometry:
            return
        a = math.cos(TL.pw(t, TL.HW_T))
        bars = []
        for z in np.linspace(-HL + 0.15, HL - 0.15, 15):
            v = 1.1 * math.cos(math.pi / 2 * z / HL) * a
            if abs(v) > 0.03:
                bars.append(B.tube([(WX, 0, z), (WX + v, 0, z)], 0.022, sides=6))
        self.bars.set_parts(bars)
        B.fade_material(self.m_env, B.progress(t, TL.HW_INTRO))
        B.fade_material(self.m_short, B.progress(t, TL.HW_SHORT_IN))
        ap = B.progress(t, TL.HW_PAT_IN)
        B.fade_material(self.m_cut, ap)
        B.fade_material(self.m_pat, ap)
        B.fade_material(self.m_hp, B.progress(t, TL.HW_HP_IN))
        surf, c = self.pattern(TL.hw_n(t))
        self.pat.set(*surf)
        self.cutd.set(*B.tube(c, 0.04, sides=8))

    def state(self, t):
        return (round(TL.pw(t, TL.HW_T), 5), TL.hw_n(t),
                *(round(B.progress(t, s), 4) for s in (TL.HW_INTRO, TL.HW_SHORT_IN, TL.HW_PAT_IN, TL.HW_HP_IN)))

    def labels(self, t):
        return {"I": (WX, 0, HL + 0.45), "lam": (WX - 1.75, 0, 0)}


if __name__ == "__main__":
    B.run(HalfWaveDipole)
