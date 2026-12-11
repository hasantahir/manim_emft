"""LaTeX overlays for the Blender versions of the Part 2 videos (7, 9, 12, 13).

    LABELS=/tmp/bl uv run manim -qh --transparent --frame_rate 30 eng3023/l2_overlays.py FluxIntegralOverlay
"""

import os
import sys

import numpy as np
from manim import DOWN, LEFT, RIGHT, UL, UP, UR, Axes, FadeIn, FadeOut, FadeTransform, VGroup, VMobject, always_redraw

import style as S
from common import live_number
from overlay import Timed

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "blender"))

LAB = os.environ.get("LABELS", "/tmp/bl")


# ================================================================== 7
class FluxIntegralOverlay(Timed):
    def construct(self):
        import tl_flux as TL

        c = TL.CAPS
        self.until(c[0])
        self.say(r"Uniform field $\vec{E}$ crossing a flat surface split into small patches $\Delta A$.")
        self.until(c[1])
        self.say(r"Each patch has a unit normal $\hat{n}$ and contributes $\vec{E}\cdot\hat{n}\,\Delta A$.")
        self.until(TL.EQ_IN[0])
        eq = S.M(r"\Phi = \sum \vec{E}\cdot\hat{n}\,\Delta A \;\to\; \iint_S \vec{E}\cdot d\vec{A}", size=38)
        eq.to_corner(UL, buff=0.5)
        rlab = S.M(r"\Phi / EA = \cos\theta =", size=38).next_to(eq, DOWN, aligned_edge=LEFT, buff=0.3)
        tlab = S.M(r"\theta =", size=38).next_to(rlab, DOWN, aligned_edge=LEFT, buff=0.25)
        th = lambda: TL.theta(self.now())  # noqa: E731
        rnum = live_number(self, rlab, lambda: max(np.cos(np.radians(th())), 0.0), places=2)
        tnum = live_number(self, tlab, th, places=0, suffix=r"^\circ")
        self.play(FadeIn(eq), run_time=S.FADE)
        self.play(FadeIn(VGroup(rlab, tlab, rnum, tnum)), run_time=S.FADE)
        self.until(c[2])
        self.say(r"Tilt the surface by $\theta$: every contribution shrinks by $\cos\theta$, so $\Phi = EA\cos\theta$.")
        self.until(c[3])
        self.say(r"At $\theta = 90^\circ$ the normal is perpendicular to $\vec{E}$: no field crosses, $\Phi = 0$.")
        self.until(TL.FADE_OUT[0] - 2.0)
        self.end()


# ================================================================== 9
class LineChargeGaussOverlay(Timed):
    def construct(self):
        import tl_linecharge as TL

        c = TL.CAPS
        self.until(c[0])
        self.say(r"An infinite line charge $\rho_l$: by symmetry $\vec{E}$ points radially outward.")
        self.until(c[1])
        self.say(r"Choose a cylinder of radius $r$ and length $L$ around the line.")
        self.until(c[2])
        self.say(r"On the side $\vec{E}\parallel\hat{n}$ and $|\vec{E}|$ is constant; on the caps $\vec{E}\perp\hat{n}$.")
        steps = VGroup(
            S.M(r"\oint \vec{D}\cdot d\vec{A} = D\,(2\pi r L) + 0", size=38),
            S.M(r"D\,(2\pi r L) = \rho_l L", size=38),
            S.M(r"E = \frac{\rho_l}{2\pi\varepsilon_0 r}", size=44, color=S.E_COLOR),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).to_corner(UL, buff=0.5)
        for m, (a, b) in zip(steps, TL.STEPS):
            self.until(a)
            self.play(FadeIn(m), run_time=b - a)
        self.until(c[3])
        e10 = 1e-7 / (2 * np.pi * 8.854e-12 * 10)
        self.say(rf"Exercise L2.1: $\rho_l = 10^{{-7}}$ C/m at $r = 10$ m gives $E \approx {e10:.0f}$ V/m.")
        self.until(TL.FADE_OUT[0] - 2.0)
        self.end()


