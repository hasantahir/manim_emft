"""Video 28 (ReflectionWall), 3D layer: a plane wave meets a metal wall head on. The current that H drives in
the surface radiates the reflected wave; E and H settle into a standing wave with E zero and H doubled at the
wall. Fields and axes: tl_reflection.py. Overlay: l3_overlays.py::ReflectionWallOverlay.

The fields of a plane wave are the same at every point of a plane z = constant, so they are drawn along one
line only; the current is drawn over the whole wall."""

import os
import shutil
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bl_common as B  # noqa: E402
import tl_reflection as TL  # noqa: E402

W, H, TH = 5.6, 4.9, 0.5  # wall: width (y), height (x), thickness (z)
FLOOR = -H / 2


def to3d(z, ex=0.0, hy=0.0):
    return np.array([z, -hy, ex], dtype=float)


def box(lo, hi):
    (x0, y0, z0), (x1, y1, z1) = lo, hi
    V = np.array([(x, y, z) for x in (x0, x1) for y in (y0, y1) for z in (z0, z1)], float)
    return V, [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]


class ReflectionWall(B.Video):
    FPS, END, FADE_OUT = TL.FPS, TL.END, TL.FADE
    FOCAL, DENOISE, SAMPLES, WORLD = 48.0, True, 6, 0.6

    def build(self):
        self.studio(z=FLOOR, sun=2.7, azimuth=-130.0, elevation=50)
        m_metal = B.solid("metal", "#A3B1BA", rough=0.42, metallic=0.45, emit=0.06)
        m_axis = B.solid("axis", B.AXIS, rough=0.7, emit=0.0)
        B.static("wall", [box((0.0, -W / 2, FLOOR), (TH, W / 2, H / 2))], m_metal, smooth=False)
        B.unlit(B.static("zaxis", [B.arrow(to3d(-TL.L - 0.4), to3d(-0.02), r=0.02, head_r=0.02, head_len=0.05)], m_axis))
        self.mE, self.mH = B.solid("E", B.E_COLOR, rough=0.45, emit=0.06), B.solid("H", B.H_COLOR, rough=0.45, emit=0.06)
        self.mI = B.solid("I", "#E07B00", rough=0.45, emit=0.06)
        self.eE, self.eH = B.glass("envE", B.E_COLOR, 0.55, 0.7, 0.2), B.glass("envH", B.H_COLOR, 0.55, 0.7, 0.2)
        self.dE, self.dH = B.Dyn("Efield", self.mE), B.Dyn("Hfield", self.mH)
        self.dI, self.dHs = B.Dyn("current", self.mI), B.Dyn("Hwall", self.mH)
        z = np.linspace(-TL.L, 0, 181)
        k = 2 * np.pi / TL.LAM
        env = []
        for m, key, a in ((self.eE, "ex", 2 * TL.E0 * np.abs(np.sin(k * z))), (self.eH, "hy", 2 * TL.E0 * np.abs(np.cos(k * z)))):
            env.append(B.unlit(B.static("env" + key, [B.tube([to3d(q, **{key: s * v}) for q, v in zip(z, a)], 0.022, sides=6)
                                                     for s in (1, -1)], m)))
        for o in (self.dE, self.dH, self.dHs, self.dI):
            B.unlit(o.ob)
        self.z = z

    def configure(self, samples):
        super().configure(samples)
        self.sc.cycles.denoising_quality, self.sc.cycles.denoising_prefilter = "BALANCED", "FAST"  # 2.5 times faster

    def view(self, t):
        side, front = (69, -112, 18.0, -4.0, 0, -0.25), (70, -146, 15.0, -1.6, 0, -0.25)
        return B.keyed(t, [(0.0, (69, -106, 18.0, -4.0, 0, -0.25)), (TL.STEADY, side), (TL.TURN[0], side), (TL.TURN[1], front)])

    def render_frame(self, t, path):
        """Once the wave is steady and the camera is still, every period looks the same: reuse those frames."""
        still = TL.ENV[1] <= t < TL.TURN[0] or t >= TL.TURN[1] + 1e-6
        key = (t >= TL.TURN[1], round((t % TL.PERIOD) * TL.FPS)) if still else None
        done = self.__dict__.setdefault("done", {})
        if key in done:
            shutil.copyfile(done[key], path)
            return
        super().render_frame(t, path)
        if key is not None:
            done[key] = path

    def update(self, t, geometry=True):
        ph, th, d, x, y, zt = self.view(t)
        self.camera(ph, th, dist=d, target=(x, y, zt))
        if not geometry:
            return
        z = self.z
        e, h = TL.fields(z, t)
        for v, key, dyn in ((e, "ex", self.dE), (h, "hy", self.dH)):
            parts = []
            on = np.nonzero(np.abs(v) > 4e-3)[0]
            if len(on) > 2:
                a, b = max(on[0] - 1, 0), min(on[-1] + 2, len(z))
                parts.append(B.tube([to3d(q, **{key: w}) for q, w in zip(z[a:b], v[a:b])], 0.042, sides=10))
            for i in range(0, len(z), 9):  # one arrow every tenth of a wavelength
                if abs(v[i]) > 0.12:
                    parts.append(B.arrow(to3d(z[i]), to3d(z[i], **{key: v[i]}), r=0.024, head_r=0.075, head_len=0.2, sides=10))
            dyn.set_parts(parts)
        env = B.progress(t, TL.ENV) * (1 - B.progress(t, TL.ENV_OUT))
        B.fade_material(self.eE, env)
        B.fade_material(self.eH, env)
        # surface current over the wall, along E; and H just outside it in the last part
        j = TL.current(t)
        cur, hw = [], []
        s = B.progress(t, TL.TURN)
        for y in np.linspace(-2.2, 2.2, 5):
            for x in (-1.5, 0.0, 1.5):
                if abs(j) > 0.06:
                    a = 0.62 * j / (2 * TL.E0)
                    r = 0.05
                    cur.append(B.arrow((-0.07, y, x - a), (-0.07, y, x + a), r=r, head_r=0.13, head_len=0.26, sides=12))
        if s > 0.02 and abs(j) > 0.06:
            for x in (-0.75, 0.75):
                for y in np.linspace(-1.65, 1.65, 4):
                    a = 0.45 * s * j / (2 * TL.E0)
                    hw.append(B.arrow((-0.1, y + a, x), (-0.1, y - a, x), r=0.035, head_r=0.1, head_len=0.2, sides=12))
        self.dI.set_parts(cur)
        self.dHs.set_parts(hw)

    def labels(self, t):
        return {"E": to3d(-7.9, ex=2.15), "H": to3d(-7.9, hy=2.2), "metal": (TH / 2, -1.7, H / 2 + 0.4), "z": to3d(-TL.L - 0.75)}


if __name__ == "__main__":
    B.run(ReflectionWall)
