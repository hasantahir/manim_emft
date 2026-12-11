"""ENG3023 Part 2 (Maxwell's equations): divergence, curl and the integral theorems, ~30 s each.

    uv run manim -qh --format=mp4 eng3023/l2_operators.py Divergence
    uv run manim -qh --format=mp4 eng3023/l2_operators.py Curl
    uv run manim -qh --format=mp4 eng3023/l2_operators.py IntegralTheorems

Divergence: E = (0.9 sin(x/1.5), 0.3), so div E = 0.6 cos(x/1.5) exactly; the
readout is the outward flux through the drawn box divided by its area,
integrated numerically, and it converges to div E as the box shrinks.
Curl: H of a uniform current density J in a round conductor of radius a,
H = J r / 2 inside and J a^2 / (2 r) outside; curl H = J inside and 0 outside.
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from manim import *  # noqa: E402,F403

import style as S  # noqa: E402
from common import Base, arrow_head, dot_symbol  # noqa: E402

S.setup()


def readout(tex, value, places=2, size=38):
    g = VGroup(S.M(tex, size=size), DecimalNumber(value, num_decimal_places=places, font_size=size + 2, color=S.INK,
                                                  include_sign=True))
    return g.arrange(RIGHT, buff=0.15)


# ================================================================== 14
class Divergence(Base):
    """Divergence is outward flux per unit volume of a vanishing box."""

    def construct(self):
        def E(p):
            return np.array([0.9 * np.sin(p[0] / 1.5), 0.3, 0])

        def div(x):
            return 0.6 * np.cos(x / 1.5)

        field = ArrowVectorField(E, x_range=[-7, 7, 0.8], y_range=[-3.6, 3.6, 0.8], color=S.E_COLOR,
                                 length_func=lambda n: 0.75 * n)
        px = ValueTracker(0.0)
        h = ValueTracker(3.0)
        PY = 0.4

        def flux_per_area():
            x, s = px.get_value(), h.get_value()
            y = np.linspace(-s / 2, s / 2, 101)
            # left and right faces (E_y is uniform, so top and bottom cancel exactly)
            out = np.trapezoid(np.full_like(y, 0.9 * np.sin((x + s / 2) / 1.5)), y)
            out -= np.trapezoid(np.full_like(y, 0.9 * np.sin((x - s / 2) / 1.5)), y)
            return out / (s * s)

        def box():
            x, s = px.get_value(), h.get_value()
            c = np.array([x, PY, 0])
            g = VGroup(Square(side_length=s, stroke_color=S.INK, stroke_width=4, fill_color=S.BG,
                              fill_opacity=0.55).move_to(c))
            for n in (RIGHT, LEFT, UP, DOWN):
                f = np.dot(E(c + n * s / 2), n)
                L = 0.25 + 0.5 * abs(f)
                col = S.TOTAL if f > 0 else S.REFLECTED
                p = c + n * s / 2
                g.add(Arrow(p - (0 if f > 0 else L) * n, p + (L if f > 0 else 0) * n, buff=0, color=col,
                            stroke_width=5, tip_length=0.16, max_tip_length_to_length_ratio=0.5))
            return g

        defn = S.bg(S.M(r"\nabla\cdot\vec{E} = \lim_{\Delta V\to 0}\frac{1}{\Delta V}\oint_S \vec{E}\cdot d\vec{A}",
                        size=40)).to_corner(UL, buff=0.4)
        r1 = readout(r"\frac{1}{\Delta V}\oint \vec{E}\cdot d\vec{A} =", flux_per_area())
        r2 = readout(r"\nabla\cdot\vec{E} =", div(0.0))
        panel = VGroup(r1, r2).arrange(DOWN, aligned_edge=RIGHT, buff=0.25).to_corner(UR, buff=0.4)
        r1[1].add_updater(lambda m: m.set_value(flux_per_area()))
        r2[1].add_updater(lambda m: m.set_value(div(px.get_value())))
        pbg = BackgroundRectangle(panel, color=S.BG, fill_opacity=0.9, buff=0.15)

        self.play(FadeIn(field), run_time=1.5)
        bx = always_redraw(box)
        self.say(r"Put a small box in the field $\vec{E}$ and add up the flux leaving through its faces.",
                 extra=[FadeIn(bx)], hold=1.5)
        self.say(r"Divide by the volume and shrink the box: the ratio tends to $\nabla\cdot\vec{E}$ at that point.",
                 extra=[FadeIn(defn), FadeIn(pbg), FadeIn(panel)])
        self.play(h.animate.set_value(1.0), run_time=4)
        self.wait(1)
        self.say(r"Here more flux leaves than enters: a source, $\nabla\cdot\vec{E} > 0$.", hold=1.5)
        self.say(r"Where the field only passes through, in equals out: $\nabla\cdot\vec{E} = 0$.",
                 extra=[px.animate.set_value(1.5 * PI / 2)])
        self.wait(1.5)
        self.say(r"Where more enters than leaves: a sink, $\nabla\cdot\vec{E} < 0$.",
                 extra=[px.animate.set_value(1.5 * PI)])
        self.wait(1.5)
        law = S.bg(S.M(r"\nabla\cdot\vec{D} = \rho_v", size=46)).next_to(defn, DOWN, aligned_edge=LEFT, buff=0.3)
        self.say(r"Gauss's law at a point: the divergence of $\vec{D}$ is the local charge density.",
                 extra=[FadeIn(law)], hold=3.0)
        for m in (r1[1], r2[1]):
            m.clear_updaters()
        self.end()


# ================================================================== 15
class Curl(Base):
    """Curl is circulation per unit area; a paddle wheel spins only where it is non-zero."""

    def construct(self):
        A, J = 1.3, 1.4
        C = np.array([-0.6, -0.4, 0])

        def H(p):
            d = p - C
            r = np.hypot(d[0], d[1]) + 1e-9
            mag = J * r / 2 if r < A else J * A * A / (2 * r)
            return mag * np.array([-d[1] / r, d[0] / r, 0])

        def curl(p):
            return J if np.linalg.norm((p - C)[:2]) < A else 0.0

        cond = Circle(radius=A, stroke_color=S.COPPER, stroke_width=3, fill_color=S.COPPER, fill_opacity=0.25).move_to(C)
        jsyms = VGroup(*[dot_symbol(C + [x, y, 0], S.COPPER, r=0.09, sw=2) for x in (-0.6, 0, 0.6) for y in (-0.6, 0, 0.6)
                         if x * x + y * y < 0.8])
        field = ArrowVectorField(H, x_range=[-7, 7, 0.65], y_range=[-3.4, 3.4, 0.65], color=S.H_COLOR,
                                 length_func=lambda n: min(0.9 * n, 0.6))

        pos = ValueTracker(0.0)

        def wheel_pos():
            # from inside the conductor to well outside it
            a = pos.get_value()
            return C + (1 - a) * np.array([0.6, 0.0, 0]) + a * np.array([3.2, 0.0, 0])

        wheel = VGroup(Circle(radius=0.07, color=S.INK, fill_opacity=1),
                       *[Line(ORIGIN, 0.42 * np.array([np.cos(k * PI / 2), np.sin(k * PI / 2), 0]), color=S.INK,
                              stroke_width=5) for k in range(4)])
        wheel.set_z_index(5).move_to(wheel_pos())

        def spin(m, dt):
            p = wheel_pos()
            m.rotate(1.2 * curl(p) * dt, about_point=m[0].get_center())
            m.shift(p - m[0].get_center())

        self.play(FadeIn(cond), FadeIn(jsyms), FadeIn(field), run_time=1.5)
        self.say(r"$\vec{H}$ in and around a wire carrying a uniform current density $\vec{J}$ out of the page.",
                 hold=1.5)
        defn = S.bg(S.M(r"(\nabla\times\vec{H})\cdot\hat{n} = \lim_{\Delta A\to 0}\frac{1}{\Delta A}\oint_C \vec{H}\cdot d\vec{l}",
                        size=38)).to_corner(UL, buff=0.4)
        self.add(wheel)
        wheel.add_updater(spin)
        self.say(r"A paddle wheel spins where the field circulates: inside the wire, $\nabla\times\vec{H} = \vec{J}$.",
                 extra=[FadeIn(defn)])
        self.wait(3)
        self.say(r"Outside, the field lines still curve round, but the wheel does not spin: $\nabla\times\vec{H} = 0$.")
        self.play(pos.animate.set_value(1.0), run_time=3)
        self.wait(2.5)
        self.say(r"Curl measures local rotation, not the curvature of the field lines.", hold=2.0)
        law = S.bg(S.M(r"\nabla\times\vec{H} = \vec{J} + \frac{\partial\vec{D}}{\partial t}", size=44))
        law.next_to(defn, DOWN, aligned_edge=LEFT, buff=0.3)
        self.say(r"Amp\`ere--Maxwell law at a point: the curl of $\vec{H}$ is the local current density.",
                 extra=[FadeIn(law)], hold=3.0)
        wheel.clear_updaters()
        self.end()


# ================================================================== 16
class IntegralTheorems(Base):
    """Tiling a surface: shared edges cancel, leaving the boundary (Stokes, then divergence)."""

    def construct(self):
        s = 1.05
        cells = [(i, j) for i in range(4) for j in range(3) if (i, j) != (3, 2)]
        org = np.array([-4.6, -1.8, 0])

        def corner(i, j):
            return org + np.array([i * s, j * s, 0])

        squares = VGroup(*[Square(side_length=s, stroke_color=S.FAINT, stroke_width=2, fill_color=S.DIELECTRIC,
                                  fill_opacity=0.6).move_to(corner(i, j) + [s / 2, s / 2, 0]) for i, j in cells])
        cellset = set(cells)

        def edges(i, j):
            """(start, end, outward normal, neighbour) for the four edges, anticlockwise."""
            a, b, c, d = corner(i, j), corner(i + 1, j), corner(i + 1, j + 1), corner(i, j + 1)
            return [(a, b, DOWN, (i, j - 1)), (b, c, RIGHT, (i + 1, j)), (c, d, UP, (i, j + 1)), (d, a, LEFT, (i - 1, j))]

        circ, flux = [], []
        for i, j in cells:
            for p, q, n, nb in edges(i, j):
                mid, t = (p + q) / 2, (q - p) / s
                shared = nb in cellset
                ar = Arrow(mid - 0.22 * t - 0.13 * n, mid + 0.22 * t - 0.13 * n, buff=0, color=S.H_COLOR,
                           stroke_width=4, tip_length=0.13, max_tip_length_to_length_ratio=0.4)
                circ.append((ar, shared))
                fl = Arrow(mid - 0.02 * n, mid + 0.34 * n, buff=0, color=S.E_COLOR, stroke_width=4, tip_length=0.13,
                           max_tip_length_to_length_ratio=0.45).shift(0.1 * t * (1 if n[0] + n[1] > 0 else -1))
                flux.append((fl, shared))

        circ_all = VGroup(*[a for a, _ in circ])
        inner_c = VGroup(*[a for a, sh in circ if sh])
        self.play(FadeIn(squares), run_time=1.2)
        self.say(r"Split a surface into small cells and add up the circulation of $\vec{H}$ round each one.",
                 extra=[LaggedStart(*[GrowArrow(a) for a in circ_all], lag_ratio=0.01, run_time=2)], hold=1.0)
        self.say(r"On every shared edge the two contributions point opposite ways and cancel.",
                 extra=[inner_c.animate.set_opacity(0.25)])
        self.play(FadeOut(inner_c), run_time=1.5)
        stokes = S.bg(S.M(r"\iint_S (\nabla\times\vec{H})\cdot d\vec{A} = \oint_C \vec{H}\cdot d\vec{l}", size=42))
        stokes.to_corner(UR, buff=0.5)
        self.say(r"Only the boundary survives: Stokes' theorem.", extra=[FadeIn(stokes)], hold=2.5)

        outer_c = VGroup(*[a for a, sh in circ if not sh])
        flux_all = VGroup(*[a for a, _ in flux])
        inner_f = VGroup(*[a for a, sh in flux if sh])
        self.play(FadeOut(outer_c), run_time=1.0)
        self.say(r"The same bookkeeping with the flux of $\vec{E}$ out of each cell of a volume.",
                 extra=[LaggedStart(*[GrowArrow(a) for a in flux_all], lag_ratio=0.01, run_time=2)])
        self.play(inner_f.animate.set_opacity(0.25), run_time=1.0)
        self.play(FadeOut(inner_f), run_time=1.2)
        gauss = S.bg(S.M(r"\iiint_V \nabla\cdot\vec{E}\,dV = \oint_S \vec{E}\cdot d\vec{A}", size=42))
        gauss.next_to(stokes, DOWN, aligned_edge=RIGHT, buff=0.4)
        self.say(r"Flux out of shared faces cancels: the divergence theorem.", extra=[FadeIn(gauss)], hold=2.5)
        self.say(r"Both theorems turn the point form of Maxwell's equations into the integral form.", hold=2.5)
        self.end()
