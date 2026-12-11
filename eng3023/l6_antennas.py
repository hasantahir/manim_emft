"""ENG3023 Part 6 (antennas: from current source to radiation), ~30 s each.

    uv run manim -qh --format=mp4 eng3023/l6_antennas.py KinkRadiation
    uv run manim -qh --format=mp4 eng3023/l6_antennas.py RetardedPotential
    uv run manim -qh --format=mp4 eng3023/l6_antennas.py NearFarField
    uv run manim -qh --format=mp4 eng3023/l6_antennas.py DipoleFieldLines
    uv run manim -qh --format=mp4 eng3023/l6_antennas.py RadiationPattern
    uv run manim -qh --format=mp4 eng3023/l6_antennas.py RadiatedPower
    uv run manim -qh --format=mp4 eng3023/l6_antennas.py HalfWaveDipole
    uv run manim -qh --format=mp4 eng3023/l6_antennas.py Directivity
    uv run manim -qh --format=mp4 eng3023/l6_antennas.py TwoElementArray
    uv run manim -qh --format=mp4 eng3023/l6_antennas.py CommonModeRadiation
    uv run manim -qh --format=mp4 eng3023/l6_antennas.py FriisLink

Computed throughout: the Hertzian dipole field-line stream function
sin^2(th) [cos(wt - kr)/kr - sin(wt - kr)], its 1/r^3, 1/r^2, 1/r terms, the
sin^2 pattern and its sphere integral 8 pi / 3, the half-wave pattern by
summing current elements, the two-element array factor, Paul's differential-
and common-mode emission estimates, and the Friis link budget. Radiated power
and patterns are purple (Poynting); E is red; nothing is blue (no H shown).
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from manim import *  # noqa: E402,F403

import style as S  # noqa: E402
from common import Base, Base3D, contour_fast, cross_symbol, dot_symbol, live_number  # noqa: E402

S.setup()

ETA0 = 376.73
C0 = 2.998e8


TRAPZ = getattr(np, "trapezoid", None) or np.trapz


def fix(scene, *mobs):
    """Register mobjects as fixed in frame without adding them (so they can FadeIn later)."""
    scene.renderer.camera.add_fixed_in_frame_mobjects(*mobs)
    return mobs


def polar_pts(center, R, fn, n=361, axis="vertical"):
    """Points of r = R f(theta); theta measured from the vertical (dipole) axis, full turn."""
    th = np.linspace(0, TAU, n)
    f = np.array([fn(t) for t in th])
    c = np.array(center, dtype=float)
    if axis == "vertical":
        return [c + R * fi * np.array([np.sin(t), np.cos(t), 0]) for t, fi in zip(th, f)]
    return [c + R * fi * np.array([np.cos(t), np.sin(t), 0]) for t, fi in zip(th, f)]


def polar_curve(center, R, fn, color=S.POYNTING, sw=4, n=361, axis="vertical", fill=0.0):
    m = VMobject(stroke_color=color, stroke_width=sw).set_points_smoothly(polar_pts(center, R, fn, n, axis))
    if fill:
        m.set_fill(color, fill)
    return m


def polar_grid(center, R, rings=(0.25, 0.5, 0.75, 1.0), spokes=12, color=S.FAINT):
    g = VGroup()
    c = np.array(center, dtype=float)
    for r in rings:
        g.add(Circle(radius=R * r, color=color, stroke_width=1.5).move_to(c))
    for k in range(spokes):
        a = k * TAU / spokes
        g.add(Line(c, c + R * np.array([np.cos(a), np.sin(a), 0]), color=color, stroke_width=1.2))
    return g


def dipole_symbol(center, h=0.7, color=S.COPPER, gap=0.12, sw=6):
    c = np.array(center, dtype=float)
    return VGroup(Line(c + UP * gap / 2, c + UP * h, color=color, stroke_width=sw),
                  Line(c + DOWN * gap / 2, c + DOWN * h, color=color, stroke_width=sw))


# ================================================================== 51
class KinkRadiation(Base):
    """A briefly accelerated charge: the transverse part of its field lines travels out at c and is the radiation.

    The lines are exact for a point charge (Lienard-Wiechert): a line that leaves the charge at angle alpha
    in its instantaneous rest frame is the locus x_q(t') + c (t - t') n(t'), where n is alpha aberrated by
    the velocity beta(t') at the emission time t'. The velocity is a smooth sin^2 bump (peak 0.25 c), so every
    line is continuous and smooth.
    """

    def construct(self):
        c, tau, bm = 1.5, 1.3, 0.25
        P0 = np.array([-1.2, -0.1, 0])
        T = ValueTracker(0.0)
        RMAX = 12.0
        n = 22
        alphas = np.linspace(0, TAU, n, endpoint=False) + PI / n

        def beta(tp):
            return bm * np.sin(PI * np.clip(tp, 0, tau) / tau) ** 2

        def xq(tp):
            tp = np.clip(tp, 0, tau)
            return bm * c * (tp / 2 - tau * np.sin(2 * PI * tp / tau) / (4 * PI))

        def direction(a, b):
            ca, sa = np.cos(a), np.sin(a)
            den = 1 + b * ca
            return (ca + b) / den, sa * np.sqrt(1 - b * b) / den

        def line(a, t):
            tend = t - 0.24 / c  # stop just outside the charge
            tps = np.concatenate([[t - RMAX / c, 0.0], np.linspace(0.0, tau, 120), [tau, tend]])
            tps = np.sort(np.unique(np.clip(tps, None, tend)))[::-1]
            pts = []
            for tp in tps:
                b = beta(tp)
                ux, uy = direction(a, b)
                r = c * (t - tp)
                pts.append(P0 + np.array([xq(tp) + r * ux, r * uy, 0]))
            return np.array(pts)

        def lines():
            t = T.get_value()
            g = VGroup()
            for a in alphas:
                pts = line(a, t)
                if len(pts) > 1:
                    g.add(VMobject(stroke_color=S.E_COLOR, stroke_width=2.5).set_points_as_corners(pts))
            return g

        def front():
            t = T.get_value()
            if t <= 0.02:
                return VGroup()
            g = VGroup()
            for t0 in (0.0, tau):
                if t > t0 + 0.02:
                    g.add(DashedVMobject(Circle(radius=c * (t - t0), color=S.MUTED, stroke_width=1.5)
                                         .move_to(P0 + RIGHT * xq(t0)),
                                         num_dashes=max(int(12 * (t - t0) * c), 12), dashed_ratio=0.4))
            return g

        charge = always_redraw(lambda: VGroup(Circle(radius=0.2, stroke_width=0, fill_color=S.COPPER, fill_opacity=1),
                                              S.M("+", size=28, color=S.BG)).move_to(P0 + RIGHT * xq(T.get_value()))
                               .set_z_index(5))
        ln, fr = always_redraw(lines), always_redraw(front)
        self.add(ln, charge)
        self.say(r"A charge at rest: its field lines are straight and radial.", hold=1.5)
        self.add(fr)
        self.say(r"Push it briefly to the right, then let it come to rest again.")
        self.play(T.animate.set_value(1.5), run_time=3.5, rate_func=linear)
        self.say(r"The change travels out at $c$: beyond $r = ct$ the lines still point to the old position.")
        self.play(T.animate.set_value(2.6), run_time=4.0, rate_func=linear)
        self.wait(0.5)
        eqs = VGroup(S.M(r"E_r \propto \frac{q}{r^2}", size=32),
                     S.M(r"E_\perp \propto \frac{q\,a \sin\theta}{c^2\, r}", size=32, color=S.E_COLOR)).arrange(
            DOWN, aligned_edge=LEFT, buff=0.25)
        eb = S.bg(eqs, opacity=1.0).to_corner(UR, buff=0.35).set_z_index(6)
        self.say(r"In the shell between the two the lines turn sideways. This transverse field falls only as $1/r$: "
                 r"it is the radiated field.", extra=[FadeIn(eb)])
        self.play(T.animate.set_value(3.3), run_time=3.5, rate_func=linear)
        self.say(r"It is strongest at right angles to the acceleration and zero along it.", hold=1.0)
        self.play(T.animate.set_value(3.8), run_time=3.0, rate_func=linear)
        self.wait(1.5)
        self.end()


# ================================================================== 52
class RetardedPotential(Base):
    """The potential at distance r copies the source current a time r/c later."""

    def construct(self):
        c = 1.5
        SRC = np.array([-5.0, 0.4, 0])
        RP = 4.2
        P = SRC + RIGHT * RP
        delay = RP / c
        TP = 2.0  # period, s
        tt = ValueTracker(0.0)

        def I(t):
            t = np.asarray(t, dtype=float)
            ramp = np.clip(t / 0.6, 0, 1)
            return np.where(t > 0, ramp * np.sin(TAU * t / TP), 0.0)

        el = VGroup(Line(SRC + DOWN * 0.45, SRC + UP * 0.45, color=S.COPPER, stroke_width=8))
        iarr = always_redraw(lambda: Arrow(SRC + RIGHT * 0.3 + DOWN * 0.45 * np.sign(float(I(tt.get_value())) + 1e-9),
                                           SRC + RIGHT * 0.3 + UP * 0.45 * np.sign(float(I(tt.get_value())) + 1e-9), buff=0,
                                           color=S.INK, stroke_width=5, tip_length=0.18,
                                           max_tip_length_to_length_ratio=0.4)
                             .set_opacity(min(1.0, abs(float(I(tt.get_value()))) * 1.5)))
        il = S.M(r"I(t)\,d\ell", size=28).next_to(SRC, LEFT, buff=0.35)
        pd = Dot(P, radius=0.08, color=S.INK)
        pl = S.M("P", size=30).next_to(pd, DOWN, buff=0.12)
        rline = DashedLine(SRC, P, color=S.MUTED, stroke_width=2, dash_length=0.1)
        rl = S.M("r", size=30, color=S.MUTED).next_to(rline, UP, buff=0.08)
        def front_op():
            rr = c * tt.get_value()
            if rr <= 0.03:
                return 0.0
            return 0.7 * float(np.clip(1 - (rr - RP - 0.3) / 1.0, 0, 1))

        front = always_redraw(lambda: Circle(radius=max(c * tt.get_value(), 0.01), color=S.MUTED,
                                             stroke_width=2.5).move_to(SRC).set_stroke(opacity=front_op()))
        aarr = always_redraw(lambda: Arrow(P, P + UP * 0.9 * float(I(tt.get_value() - delay)), buff=0, color=S.INK,
                                           stroke_width=5, tip_length=0.16, max_tip_length_to_length_ratio=0.4)
                             if abs(float(I(tt.get_value() - delay))) > 0.05 else VMobject())
        al = S.M(r"\vec{A}", size=30).next_to(P, RIGHT, buff=0.25)

        TMAX = 9.0
        ax1 = Axes(x_range=[0, TMAX, 1], y_range=[-1.2, 1.2, 1], x_length=5.6, y_length=1.5,
                   axis_config={"color": S.MUTED, "stroke_width": 2, "include_tip": False, "include_ticks": False})
        ax2 = ax1.copy()
        ax1.move_to([3.9, 2.0, 0])
        ax2.move_to([3.9, -0.6, 0])
        l1 = S.M(r"I(t) \text{ at the source}", size=26).next_to(ax1, UP, buff=0.05, aligned_edge=LEFT)
        l2 = S.M(r"A(t) \text{ at } P", size=26).next_to(ax2, UP, buff=0.05, aligned_edge=LEFT)
        tl = S.M("t", size=26, color=S.MUTED).next_to(ax2.c2p(TMAX, 0), RIGHT, buff=0.1)

        def trace(ax, shift, col):
            t = tt.get_value()
            ts = np.linspace(0, max(min(t, TMAX), 0.01), 240)
            return VMobject(stroke_color=col, stroke_width=3.5).set_points_as_corners(
                [ax.c2p(x, float(I(x - shift))) for x in ts])

        tr1 = always_redraw(lambda: trace(ax1, 0, S.INK))
        tr2 = always_redraw(lambda: trace(ax2, delay, S.INK))
        dl = DashedLine(ax2.c2p(delay, -1.2), ax2.c2p(delay, 1.2), color=S.REFLECTED, stroke_width=2.5)
        dlab = S.M(r"r/c", size=26, color=S.REFLECTED).next_to(ax2.c2p(delay, -1.2), DOWN, buff=0.08)
        eq = S.bg(S.M(r"\vec{A}(r,t) = \frac{\mu_0\, I(t - r/c)\, d\ell}{4\pi r}\,\hat{z}", size=34)).move_to([-3.2, 2.7, 0])

        self.add(el, il, pd, pl, rline, rl, ax1, ax2, l1, l2, tl)
        self.add(front, iarr, aarr, tr1, tr2)
        self.say(r"A short current element switches on at $t = 0$; watch a point $P$ at distance $r$.", hold=1.5)
        self.play(tt.animate.set_value(delay - 0.2), run_time=4.0, rate_func=linear)
        self.say(r"Nothing reaches $P$ until the expanding front arrives, a time $r/c$ later.",
                 extra=[Create(dl), FadeIn(dlab)])
        self.play(tt.animate.set_value(delay + 2.5), run_time=4.5, rate_func=linear)
        self.say(r"From then on, the potential at $P$ repeats the current with that delay: the retarded time.",
                 extra=[FadeIn(eq)])
        self.play(tt.animate.set_value(TMAX), run_time=4.0, rate_func=linear)
        self.say(r"The current is the source; $\vec{E}$ and $\vec{H}$ follow from $\vec{A}$ at $t - r/c$.", hold=4.5)
        self.end()


# ================================================================== 53
class NearFarField(Base):
    """The 1/r^3, 1/r^2 and 1/r terms of the dipole field cross at kr = 1."""

    def construct(self):
        ax = Axes(x_range=[-1.2, 1.2, 1], y_range=[-3, 3, 1], x_length=7.4, y_length=5.2,
                  axis_config={"color": S.MUTED, "stroke_width": 2, "include_tip": False, "include_ticks": False})
        ax.move_to([-1.9, 0.45, 0])
        ax.set_opacity(0)
        frame_ax = VGroup(Line(ax.c2p(-1.2, -3), ax.c2p(-1.2, 3), color=S.MUTED, stroke_width=2),
                          Line(ax.c2p(-1.2, -3), ax.c2p(1.2, -3), color=S.MUTED, stroke_width=2))
        for v in (-1, 0, 1):
            frame_ax.add(Line(ax.c2p(v, -3), ax.c2p(v, -3) + UP * 0.12, color=S.MUTED, stroke_width=2))
        for v in range(-3, 4):
            frame_ax.add(Line(ax.c2p(-1.2, v), ax.c2p(-1.2, v) + RIGHT * 0.12, color=S.MUTED, stroke_width=2))
        xt = VGroup(*[S.M(t, size=24, color=S.MUTED).next_to(ax.c2p(v, -3), DOWN, buff=0.12)
                      for v, t in ((-1, "0.1"), (0, "1"), (1, "10"))])
        yt = VGroup(*[S.M(rf"10^{{{v}}}", size=22, color=S.MUTED).next_to(ax.c2p(-1.2, v), LEFT, buff=0.1)
                      for v in (-3, -2, -1, 0, 1, 2, 3)])
        xl = S.M(r"kr = 2\pi r/\lambda", size=28, color=S.MUTED).next_to(ax.c2p(1.2, -3), DOWN, buff=0.5)
        yl = S.T(r"relative size of each term", 24, color=S.MUTED).next_to(ax.c2p(-1.2, 3), UP, buff=0.15,
                                                                           aligned_edge=LEFT)
        styles = [(3, r"\frac{1}{(kr)^3}", "dash"), (2, r"\frac{1}{(kr)^2}", "dot"), (1, r"\frac{1}{kr}", "solid")]
        curves, labs = VGroup(), VGroup()
        for p, lab, st in styles:
            x0, x1 = max(-1.2, -3 / p), min(1.2, 3 / p)
            ln = Line(ax.c2p(x0, -p * x0), ax.c2p(x1, -p * x1), color=S.E_COLOR, stroke_width=5)
            if st == "dash":
                ln = DashedLine(ax.c2p(x0, -p * x0), ax.c2p(x1, -p * x1), color=S.E_COLOR, stroke_width=5,
                                dash_length=0.18)
            elif st == "dot":
                ln = DashedLine(ax.c2p(x0, -p * x0), ax.c2p(x1, -p * x1), color=S.E_COLOR, stroke_width=5,
                                dash_length=0.05, dashed_ratio=0.45)
            curves.add(ln)
            labs.add(S.bg(S.M(lab, size=30, color=S.E_COLOR)).next_to(ax.c2p(x0, -p * x0), RIGHT, buff=0.15)
                     .shift(DOWN * (0.15 if p == 3 else 0)))
        near = Rectangle(width=ax.c2p(0, 0)[0] - ax.c2p(-1.2, 0)[0], height=5.2, stroke_width=0,
                         fill_color=S.DIELECTRIC, fill_opacity=1).move_to(
            [(ax.c2p(-1.2, 0)[0] + ax.c2p(0, 0)[0]) / 2, ax.c2p(0, 0)[1], 0]).set_z_index(-2)
        nl = S.T("near field", 28, color=S.MUTED).move_to(ax.c2p(-0.6, -2.4))
        fl = S.T("far field", 28, color=S.MUTED).move_to(ax.c2p(0.6, 2.4))
        mark = DashedLine(ax.c2p(0, -3), ax.c2p(0, 3), color=S.INK, stroke_width=2)
        cross = Dot(ax.c2p(0, 0), radius=0.09, color=S.INK).set_z_index(4)
        eqs = VGroup(S.M(r"E_\theta \propto \frac{1}{kr} + \frac{1}{(kr)^2} + \frac{1}{(kr)^3}", size=30),
                     S.M(r"kr = 1:\ r = \frac{\lambda}{2\pi}", size=32)).arrange(DOWN, aligned_edge=LEFT, buff=0.35)
        eqs.move_to([2.6, 2.2, 0], aligned_edge=LEFT)
        f3 = C0 / (TAU * 3.0) / 1e6
        emc = VGroup(S.T(r"EMC test at $r = 3$ m:", 28),
                     S.M(r"r = \frac{\lambda}{2\pi} \Rightarrow f = \frac{c}{2\pi r} = " + f"{f3:.0f}" + r"\ \mathrm{MHz}",
                         size=30)).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        emc.next_to(eqs, DOWN, aligned_edge=LEFT, buff=0.6)

        self.add(ax)
        self.play(Create(frame_ax), FadeIn(xt), FadeIn(yt), FadeIn(xl), run_time=1.5)
        self.say(r"The field of a short dipole has three terms, falling as $1/r^3$, $1/r^2$ and $1/r$.",
                 extra=[FadeIn(eqs[0])])
        for cv, lb in zip(curves, labs):
            self.play(Create(cv), FadeIn(lb), run_time=1.2)
        self.wait(0.5)
        self.say(r"All three are equal at $kr = 1$, a distance of $\lambda/2\pi$.",
                 extra=[Create(mark), FadeIn(cross), FadeIn(eqs[1])], hold=2.5)
        self.add(near)
        self.say(r"Closer in, $1/r^3$ dominates: the near field, which mostly stores energy.",
                 extra=[FadeIn(near), FadeIn(nl)], hold=2.5)
        self.say(r"Further out only $1/r$ survives: the radiated far field.", extra=[FadeIn(fl)], hold=2.5)
        self.say(r"At a $3$ m test distance, frequencies below about $16$ MHz are measured in the near field.",
                 extra=[FadeIn(emc)], hold=3.5)
        self.end()


# ================================================================== 54
class DipoleFieldLines(Base):
    """E-field lines of an oscillating dipole: contours of the exact stream function."""

    def construct(self):
        SC = 0.56  # screen units per 1/k
        xs = np.linspace(-7.2, 7.2, 300)
        ys = np.linspace(-3.0, 3.8, 150)
        X, Y = np.meshgrid(xs, ys)
        Yc = Y - 0.4
        R = np.hypot(X, Yc) / SC + 1e-9
        S2 = (X / SC) ** 2 / (R * R)
        levels = [-2.0, -1.2, -0.7, -0.35, -0.12, 0.12, 0.35, 0.7, 1.2, 2.0]
        t = ValueTracker(0.0)

        def psi(tv):
            Z = S2 * (np.cos(tv - R) / R - np.sin(tv - R))
            Z[R < 0.45] = 0.0
            return Z

        lines = always_redraw(lambda: contour_fast(psi(t.get_value()), xs, ys, levels, color=S.E_COLOR, sw=2.6))
        cen = np.array([0, 0.4, 0])
        dip = VGroup(Line(cen + DOWN * 0.22, cen + UP * 0.22, color=S.COPPER, stroke_width=7))
        parr = always_redraw(lambda: Arrow(cen - UP * 0.3 * np.cos(t.get_value()), cen + UP * 0.3 * np.cos(t.get_value()),
                                           buff=0, color=S.INK, stroke_width=4, tip_length=0.14,
                                           max_tip_length_to_length_ratio=0.5)
                             .set_opacity(min(1, 3 * abs(np.cos(t.get_value())))))
        mask = Circle(radius=0.45 * SC, stroke_width=0, fill_color=S.BG, fill_opacity=1).move_to(cen)
        eq = S.bg(S.M(r"\text{lines: } \sin^2\theta\left[\frac{\cos(\omega t - kr)}{kr} - \sin(\omega t - kr)\right]"
                      r" = \text{const}", size=28), opacity=0.96).to_corner(UL, buff=0.3).set_z_index(6)
        lam = VGroup(DoubleArrow(np.array([3.3, -2.55, 0]), np.array([3.3 + TAU * SC / 2, -2.55, 0]), buff=0,
                                 color=S.MUTED, stroke_width=2.5, tip_length=0.14),
                     S.M(r"\lambda/2", size=26, color=S.MUTED))
        lam[1].next_to(lam[0], UP, buff=0.06)
        lam = S.bg(lam).set_z_index(6)
        self.add(lines, mask, dip, parr)
        self.say(r"Electric field lines of an oscillating dipole, drawn from the exact solution.", extra=[FadeIn(eq)])
        self.play(t.animate.set_value(PI), run_time=5, rate_func=linear)
        self.say(r"Near the dipole the lines stretch out and snap back as the charges swap ends.")
        self.play(t.animate.set_value(2 * PI), run_time=5, rate_func=linear)
        self.say(r"Each half cycle a closed loop pinches off and travels outward at $c$.")
        self.play(t.animate.set_value(3 * PI), run_time=5, rate_func=linear)
        self.say(r"Far away the loops are half a wavelength apart and $\vec{E}$ is transverse: radiation.",
                 extra=[FadeIn(lam)])
        self.play(t.animate.set_value(4 * PI), run_time=5, rate_func=linear)
        self.wait(0.5)
        self.end()


# ================================================================== 55
class RadiationPattern(Base3D):
    """The sin^2 pattern built from its E-plane and H-plane cuts, then shown in dB."""

    def construct(self):
        th0, ph0 = -55 * DEGREES, 68 * DEGREES
        right = np.array([-np.sin(th0), np.cos(th0), 0])
        self.set_camera_orientation(phi=ph0, theta=th0)
        sh = -2.7 * right  # fixed-in-frame text ignores frame_center, so shift the 3D content instead
        A = 2.5
        dip = Line3D(np.array([0, 0, -0.45]), np.array([0, 0, 0.45]), color=S.COPPER, thickness=0.04)
        zax = DashedLine(np.array([0, 0, -3.0]), np.array([0, 0, 3.0]), color=S.MUTED, stroke_width=2)
        zl = S.M("z", size=30, color=S.MUTED)
        ecut = ParametricFunction(lambda u: A * np.sin(u) ** 2 * np.array([np.sin(u), 0, np.cos(u)]), t_range=[0, TAU],
                                  color=S.POYNTING, stroke_width=5)
        hcut = Circle(radius=A, color=S.POYNTING, stroke_width=5)
        surf = Surface(lambda u, v: A * np.sin(u) ** 2 * np.array([np.sin(u) * np.cos(v), np.sin(u) * np.sin(v), np.cos(u)]),
                       u_range=[0.02, PI - 0.02], v_range=[0, TAU], resolution=(28, 40), fill_color=S.POYNTING,
                       fill_opacity=0.35, stroke_color=S.POYNTING, stroke_width=0.4, checkerboard_colors=False)
        for m in (dip, zax, ecut, hcut, surf):
            m.shift(sh)
        self.add(zax, dip)
        self.add_fixed_orientation_mobjects(zl)
        zl.move_to(np.array([0, 0, 3.3]) + sh)
        self.say(r"A short dipole along $z$: in its E-plane the pattern is $\sin^2\theta$, zero along the axis.",
                 extra=[Create(ecut, run_time=2.5)], hold=2.0)
        self.say(r"In the H-plane, around the axis, it is the same in every direction: a circle.",
                 extra=[Create(hcut, run_time=2.0)], hold=2.0)
        self.say(r"Sweep the E-plane cut round the axis and it fills a doughnut, $U \propto \sin^2\theta$.",
                 extra=[FadeIn(surf, run_time=2.5)])
        self.move_camera(phi=80 * DEGREES, run_time=3.5)
        self.wait(1.0)

        # dB polar plot (fixed in frame)
        PC, PR = np.array([4.2, 0.4, 0]), 2.2
        rings = polar_grid(PC, PR, rings=(1 / 3, 2 / 3, 1.0), spokes=12)
        # ring labels where the curve never passes: on the null axis (0 dB) and inside the lobe (-10, -20)
        rl = VGroup(S.M(r"0\,\mathrm{dB}", size=20, color=S.MUTED).next_to(PC + UP * PR, UP, buff=0.08),
                    *[S.M(t, size=20, color=S.MUTED).next_to(PC + RIGHT * PR * r + DOWN * 0.17, RIGHT, buff=0.05)
                      for r, t in ((2 / 3, r"-10"), (1 / 3, r"-20"))])

        def db(t):
            v = max(np.sin(t) ** 2, 1e-3)
            return max(0.0, 1 + 10 * np.log10(v) / 30)

        dbc = polar_curve(PC, PR, db, S.POYNTING, 4)
        hp = VGroup(*[DashedLine(PC, PC + PR * 1.05 * np.array([np.sin(a), np.cos(a), 0]), color=S.REFLECTED,
                                 stroke_width=2.5) for a in (45 * DEGREES, 135 * DEGREES)])
        hpl = S.M(r"-3\,\mathrm{dB}:\ 90^\circ", size=26, color=S.REFLECTED).next_to(rings, DOWN, buff=0.15)
        panel = Rectangle(width=5.4, height=6.0, stroke_width=0, fill_color=S.BG, fill_opacity=1).move_to(PC + DOWN * 0.2)
        grp = VGroup(panel, rings, rl, dbc, hp, hpl)
        fix(self, grp)
        self.say(r"On a decibel polar plot the nulls deepen and the half-power beamwidth reads $90^\circ$.",
                 extra=[FadeIn(panel), FadeIn(rings), FadeIn(rl), Create(dbc)])
        self.play(Create(hp), FadeIn(hpl), run_time=1.2)
        self.wait(6.5)
        self.end()


# ================================================================== 56
class RadiatedPower(Base3D):
    """Sum S over strips of a sphere: P, then R_rad = 80 pi^2 (dl/lambda)^2."""

    def construct(self):
        self.set_camera_orientation(phi=70 * DEGREES, theta=-50 * DEGREES)
        sh = -2.9 * np.array([np.sin(50 * DEGREES), np.cos(50 * DEGREES), 0])
        Rs = 2.3
        nb = 18
        edges = np.linspace(0, PI, nb + 1)
        mids = (edges[:-1] + edges[1:]) / 2
        dth = edges[1] - edges[0]
        wire = Surface(lambda u, v: Rs * np.array([np.sin(u) * np.cos(v), np.sin(u) * np.sin(v), np.cos(u)]),
                       u_range=[0, PI], v_range=[0, TAU], resolution=(nb, 24), fill_opacity=0.0,
                       stroke_color=S.FAINT, stroke_width=0.8, checkerboard_colors=False)
        dip = Line3D(np.array([0, 0, -0.4]), np.array([0, 0, 0.4]), color=S.COPPER, thickness=0.04)
        bands = []
        for a, b, m in zip(edges[:-1], edges[1:], mids):
            col = interpolate_color(ManimColor(S.BG), ManimColor(S.POYNTING), np.sin(m) ** 2)
            bands.append(Surface(lambda u, v: Rs * np.array([np.sin(u) * np.cos(v), np.sin(u) * np.sin(v), np.cos(u)]),
                                 u_range=[a, b], v_range=[0, TAU], resolution=(1, 32), fill_color=col, fill_opacity=0.85,
                                 stroke_width=0, checkerboard_colors=False))
        partial = np.cumsum(TAU * np.sin(mids) ** 3 * dth)
        k = ValueTracker(0)
        lab = S.M(r"\oint \sin^2\theta\, d\Omega \approx", size=34)
        lab.move_to([1.2, 2.5, 0], aligned_edge=LEFT)
        fix(self, lab)
        num = live_number(self, lab, lambda: partial[int(k.get_value()) - 1] if k.get_value() >= 1 else 0.0, places=3,
                          size=34)
        for m in (wire, dip, *bands):
            m.shift(sh)
        self.add(wire, dip)
        self.say(r"Surround the dipole with a sphere and cut it into strips of constant $\theta$.", hold=1.0)
        self.say(r"Each strip receives $S \propto \sin^2\theta$ over its area $2\pi r^2\sin\theta\,d\theta$.",
                 extra=[FadeIn(lab), FadeIn(num)])
        for i, bd in enumerate(bands):
            self.play(FadeIn(bd), k.animate.set_value(i + 1), run_time=0.42, rate_func=linear)
        exact = S.M(r"= \frac{8\pi}{3} = " + f"{8 * PI / 3:.3f}", size=34).next_to(lab, DOWN, aligned_edge=LEFT,
                                                                                    buff=0.3)
        rows = VGroup(S.M(r"P = 40\pi^2 I_0^2 \left(\frac{d\ell}{\lambda}\right)^2", size=34),
                      S.M(r"R_{rad} = \frac{2P}{I_0^2} = 80\pi^2 \left(\frac{d\ell}{\lambda}\right)^2", size=34),
                      S.M(r"d\ell = \lambda/50:\ R_{rad} = " + f"{80 * PI ** 2 / 2500:.2f}" + r"\,\Omega", size=34,
                          color=S.POYNTING)).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        rows.next_to(exact, DOWN, aligned_edge=LEFT, buff=0.45)
        fix(self, exact, rows)
        self.say(r"The strips sum to $8\pi/3$: that, times the peak intensity, is the total radiated power.",
                 extra=[FadeIn(exact), FadeIn(rows[0])], hold=1.5)
        self.say(r"Equating it to $\tfrac12 I_0^2 R_{rad}$ defines the radiation resistance.",
                 extra=[FadeIn(rows[1])], hold=1.5)
        self.say(r"A short element is a poor radiator: well under an ohm for $d\ell = \lambda/50$.",
                 extra=[FadeIn(rows[2])], hold=3.0)
        num.clear_updaters()
        self.end()


# ================================================================== 57
def halfwave_field(N):
    """Normalised far-field pattern of a lambda/2 wire made of N equal-length elements with I = cos kz."""
    zs = (np.arange(N) + 0.5) / N * 0.5 - 0.25  # in wavelengths, |z| < lambda/4
    w = np.cos(TAU * zs)

    def F(th):
        s = np.sum(w * np.exp(1j * TAU * zs * np.cos(th)))
        return abs(s) * abs(np.sin(th))

    peak = F(PI / 2)
    return lambda th: F(th) / peak


class HalfWaveDipole(Base):
    """A standing-wave current on a lambda/2 wire; summing its elements sharpens the pattern."""

    def construct(self):
        WX, WY, HL = -4.6, 0.3, 2.3
        t = ValueTracker(0.0)
        wire = VGroup(Line([WX, WY + 0.06, 0], [WX, WY + HL, 0], color=S.COPPER, stroke_width=7),
                      Line([WX, WY - 0.06, 0], [WX, WY - HL, 0], color=S.COPPER, stroke_width=7))
        zs = np.linspace(-HL, HL, 41)
        env = VGroup(*[VMobject(stroke_color=S.MUTED, stroke_width=2).set_points_smoothly(
            [[WX + sgn * 1.1 * np.cos(PI / 2 * z / HL), WY + z, 0] for z in zs]) for sgn in (1, -1)])
        env = VGroup(*[DashedVMobject(e, num_dashes=30) for e in env])

        def bars():
            g = VGroup()
            a = np.cos(t.get_value())
            for z in np.linspace(-HL + 0.15, HL - 0.15, 15):
                v = 1.1 * np.cos(PI / 2 * z / HL) * a
                if abs(v) > 0.03:
                    g.add(Line([WX, WY + z, 0], [WX + v, WY + z, 0], color=S.INK, stroke_width=3))
            return g

        br = always_redraw(bars)
        il = S.M(r"I(z) = I_0 \cos kz", size=30).move_to([WX, WY + HL + 0.45, 0])
        ll = S.M(r"\lambda/2", size=28, color=S.MUTED).next_to(wire, LEFT, buff=1.35)

        PC, PR = np.array([2.6, 0.3, 0]), 2.6
        grid = polar_grid(PC, PR, rings=(0.5, 1.0), spokes=12)
        short = DashedVMobject(polar_curve(PC, PR, lambda th: np.sin(th) ** 2, S.MUTED, 3), num_dashes=80)
        Ntr = ValueTracker(1)
        Ns = [1, 2, 3, 4, 6, 10, 40]

        def pat():
            N = Ns[int(Ntr.get_value())] if Ntr.get_value() >= 1 else 1
            F = halfwave_field(N)
            return polar_curve(PC, PR, lambda th: F(th) ** 2, S.POYNTING, 4.5)

        pc = always_redraw(pat)
        nlab = S.M(r"\text{elements } N =", size=30).move_to([0.2, -2.55, 0], aligned_edge=LEFT)
        nnum = live_number(self, nlab, lambda: Ns[int(Ntr.get_value())] if Ntr.get_value() >= 1 else 1, places=0, size=30)
        leg = VGroup(VGroup(DashedLine(ORIGIN, RIGHT * 0.6, color=S.MUTED, stroke_width=3), S.T("short dipole", 24))
                     .arrange(RIGHT, buff=0.15),
                     VGroup(Line(ORIGIN, RIGHT * 0.6, color=S.POYNTING, stroke_width=4.5), S.T(r"$\lambda/2$ dipole", 24))
                     .arrange(RIGHT, buff=0.15)).arrange(DOWN, aligned_edge=LEFT, buff=0.15).move_to([5.6, 3.2, 0])

        self.add(wire, br)
        self.play(FadeIn(il), FadeIn(ll), FadeIn(env), t.animate.set_value(2 * PI), run_time=3, rate_func=linear)
        self.say(r"A half-wave dipole carries a standing wave of current, largest at the feed and zero at the ends.",
                 extra=[t.animate.set_value(3 * PI)], hold=0.5)
        self.play(t.animate.set_value(4 * PI), run_time=2, rate_func=linear)
        self.say(r"Treat it as many short elements, each with its own current and path phase.",
                 extra=[FadeIn(grid), Create(short), FadeIn(leg[0])], hold=2.0)
        self.add(pc)
        self.say(r"Adding their fields gives a power pattern sharper than one short element.",
                 extra=[FadeIn(pc), FadeIn(leg[1]), FadeIn(nlab), FadeIn(nnum)])
        self.play(Ntr.animate.set_value(len(Ns) - 1), run_time=5, rate_func=linear)
        hp = VGroup(*[DashedLine(PC, PC + PR * 1.05 * np.array([np.sin(a), np.cos(a), 0]), color=S.REFLECTED,
                                 stroke_width=2.5) for a in (51 * DEGREES, 129 * DEGREES)])
        res = VGroup(S.M(r"\text{beamwidth: } 90^\circ \to 78^\circ", size=30),
                     S.M(r"R_{rad} \approx 73\,\Omega", size=30)).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        res.move_to([-3.4, -2.2, 0], aligned_edge=LEFT)
        self.say(r"Its half-power beamwidth narrows to $78^\circ$ and its input resistance is about $73\,\Omega$.",
                 extra=[Create(hp), FadeIn(res)], hold=5.0)
        nnum.clear_updaters()
        self.end()


# ================================================================== 58
class Directivity(Base):
    """Directivity: the peak of the pattern over the isotropic level for the same power."""

    def construct(self):
        PC, PR = np.array([-2.4, 0.25, 0]), 3.1
        grid = polar_grid(PC, PR, rings=(0.25, 0.5, 0.75, 1.0), spokes=12)
        hw = halfwave_field(200)
        th = np.linspace(0, PI, 4001)
        avg_s = TRAPZ(np.sin(th) ** 2 * np.sin(th), th) / 2
        avg_h = TRAPZ(np.array([hw(x) ** 2 for x in th]) * np.sin(th), th) / 2
        mix = ValueTracker(0.0)

        def U(x):
            m = mix.get_value()
            return (1 - m) * np.sin(x) ** 2 + m * hw(x) ** 2

        def avg():
            m = mix.get_value()
            return (1 - m) * avg_s + m * avg_h

        pat = always_redraw(lambda: polar_curve(PC, PR, U, S.POYNTING, 4.5, fill=0.15))
        iso = always_redraw(lambda: DashedVMobject(Circle(radius=PR * avg(), color=S.INK, stroke_width=3).move_to(PC),
                                                   num_dashes=50))
        peak = always_redraw(lambda: VGroup(
            Line(PC + RIGHT * PR * avg(), PC + RIGHT * PR, color=S.REFLECTED, stroke_width=6),
            Dot(PC + RIGHT * PR, radius=0.07, color=S.REFLECTED), Dot(PC + RIGHT * PR * avg(), radius=0.07,
                                                                      color=S.REFLECTED)))
        rows = VGroup(S.M(r"D = \frac{U_{max}}{U_{avg}} = \frac{4\pi U_{max}}{P}", size=34)).move_to([2.0, 2.4, 0],
                                                                                                aligned_edge=LEFT)
        dl = S.M(r"D =", size=34).next_to(rows, DOWN, aligned_edge=LEFT, buff=0.5)
        dn = live_number(self, dl, lambda: 1 / avg(), places=2, size=34)
        dbl = S.M(r"=", size=34).next_to(dl, DOWN, aligned_edge=LEFT, buff=0.35)
        dbn = live_number(self, dbl, lambda: 10 * np.log10(1 / avg()), places=2, size=34, suffix=r"\ \mathrm{dBi}")
        g = S.M(r"G = e_{rad}\, D", size=34).next_to(dbl, DOWN, aligned_edge=LEFT, buff=0.6)
        self.add(grid)
        self.add(pat)
        self.say(r"The power pattern of a short dipole, normalised to its peak.", extra=[FadeIn(pat)], hold=2.5)
        self.add(iso)
        self.say(r"An isotropic antenna radiating the same total power would have the average level everywhere.",
                 extra=[FadeIn(iso)], hold=2.5)
        self.add(peak)
        self.say(r"Directivity is the ratio at the peak: $1.5$ for the short dipole.",
                 extra=[FadeIn(peak), FadeIn(rows), FadeIn(dl), FadeIn(dn), FadeIn(dbl), FadeIn(dbn)], hold=1.5)
        self.say(r"A half-wave dipole concentrates more power broadside: $D = 1.64$.")
        self.play(mix.animate.set_value(1.0), run_time=3.5)
        self.wait(1.0)
        self.say(r"Gain also counts the losses in the antenna: $G = e_{rad}D$.", extra=[FadeIn(g)], hold=4.0)
        for m in (dn, dbn):
            m.clear_updaters()
        self.end()


# ================================================================== 59
class TwoElementArray(Base):
    """Two phasors add with phase kd cos(phi) + alpha; the array factor, then beam steering."""

    def construct(self):
        AC, AR = np.array([-3.4, 0.2, 0]), 2.6
        kd = PI  # d = lambda/2
        phi = ValueTracker(0.0)
        alpha = ValueTracker(0.0)

        def AF(p, a=None):
            a = alpha.get_value() if a is None else a
            return abs(1 + np.exp(1j * (kd * np.cos(p) + a))) / 2

        grid = polar_grid(AC, AR, rings=(0.5, 1.0), spokes=12)
        els = VGroup(*[Dot(AC + RIGHT * s * 0.55, radius=0.11, color=S.COPPER) for s in (-1, 1)])
        dlab = S.M(r"d = \lambda/2", size=26, color=S.MUTED).move_to(AC + LEFT * 2.3 + DOWN * 2.4)

        def curve_upto():
            p = phi.get_value()
            if p < 0.02:
                return VMobject()
            ps = np.linspace(0, p, max(int(200 * p / TAU), 4))
            return VMobject(stroke_color=S.POYNTING, stroke_width=4.5).set_points_smoothly(
                [AC + AR * AF(x) * np.array([np.cos(x), np.sin(x), 0]) for x in ps])

        trace = always_redraw(curve_upto)
        ray = always_redraw(lambda: DashedLine(AC, AC + 3.0 * np.array([np.cos(phi.get_value()), np.sin(phi.get_value()), 0]),
                                               color=S.MUTED, stroke_width=2))
        tip = always_redraw(lambda: Dot(AC + AR * AF(phi.get_value()) * np.array([np.cos(phi.get_value()),
                                                                                   np.sin(phi.get_value()), 0]),
                                        radius=0.08, color=S.POYNTING))
        PH = np.array([3.4, 0.6, 0])
        SC = 1.3

        def phasors():
            psi = kd * np.cos(phi.get_value()) + alpha.get_value()
            a = PH + RIGHT * SC
            b = a + SC * np.array([np.cos(psi), np.sin(psi), 0])
            g = VGroup(Arrow(PH, a, buff=0, color=S.E_COLOR, stroke_width=5, tip_length=0.18),
                       Arrow(a, b, buff=0, color=S.E_COLOR, stroke_width=5, tip_length=0.18))
            if np.linalg.norm(b - PH) > 0.1:
                g.add(Arrow(PH, b, buff=0, color=S.TOTAL, stroke_width=6, tip_length=0.2))
            return g

        ph = always_redraw(phasors)
        phl = S.T("phasors at the far point", 24, color=S.MUTED).move_to(PH + RIGHT * 1.3 + UP * 1.9)
        psil = S.M(r"\psi = kd\cos\phi + \alpha", size=32).move_to([3.9, -1.6, 0])
        afl = S.M(r"AF = |1 + e^{j\psi}| = 2\left|\cos\tfrac{\psi}{2}\right|", size=30).next_to(psil, DOWN, buff=0.25)
        al = S.M(r"\alpha =", size=30).move_to([2.6, 3.2, 0], aligned_edge=LEFT)
        an = live_number(self, al, lambda: np.degrees(alpha.get_value()), places=0, size=30, suffix=r"^\circ")

        self.add(grid, els, dlab)
        self.say(r"Two equal sources half a wavelength apart, seen from a distant point in direction $\phi$.",
                 extra=[FadeIn(ray)], hold=1.0)
        self.add(trace, tip, ph)
        self.say(r"Each contributes a phasor; their phases differ by $\psi = kd\cos\phi + \alpha$.",
                 extra=[FadeIn(ph), FadeIn(phl), FadeIn(psil)])
        self.play(phi.animate.set_value(TAU), run_time=7, rate_func=linear)
        self.say(r"The length of the sum traces the array factor: broadside beams, nulls along the axis.",
                 extra=[FadeIn(afl)], hold=1.0)
        self.remove(trace)
        full = always_redraw(lambda: polar_curve(AC, AR, lambda x: AF(x), S.POYNTING, 4.5, axis="horizontal"))
        self.add(full)
        self.say(r"Feed one element with a phase shift $\alpha$ and the beam swings round: beam steering.",
                 extra=[FadeIn(al), FadeIn(an)])
        self.play(alpha.animate.set_value(-PI), phi.animate.set_value(TAU + PI / 4), run_time=5)
        self.play(alpha.animate.set_value(-PI / 2), run_time=2.5)
        self.wait(2.0)
        an.clear_updaters()
        self.end()


# ================================================================== 60
class CommonModeRadiation(Base):
    """Differential-mode fields nearly cancel; common-mode fields add (Paul's estimates)."""

    def construct(self):
        L, s, f, d = 1.0, 1.27e-3, 30e6, 3.0
        Elim = 100e-6  # 40 dBuV/m
        kD = 1.316e-14 * f ** 2 * L * s / d
        kC = 1.257e-6 * f * L / d
        ID, IC = Elim / kD, Elim / kC

        def pair(y0, same, label):
            g = VGroup()
            for k, yy in enumerate((y0 + 0.3, y0 - 0.3)):
                g.add(Line([-6.6, yy, 0], [-2.6, yy, 0], color=S.COPPER, stroke_width=6))
                direc = RIGHT if (same or k == 0) else LEFT
                mid = np.array([-4.6, yy, 0])
                g.add(Arrow(mid - direc * 0.5, mid + direc * 0.5, buff=0, color=S.INK, stroke_width=5,
                            tip_length=0.18).shift(UP * 0.2 if k == 0 else DOWN * 0.2))
            g.add(S.T(label, 26, color=S.MUTED).move_to([-4.6, y0 + 0.95, 0]))
            return g

        dm = pair(1.6, False, "differential mode")
        cm = pair(-1.3, True, "common mode")
        PD, PCm = np.array([-0.8, 1.6, 0]), np.array([-0.8, -1.3, 0])
        eps = 0.18

        def far(P, same):
            a = Arrow(P, P + UP * 1.0, buff=0, color=S.E_COLOR, stroke_width=5, tip_length=0.16)
            b = Arrow(P + RIGHT * 0.25, P + RIGHT * 0.25 + (UP if same else DOWN) * (1.0 if same else 1.0 - eps),
                      buff=0, color=S.E_COLOR, stroke_width=5, tip_length=0.16)
            tot = Arrow(P + RIGHT * 0.7, P + RIGHT * 0.7 + UP * (2.0 if same else eps), buff=0, color=S.TOTAL,
                        stroke_width=7, tip_length=0.16, max_tip_length_to_length_ratio=0.9)
            return VGroup(a, b, tot)

        fD, fC = far(PD + DOWN * 0.5, False), far(PCm + DOWN * 0.8, True)
        fl = S.T("far fields from each wire, and their sum", 22, color=S.MUTED).move_to([-0.3, 3.4, 0])
        eqD = S.M(r"|E_D| = 1.32\times10^{-14}\,\frac{|I_D| f^2 L s}{d}", size=30).move_to([1.2, 2.2, 0], aligned_edge=LEFT)
        eqC = S.M(r"|E_C| = 1.26\times10^{-6}\,\frac{|I_C| f L}{d}", size=30).move_to([1.2, -0.7, 0], aligned_edge=LEFT)
        ex = S.T(r"$L = 1$ m, $s = 1.27$ mm, $f = 30$ MHz, $d = 3$ m, limit $40$ dB$\mu$V/m", 24, color=S.MUTED)
        ex.move_to([0.4, -2.55, 0])
        rD = S.M(rf"I_D = {ID * 1e3:.0f}\ \mathrm{{mA}}", size=34, color=S.TOTAL).next_to(eqD, DOWN, aligned_edge=LEFT,
                                                                                        buff=0.3)
        rC = S.M(rf"I_C = {IC * 1e6:.0f}\ \mu\mathrm{{A}}", size=34, color=S.TOTAL).next_to(eqC, DOWN, aligned_edge=LEFT,
                                                                                          buff=0.3)
        self.play(FadeIn(dm), run_time=1.2)
        self.say(r"A cable pair carries the signal as differential-mode current: equal and opposite.", hold=2.0)
        self.say(r"Their far fields almost cancel; what is left grows with the spacing $s$ and with $f^2$.",
                 extra=[FadeIn(fD), FadeIn(fl), FadeIn(eqD)], hold=2.5)
        self.say(r"A small common-mode current flows the same way on both wires, so their fields add.",
                 extra=[FadeIn(cm), FadeIn(fC), FadeIn(eqC)], hold=1.5)
        self.say(r"Current needed to just reach a typical radiated-emission limit:", extra=[FadeIn(ex)], hold=0.5)
        self.play(FadeIn(rD), run_time=1.2)
        self.play(FadeIn(rC), run_time=1.2)
        self.wait(1.5)
        self.say(r"Microamps of common-mode current radiate as much as milliamps of signal current.", hold=4.5)
        self.end()


# ================================================================== 61
class FriisLink(Base):
    """Spreading from a transmitter, capture by an effective area: the Friis equation."""

    def construct(self):
        TX, RX = np.array([-5.6, 0.6, 0]), np.array([0.6, 0.6, 0])
        f, Gt, Gr, r, Pt = 1e9, 1.64, 1.64, 10.0, 1.0
        lam = C0 / f
        Pr = Pt * Gt * Gr * (lam / (4 * PI * r)) ** 2
        Prdbm = 10 * np.log10(Pr / 1e-3)
        tx = dipole_symbol(TX, 0.6)
        rx = dipole_symbol(RX, 0.6)
        t = ValueTracker(0.0)

        def waves():
            g = VGroup()
            for k in range(7):
                rr = (t.get_value() * 1.2 + k * 1.0) % 7.0
                if rr < 0.3:
                    continue
                op = max(0.0, 0.85 * (1 - rr / 7.0)) * min(1, rr / 0.6)
                g.add(Arc(radius=rr, start_angle=-40 * DEGREES, angle=80 * DEGREES, arc_center=TX, color=S.POYNTING,
                          stroke_width=3, stroke_opacity=op))
            return g

        wv = always_redraw(waves)
        t.add_updater(lambda m, dt: m.increment_value(dt))
        rarr = DoubleArrow(TX + DOWN * 1.2, RX + DOWN * 1.2, buff=0, color=S.MUTED, stroke_width=2.5, tip_length=0.16)
        rl = S.M("r", size=30, color=S.MUTED).next_to(rarr, DOWN, buff=0.08)
        ae = Rectangle(width=0.18, height=1.6, stroke_color=S.POYNTING, stroke_width=2, fill_color=S.POYNTING,
                       fill_opacity=0.35).move_to(RX + LEFT * 0.25)
        ael = S.M(r"A_e", size=30, color=S.POYNTING).next_to(ae, UP, buff=0.1)
        rows = VGroup(S.M(r"S = \frac{P_t G_t}{4\pi r^2}", size=34),
                      S.M(r"A_e = \frac{G_r \lambda^2}{4\pi}", size=34),
                      S.M(r"\frac{P_r}{P_t} = G_t G_r \left(\frac{\lambda}{4\pi r}\right)^2", size=36)).arrange(
            DOWN, aligned_edge=LEFT, buff=0.35)
        rows.move_to([2.2, 1.6, 0], aligned_edge=LEFT)
        ex = VGroup(S.T(r"$1$ W, $1$ GHz, two half-wave dipoles, $r = 10$ m:", 26),
                    S.M(rf"P_r = {Pr * 1e6:.1f}\ \mu\mathrm{{W}} = {Prdbm:.1f}\ \mathrm{{dBm}}", size=34, color=S.POYNTING))
        ex.arrange(DOWN, aligned_edge=LEFT, buff=0.2).move_to([0.2, -1.95, 0], aligned_edge=LEFT)
        self.add(t, tx)
        self.play(FadeIn(S.M(r"P_t,\ G_t", size=30).next_to(TX, LEFT, buff=0.3)), run_time=1.0)
        self.add(wv)
        self.say(r"A transmitter spreads its power over an expanding sphere, concentrated by its gain $G_t$.", hold=1.5)
        self.say(r"At distance $r$ the power density has fallen to $S = P_t G_t/4\pi r^2$.",
                 extra=[FadeIn(rarr), FadeIn(rl), FadeIn(rx), FadeIn(rows[0])], hold=1.5)
        self.say(r"A receiving antenna collects the power falling on its effective area $A_e$.",
                 extra=[FadeIn(ae), FadeIn(ael), FadeIn(rows[1])], hold=1.5)
        self.say(r"Multiply them: the Friis transmission equation.", extra=[FadeIn(rows[2])], hold=1.5)
        self.say(r"A worked link budget.", extra=[FadeIn(ex)], hold=3.0)
        self.say(r"The same equation sets radiated coupling from a cable acting as an antenna into a receptor.",
                 hold=3.0)
        self.end()
