"""ENG3023 Part 3 (plane waves): how a wave forms and what it carries, ~30 s each.

    uv run manim -qh --format=mp4 eng3023/l3_waves.py LeapfrogWave
    uv run manim -qh --format=mp4 eng3023/l3_waves.py WaveEquationBeads
    uv run manim -qh --format=mp4 eng3023/l3_waves.py TravellingWave
    uv run manim -qh --format=mp4 eng3023/l3_waves.py IntrinsicImpedance
    uv run manim -qh --format=mp4 eng3023/l3_waves.py PoyntingVector

Axes in the 3D scenes: physical z (propagation) is drawn to the right,
physical x (E) upwards and physical y (H) towards the viewer, so x, y, z
stay right-handed. LeapfrogWave is a genuine 1D FDTD (Yee) simulation of
dE_x/dt = -(1/eps) dH_y/dz and dH_y/dt = -(1/mu) dE_x/dz at Courant number 1.
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from manim import *  # noqa: E402,F403

import style as S  # noqa: E402
from common import Base, Base3D, live_number  # noqa: E402

S.setup()

ETA0 = 376.73
C0 = 2.998e8


def to3d(z, ex=0.0, hy=0.0):
    """Physical (x, y, z) components to scene coordinates: z right, x up, y towards the viewer."""
    return np.array([z, -hy, ex])


def axes3d(z0=-6.3, z1=6.3, scene=None):
    g = VGroup(Arrow3D(to3d(z0), to3d(z1 + 0.4), color=S.MUTED, thickness=0.01, height=0.25, base_radius=0.06))
    lab = VGroup(S.M("z", size=34, color=S.MUTED).move_to(to3d(z1 + 0.75)),
                 S.M("x", size=34, color=S.E_COLOR).move_to(to3d(z0, ex=1.75)),
                 S.M("y", size=34, color=S.H_COLOR).move_to(to3d(z0, hy=1.75)))
    if scene is not None:
        scene.add_fixed_orientation_mobjects(*lab)
    return g, lab


def stems(zs, ev, hv, sE=1.0, sH=1.0, sw=2.2, curves=True):
    g = VGroup()
    for z, e, h in zip(zs, ev, hv):
        if abs(e) > 1e-3:
            g.add(Line(to3d(z), to3d(z, ex=sE * e), color=S.E_COLOR, stroke_width=sw))
        if abs(h) > 1e-3:
            g.add(Line(to3d(z), to3d(z, hy=sH * h), color=S.H_COLOR, stroke_width=sw))
    if curves:
        for vals, col, key, sc in ((ev, S.E_COLOR, "ex", sE), (hv, S.H_COLOR, "hy", sH)):
            # draw the envelope only where the field is non-zero, so it never paints over the axis
            on = np.abs(np.asarray(vals)) > 2e-3
            k = 0
            while k < len(zs):
                if not on[k]:
                    k += 1
                    continue
                j = k
                while j < len(zs) and on[j]:
                    j += 1
                a, b = max(k - 1, 0), min(j + 1, len(zs))
                if b - a >= 2:
                    pts = [to3d(z, **{key: sc * v}) for z, v in zip(zs[a:b], vals[a:b])]
                    g.add(VMobject(stroke_color=col, stroke_width=4).set_points_smoothly(pts))
                k = j
    return g


def legend3d(scene):
    lg = VGroup(S.M(r"\vec{E} = E_x\,\hat{x}", size=34, color=S.E_COLOR),
                S.M(r"\vec{H} = H_y\,\hat{y}", size=34, color=S.H_COLOR)).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
    lg.to_corner(UL, buff=0.45)
    scene.add_fixed_in_frame_mobjects(lg)
    return lg


# ================================================================== 20
def fdtd(n_steps, N, init_e=None, source=None):
    """1D Yee scheme, Courant number 1 (exact in 1D); H stored as eta*H so both share units."""
    E = np.zeros(N + 1) if init_e is None else init_e.copy()
    H = np.zeros(N)
    out_e, out_h = [E.copy()], [np.concatenate([H, [0]])]
    for n in range(n_steps):
        e1, eN = E[1], E[-2]
        H -= E[1:] - E[:-1]
        E[1:-1] -= H[1:] - H[:-1]
        E[0], E[-1] = e1, eN  # first-order absorbing ends (exact for Courant number 1)
        if source is not None:
            E[0] = source(n + 1)
        out_e.append(E.copy())
        out_h.append(np.concatenate([H, [H[-1]]]))
    return np.array(out_e), np.array(out_h)


class LeapfrogWave(Base3D):
    """A changing E drives H, which drives E further on: the fields propagate as a wave."""

    def construct(self):
        self.set_camera_orientation(phi=68 * DEGREES, theta=-72 * DEGREES, zoom=0.8)
        L, N = 6.0, 300
        z = np.linspace(-L, L, N + 1)
        dz = z[1] - z[0]
        idx = np.arange(0, N + 1, 5)
        ax, labs = axes3d(-L, L, self)
        lg = legend3d(self)
        self.add(ax, labs)

        # 1) a burst of E with no H splits into two waves
        e0 = 1.5 * np.exp(-(z / 0.45) ** 2)
        hist_e, hist_h = fdtd(int(4.6 / dz), N, init_e=e0)
        n = ValueTracker(0)

        def draw(he, hh):
            def f():
                k = int(n.get_value())
                return stems(z[idx], he[k][idx], hh[k][idx], sE=1.0, sH=1.0)
            return f

        fld = always_redraw(draw(hist_e, hist_h))
        self.add(fld)
        self.say(r"A burst of $\vec{E}$ appears. As it changes, Faraday's law creates $\vec{H}$ beside it.",
                 extra=[FadeIn(lg)], hold=0.5)
        self.play(n.animate.set_value(12), run_time=2.0, rate_func=linear)
        self.say(r"The changing $\vec{H}$ creates $\vec{E}$ further on (Amp\`ere--Maxwell): each field regenerates the other.")
        self.play(n.animate.set_value(len(hist_e) - 1), run_time=6, rate_func=linear)
        self.remove(fld)

        # 2) driven steadily from the left: a continuous plane wave
        lam = 3.0
        src = lambda k: 1.2 * np.sin(TAU * k * dz / lam) * min(1.0, k * dz / lam)  # noqa: E731
        hist_e2, hist_h2 = fdtd(int(15.0 / dz), N, source=src)
        n.set_value(0)
        fld2 = always_redraw(draw(hist_e2, hist_h2))
        self.add(fld2)
        self.say(r"Driven steadily, the fields settle into a plane wave travelling along $+z$.")
        self.play(n.animate.set_value(int(9 / dz)), run_time=6, rate_func=linear)
        self.say(r"$E_x$ and $H_y$ are in phase and at right angles: neither can exist alone.")
        self.play(n.animate.set_value(len(hist_e2) - 1), run_time=5, rate_func=linear)
        self.wait(1)
        self.end()


# ================================================================== 21
class WaveEquationBeads(Base):
    """Curvature in z drives acceleration in t: the wave equation, bead by bead."""

    def construct(self):
        u = 1.0
        t = ValueTracker(0.0)
        zs = np.linspace(-6.5, 6.5, 53)
        Y0 = 0.3

        def f(x):
            return 1.4 * np.exp(-((x + 3.0) / 0.9) ** 2)

        def E(x, tt):
            return f(x - u * tt)

        def curv(x, tt, h=1e-3):
            return (E(x + h, tt) - 2 * E(x, tt) + E(x - h, tt)) / h**2

        axis = Line([-7, Y0, 0], [7, Y0, 0], color=S.FAINT, stroke_width=2)
        zl = S.M("z", size=32, color=S.MUTED).next_to(axis, RIGHT, buff=0.1).shift(LEFT * 0.4 + UP * 0.25)

        def string():
            tt = t.get_value()
            xs = np.linspace(-7, 7, 300)
            return VMobject(stroke_color=S.E_COLOR, stroke_width=3, stroke_opacity=0.5).set_points_smoothly(
                [[x, Y0 + E(x, tt), 0] for x in xs])

        def beads():
            tt = t.get_value()
            return VGroup(*[Dot([x, Y0 + E(x, tt), 0], radius=0.07, color=S.E_COLOR) for x in zs])

        acc_on = ValueTracker(0.0)

        def accel():
            g = VGroup()
            if acc_on.get_value() < 0.5:
                return g
            tt = t.get_value()
            for x in zs:
                a = 0.35 * u * u * curv(x, tt)
                if abs(a) < 0.05:
                    continue
                p = np.array([x, Y0 + E(x, tt), 0])
                g.add(Arrow(p, p + UP * a, buff=0, color=S.TOTAL, stroke_width=4, tip_length=0.14,
                            max_tip_length_to_length_ratio=0.4))
            return g

        eq = S.bg(S.M(r"\frac{\partial^2 E_x}{\partial t^2}", "=", r"\frac{1}{\mu\varepsilon}",
                      r"\frac{\partial^2 E_x}{\partial z^2}", size=46)).to_corner(UL, buff=0.45)
        st, bd, ac = always_redraw(string), always_redraw(beads), always_redraw(accel)
        self.play(Create(axis), FadeIn(zl), FadeIn(st), FadeIn(bd), run_time=1.5)
        self.say(r"Think of the field values $E_x(z)$ as beads on a string.", extra=[FadeIn(eq)], hold=1.0)
        self.add(ac)
        acc_on.set_value(1)
        self.say(r"Right side: the curvature $\partial^2 E_x/\partial z^2$ at each bead (green arrows).",
                 extra=[eq[4].animate.set_color(S.TOTAL)], hold=1.5)
        self.say(r"Left side: that curvature sets each bead's acceleration. Bent down, it accelerates down.",
                 extra=[eq[1].animate.set_color(S.TOTAL)], hold=1.0)
        self.play(t.animate.set_value(3.0), run_time=5, rate_func=linear)
        self.say(r"Each bead only moves up and down, yet the shape travels at $u = 1/\sqrt{\mu\varepsilon}$.")
        self.play(t.animate.set_value(6.0), run_time=5, rate_func=linear)
        uval = S.bg(S.M(r"u = \frac{1}{\sqrt{\mu_0\varepsilon_0}} = 3\times10^8\ \text{m/s in free space}", size=38))
        uval.next_to(eq, DOWN, aligned_edge=LEFT, buff=0.3)
        self.say(r"In free space this speed is the speed of light.", extra=[FadeIn(uval)], hold=2.5)
        self.end()


# ================================================================== 22
class TravellingWave(Base):
    """A point of constant phase moves at u = omega/beta; lambda = 2 pi / beta. Exercise L3.3."""

    def construct(self):
        t = ValueTracker(0.0)
        lam, T = 3.0, 1.5  # scene units; u = 2 per second
        beta, om = TAU / lam, TAU / T
        ax = Axes(x_range=[0, 12, 1], y_range=[-1.3, 1.3, 1], x_length=12, y_length=3.0,
                  axis_config={"color": S.MUTED, "stroke_width": 2, "include_ticks": False})
        ax.shift(DOWN * 0.1)
        zl = S.M("z", size=32, color=S.MUTED).next_to(ax.x_axis, RIGHT, buff=0.1)
        wave = always_redraw(lambda: ax.plot(lambda z: np.cos(om * t.get_value() - beta * z), x_range=[0, 12, 0.02],
                                             color=S.E_COLOR, stroke_width=4))
        expr = S.bg(S.M(r"E_x = E_0\cos(\omega t - \beta z)", size=42)).to_corner(UL, buff=0.45)

        self.play(Create(ax), FadeIn(zl), run_time=1.0)
        self.add(wave)
        self.say(r"A forward wave: the whole pattern slides towards $+z$.", extra=[FadeIn(wave), FadeIn(expr)])
        self.play(t.animate.set_value(1.5), run_time=3, rate_func=linear)

        z_c = lambda: (om * t.get_value() - TAU * 1) / beta  # noqa: E731  (a crest, phase = 2 pi)
        crest = always_redraw(lambda: Dot(ax.c2p(z_c() % 12, 1.0), radius=0.1, color=S.INK).set_z_index(5))
        self.add(crest)
        ph = S.bg(S.M(r"\omega t - \beta z = \text{const} \;\Rightarrow\; u = \frac{dz}{dt} = \frac{\omega}{\beta}",
                      size=38)).next_to(expr, DOWN, aligned_edge=LEFT, buff=0.25)
        self.say(r"Ride one crest: its phase stays constant, so it moves at $u = \omega/\beta$.",
                 extra=[FadeIn(crest), FadeIn(ph)])
        self.play(t.animate.set_value(3.75), run_time=4.5, rate_func=linear)

        # freeze and bracket a wavelength between neighbouring crests
        crest.clear_updaters()
        t0 = t.get_value()
        zc = (om * t0 - TAU) / beta % 12
        z1 = zc + lam if zc + lam < 12 else zc - lam
        a, b = sorted([zc, z1])
        br = BraceBetweenPoints(ax.c2p(a, 1.15), ax.c2p(b, 1.15), direction=UP, color=S.INK)
        bl = S.M(r"\lambda = \frac{2\pi}{\beta}", size=36).next_to(br, UP, buff=0.1)
        self.say(r"Neighbouring crests are $2\pi/\beta$ apart: the wavelength.", extra=[FadeIn(br), FadeIn(bl)], hold=1.5)

        f, lm = 5e9, 0.03
        b_ = TAU / lm
        u_ = f * lm
        er = (C0 / u_) ** 2
        eta = ETA0 / np.sqrt(er)
        ex = VGroup(
            S.T(r"Exercise L3.3: $f = 5$ GHz, $\lambda = 3$ cm", 32),
            S.M(rf"\beta = \frac{{2\pi}}{{\lambda}} = {b_:.0f}\ \text{{rad/m}}, \quad u = f\lambda = {u_ / 1e8:.1f}\times10^8\ \text{{m/s}}",
                size=34),
            S.M(rf"\varepsilon_r = (c/u)^2 = {er:.1f}, \quad \eta = \frac{{\eta_0}}{{\sqrt{{\varepsilon_r}}}} = {eta:.0f}\ \Omega",
                size=34),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.18)
        exb = S.bg(ex).to_corner(UR, buff=0.4)
        self.play(FadeOut(br), FadeOut(bl), run_time=0.8)
        self.say(r"Exercise L3.3: read $\beta$ and $u$ from the expression, then $\varepsilon_r$ and $\eta$.",
                 extra=[FadeOut(ph), FadeIn(exb)], hold=6.0)
        self.end()


# ================================================================== 23
class IntrinsicImpedance(Base3D):
    """E/H = eta at every z; raising eps_r to 4 halves eta (and the wavelength)."""

    def construct(self):
        self.set_camera_orientation(phi=68 * DEGREES, theta=-72 * DEGREES, zoom=0.8)
        t = ValueTracker(0.0)
        er = ValueTracker(1.0)
        L = 6.0
        zs = np.linspace(-L, L, 97)
        ax, labs = axes3d(-L, L, self)
        lg = legend3d(self)
        self.add(ax, labs)
        E0, LAM0, T = 1.1, 4.0, 2.0

        def fields():
            k = TAU * np.sqrt(er.get_value()) / LAM0
            ev = E0 * np.cos(TAU * t.get_value() / T - k * (zs + L))
            hv = ev * np.sqrt(er.get_value()) * 0.75  # H drawn to scale: H = E / eta, eta = eta0 / sqrt(eps_r)
            return stems(zs, ev, hv)

        fld = always_redraw(fields)
        self.add(fld)
        self.say(r"In a plane wave $\vec{E}$ and $\vec{H}$ rise and fall together.", extra=[FadeIn(lg)])
        self.play(t.animate.set_value(3.0), run_time=4, rate_func=linear)

        eqn = S.M(r"\eta = \frac{E_x}{H_y} = \sqrt{\frac{\mu}{\varepsilon}}", size=40)
        eqn.to_corner(UR, buff=0.45).shift(LEFT * 0.9)
        erl = S.M(r"\varepsilon_r =", size=38).next_to(eqn, DOWN, aligned_edge=LEFT, buff=0.3)
        etl = S.M(r"\eta =", size=38).next_to(erl, DOWN, aligned_edge=LEFT, buff=0.2)
        for m in (eqn, erl, etl):
            self.add_fixed_in_frame_mobjects(m)
            m.set_opacity(0)
        self.say(r"Their ratio is the same at every point: the intrinsic impedance $\eta$.",
                 extra=[eqn.animate.set_opacity(1), erl.animate.set_opacity(1), etl.animate.set_opacity(1),
                        t.animate(rate_func=linear).set_value(4.2)])
        ern = live_number(self, erl, lambda: er.get_value(), places=1)
        etn = live_number(self, etl, lambda: ETA0 / np.sqrt(er.get_value()), places=0, suffix=r"\Omega")
        self.add_fixed_in_frame_mobjects(ern, etn)
        self.play(t.animate.set_value(6.0), run_time=3, rate_func=linear)
        self.say(r"In a dielectric with $\varepsilon_r = 4$: $\eta$ halves, so for the same $E$ the field $H$ doubles.")
        self.play(er.animate.set_value(4.0), t.animate.set_value(9.0), run_time=5, rate_func=linear)
        self.play(t.animate.set_value(12.0), run_time=4, rate_func=linear)
        self.say(r"The wavelength halves too, because $u = c/\sqrt{\varepsilon_r}$.")
        self.play(t.animate.set_value(15.0), run_time=4, rate_func=linear)
        self.end()


# ================================================================== 24
class PoyntingVector(Base3D):
    """S = E x H points along +z; its time average is E0^2 / (2 eta)."""

    def construct(self):
        self.set_camera_orientation(phi=68 * DEGREES, theta=-72 * DEGREES, zoom=0.8)
        t = ValueTracker(0.0)
        L = 6.0
        zs = np.linspace(-L, 2.0, 70)
        ax, labs = axes3d(-L, 3.0, self)
        lg = legend3d(self)
        self.add(ax, labs)
        E0, LAM, T = 1.1, 4.0, 2.0
        ZP = 0.0  # observation plane

        def e_at(z, tt):
            return E0 * np.cos(TAU * tt / T - TAU * (z + L) / LAM)

        def fields():
            ev = e_at(zs, t.get_value())
            g = stems(zs, ev, 0.8 * ev, sw=1.6)
            e = e_at(ZP, t.get_value())
            ls = 2.6 * e * e / (E0 * E0)
            if ls > 0.35:
                g.add(Arrow3D(to3d(ZP, ex=0.02), to3d(ZP + ls, ex=0.02), color=S.POYNTING, thickness=0.045,
                              height=0.3, base_radius=0.11))
            return g

        plane = Polygon(to3d(ZP, ex=-1.4, hy=-1.4), to3d(ZP, ex=1.4, hy=-1.4), to3d(ZP, ex=1.4, hy=1.4),
                        to3d(ZP, ex=-1.4, hy=1.4), stroke_color=S.FAINT, stroke_width=1.5, fill_color=S.DIELECTRIC,
                        fill_opacity=0.35)
        self.add(plane)
        fld = always_redraw(fields)
        self.add(fld)
        self.say(r"The power flow is $\vec{S} = \vec{E}\times\vec{H}$: with $\hat{x}\times\hat{y} = \hat{z}$ it points along $+z$.",
                 extra=[FadeIn(lg)])
        self.play(t.animate.set_value(3.0), run_time=5.5, rate_func=linear)

        # 2D inset (fixed in frame): S(t) at z = 0 and its running average
        pa = Axes(x_range=[0, 9, 1], y_range=[0, 1.1, 0.5], x_length=4.4, y_length=1.8,
                  axis_config={"color": S.MUTED, "stroke_width": 2, "include_ticks": False, "include_tip": False})
        pa.to_corner(UR, buff=0.5).shift(DOWN * 0.2)
        pl = S.M(r"S_z(t) \text{ at } z = 0", size=28, color=S.POYNTING).next_to(pa, UP, buff=0.08)
        avg_line = DashedLine(pa.c2p(0, 0.5), pa.c2p(9, 0.5), color=S.INK, stroke_width=2)
        avg_lab = S.M(r"\langle S\rangle = \frac{E_0^2}{2\eta}", size=32).next_to(pa, DOWN, buff=0.15)
        t0 = t.get_value()

        def s_norm(tt):
            return np.cos(TAU * tt / T - TAU * (ZP + L) / LAM) ** 2

        def trace():
            tt = t.get_value() - t0
            if tt < 1e-3:
                return VMobject()
            xs = np.linspace(0, min(tt, 9), max(int(tt * 60), 2))
            return VMobject(stroke_color=S.POYNTING, stroke_width=3).set_points_as_corners(
                [pa.c2p(x, s_norm(x + t0)) for x in xs])

        def running():
            tt = t.get_value() - t0
            if tt < 0.05:
                return VMobject()
            xs = np.linspace(0.05, min(tt, 9), max(int(tt * 40), 2))
            ys = [np.mean(s_norm(np.linspace(t0, x + t0, 200))) for x in xs]
            return VMobject(stroke_color=S.INK, stroke_width=3).set_points_as_corners(
                [pa.c2p(x, y) for x, y in zip(xs, ys)])

        tr, rn = always_redraw(trace), always_redraw(running)
        for m in (pa, pl, avg_line, avg_lab):
            self.add_fixed_in_frame_mobjects(m)
            m.set_opacity(0)
        self.add_fixed_in_frame_mobjects(tr, rn)
        cam = self.renderer.camera
        tr.add_updater(lambda m: cam.add_fixed_in_frame_mobjects(m))
        rn.add_updater(lambda m: cam.add_fixed_in_frame_mobjects(m))
        self.say(r"At a fixed point $S$ pulses between $0$ and $E_0^2/\eta$ twice per cycle.",
                 extra=[pa.animate.set_opacity(1), pl.animate.set_opacity(1)])
        self.play(t.animate.set_value(t0 + 3.0), run_time=4, rate_func=linear)
        self.say(r"Its running average settles at half the peak: the average power density $E_0^2/2\eta$.",
                 extra=[avg_line.animate.set_opacity(1), avg_lab.animate.set_opacity(1)])
        self.play(t.animate.set_value(t0 + 6.0), run_time=6, rate_func=linear)
        self.play(t.animate.set_value(t0 + 9.0), run_time=4, rate_func=linear)
        self.end()
