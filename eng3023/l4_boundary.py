"""ENG3023 Part 4 (boundary value problems): why the rules hold, ~30 s each.

    uv run manim -qh --format=mp4 eng3023/l4_boundary.py PillboxBoundary
    uv run manim -qh --format=mp4 eng3023/l4_boundary.py FieldLineRefraction
    uv run manim -qh --format=mp4 eng3023/l4_boundary.py ConductorBoundary
    uv run manim -qh --format=mp4 eng3023/l4_boundary.py LaplaceRelaxation
    uv run manim -qh --format=mp4 eng3023/l4_boundary.py Uniqueness
    uv run manim -qh --format=mp4 eng3023/l4_boundary.py MethodOfImages
    uv run manim -qh --format=mp4 eng3023/l4_boundary.py SeparationOfVariables
    uv run manim -qh --format=mp4 eng3023/l4_boundary.py PoissonCurvature

Potentials are computed: Jacobi relaxation of Laplace's/Poisson's equation on a
grid, the image solution of a line charge over a grounded plane, the Fourier
sine series of a rectangular trough, and the exact 1D Poisson solution.
Equipotentials come from marching squares (common.contour_mobject).
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from manim import *  # noqa: E402,F403

import style as S  # noqa: E402
from common import (  # noqa: E402
    Base,
    contour_mobject,
    cross_symbol,
    heat_image,
    live_number,
    trace_field_line,
)

S.setup()


def arrow(p, v, col, sw=5, tip=0.18):
    p = np.array(p, dtype=float)
    return Arrow(p, p + np.array([v[0], v[1], 0]), buff=0, color=col, stroke_width=sw, tip_length=tip,
                 max_tip_length_to_length_ratio=0.3)


# ================================================================== 33
class PillboxBoundary(Base):
    """Shrink a pillbox and a loop onto an interface: D_1n - D_2n = rho_s and E_1t = E_2t."""

    def construct(self):
        e1, e2 = 1.0, 2.0
        E1 = np.array([0.9, 1.5])
        rho = 0.3
        D1 = e1 * E1
        D2n = D1[1] - rho
        E2 = np.array([E1[0], D2n / e2])
        D2 = e2 * E2
        SC = 0.55
        Y0 = -0.6

        lower = Rectangle(width=14.5, height=3.2, stroke_width=0, fill_color=S.DIELECTRIC, fill_opacity=1)
        lower.move_to([0, Y0 - 1.6, 0])
        iface = Line([-7.2, Y0, 0], [7.2, Y0, 0], color=S.INK, stroke_width=2.5)
        plus = VGroup(*[S.M("+", size=24).move_to([x, Y0 + 0.13, 0]) for x in np.arange(-6.6, 6.8, 0.6)])
        lab1 = S.M(r"\varepsilon_1", size=34, color=S.MUTED).move_to([-6.3, Y0 + 1.2, 0])
        lab2 = S.M(r"\varepsilon_2 = 2\varepsilon_1", size=30, color=S.MUTED).move_to([-6.2, Y0 - 1.2, 0])
        rs = S.M(r"\rho_s", size=30).move_to([6.5, Y0 + 0.45, 0])

        def field(v1, v2):
            g = VGroup()
            for x in np.arange(-5.0, 6.0, 1.2):
                for y in (Y0 + 1.0, Y0 + 2.1):
                    g.add(arrow([x, y - 0.4, 0], SC * v1, S.E_COLOR, sw=4, tip=0.15))
                for y in (Y0 - 0.9, Y0 - 1.9):
                    g.add(arrow([x, y - 0.4, 0], SC * v2, S.E_COLOR, sw=4, tip=0.15))
            return g

        Dfield = field(D1, D2)
        self.add(lower, iface)
        self.play(FadeIn(lab1), FadeIn(lab2), FadeIn(plus), FadeIn(rs), FadeIn(Dfield), run_time=1.5)
        self.say(r"Two dielectrics with surface charge $\rho_s$ on the interface; arrows show $\vec{D}$.", hold=1.0)

        h = ValueTracker(2.2)
        W = 2.4

        def box():
            hh = h.get_value()
            g = VGroup(Rectangle(width=W, height=hh, stroke_color=S.TOTAL, stroke_width=4, fill_color=S.TOTAL,
                                 fill_opacity=0.12).move_to([0, Y0, 0]))
            g.add(arrow([0, Y0 + hh / 2, 0], [0, 0.6], S.TOTAL, sw=4, tip=0.15))
            g.add(arrow([0, Y0 - hh / 2, 0], [0, -0.6], S.TOTAL, sw=4, tip=0.15))
            return g

        bx = always_redraw(box)
        eqs = VGroup(S.M(r"\oint \vec{D}\cdot d\vec{A} = D_{1n}\Delta A - D_{2n}\Delta A + (\text{sides})", size=34),
                     S.M(r"= Q_{\text{enc}} = \rho_s\,\Delta A", size=34))
        eqs.arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        eb = S.bg(eqs).to_corner(UR, buff=0.3)
        self.add(bx)
        self.say(r"Gauss's law on a pillbox straddling the interface.", extra=[FadeIn(bx), FadeIn(eb)], hold=1.0)
        self.say(r"Shrink its height to zero: the side area vanishes, only top and bottom remain.")
        self.play(h.animate.set_value(0.08), run_time=3.5)
        res1 = S.bg(S.M(r"D_{1n} - D_{2n} = \rho_s", size=42, color=S.TOTAL)).to_corner(UL, buff=0.4)
        self.play(FadeIn(res1), run_time=1.2)
        self.wait(1.5)

        # tangential E with a thin loop
        Efield = field(E1, E2)
        h.set_value(2.2)

        def loop():
            hh = h.get_value()
            r = Rectangle(width=W, height=hh, stroke_color=S.TOTAL, stroke_width=4).move_to([0, Y0, 0])
            g = VGroup(r)
            g.add(arrow([-0.3, Y0 + hh / 2, 0], [0.6, 0], S.TOTAL, sw=4, tip=0.15))
            g.add(arrow([0.3, Y0 - hh / 2, 0], [-0.6, 0], S.TOTAL, sw=4, tip=0.15))
            return g

        lp = always_redraw(loop)
        self.remove(bx)
        eq2 = S.bg(S.M(r"\oint \vec{E}\cdot d\vec{l} = E_{1t}\Delta l - E_{2t}\Delta l + (\text{sides}) = 0", size=34))
        eq2.move_to(eb, aligned_edge=RIGHT)
        self.add(lp)
        self.say(r"Now $\vec{E}$ and a thin loop: with no area left, no changing flux threads it.",
                 extra=[ReplacementTransform(Dfield, Efield), FadeOut(eb), FadeIn(eq2), FadeIn(lp)])
        self.play(h.animate.set_value(0.08), run_time=3)
        res2 = S.bg(S.M(r"E_{1t} = E_{2t}", size=42, color=S.TOTAL)).next_to(res1, DOWN, aligned_edge=LEFT, buff=0.2)
        self.say(r"Normal $\vec{D}$ jumps by the surface charge; tangential $\vec{E}$ is continuous.",
                 extra=[FadeIn(res2)],
                 hold=3.0)
        self.end()


# ================================================================== 34
class FieldLineRefraction(Base):
    """Keep E_t, scale E_n by eps1/eps2: lines of D bend; tan(th1)/tan(th2) = eps1/eps2."""

    def construct(self):
        e2 = ValueTracker(1.0)
        Y0 = -0.4
        TH1 = 35 * DEGREES
        L1 = 3.2

        def th2():
            return np.arctan(e2.get_value() * np.tan(TH1))

        lower = always_redraw(lambda: Rectangle(width=14.5, height=3.4, stroke_width=0, fill_color=S.DIELECTRIC,
                                                fill_opacity=min(1.0, 0.2 + 0.2 * e2.get_value())).move_to([0, Y0 - 1.7, 0]))
        iface = Line([-7.2, Y0, 0], [7.2, Y0, 0], color=S.INK, stroke_width=2.5)
        normal = DashedLine([-1.0, Y0 + 2.6, 0], [-1.0, Y0 - 2.8, 0], color=S.MUTED, stroke_width=2)

        def lines():
            g = VGroup()
            d1 = np.array([np.sin(TH1), -np.cos(TH1), 0])
            d2 = np.array([np.sin(th2()), -np.cos(th2()), 0])
            for x in np.arange(-7.5, 6.0, 1.1):
                p = np.array([x, Y0, 0])
                g.add(Line(p - 4.0 * d1, p, color=S.E_COLOR, stroke_width=2.5, stroke_opacity=0.45))
                g.add(Line(p, p + 4.0 * d2, color=S.E_COLOR, stroke_width=2.5, stroke_opacity=0.45))
            return g

        P = np.array([-1.0, Y0, 0])

        def vectors():
            Et = L1 * np.sin(TH1)
            En1 = L1 * np.cos(TH1)
            En2 = En1 / e2.get_value()
            a1s = P + np.array([-Et, En1, 0])
            g = VGroup(
                Arrow(a1s, P, buff=0, color=S.E_COLOR, stroke_width=7, tip_length=0.22, max_tip_length_to_length_ratio=0.15),
                Arrow(P, P + np.array([Et, -En2, 0]), buff=0, color=S.E_COLOR, stroke_width=7, tip_length=0.22,
                      max_tip_length_to_length_ratio=0.15),
                DashedLine(a1s, a1s + RIGHT * Et, color=S.TOTAL, stroke_width=3),
                DashedLine(P, P + RIGHT * Et, color=S.TOTAL, stroke_width=3).shift(DOWN * En2),
                DashedLine(a1s + RIGHT * Et, P, color=S.REFLECTED, stroke_width=3),
                DashedLine(P + RIGHT * Et, P + RIGHT * Et + DOWN * En2, color=S.REFLECTED, stroke_width=3),
                Arc(radius=0.8, start_angle=PI / 2, angle=TH1, arc_center=P, color=S.INK, stroke_width=2.5),
                Arc(radius=0.8, start_angle=-PI / 2, angle=th2(), arc_center=P, color=S.INK, stroke_width=2.5),
                S.M(r"\theta_1", size=30).move_to(P + 1.1 * np.array([-np.sin(TH1 / 2), np.cos(TH1 / 2), 0])),
                S.M(r"\theta_2", size=30).move_to(P + 1.15 * np.array([np.sin(th2() / 2), -np.cos(th2() / 2), 0])
                                                   + 0.18 * np.array([np.sin(th2() / 2), 0, 0])),
            )
            return g

        lab1 = S.M(r"\varepsilon_1", size=34, color=S.MUTED).move_to([-6.4, Y0 + 2.5, 0])
        e2l = S.M(r"\varepsilon_2/\varepsilon_1 =", size=34, color=S.MUTED).move_to([-6.9, Y0 - 2.5, 0], aligned_edge=LEFT)
        e2n = live_number(self, e2l, lambda: e2.get_value(), places=1, size=34, color=S.MUTED)
        rules = VGroup(S.M(r"E_{1t} = E_{2t}", size=34, color=S.TOTAL),
                       S.M(r"\varepsilon_1 E_{1n} = \varepsilon_2 E_{2n}", size=34, color=S.REFLECTED),
                       S.M(r"\frac{\tan\theta_1}{\tan\theta_2} = \frac{\varepsilon_1}{\varepsilon_2}", size=38))
        rules.arrange(DOWN, aligned_edge=LEFT, buff=0.22)
        rb = S.bg(rules).to_corner(UR, buff=0.35)
        t2l = S.M(r"\theta_2 =", size=34).next_to(rb, DOWN, aligned_edge=LEFT, buff=0.3)
        t2n = live_number(self, t2l, lambda: np.degrees(th2()), places=0, size=34, suffix=r"^\circ")
        ptop, pbot = 4.1, t2l.get_bottom()[1] - 0.25
        panel = Rectangle(width=rb.width + 0.6, height=ptop - pbot, stroke_width=0, fill_color=S.BG,
                          fill_opacity=0.94).move_to([rb.get_center()[0] + 0.1, (ptop + pbot) / 2, 0])

        ln, vc = always_redraw(lines), always_redraw(vectors)
        self.add(lower, iface)
        self.play(FadeIn(lab1), FadeIn(e2l), FadeIn(e2n), Create(normal), run_time=1.2)
        self.add(ln)
        self.say(r"Lines of $\vec{D}$ cross an interface at $\theta_1 = 35^\circ$ from the normal.", extra=[FadeIn(ln)],
                 hold=1.0)
        self.add(vc)
        self.say(r"Split $\vec{E}$ into tangential and normal parts at the boundary.", extra=[FadeIn(vc)], hold=1.5)
        self.say(r"The tangential part is kept; the normal part is scaled by $\varepsilon_1/\varepsilon_2$.",
                 extra=[FadeIn(panel), FadeIn(rb[0]), FadeIn(rb[1]), FadeIn(rb[2])], hold=1.0)
        self.add(t2l, t2n)
        self.say(r"Raise $\varepsilon_2$: the lines bend away from the normal inside the denser medium.",
                 extra=[FadeIn(t2l), FadeIn(t2n)])
        self.play(e2.animate.set_value(4.0), run_time=4)
        self.wait(1)
        self.play(FadeIn(rb[3]), run_time=1.2)
        self.say(r"The refraction law for field lines: $\tan\theta_1/\tan\theta_2 = \varepsilon_1/\varepsilon_2$.", hold=3.0)
        for m in (e2n, t2n):
            m.clear_updaters()
        self.end()


# ================================================================== 35
class ConductorBoundary(Base):
    """At a perfect conductor E ends normally on surface charge and H runs tangentially over surface current."""

    def construct(self):
        Y0 = -1.2
        metal = Rectangle(width=14.5, height=2.4, stroke_width=0, fill_color=S.METAL, fill_opacity=0.9).move_to([0, Y0 - 1.2, 0])
        ml = S.T(r"perfect conductor: $\vec{E} = 0$, $\vec{H} = 0$ inside", 28, color=S.BG).move_to([0, Y0 - 1.25, 0])
        rng = np.random.default_rng(3)
        xs_e = np.arange(-6.0, 6.5, 1.6)
        xs_h = xs_e + 0.8
        ang_e = rng.uniform(-70, 70, len(xs_e)) * DEGREES
        ang_h = rng.uniform(20, 160, len(xs_h)) * DEGREES
        k = ValueTracker(0.0)

        def arrows():
            g = VGroup()
            a = k.get_value()
            for x, th in zip(xs_e, ang_e):
                t = (1 - a) * th
                base = np.array([x, Y0 + 0.08, 0])
                g.add(arrow(base, 1.9 * np.array([np.sin(t), np.cos(t)]), S.E_COLOR, sw=5))
            for x, th in zip(xs_h, ang_h):
                t = (1 - a) * th
                base = np.array([x - 0.6 * np.cos(t), Y0 + 1.0 - 0.6 * np.sin(t), 0])
                g.add(arrow(base, 1.2 * np.array([np.cos(t), np.sin(t)]), S.H_COLOR, sw=5))
            return g

        ar = always_redraw(arrows)
        self.add(metal)
        self.play(FadeIn(ml), FadeIn(ar), run_time=1.5)
        self.say(r"Fields just outside a perfect conductor, before the boundary conditions are applied.", hold=1.0)
        self.say(r"No field can exist inside, so tangential $\vec{E}$ and normal $\vec{B}$ must vanish at the surface.",
                 hold=0.3)
        self.play(k.animate.set_value(1.0), run_time=3.5)
        el = S.M(r"\vec{E}", size=38, color=S.E_COLOR).move_to([xs_e[-1] + 0.35, Y0 + 2.2, 0])
        hl = S.M(r"\vec{H}", size=38, color=S.H_COLOR).move_to([xs_h[-1] - 0.1, Y0 + 1.45, 0])
        self.play(FadeIn(el), FadeIn(hl), run_time=1.2)
        charges = VGroup(*[S.M("+", size=30).move_to([x, Y0 - 0.15, 0]) for x in xs_e]).set_color(S.BG)
        currents = VGroup(*[cross_symbol([x, Y0 - 0.25, 0], S.BG, r=0.12) for x in xs_h])
        self.say(r"$\vec{E}$ lines end on surface charge $\rho_s$; $\vec{H}$ is carried by a surface current $\vec{J}_s$.",
                 extra=[FadeIn(charges), FadeIn(currents)], hold=2.0)
        rules = VGroup(S.M(r"E_t = 0,\quad D_n = \rho_s", size=36), S.M(r"B_n = 0,\quad \vec{H}_t:\ \hat{n}\times\vec{H} = \vec{J}_s", size=36))
        rules.arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        rb = S.bg(rules).to_corner(UL, buff=0.4)
        self.say(r"These four conditions fix the fields at every metal surface.", extra=[FadeIn(rb)], hold=2.5)
        self.say(r"A shield works by carrying exactly the charges and currents that cancel the field inside.", hold=3.0)
        self.end()


# ================================================================== 36
def jacobi_snapshots(V0, fixed, iters, source=None):
    """Jacobi sweeps of Laplace (or Poisson, with source = h^2 rho / eps) keeping `fixed` cells; return snapshots."""
    V = V0.copy()
    snaps = {0: V.copy()}
    last = max(iters)
    for n in range(1, last + 1):
        Vn = V.copy()
        Vn[1:-1, 1:-1] = 0.25 * (V[2:, 1:-1] + V[:-2, 1:-1] + V[1:-1, 2:] + V[1:-1, :-2])
        if source is not None:
            Vn[1:-1, 1:-1] += 0.25 * source[1:-1, 1:-1]
        Vn[fixed] = V0[fixed]
        V = Vn
        if n in iters:
            snaps[n] = V.copy()
    return snaps


class LaplaceRelaxation(Base):
    """Laplace's equation as the mean-value property: each cell relaxes to the average of its neighbours."""

    def construct(self):
        NX, NY = 61, 37
        X0, X1, Y0, Y1 = -6.0, 2.8, -2.3, 3.1
        xs, ys = np.linspace(X0, X1, NX), np.linspace(Y0, Y1, NY)
        V0 = np.zeros((NY, NX))
        V0[-1, :] = 1.0  # top plate at V0, other walls grounded
        fixed = np.zeros_like(V0, dtype=bool)
        fixed[0, :] = fixed[-1, :] = fixed[:, 0] = fixed[:, -1] = True
        steps = [0, 1, 2, 4, 8, 16, 32, 64, 128, 256, 512, 1024, 2048, 4000]
        snaps = jacobi_snapshots(V0, fixed, set(steps))
        k = ValueTracker(0)

        def img():
            return heat_image(snaps[steps[int(k.get_value())]], X0, X1, Y0, Y1, vmin=0, vmax=1, opacity=0.85)

        def cont():
            Z = snaps[steps[int(k.get_value())]]
            return contour_mobject(Z, xs, ys, [0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9], color=S.INK, sw=1.6)

        frame = Rectangle(width=X1 - X0, height=Y1 - Y0, stroke_color=S.INK, stroke_width=3).move_to(
            [(X0 + X1) / 2, (Y0 + Y1) / 2, 0])
        topl = S.M(r"V = V_0", size=30).next_to(frame, UP, buff=0.1)
        wl = S.M(r"V = 0", size=28, color=S.MUTED).next_to(frame, DOWN, buff=0.1)
        im, ct = always_redraw(img), always_redraw(cont)

        stencil = VGroup()
        cx, cy = 5.0, 1.0
        for dx, dy, lab in ((0, 0, r"V_P"), (1, 0, r"V_E"), (-1, 0, r"V_W"), (0, 1, r"V_N"), (0, -1, r"V_S")):
            sq = Square(0.8, stroke_color=S.INK, stroke_width=2, fill_color=S.REFLECTED if lab == r"V_P" else S.BG,
                        fill_opacity=0.35 if lab == r"V_P" else 0).move_to([cx + 0.8 * dx, cy + 0.8 * dy, 0])
            stencil.add(VGroup(sq, S.M(lab, size=24).move_to(sq)))
        rule = S.M(r"V_P = \tfrac{1}{4}(V_N + V_S + V_E + V_W)", size=28).next_to(stencil, DOWN, buff=0.35)
        lap = S.M(r"\nabla^2 V = 0", size=40).next_to(stencil, UP, buff=0.35)
        itl = S.M(r"\text{sweep } n =", size=32).move_to([3.6, -1.9, 0], aligned_edge=LEFT)
        itn = live_number(self, itl, lambda: steps[int(k.get_value())], places=0, size=32)

        self.add(im, frame)
        self.play(FadeIn(topl), FadeIn(wl), run_time=1.0)
        self.say(r"A box with its top at $V_0$ and the other walls grounded. Start with $V = 0$ inside.",
                 extra=[FadeIn(itl), FadeIn(itn)], hold=0.5)
        self.say(r"Laplace's equation says each point equals the average of its neighbours.",
                 extra=[FadeIn(stencil), FadeIn(rule), FadeIn(lap)], hold=1.5)
        self.add(ct)
        self.say(r"Apply that rule to every cell, again and again: the potential relaxes inward.")
        self.play(k.animate.set_value(7), run_time=5, rate_func=linear)
        self.play(k.animate.set_value(len(steps) - 1), run_time=5, rate_func=linear)
        self.say(r"When the picture stops changing, every cell is its neighbours' average: the solution.", hold=1.5)
        self.remove(ct, im)
        Z = snaps[steps[-1]]
        final_im = heat_image(Z, X0, X1, Y0, Y1, vmin=0, vmax=1, opacity=0.85)
        final_ct = contour_mobject(Z, xs, ys, [0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9], color=S.INK, sw=1.6)
        self.add(final_im, final_ct, frame)
        gy, gx = np.gradient(Z, ys, xs)

        def efield(p):
            i = int(np.clip((p[0] - X0) / (X1 - X0) * (NX - 1), 0, NX - 1))
            j = int(np.clip((p[1] - Y0) / (Y1 - Y0) * (NY - 1), 0, NY - 1))
            return np.array([-gx[j, i], -gy[j, i]])

        elines = VGroup()
        for x in np.linspace(X0 + 0.5, X1 - 0.5, 9):
            pts = trace_field_line(efield, [x, Y1 - 0.05], step=0.05, nmax=300,
                                   stop=lambda p: not (X0 + 0.05 < p[0] < X1 - 0.05 and Y0 + 0.05 < p[1] < Y1 - 0.05))
            elines.add(VMobject(stroke_color=S.E_COLOR, stroke_width=3).set_points_smoothly([[a, b, 0] for a, b in pts]))
        self.say(r"Equipotentials in black, and $\vec{E} = -\nabla V$ in red, crossing them at right angles.",
                 extra=[Create(elines, run_time=2.5)], hold=2.0)
        itn.clear_updaters()
        self.end()


