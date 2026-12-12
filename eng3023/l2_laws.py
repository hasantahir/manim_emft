"""ENG3023 Part 2 (Maxwell's equations): the two curl laws in integral form, ~30 s each.

    uv run manim -qh --format=mp4 eng3023/l2_laws.py AmpereCirculation
    uv run manim -qh --format=mp4 eng3023/l2_laws.py FaradayLaw
    uv run manim -qh --format=mp4 eng3023/l2_laws.py DisplacementCurrent

Readouts are computed: the circulation of H is summed numerically along the
drawn path, and the Faraday traces use Phi = B A sin(wt), emf = -dPhi/dt.
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from manim import *  # noqa: E402,F403

import style as S  # noqa: E402
from common import Base, arrow_head, cross_symbol, dot_symbol  # noqa: E402

S.setup()


def wire(center, r=0.2, out=True):
    c = Circle(radius=r, stroke_width=0, fill_color=S.COPPER, fill_opacity=1).move_to(center)
    sym = dot_symbol(center, S.BG, r=0.12) if out else cross_symbol(center, S.BG, r=0.12)
    return VGroup(c, sym).set_z_index(6)


# ================================================================== 11
class AmpereCirculation(Base):
    """The circulation of H round any closed path equals the current it encloses."""

    def construct(self):
        W = np.array([-2.2, 0.3, 0])
        cx = ValueTracker(0.0)
        a = ValueTracker(0.0)

        def H(p):
            d = p[:, :2] - W[:2]
            r2 = np.sum(d * d, axis=1)[:, None]
            return np.stack([-d[:, 1], d[:, 0]], axis=1) / (TAU * r2)  # I = 1

        # H lines: circles with geometric radii, so line density falls as 1/r
        hl = VGroup()
        for n in range(8):
            r = 0.55 * 1.33**n
            hl.add(Circle(radius=r, color=S.H_COLOR, stroke_width=2).move_to(W))
            hl.add(arrow_head(W + [0, r, 0], LEFT, S.H_COLOR, size=0.13))
        self.play(FadeIn(wire(W)), Create(hl), run_time=2)
        self.say(r"A current $I$ out of the page: $\vec{H}$ circles the wire, weaker as $1/r$.", hold=1.5)

        def path_pts(n=360):
            t = np.linspace(0, TAU, n, endpoint=False)
            k = a.get_value()
            r = 1.7 * (1 + k * np.sin(3 * t + 0.4) + 0.5 * k * np.cos(2 * t))
            c = W + np.array([cx.get_value(), 0, 0])
            return np.stack([c[0] + 1.25 * r * np.cos(t), c[1] + r * np.sin(t), 0 * t], axis=1)

        def circulation():
            p = path_pts(2000)
            dl = np.roll(p, -1, axis=0) - p
            mid = p + dl / 2
            return float(np.sum(np.sum(H(mid) * dl[:, :2], axis=1)))

        def path():
            p = path_pts()
            g = VGroup(Polygon(*p, stroke_color=S.INK, stroke_width=4, fill_opacity=0))
            for i in range(0, len(p), 45):  # direction of dl (anticlockwise)
                g.add(arrow_head(p[i], p[(i + 1) % len(p)] - p[i], S.INK, size=0.17))
            return g

        def h_samples():
            p = path_pts()[::30]
            g = VGroup()
            for q, h in zip(p, H(p)):
                g.add(Arrow(q, q + 7.0 * np.append(h, 0), buff=0, color=S.H_COLOR, stroke_width=4,
                            max_tip_length_to_length_ratio=0.35, tip_length=0.14))
            return g

        pth, hs = always_redraw(path), always_redraw(h_samples)
        rd = VGroup(S.M(r"\frac{1}{I}\oint_C \vec{H}\cdot d\vec{l} =", size=38),
                    DecimalNumber(1.0, num_decimal_places=2, font_size=40, color=S.INK)).arrange(RIGHT, buff=0.15)
        rd.to_corner(UR, buff=0.5)
        rd[1].add_updater(lambda m: m.set_value(circulation() + 0.0))
        rdb = BackgroundRectangle(rd, color=S.BG, fill_opacity=0.9, buff=0.15)
        self.add(pth)
        self.say(r"Walk round a closed path $C$ and add up $\vec{H}\cdot d\vec{l}$.",
                 extra=[FadeIn(pth), FadeIn(rdb), FadeIn(rd)], hold=1.0)
        self.add(hs)
        self.say(r"Far from the wire $\vec{H}$ is weaker but the path is longer: the sum stays $I$.",
                 extra=[FadeIn(hs)])
        self.play(a.animate.set_value(0.25), run_time=4, rate_func=there_and_back_with_pause)
        self.say(r"Move the path off the wire: positive and negative parts cancel, the sum is zero.")
        self.play(cx.animate.set_value(4.6), run_time=4, rate_func=smooth)
        self.wait(1)
        law = S.bg(S.M(r"\oint_C \vec{H}\cdot d\vec{l} = I_{\text{enc}}", size=46)).to_corner(UL, buff=0.5)
        self.say(r"Amp\`ere's law: the circulation of $\vec{H}$ equals the current through the path.",
                 extra=[FadeIn(law)], hold=3.0)
        rd[1].clear_updaters()
        self.end()


# ================================================================== 12
class FaradayLaw(Base):
    """A changing flux through a loop drives a circulating E: emf = -dPhi/dt."""

    def construct(self):
        t = ValueTracker(0.0)
        w = ValueTracker(1.8)  # loop width
        HGT = 2.6
        X0, Y0 = -5.6, -0.9  # lower-left corner of the loop

        def B(tt):
            return np.sin(TAU * tt)

        def amp():
            return w.get_value() / 1.8

        def flux(tt):
            return amp() * B(tt)

        def emf(tt):
            return -amp() * np.cos(TAU * tt)  # -dPhi/dt, normalised

        def loop():
            return Rectangle(width=w.get_value(), height=HGT, stroke_color=S.COPPER, stroke_width=6).move_to(
                [X0 + w.get_value() / 2, Y0 + HGT / 2, 0])

        def bfield():
            g = VGroup()
            b = B(t.get_value())
            if abs(b) < 0.04:
                return g
            for x in np.arange(-6.0, -1.2, 0.6):
                for y in np.arange(Y0 - 0.5, Y0 + HGT + 0.4, 0.6):
                    r = 0.05 + 0.1 * abs(b)
                    g.add((dot_symbol if b > 0 else cross_symbol)([x, y, 0], S.H_COLOR, r=r, sw=2))
            return g

        def e_arrows():
            g = VGroup()
            e = emf(t.get_value())
            if abs(e) < 0.08:
                return g
            x0, x1, y0, y1 = X0, X0 + w.get_value(), Y0, Y0 + HGT
            mids = [((x0 + x1) / 2, y0, RIGHT), (x1, (y0 + y1) / 2, UP), ((x0 + x1) / 2, y1, LEFT), (x0, (y0 + y1) / 2, DOWN)]
            L = 0.35 * abs(e)
            for mx, my, d in mids:
                d = np.array(d) * np.sign(e)  # positive emf: anticlockwise (n out of page)
                p = np.array([mx, my, 0])
                g.add(Arrow(p - L * d, p + L * d, buff=0, color=S.E_COLOR, stroke_width=6, tip_length=0.2,
                            max_tip_length_to_length_ratio=0.5))
            return g

        ax = Axes(x_range=[0, 1, 0.25], y_range=[-2.3, 2.3, 1], x_length=5.6, y_length=4.2,
                  axis_config={"color": S.MUTED, "stroke_width": 2, "include_ticks": False}).to_edge(RIGHT, buff=0.5)
        ax.shift(UP * 0.4)
        xl = S.M("t", size=32, color=S.MUTED).next_to(ax.x_axis, RIGHT, buff=0.1)

        def trace(fn, col):
            def draw():
                tt = t.get_value()
                if tt < 1e-3:
                    return VMobject()
                # use the area in force at each time: first period w0, second period current w
                xs = np.linspace(0, tt, max(int(tt * 120), 2))
                ys = [fn(x) for x in xs]
                return VMobject(stroke_color=col, stroke_width=4).set_points_as_corners(
                    [ax.c2p(x, y) for x, y in zip(xs, ys)])
            return draw

        phi_tr = always_redraw(trace(flux, S.H_COLOR))
        emf_tr = always_redraw(trace(emf, S.E_COLOR))
        lab_phi = S.M(r"\Phi_B", size=34, color=S.H_COLOR)
        lab_emf = S.M(r"\oint \vec{E}\cdot d\vec{l}", size=34, color=S.E_COLOR)
        legend = VGroup(lab_phi, lab_emf).arrange(RIGHT, buff=0.6).next_to(ax, UP, buff=0.15)

        lp, bf, ea = always_redraw(loop), always_redraw(bfield), always_redraw(e_arrows)
        t.set_value(0.08)
        self.add(bf)  # structure changes frame to frame: add, never FadeIn
        self.play(FadeIn(lp), t.animate.set_value(0.12), run_time=1.5)
        self.say(r"A wire loop in a magnetic field $\vec{B}$ out of the page.", hold=1.0)
        self.add(ea)
        self.play(FadeIn(ax), FadeIn(xl), FadeIn(legend), run_time=1.2)
        self.add(phi_tr, emf_tr)
        self.say(r"As $\Phi_B$ changes, an electric field circulates round the loop: $\oint\vec{E}\cdot d\vec{l} = -d\Phi_B/dt$.")
        self.play(t.animate.set_value(1.0), run_time=7, rate_func=linear)
        self.say(r"The induced $\vec{E}$ opposes the change in flux (Lenz's law); it peaks when $\Phi_B$ crosses zero.")
        ghost = VGroup(phi_tr.copy().clear_updaters().set_stroke(opacity=0.3),
                       emf_tr.copy().clear_updaters().set_stroke(opacity=0.3))
        self.add(ghost)
        self.remove(phi_tr, emf_tr)
        t.set_value(0.0)  # B and emf are the same at t = 0 and t = 1: no visible jump
        self.say(r"Double the loop area: the same $\vec{B}$ gives twice the flux and twice the emf.",
                 extra=[w.animate.set_value(3.6)])
        self.add(phi_tr, emf_tr)
        self.play(t.animate.set_value(0.9), run_time=5.5, rate_func=linear)  # stop where B is still visible
        law = S.bg(S.M(r"\oint_C \vec{E}\cdot d\vec{l} = -\frac{d}{dt}\iint_S \vec{B}\cdot d\vec{A}", size=42))
        law.to_corner(UL, buff=0.4)
        self.say(r"Faraday's law: keep loop areas small to limit magnetic coupling.", extra=[FadeIn(law)], hold=3.0)
        self.end()


# ================================================================== 13
class DisplacementCurrent(Base):
    """Two surfaces on one loop: only the displacement current makes Ampere's law consistent."""

    def construct(self):
        ph = ValueTracker(0.0)  # current animation phase
        q = ValueTracker(0.15)  # plate charge (grows while charging)
        GX, GAP, PH = 1.0, 0.35, 1.5  # gap centre, half-gap, plate half-height
        RX = -2.4  # Ampere ring position

        wire_l = Line([-7, 0, 0], [GX - GAP, 0, 0], color=S.COPPER, stroke_width=9)
        wire_r = Line([GX + GAP, 0, 0], [7, 0, 0], color=S.COPPER, stroke_width=9)
        plates = VGroup(*[Line([GX + s * GAP, -PH, 0], [GX + s * GAP, PH, 0], color=S.COPPER, stroke_width=10)
                          for s in (-1, 1)])
        pl_lab = VGroup(S.M("+Q", size=30).next_to(plates[0].get_top(), LEFT, buff=0.15),
                        S.M("-Q", size=30).next_to(plates[1].get_top(), RIGHT, buff=0.15))

        def current_marks():
            g = VGroup()
            off = (ph.get_value() % 1.0) * 1.2
            for x0 in np.arange(-7.6, 7.0, 1.2):
                x = x0 + off
                if -6.9 < x < GX - GAP - 0.2 or GX + GAP + 0.2 < x < 6.9:
                    g.add(arrow_head([x, 0, 0], RIGHT, S.BG, size=0.16))
            return g.set_z_index(3)

        def e_lines():
            g = VGroup()
            op = min(1.0, q.get_value())
            for y in np.linspace(-PH + 0.25, PH - 0.25, 6):
                g.add(Line([GX - GAP + 0.04, y, 0], [GX + GAP - 0.04, y, 0], color=S.E_COLOR, stroke_width=3,
                           stroke_opacity=op))
                g.add(arrow_head([GX + 0.05, y, 0], RIGHT, S.E_COLOR, size=0.12, opacity=op))
            return g

        ring = Ellipse(width=0.45, height=1.8, color=S.INK, stroke_width=4).move_to([RX, 0, 0])
        h_syms = VGroup(dot_symbol([RX, 1.25, 0], S.H_COLOR), cross_symbol([RX, -1.25, 0], S.H_COLOR))
        h_gap = VGroup(dot_symbol([GX, PH + 0.45, 0], S.H_COLOR), cross_symbol([GX, -PH - 0.45, 0], S.H_COLOR))

        cm, el = always_redraw(current_marks), always_redraw(e_lines)
        self.add(wire_l, wire_r, plates, cm)
        self.play(FadeIn(VGroup(wire_l, wire_r, plates, pl_lab)), ph.animate.set_value(1), run_time=1.5, rate_func=linear)
        self.add(el)
        self.say(r"A current $I$ charges a capacitor; $\vec{E}$ grows between the plates.",
                 extra=[ph.animate(rate_func=linear).set_value(3), q.animate.set_value(0.4)], hold=0)
        self.play(ph.animate.set_value(5), q.animate.set_value(0.6), run_time=3, rate_func=linear)
        s1 = Ellipse(width=0.45, height=1.8, stroke_width=0, fill_color=S.TOTAL, fill_opacity=0.45).move_to(ring)
        self.say(r"Amp\`ere's law round this ring, using the flat surface $S_1$: the wire carries $I$ through it.",
                 extra=[Create(ring), FadeIn(h_syms), FadeIn(s1), ph.animate(rate_func=linear).set_value(6),
                        q.animate.set_value(0.75)])
        r1 = S.bg(S.M(r"S_1:\ \oint\vec{H}\cdot d\vec{l} = I", size=36)).to_corner(UL, buff=0.5)
        self.play(FadeIn(r1), ph.animate.set_value(8), q.animate.set_value(0.85), run_time=2.5, rate_func=linear)

        bag = VMobject(stroke_color=S.INK, stroke_width=2, fill_color=S.TOTAL, fill_opacity=0.3)
        bag.set_points_smoothly([[RX, 0.9, 0], [RX + 1.6, 1.25, 0], [GX, 1.1, 0], [GX, 0, 0], [GX, -1.1, 0],
                                 [RX + 1.6, -1.25, 0], [RX, -0.9, 0]])
        self.say(r"Same ring, but a surface $S_2$ that passes between the plates: no wire crosses it.",
                 extra=[FadeOut(s1), FadeIn(bag), ph.animate(rate_func=linear).set_value(9.5), q.animate.set_value(0.95)])
        r2 = S.bg(S.M(r"S_2:\ \oint\vec{H}\cdot d\vec{l} = 0\ ?", size=36)).next_to(r1, DOWN, aligned_edge=LEFT, buff=0.25)
        self.play(FadeIn(r2), ph.animate.set_value(12), q.animate.set_value(1.0), run_time=2.5, rate_func=linear)

        r2b = S.bg(S.M(r"S_2:\ \oint\vec{H}\cdot d\vec{l} = \frac{d}{dt}\iint \vec{D}\cdot d\vec{A} = I", size=36))
        r2b.move_to(r2, aligned_edge=LEFT)
        self.say(r"The changing $\vec{D}$ through $S_2$ carries the same $I$: the displacement current.",
                 extra=[FadeTransform(r2, r2b), FadeIn(h_gap), ph.animate(rate_func=linear).set_value(14)])
        self.play(ph.animate.set_value(17), run_time=3, rate_func=linear)
        law = S.bg(S.M(r"\oint_C \vec{H}\cdot d\vec{l} = I_{\text{enc}} + \frac{d}{dt}\iint_S \vec{D}\cdot d\vec{A}",
                       size=40)).to_corner(UR, buff=0.5)
        self.say(r"Amp\`ere--Maxwell law: $\vec{H}$ also circles the gap, so changing fields can couple circuits.",
                 extra=[FadeIn(law), ph.animate(rate_func=linear).set_value(18)])
        self.play(ph.animate.set_value(23), run_time=4, rate_func=linear)
        self.end()
