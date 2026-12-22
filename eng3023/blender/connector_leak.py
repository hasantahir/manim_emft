"""Video T4-3 (ConnectorLeak), 3D layer: a USB 3.0 connector in the metal back panel of a computer. With one
bond between shell and panel, the noise current leaves a voltage across the gap, which drives the cable as an
antenna; three more bonds cut the voltage, and so the field, to a quarter (-12 dB).

Field: an infinitely thin, long straight cable leaving a large flat conducting panel at a right angle, driven
by the gap voltage, with an outward-travelling current. The exact solution is the spherical TEM wave
E_theta ~ exp(-jkr) / (r sin(theta)), so every electric field line is a circular arc of radius r from the panel
to the cable. The number of lines drawn is proportional to the field. One unit is 2 cm (the connector is drawn
larger); the wavelength at 2.45 GHz is 12.2 cm and the antenna is 12 cm above the connector. The panel edges,
the desk and the antenna do not disturb the field drawn. Overlay: t4_overlays.py::ConnectorLeakOverlay."""

import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bl_common as B  # noqa: E402
import t4_models as P  # noqa: E402
from tl_t4 import FPS, Leak as TL, prog  # noqa: E402

LAM = 6.12  # wavelength, units of 2 cm
ZA = 6.0  # antenna height above the connector (12 cm)
FLOOR = -3.0
SW, SH, GAP, TH = 1.05, 0.44, 0.13, 0.07  # shell width (y) and height (z), gap to the panel, panel thickness
RMAX = 13.5
YP, ZP = 5.6, 12.6  # half width and top of the panel
N_AZ = 16  # azimuths carrying a field line at full amplitude


def arc(r, phi, n=40):
    """Field line of radius r in the half plane at azimuth phi about the cable, from the panel to the cable."""
    th = np.linspace(math.pi / 2, math.asin(min(0.13 / r, 1.0)), n)
    return np.stack([r * np.cos(th), r * np.sin(th) * math.cos(phi), r * np.sin(th) * math.sin(phi)], 1)