# ================================================================== 37
def image_potential(X, Y, h):
    """Line charge at (0, h) above a grounded plane y = 0 (units rho_l / 2 pi eps = 1)."""
    return np.log(np.sqrt(X**2 + (Y + h) ** 2) / np.sqrt(X**2 + (Y - h) ** 2 + 1e-12))


class Uniqueness(Base):
    """Two different methods, one answer: the uniqueness theorem."""

    def construct(self):
        NX, NY = 71, 41
        X0, X1, Y0, Y1 = -3.5, 3.5, 0.0, 4.0
        H = 1.6
        xs, ys = np.linspace(X0, X1, NX), np.linspace(Y0, Y1, NY)
        Xg, Yg = np.meshgrid(xs, ys)
        Vimg = image_potential(Xg, Yg, H)
        levels = [0.15, 0.3, 0.5, 0.75, 1.0, 1.4]
        SH = np.array([-3.3, -1.2, 0])

        # relaxation: same charge, same boundaries (plane V = 0, outer edges from the far-field values)
        V0 = np.zeros((NY, NX))
        fixed = np.zeros_like(V0, dtype=bool)
        fixed[0, :] = True
        V0[-1, :] = Vimg[-1, :]
        V0[:, 0], V0[:, -1] = Vimg[:, 0], Vimg[:, -1]
        fixed[-1, :] = fixed[:, 0] = fixed[:, -1] = True
        hgrid = xs[1] - xs[0]
        src = np.zeros_like(V0)
        jq, iq = int(round(H / hgrid)), NX // 2
        src[jq, iq] = 2 * np.pi / 1.0  # rho_l h^2 / eps for a unit line charge in these units
        Vrel = jacobi_snapshots(V0, fixed, {6000}, source=src)[6000]

        plane = Line([X0, Y0, 0], [X1, Y0, 0], color=S.METAL, stroke_width=8).shift(SH)
        q = VGroup(Circle(radius=0.14, stroke_width=0, fill_color=S.COPPER, fill_opacity=1),
                   S.M("+", size=24, color=S.BG)).move_to([0, H, 0] + SH)
        img_ct = contour_mobject(Vimg, xs, ys, levels, color=S.INK, sw=9).shift(SH).set_stroke(opacity=0.22)
        rel_ct = contour_mobject(Vrel, xs, ys, levels, color=S.TOTAL, sw=3).shift(SH)
        rel_ct_dash = DashedVMobject(rel_ct, num_dashes=220, dashed_ratio=0.55)
        ghost = VGroup(Circle(radius=0.14, stroke_color=S.COPPER, stroke_width=2.5).set_fill(opacity=0),
                       S.M("-", size=24, color=S.COPPER)).move_to([0, -H, 0] + SH)
        ghost_l = DashedLine(q.get_bottom(), ghost.get_top(), color=S.MUTED, stroke_width=1.5,
                             dash_length=0.08).set_z_index(-1)

        self.play(Create(plane), FadeIn(q), run_time=1.2)
        self.say(r"A line charge above a grounded plane. Solve for $V$ in two completely different ways.", hold=1.0)
        key1 = Line(ORIGIN, RIGHT * 0.6, color=S.INK, stroke_width=7, stroke_opacity=0.28)
        key2 = DashedLine(ORIGIN, RIGHT * 0.6, color=S.TOTAL, stroke_width=3, dash_length=0.08)
        m1 = VGroup(key1, S.T(r"Method 1: image charge (formula)", 28)).arrange(RIGHT, buff=0.2)
        m1.move_to([0.7, 2.2, 0], aligned_edge=LEFT)
        self.say(r"Method 1: replace the plane by an image charge and write $V$ down.",
                 extra=[FadeIn(m1), FadeIn(ghost), FadeIn(ghost_l), Create(img_ct, run_time=2.5)],
                 hold=1.0)
        m2 = VGroup(key2, S.T(r"Method 2: relaxation grid (numbers)", 28, color=S.TOTAL)).arrange(RIGHT, buff=0.2)
        m2.next_to(m1, DOWN, aligned_edge=LEFT, buff=0.3)
        self.say(r"Method 2: relax a grid with the same charge and the same boundary values.",
                 extra=[FadeIn(m2), Create(rel_ct_dash, run_time=3)], hold=1.5)
        self.say(r"The two sets of equipotentials lie on top of each other.", hold=2.5)
        thm = VGroup(S.T(r"Same charges + same boundary values", 30),
                     S.T(r"$\Rightarrow$ the same $V$ everywhere", 30)).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        thm.next_to(m2, DOWN, aligned_edge=LEFT, buff=0.6)
        self.say(r"Uniqueness: any $V$ that satisfies the equation and the boundary conditions is the solution.",
                 extra=[FadeIn(thm)], hold=3.0)
        self.say(r"That is why a clever guess, such as an image, is a valid method.", hold=2.5)
        self.end()