# ================================================================== 12
class FaradayLawOverlay(Timed):
    def construct(self):
        import tl_faraday as TL

        self.load_labels(f"{LAB}/faraday_law_labels.json")
        c = TL.CAPS
        ax = Axes(x_range=[0, 1, 0.25], y_range=[-2.3, 2.3, 1], x_length=5.6, y_length=4.2,
                  axis_config={"color": "#424242", "stroke_width": 2.5, "include_ticks": False}).to_edge(RIGHT, buff=0.5)
        ax.shift(UP * 0.4)
        xl = S.M("t", size=34, color="#424242").next_to(ax.x_axis, RIGHT, buff=0.1)
        legend = VGroup(S.M(r"\Phi_B", size=36, color=S.H_COLOR), S.M(r"\oint \vec{E}\cdot d\vec{l}", size=36,
                                                                         color=S.E_COLOR)).arrange(RIGHT, buff=0.6)
        legend.next_to(ax, UP, buff=0.15)

        def trace(run, which, opacity=1.0):
            def draw():
                now = self.now()
                if run == 1 and now >= TL.SWITCH and opacity == 1.0:
                    return VMobject()
                if run == 2 and now < TL.SWITCH:
                    return VMobject()
                x_end = TL.tt(now) if (run == 1 and now < TL.SWITCH) or run == 2 else 1.0
                if run == 1 and opacity < 1.0:
                    if now < TL.SWITCH:
                        return VMobject()
                    x_end = 1.0
                if x_end < 1e-3:
                    return VMobject()
                w = 1.8 if run == 1 else TL.width(now)
                xs = np.linspace(0, x_end, max(int(x_end * 120), 2))
                f = (lambda x: (w / 1.8) * TL.bval(x)) if which == "phi" else (lambda x: TL.emf(x, w))
                col = S.H_COLOR if which == "phi" else S.E_COLOR
                return VMobject(stroke_color=col, stroke_width=4, stroke_opacity=opacity).set_points_as_corners(
                    [ax.c2p(x, f(x)) for x in xs])
            return always_redraw(draw)

        self.until(c[0])
        self.say(r"A wire loop in a magnetic field $\vec{B}$, here along the loop's normal.",
                 extra=[FadeIn(self.label(r"\vec{B}", "B", color=S.H_COLOR, size=40))])
        self.until(TL.GRAPH_IN[0])
        self.play(FadeIn(ax), FadeIn(xl), FadeIn(legend), run_time=TL.GRAPH_IN[1] - TL.GRAPH_IN[0])
        for run in (1, 2):
            for which in ("phi", "emf"):
                self.add(trace(run, which))
        for which in ("phi", "emf"):
            self.add(trace(1, which, opacity=0.3))
        self.say(r"As $\Phi_B$ changes, an electric field circulates round the loop: $\oint\vec{E}\cdot d\vec{l} = -d\Phi_B/dt$.")
        self.until(c[2])
        self.say(r"The induced $\vec{E}$ opposes the change in flux (Lenz's law); it peaks when $\Phi_B$ crosses zero.")
        self.until(c[3])
        self.say(r"Double the loop area: the same $\vec{B}$ gives twice the flux and twice the emf.")
        self.until(c[4])
        law = S.bg(S.M(r"\oint_C \vec{E}\cdot d\vec{l} = -\frac{d}{dt}\iint_S \vec{B}\cdot d\vec{A}", size=42))
        law.to_corner(UL, buff=0.4)
        self.say(r"Faraday's law: keep loop areas small to limit magnetic coupling.", extra=[FadeIn(law)])
        self.until(TL.FADE_OUT[0] - 2.0)
        self.end()


# ================================================================== 13
class DisplacementCurrentOverlay(Timed):
    def construct(self):
        import tl_displacement as TL

        self.load_labels(f"{LAB}/displacement_current_labels.json")
        c = TL.CAPS
        q = VGroup(self.label("+Q", "plus", size=32), self.label("-Q", "minus", size=32),
                   self.label("I", "I", size=34))
        self.play(FadeIn(q), run_time=TL.WIRE_IN[1])
        self.say(r"A current $I$ charges a capacitor; $\vec{E}$ grows between the plates.")
        self.until(c[1])
        lc = self.label("C", "C", size=34)
        self.say(r"Amp\`ere's law round this ring, using the flat surface $S_1$: the wire carries $I$ through it.",
                 extra=[FadeIn(lc)])
        r1 = S.bg(S.M(r"S_1:\ \oint\vec{H}\cdot d\vec{l} = I", size=36)).to_corner(UL, buff=0.5)
        self.play(FadeIn(r1), run_time=TL.R1_IN[1] - TL.R1_IN[0])
        self.until(c[2])
        ls2 = self.label("S_2", "S2", color=S.TOTAL, size=36)
        self.say(r"Same ring, but a surface $S_2$ that passes between the plates: no wire crosses it.",
                 extra=[FadeIn(ls2)])
        r2 = S.bg(S.M(r"S_2:\ \oint\vec{H}\cdot d\vec{l} = 0\ ?", size=36)).next_to(r1, DOWN, aligned_edge=LEFT,
                                                                                     buff=0.25)
        self.play(FadeIn(r2), run_time=TL.R2_IN[1] - TL.R2_IN[0])
        self.until(c[3])
        r2b = S.bg(S.M(r"S_2:\ \oint\vec{H}\cdot d\vec{l} = \frac{d}{dt}\iint \vec{D}\cdot d\vec{A} = I", size=36))
        r2b.move_to(r2, aligned_edge=LEFT)
        self.say(r"The changing $\vec{D}$ through $S_2$ carries the same $I$: the displacement current.",
                 extra=[FadeTransform(r2, r2b)])
        self.until(c[4])
        law = S.bg(S.M(r"\oint_C \vec{H}\cdot d\vec{l} = I_{\text{enc}} + \frac{d}{dt}\iint_S \vec{D}\cdot d\vec{A}",
                       size=40)).to_corner(UR, buff=0.5)
        self.say(r"Amp\`ere--Maxwell law: $\vec{H}$ also circles the gap, so changing fields can couple circuits.",
                 extra=[FadeIn(law)])
        self.until(TL.FADE_OUT[0] - 2.0)
        self.end()