class ConnectorLeak(B.Video):
    FPS, END, FADE_OUT = FPS, TL.END, TL.FADE
    FOCAL, DIST, DENOISE, SAMPLES, WORLD = 50.0, 24.0, True, 8, 0.6

    def build(self):
        self.studio(z=FLOOR, sun=2.7, azimuth=-75.0, elevation=48)
        M = P.mats()
        m_pan = B.solid("panel", "#A9B8C0", rough=0.38, metallic=0.55, emit=0.05)
        m_case = B.solid("case", "#455A64", rough=0.5, metallic=0.2, emit=0.03)
        # ---- back panel with a rectangular cut-out round the connector
        hy, hz = SW / 2 + GAP, SH / 2 + GAP
        Y, Z0, Z1 = YP, FLOOR + 0.25, ZP
        for (y0, y1, z0, z1) in ((-Y, Y, hz, Z1), (-Y, Y, Z0, -hz), (-Y, -hy, -hz, hz), (hy, Y, -hz, hz)):
            P.rbox((TH, y1 - y0, z1 - z0), (-TH / 2, (y0 + y1) / 2, (z0 + z1) / 2), m_pan, 0.0)
        P.rbox((9.0, 2 * Y + 0.3, Z1 - Z0 + 0.3), (-4.5 - TH - 0.02, 0, (Z0 + Z1) / 2), m_case, 0.12)
        P.rbox((0.3, 2 * hy + 0.02, 2 * hz + 0.02), (-0.2, 0, 0), M["hole"], 0.0)
        for y in (-3.4, 3.4):
            for x in (-1.2, -7.6):
                P.rbox((0.8, 0.8, 0.26), (x, y, FLOOR + 0.13), M["key"], 0.05)
        # ---- other ports, vents and screws
        for y, z, w, h in ((-2.4, 0.0, 1.05, 0.44), (-2.4, 0.95, 1.05, 0.44), (2.5, 0.35, 1.2, 1.1), (-2.4, 2.1, 1.1, 0.42),
                           (2.5, 1.9, 1.1, 0.42)):
            P.rbox((0.05, w + 0.14, h + 0.14), (0.01, y, z), M["shell"], 0.02)
            P.rbox((0.05, w, h), (0.022, y, z), M["hole"], 0.03)
        for k in range(3):
            y = 2.05 + 0.45 * k
            ring = [(0.03, y + 0.15 * math.cos(a), -0.85 + 0.15 * math.sin(a)) for a in np.linspace(0, 2 * np.pi, 20, endpoint=False)]
            B.static("jack", [B.tube(ring, 0.035, sides=8, closed=True)], M["gold"])
        discs = []
        for i in range(12):
            for j in range(6):
                y, z = -3.6 + 0.3 * i + (0.15 if j % 2 else 0), 3.4 + 0.27 * j
                if abs(y) > 0.7 and y < -0.6:
                    a = np.linspace(0, 2 * np.pi, 6, endpoint=False) + np.pi / 6
                    V = np.stack([0 * a + 0.004, y + 0.115 * np.cos(a), z + 0.115 * np.sin(a)], 1)
                    discs.append((V, [tuple(range(6))]))
        B.static("vents", discs, M["hole"], smooth=False)
        for k in range(4):
            P.rbox((0.04, 0.42, 3.0), (0.01, 1.3 + 0.75 * k, 5.6), M["mid"], 0.02)
        for y in (-Y + 0.3, Y - 0.3):
            for z in (Z0 + 0.3, Z1 - 0.3):
                B.static("screw", [B.sphere((0.0, y, z), 0.11)], M["shell"])
        # ---- connector shell (hollow sleeve), plug overmould and cable
        w = 0.05
        for dz in (-1, 1):
            P.rbox((1.9, SW, w), (0.35, 0, dz * (SH - w) / 2), M["shell"], 0.015)
        for dy in (-1, 1):
            P.rbox((1.9, w, SH), (0.35, dy * (SW - w) / 2, 0), M["shell"], 0.015)
        P.rbox((1.8, SW + 0.36, SH + 0.34), (2.0, 0, 0), M["dark"], 0.14)
        for k in range(4):
            P.rbox((0.14, 0.62 - 0.05 * k, 0.52 - 0.04 * k), (3.0 + 0.2 * k, 0, 0), M["dark"], 0.05)
        B.static("cable", [B.tube([(x, 0, 0) for x in np.linspace(2.6, 60, 60)], 0.15, sides=24)], M["dark"])
        # ---- receiving antenna: swivel base on the panel, rod pointing outwards (parallel to E there)
        m_ant = B.solid("antenna", B.TOTAL, rough=0.4, emit=0.12, coat=0.3)
        B.static("ant_base", [B.tube([(0, 0, ZA), (0.4, 0, ZA)], 0.24, sides=24)], M["gold"])
        B.static("ant", [B.tube([(0.38, 0, ZA), (0.8, 0, ZA), (3.1, 0, ZA), (3.2, 0, ZA)], np.array([0.17, 0.2, 0.15, 0.1]), sides=24)], m_ant)
        # ---- bonds: sprung fingers bridging the gap
        self.m_gold = M["gold"]
        self.bonds = [B.Dyn(f"bond{k}", M["gold"]) for k in range(4)]
        # ---- noise current (amber) and gap field (red)
        self.m_i = B.solid("noise", B.REFLECTED, rough=0.4, emit=0.35)
        self.m_e = B.solid("E", B.E_COLOR, rough=0.45, emit=0.25)
        self.cur, self.eg = B.Dyn("current", self.m_i), B.Dyn("gapE", self.m_e)
        # ---- radiated field
        self.lines, self.heads = B.TubeSet("lines", self.m_e, 260, 40, 8), B.Dyn("heads", self.m_e)
        B.unlit(self.lines.ob)
        B.unlit(self.heads.ob)
        self.m_sheet = B.field_sheet("sheet")
        self.nr, self.nt = 320, 90
        self.sheet = B.Sheet("sheet", self.m_sheet, self.nr, self.nt)
        B.unlit(self.sheet.ob)
        r = 0.35 + (RMAX - 0.35) * np.linspace(0, 1, self.nr)
        th = np.concatenate([np.linspace(0.04, math.pi / 2, self.nt // 2), -np.linspace(math.pi / 2, 0.04, self.nt // 2)])
        self.R, self.T = np.meshgrid(r, th, indexing="ij")
        self.XS = np.stack([self.R * np.cos(self.T), 0 * self.R, self.R * np.sin(self.T)], -1)

    def view(self, t):
        close, near = (66, -44, 6.6, 0.45, 0.0, -0.02, 0, 0.0), (64, -54, 6.3, 0.45, 0.0, -0.02, 0, 0.0)
        return B.keyed(t, [(0.0, (70, -36, 7.4, 0.6, 0.0, 0.0, 0, 0.0)), (4.6, close), (TL.PULL[0], near),
                           (TL.PULL[1], (74, -57, 27.0, 5.0, 0.0, 2.9, 0, -0.03)),
                           (TL.PUSH[0], (72, -66, 27.0, 5.2, 0.0, 2.9, 0, -0.03)),
                           (TL.PUSH[1], (64, -50, 6.5, 0.45, 0.0, -0.02, 0, 0.0)),
                           (TL.PULL2[0], (63, -44, 6.3, 0.45, 0.0, -0.02, 0, 0.0)),
                           (TL.PULL2[1], (73, -58, 27.0, 5.0, 0.0, 2.9, 0, -0.03)),
                           (TL.END + 0.5, (71, -70, 27.0, 5.2, 0.0, 2.9, 0, -0.03))])

    def finger(self, k, g):
        """Sprung contact k (top, right, bottom, left), g = 0..1 as it moves in; crosses from panel to shell."""
        side = [(0, 1), (-1, 0), (0, -1), (1, 0)][k]
        d = np.array([0.0, side[0], side[1]])
        a = np.array([0.0, side[1], side[0]])
        base = SH / 2 if side[1] else SW / 2
        prof = [(0.05, base + GAP + 0.26), (0.05, base + GAP + 0.03), (0.13, base + GAP * 0.55), (0.24, base + 0.04), (0.42, base + 0.04)]
        out = 1.2 * (1 - g)
        P0 = np.array([np.array([x, 0, 0]) + d * (q + out) for x, q in prof])
        # smooth the profile and sweep a flat strip along it
        u = np.linspace(0, len(P0) - 1, 30)
        C = np.stack([np.interp(u, range(len(P0)), P0[:, i]) for i in range(3)], 1)
        for _ in range(3):
            C[1:-1] = (C[:-2] + C[1:-1] + C[2:]) / 3
        hw, th = 0.13, 0.022
        n = np.cross(np.gradient(C, axis=0), a)
        n /= np.linalg.norm(n, axis=1, keepdims=True)
        G = np.stack([C - hw * a - th * n, C + hw * a - th * n, C + hw * a + th * n, C - hw * a + th * n], 1)
        V, F = B.grid_surface(G, closed_v=True)
        m = 4 * (len(C) - 1)
        return V, F + [(0, 1, 2, 3), (m, m + 3, m + 2, m + 1)]

    def update(self, t, geometry=True):
        ph, th, d, tx, ty, tz, sx, sy = self.view(t)
        self.camera(ph, th, dist=d, target=(tx, ty, tz), shift=(sx, sy))
        if not geometry:
            return
        amp = TL.amp(t)
        wt = 2 * math.pi * t / TL.PERIOD
        g3 = prog(t, TL.BONDS)
        self.bonds[0].set_parts([self.finger(0, 1.0)])
        for k in (1, 2, 3):
            self.bonds[k].set_parts([self.finger(k, prog(t, (TL.BONDS[0] + 0.15 * (k - 1), TL.BONDS[1] - 0.15 * (3 - k))))]
                                    if g3 > 0.0 else [])
        # ---- close-up quantities
        close = t < TL.PULL[1] or TL.PUSH[0] < t < TL.PULL2[1]
        on = prog(t, TL.CURRENT)
        cur, eg = [], []
        if close and on > 0.01:
            i = math.sin(wt) * on
            share = [1.0, 0.0, 0.0, 0.0] if g3 <= 0 else [1 - 0.75 * g3] + [0.25 * g3] * 3
            for k, q in enumerate(share):
                if q * abs(i) < 0.03:
                    continue
                side = [(0, 1), (-1, 0), (0, -1), (1, 0)][k]
                dv = np.array([0.0, side[0], side[1]])
                base = SH / 2 if side[1] else SW / 2
                rr = 0.045 * math.sqrt(q)
                L = 0.62 * i
                rr *= min(1.0, abs(L) / 0.36)  # small arrows keep their shape as the current passes zero
                for c, ax in ((np.array([0.62, 0, 0]) + dv * (base + 0.09), np.array([-1.0, 0, 0])),
                              (np.array([0.12, 0, 0]) + dv * (base + GAP + 0.6), dv)):
                    a, b = c - 0.5 * L * ax, c + 0.5 * L * ax
                    cur.append(B.arrow(a, b, r=rr, head_r=2.6 * rr, head_len=min(0.2, 0.55 * abs(L))))
            v = math.cos(wt) * on * amp
            for y, z, dy, dz in [(s * q, u * SH / 2, 0, u) for u in (1, -1) for s in (1, -1) for q in (0.24, 0.42)] + \
                                [(u * SW / 2, s * 0.13, u, 0) for u in (1, -1) for s in (1, -1)]:
                dv = np.array([0.0, dy, dz])
                a = np.array([0.04, y, z]) + 0.005 * dv
                b = a + dv * (GAP - 0.01)
                rr = 0.026 * math.sqrt(abs(v))
                if rr > 0.004:
                    eg.append(B.arrow(*((a, b) if v > 0 else (b, a)), r=rr, head_r=2.3 * rr, head_len=0.07))
        self.cur.set_parts(cur)
        self.eg.set_parts(eg)
        # ---- radiated field (hidden while the camera is at the connector)
        f = prog(t, TL.FIELD) if t < TL.PUSH[1] else 1.0
        vis = 1.0 - prog(t, (TL.PUSH[0] - 0.4, TL.PUSH[0] + 0.8)) + prog(t, (TL.PULL2[0] + 0.6, TL.PULL2[1]))
        front = RMAX * min(1.0, 1.15 * f)
        lines, heads = [], []
        cyc = t / TL.PERIOD
        for m in range(int(2 * cyc) - 8, int(2 * cyc) + 1):
            r = (cyc - m / 2) * LAM  # crests of E: cos(wt - kr) = +1 (m even) or -1 (m odd)
            if f <= 0.02 or vis <= 0.02 or not (1.2 < r < front):
                continue
            edge = min(1.0, (RMAX - r) / 2.0, (r - 1.2) / 0.6) * vis
            for n in range(N_AZ):
                phi = math.pi / 2 + 2 * math.pi * n / N_AZ
                keep = 1.0 if n % 4 == 0 else 1 - g3  # a quarter of the lines remain at -12 dB
                y_, z_ = r * math.cos(phi), r * math.sin(phi)
                if keep < 0.03 or abs(y_) > YP or not (FLOOR + 0.25 < z_ < ZP):  # must end on the panel
                    continue
                rr = 0.036 * keep * edge
                if rr < 0.007:  # thinner than a pixel
                    continue
                A = arc(r, phi)
                lines.append((A, rr))
                j = 16 if m % 2 == 0 else 20
                dr = A[j + 1] - A[j] if m % 2 == 0 else A[j] - A[j + 1]
                dr = dr / np.linalg.norm(dr)
                h = 0.15 * keep * edge
                heads.append(B.arrow(A[j] - 1.4 * h * dr, A[j] + 1.4 * h * dr, r=rr, head_r=h * 0.8, head_len=2.2 * h, sides=10))
        self.lines.set(lines)
        self.heads.set_parts(heads)
        B.hide(self.lines.ob, not lines)
        B.hide(self.heads.ob, not heads)
        k = 2 * math.pi / LAM
        E = np.cos(wt - k * self.R) / (self.R * np.maximum(np.abs(np.sin(self.T)), 0.06))
        al = np.clip(1.5 * amp * vis * np.abs(E), 0, 0.62) * np.clip((RMAX - self.R) / 2.5, 0, 1) * np.clip((front - self.R) / 1.0, 0, 1)
        C = np.empty((*E.shape, 4))
        C[..., :3] = B.lin(B.E_COLOR)[:3]
        C[..., 3] = al
        self.sheet.set(self.XS, C)
        B.hide(self.sheet.ob, f <= 0.02 or vis <= 0.02)

    def labels(self, t):
        return {"panel": (0.0, -2.6, 7.4), "port": (0.0, -1.1, -0.9), "cable": (7.4, 0.0, 0.75), "ant": (1.9, 0.0, ZA + 0.55),
                "gap": (0.0, -SW / 2 - GAP / 2, SH / 2 + GAP / 2), "shell": (0.75, -SW / 2, -SH / 2), "bond": (0.05, 0.0, SH / 2 + GAP + 0.3),
                "current": (0.05, 0.0, SH / 2 + GAP + 0.62),
                "d0": (0.0, -0.9, SH / 2 + 0.35), "d1": (0.0, -0.9, ZA), "dm": (0.0, -0.9, 0.5 * ZA), "plate": (0.0, -1.2, 0.55), "E": (4.2, 0.0, 4.6)}


if __name__ == "__main__":
    B.run(ConnectorLeak)