# ================================================================== 38
class MethodOfImages(Base):
    """An image charge makes the plane an equipotential; the real half of the field is unchanged."""

    def construct(self):
        H = 1.5
        Y0 = -1.0
        SH = np.array([0, Y0, 0])
        on = ValueTracker(0.0)

        def field(p):
            r1 = p - np.array([0, H])
            r2 = p - np.array([0, -H])
            return r1 / (np.dot(r1, r1) ** 1.5 + 1e-9) - on.get_value() * r2 / (np.dot(r2, r2) ** 1.5 + 1e-9)

        def lines(upper_only=False):
            g = VGroup()
            for a in np.linspace(0, TAU, 18, endpoint=False) + PI / 18:
                st = np.array([0, H]) + 0.15 * np.array([np.cos(a), np.sin(a)])
                pts = trace_field_line(field, st, step=0.04, nmax=500,
                                       stop=lambda p: abs(p[0]) > 7.3 or p[1] > 4.6 - Y0 or p[1] < -3.0 - Y0
                                       or (on.get_value() > 0.5 and p[1] < 0.0)
                                       or np.hypot(p[0], p[1] + H) < 0.1)
                if upper_only:
                    pts = pts[pts[:, 1] >= -0.02]
                if len(pts) > 2:
                    g.add(VMobject(stroke_color=S.E_COLOR, stroke_width=2.5).set_points_smoothly(
                        [[a_, b_, 0] + SH for a_, b_ in pts]))
            return g

        plane = Line([-7.2, 0, 0], [7.2, 0, 0], color=S.METAL, stroke_width=8).shift(SH)
        q = VGroup(Circle(radius=0.2, stroke_width=0, fill_color=S.COPPER, fill_opacity=1),
                   S.M("+", size=30, color=S.BG)).move_to([0, H, 0] + SH).set_z_index(5)
        q.add(S.bg(S.M("q", size=34)).next_to(q, RIGHT, buff=0.2).shift(UP * 0.25))
        qi = VGroup(Circle(radius=0.2, stroke_color=S.COPPER, stroke_width=3, fill_color=S.BG, fill_opacity=1),
                    S.M("-", size=30, color=S.COPPER)).move_to([0, -H, 0] + SH).set_z_index(5)
        qi.add(S.bg(S.M("-q", size=34, color=S.COPPER)).next_to(qi, RIGHT, buff=0.2).shift(DOWN * 0.25))

        free = lines()
        self.play(Create(plane), FadeIn(q), run_time=1.2)
        self.say(r"A point charge $q$ at height $h$ above a grounded conducting plane.", hold=0.5)
        self.say(r"Its own field alone meets the plane at an angle: the plane would not be an equipotential.",
                 extra=[Create(free, run_time=2)], hold=1.0)
        on.set_value(1.0)
        both = VGroup()
        for a in np.linspace(0, TAU, 18, endpoint=False) + PI / 18:
            st = np.array([0, H]) + 0.15 * np.array([np.cos(a), np.sin(a)])
            pts = trace_field_line(field, st, step=0.04, nmax=500,
                                   stop=lambda p: abs(p[0]) > 7.3 or p[1] > 4.6 - Y0 or np.hypot(p[0], p[1] + H) < 0.12)
            both.add(VMobject(stroke_color=S.E_COLOR, stroke_width=2.5).set_points_smoothly([[a_, b_, 0] + SH for a_, b_ in pts]))
        self.say(r"Add an image charge $-q$ at depth $h$ below and remove the plane.",
                 extra=[FadeIn(qi), FadeOut(free), FadeIn(both), plane.animate.set_stroke(opacity=0.25)], hold=1.5)
        self.say(r"By symmetry the mid-plane is now at $V = 0$, and every line crosses it at right angles.", hold=2.0)
        upper = VGroup()
        for m in both:
            pts = m.get_points()
            pts = pts[pts[:, 1] >= Y0 - 0.01]
            if len(pts) > 4:
                n = (len(pts) // 4) * 4
                upper.add(VMobject(stroke_color=S.E_COLOR, stroke_width=2.5).set_points(pts[:n]))
        x = np.linspace(-6.8, 6.8, 69)
        sig = -H / (x * x + H * H) ** 1.5
        bars = VGroup(*[Rectangle(width=0.16, height=-0.9 * s * H * H, stroke_width=0, fill_color=S.COPPER,
                                  fill_opacity=0.8).move_to([xx, Y0 + 0.45 * s * H * H, 0]) for xx, s in zip(x, sig)])
        sl = S.M(r"\rho_s = -\frac{q\,h}{2\pi (x^2 + h^2)^{3/2}}", size=32).move_to([4.7, Y0 - 1.5, 0])
        self.say(r"Keep only the real half: it is the true field, and $\rho_s$ is the induced surface charge.",
                 extra=[FadeOut(both), FadeIn(upper), FadeOut(qi), plane.animate.set_stroke(opacity=1), FadeIn(bars),
                        FadeIn(sl)], hold=3.0)
        self.say(r"A wire above a ground plane is solved the same way: the wire plus its image.", hold=2.5)
        self.end()


# ================================================================== 39
class SeparationOfVariables(Base):
    """Fourier sine terms added one at a time converge to the boundary voltage and build the interior."""

    def construct(self):
        a, b = 1.0, 0.6
        X0, X1, Y0, Y1 = -5.8, 1.2, -2.4, 1.8
        NX, NY = 141, 85
        xs, ys = np.linspace(0, a, NX), np.linspace(0, b, NY)
        Xg, Yg = np.meshgrid(xs, ys)
        sx, sy = (X1 - X0) / a, (Y1 - Y0) / b
        N = ValueTracker(1)
        ns = [1, 3, 5, 7, 9, 15, 25, 51]

        def V(nmax, Xa, Ya):
            out = 0 * Xa
            for n in range(1, nmax + 1, 2):
                out = out + 4 / (n * np.pi) * np.sin(n * np.pi * Xa / a) * np.sinh(n * np.pi * Ya / a) / np.sinh(n * np.pi * b / a)
            return out

        cache = {n: V(n, Xg, Yg) for n in ns}

        def nmax():
            return ns[int(N.get_value())] if N.get_value() >= 0 else 1

        def img():
            return heat_image(cache[nmax()], X0, X1, Y0, Y1, vmin=0, vmax=1, opacity=0.85)

        def cont():
            return contour_mobject(cache[nmax()], [X0 + sx * x for x in xs], [Y0 + sy * y for y in ys],
                                   [0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9], color=S.INK, sw=1.5)

        frame = Rectangle(width=X1 - X0, height=Y1 - Y0, stroke_color=S.INK, stroke_width=3).move_to(
            [(X0 + X1) / 2, (Y0 + Y1) / 2, 0])
        tl = S.M(r"V = V_0", size=28).next_to(frame, UP, buff=0.1)
        gl = S.M(r"V = 0", size=26, color=S.MUTED).next_to(frame, LEFT, buff=0.1)

        # top-edge plot of the partial sum against the target V0
        bx = Axes(x_range=[0, 1, 0.5], y_range=[0, 1.3, 1], x_length=4.6, y_length=1.9,
                  axis_config={"color": S.MUTED, "stroke_width": 2, "include_tip": False, "include_ticks": False})
        bx.move_to([4.3, 1.6, 0])
        tgt = DashedLine(bx.c2p(0, 1), bx.c2p(1, 1), color=S.INK, stroke_width=2)
        bl = S.T(r"top edge, $y = b$", 24, color=S.MUTED).next_to(bx, UP, buff=0.1)

        def edge():
            xx = np.linspace(0, 1, 600)
            return bx.plot_line_graph(xx, V(nmax(), xx, b * np.ones_like(xx)), add_vertex_dots=False,
                                      line_color=S.TOTAL, stroke_width=3)

        terml = S.M(r"\text{terms up to } n =", size=30).move_to([2.2, -0.2, 0], aligned_edge=LEFT)
        termn = live_number(self, terml, lambda: nmax(), places=0, size=30)
        ser = S.bg(S.M(r"V = \sum_{n\ \text{odd}} \frac{4V_0}{n\pi}\,\sin\frac{n\pi x}{a}\,\frac{\sinh(n\pi y/a)}{\sinh(n\pi b/a)}",
                       size=28)).move_to([4.45, -1.4, 0])

        N.set_value(0)
        im, ct, ed = always_redraw(img), always_redraw(cont), always_redraw(edge)
        self.add(im, frame)
        self.play(FadeIn(tl), FadeIn(gl), run_time=1.0)
        self.say(r"A trough: top held at $V_0$, other sides grounded. Try $V = X(x)\,Y(y)$.", extra=[FadeIn(ser)], hold=1.0)
        self.add(ct)
        self.say(r"Each term $\sin(n\pi x/a)\sinh(n\pi y/a)$ satisfies Laplace's equation and the grounded sides.",
                 extra=[FadeIn(ct)], hold=1.5)
        self.add(ed)
        self.say(r"Add terms one at a time so that their sum matches $V_0$ along the top.",
                 extra=[FadeIn(bx), FadeIn(tgt), FadeIn(bl), FadeIn(ed), FadeIn(terml), FadeIn(termn)])
        for k in range(1, len(ns)):
            self.play(N.animate.set_value(k), run_time=0.01)
            self.wait(1.0)
        self.say(r"The sum converges to $V_0$; the overshoot at the corners is the Gibbs phenomenon.", hold=2.0)
        self.say(r"Below the top the $\sinh$ ratio kills high $n$ quickly: a few terms describe most of the trough.", hold=3.0)
        termn.clear_updaters()
        self.end()


# ================================================================== 40
class PoissonCurvature(Base):
    """d^2V/dx^2 = -rho/eps: V is straight where there is no charge and bends where there is."""

    def construct(self):
        amp = ValueTracker(0.0)
        d, a1, a2 = 1.0, 0.4, 0.6  # plate gap, charge layer between a1 and a2 (normalised)

        def rho(x):
            return np.where((x > a1) & (x < a2), amp.get_value(), 0.0)

        def Vx(x):
            # exact solution of V'' = -rho with V(0) = 0, V(d) = 1 (units eps = 1)
            r = amp.get_value()
            xs = np.asarray(x, dtype=float)
            # particular part: double integral of -rho
            def P(t):
                t = np.asarray(t, dtype=float)
                out = np.zeros_like(t)
                m = (t > a1) & (t < a2)
                out[m] = -r * (t[m] - a1) ** 2 / 2
                m2 = t >= a2
                out[m2] = -r * ((a2 - a1) ** 2 / 2 + (a2 - a1) * (t[m2] - a2))
                return out
            c = 1.0 - P(np.array([d]))[0]
            return P(xs) + c * xs / d

        ax = Axes(x_range=[0, 1, 0.2], y_range=[0, 1.6, 0.5], x_length=7.6, y_length=3.6,
                  axis_config={"color": S.MUTED, "stroke_width": 2, "include_tip": False, "include_ticks": False})
        ax.move_to([-1.2, 0.55, 0])
        rax = Axes(x_range=[0, 1, 0.2], y_range=[0, 20, 5], x_length=7.6, y_length=1.0,
                   axis_config={"color": S.MUTED, "stroke_width": 2, "include_tip": False, "include_ticks": False})
        rax.next_to(ax, DOWN, buff=0.45)
        plates = VGroup(Line(ax.c2p(0, 0), ax.c2p(0, 1.6), color=S.COPPER, stroke_width=8),
                        Line(ax.c2p(1, 0), ax.c2p(1, 1.6), color=S.COPPER, stroke_width=8))
        pl = VGroup(S.M(r"V = 0", size=28).next_to(ax.c2p(0, 0), LEFT, buff=0.2),
                    S.M(r"V = V_0", size=28).next_to(ax.c2p(1, 1), RIGHT, buff=0.2))
        xl = S.M("x", size=30, color=S.MUTED).next_to(rax.c2p(1, 0), RIGHT, buff=0.15)

        def vcurve():
            xx = np.linspace(0, 1, 300)
            return VMobject(stroke_color=S.INK, stroke_width=5).set_points_as_corners([ax.c2p(x, y) for x, y in zip(xx, Vx(xx))])

        def rbar():
            r = amp.get_value()
            if r < 0.05:
                return VMobject()
            return Polygon(rax.c2p(a1, 0), rax.c2p(a1, r), rax.c2p(a2, r), rax.c2p(a2, 0), stroke_width=0,
                           fill_color=S.COPPER, fill_opacity=0.6)

        def eslope():
            # E = -dV/dx shown as red arrows along the axis (pointing -x where V rises)
            g = VGroup()
            for x in np.linspace(0.12, 0.92, 8):
                h = 1e-4
                E = -(Vx(np.array([x + h]))[0] - Vx(np.array([x - h]))[0]) / (2 * h)
                p = ax.c2p(x, 0.06) - RIGHT * 0.15 * E
                g.add(Arrow(p, p + RIGHT * 0.3 * E, buff=0, color=S.E_COLOR, stroke_width=4, tip_length=0.14,
                            max_tip_length_to_length_ratio=0.4))
            return g

        vl = S.M("V(x)", size=30).next_to(ax.c2p(0.05, 1.45), RIGHT, buff=0.1)
        rl = S.M(r"\rho_v(x)", size=28, color=S.COPPER).next_to(rax, LEFT, buff=0.15)
        eq = S.bg(S.M(r"\frac{d^2V}{dx^2} = -\frac{\rho_v}{\varepsilon}", size=44)).to_corner(UR, buff=0.4)
        vc, rb, es = always_redraw(vcurve), always_redraw(rbar), always_redraw(eslope)
        self.play(Create(ax), Create(rax), FadeIn(plates), FadeIn(pl), FadeIn(xl), run_time=1.2)
        self.add(vc, rb)
        self.say(r"Between two plates with no charge, $V$ is a straight line: zero curvature.",
                 extra=[FadeIn(vc), FadeIn(vl), FadeIn(rl)], hold=1.5)
        self.say(r"Poisson's equation: the curvature of $V$ is set by the local charge density.", extra=[FadeIn(eq)],
                 hold=1.0)
        self.say(r"Put a layer of positive charge in the middle: $V$ bends downward there only.")
        self.play(amp.animate.set_value(18.0), run_time=4)
        self.wait(1)
        self.add(es)
        self.say(r"Outside the layer $V$ is straight, so $\vec{E} = -dV/dx$ is uniform; it jumps across the charge.",
                 extra=[FadeIn(es)], hold=2.0)
        self.play(amp.animate.set_value(6.0), run_time=2)
        self.play(amp.animate.set_value(18.0), run_time=2)
        self.say(r"Read it backwards: wherever $V$ is curved, there must be charge.", hold=3.0)
        self.end()
