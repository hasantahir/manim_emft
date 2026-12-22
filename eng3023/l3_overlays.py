"""LaTeX overlays for the Blender versions of the Part 3 videos (20, 23, 24, 25, 28, 32).

    LABELS=/tmp/bl uv run manim -qh --transparent --frame_rate 30 eng3023/l3_overlays.py LeapfrogWaveOverlay
"""

import os
import sys

import numpy as np
from manim import (DOWN, LEFT, PI, RIGHT, UL, UP, UR, Axes, Create, DashedLine, Dot, FadeIn, FadeOut, Line, VGroup, VMobject,
                   always_redraw)

import style as S
from common import live_number
from overlay import GRID, LABEL, Timed

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "blender"))
import tl_reflection as TR  # noqa: E402
import tl_waves as TW  # noqa: E402
import tl_slot as TS  # noqa: E402

LAB = os.environ.get("LABELS", "/tmp/bl")
ETA0 = 376.73


class WaveOverlay(Timed):
    LABELS_FILE = ""

    def axes_labels(self):
        self.load_labels(f"{LAB}/{self.LABELS_FILE}")
        self.add(self.label("z", "z", color=LABEL, size=36), self.label("x", "x", color=S.E_COLOR, size=36),
                 self.label("y", "y", color=S.H_COLOR, size=36))

    def legend(self):
        lg = VGroup(S.M(r"\vec{E} = E_x\,\hat{x}", size=36, color=S.E_COLOR),
                    S.M(r"\vec{H} = H_y\,\hat{y}", size=36, color=S.H_COLOR)).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        return lg.to_corner(UL, buff=0.45)


# ================================================================== 20
class LeapfrogWaveOverlay(WaveOverlay):
    LABELS_FILE = "leapfrog_wave_labels.json"

    def construct(self):
        self.axes_labels()
        c = TW.LF_CAPS
        self.say(r"A burst of $\vec{E}$ appears. As it changes, Faraday's law creates $\vec{H}$ beside it.",
                 extra=[FadeIn(self.legend())])
        self.until(c[1])
        self.say(r"The changing $\vec{H}$ creates $\vec{E}$ further on (Amp\`ere--Maxwell): each field regenerates the other.")
        self.until(c[2])
        self.say(r"Driven steadily, the fields settle into a plane wave travelling along $+z$.")
        self.until(c[3])
        self.say(r"$E_x$ and $H_y$ are in phase and at right angles: neither can exist alone.")
        self.until(TW.LF_FADE[0] - 2.0)
        self.end()


# ================================================================== 23
class IntrinsicImpedanceOverlay(WaveOverlay):
    LABELS_FILE = "intrinsic_impedance_labels.json"

    def construct(self):
        self.axes_labels()
        c = TW.II_CAPS

        def er():
            return TW.pw(self.now(), TW.II_ER)

        self.say(r"In a plane wave $\vec{E}$ and $\vec{H}$ rise and fall together.", extra=[FadeIn(self.legend())])
        self.until(c[1])
        eqn = S.M(r"\eta = \frac{E_x}{H_y} = \sqrt{\frac{\mu}{\varepsilon}}", size=40)
        eqn.to_corner(UR, buff=0.45).shift(LEFT * 0.9)
        erl = S.M(r"\varepsilon_r =", size=38).next_to(eqn, DOWN, aligned_edge=LEFT, buff=0.3)
        etl = S.M(r"\eta =", size=38).next_to(erl, DOWN, aligned_edge=LEFT, buff=0.2)
        ern = live_number(self, erl, er, places=1)
        etn = live_number(self, etl, lambda: ETA0 / np.sqrt(er()), places=0, suffix=r"\Omega")
        self.say(r"Their ratio is the same at every point: the intrinsic impedance $\eta$.",
                 extra=[FadeIn(eqn), FadeIn(erl), FadeIn(etl), FadeIn(ern), FadeIn(etn)])
        self.until(c[2])
        self.say(r"In a dielectric with $\varepsilon_r = 4$: $\eta$ halves, so for the same $E$ the field $H$ doubles.")
        self.until(c[3])
        self.say(r"The wavelength halves too, because $u = c/\sqrt{\varepsilon_r}$.")
        self.until(TW.II_FADE[0] - 2.0)
        self.end()


# ================================================================== 24
class PoyntingVectorOverlay(WaveOverlay):
    LABELS_FILE = "poynting_vector_labels.json"

    def construct(self):
        self.axes_labels()
        c = TW.PV_CAPS
        E0, LAM, T, ZP, L = 1.1, 4.0, 2.0, 0.0, TW.L
        t0 = TW.PV_T0

        def tw():
            return TW.pw(self.now(), TW.PV_T)

        def s_norm(tt):
            return np.cos(2 * np.pi * tt / T - 2 * np.pi * (ZP + L) / LAM) ** 2

        self.say(r"The power flow is $\vec{S} = \vec{E}\times\vec{H}$: with $\hat{x}\times\hat{y} = \hat{z}$ it points along $+z$.",
                 extra=[FadeIn(self.legend())])
        self.until(c[1])
        pa = Axes(x_range=[0, 9, 1], y_range=[0, 1.1, 0.5], x_length=4.4, y_length=1.8,
                  axis_config={"color": LABEL, "stroke_width": 2.5, "include_ticks": False, "include_tip": False})
        pa.to_corner(UR, buff=0.5).shift(DOWN * 0.2)
        pl = S.M(r"S_z(t) \text{ at } z = 0", size=30, color=S.POYNTING).next_to(pa, UP, buff=0.08)
        avg_line = DashedLine(pa.c2p(0, 0.5), pa.c2p(9, 0.5), color=S.INK, stroke_width=2.5)
        avg_lab = S.M(r"\langle S\rangle = \frac{E_0^2}{2\eta}", size=34).next_to(pa, DOWN, buff=0.15)

        def trace():
            tt = tw() - t0
            if tt < 1e-3:
                return VMobject()
            xs = np.linspace(0, min(tt, 9), max(int(tt * 60), 2))
            return VMobject(stroke_color=S.POYNTING, stroke_width=4).set_points_as_corners(
                [pa.c2p(x, s_norm(x + t0)) for x in xs])

        def running():
            tt = tw() - t0
            if tt < 0.05:
                return VMobject()
            xs = np.linspace(0.05, min(tt, 9), max(int(tt * 40), 2))
            ys = [np.mean(s_norm(np.linspace(t0, x + t0, 200))) for x in xs]
            return VMobject(stroke_color=S.INK, stroke_width=4).set_points_as_corners(
                [pa.c2p(x, y) for x, y in zip(xs, ys)])

        self.add(always_redraw(trace), always_redraw(running))
        self.say(r"At a fixed point $S$ pulses between $0$ and $E_0^2/\eta$ twice per cycle.",
                 extra=[FadeIn(pa), FadeIn(pl)])
        self.until(c[2])
        self.say(r"Its running average settles at half the peak: the average power density $E_0^2/2\eta$.",
                 extra=[FadeIn(avg_line), FadeIn(avg_lab)])
        self.until(TW.PV_FADE[0] - 2.0)
        self.end()


# ================================================================== 25
class PropagationSpiralOverlay(Timed):
    def construct(self):
        import tl_spiral as TL

        self.load_labels(f"{LAB}/propagation_spiral_labels.json")
        self.add(self.label("z", "z", size=34), self.label(r"\mathrm{Re}", "re", size=30),
                 self.label(r"\mathrm{Im}", "im", size=30))
        c = TL.CAPS
        self.say(r"The phasor $e^{-\gamma z}$ with $\gamma = \alpha + j\beta$, drawn at every $z$ as a complex number.")
        self.until(c[1])
        self.say(r"Lossless, $\alpha = 0$: the phasor only turns, by $\beta$ radians per metre.")
        self.until(c[2])
        self.say(r"The field is the real part: its shadow on the vertical plane is $\cos(\omega t - \beta z)$.")
        self.until(c[3])
        gl = S.M(r"e^{-\gamma z} = e^{-\alpha z}\, e^{-j\beta z}", size=42).to_corner(UL, buff=0.45)
        self.say(r"Add loss, $\alpha > 0$: the spiral shrinks by $e^{-\alpha z}$ (nepers per metre) as it turns.",
                 extra=[FadeIn(gl)])
        self.until(c[4])
        self.say(r"$\alpha$ sets how fast the wave dies away, $\beta$ how fast its phase turns.")
        self.until(TL.FADE_OUT[0] - 2.0)
        self.end()


# ================================================================== 28
class ReflectionWallOverlay(Timed):
    """Captions, field labels, and the two boundary results (standing wave, surface current)."""

    CURRENT = "#B35F00"

    def construct(self):
        self.load_labels(f"{LAB}/reflection_wall_labels.json")
        c = TR.CAPS
        el = self.label(r"\vec{E}", "E", color=S.E_COLOR, size=40)
        hl = self.label(r"\vec{H}", "H", color=S.H_COLOR, size=40)
        zl, ml = self.label("z", "z", size=34), self.label(r"\text{metal}", "metal", size=32)
        self.say(r"A plane wave travels towards a metal wall: $\vec{E}$ and $\vec{H}$ are in phase.",
                 extra=[FadeIn(VGroup(el, hl, zl, ml))])
        self.until(c[1])
        jl = S.M(r"\vec{J}_s \text{: surface current}", size=36, color=self.CURRENT).to_corner(UL, buff=0.5)
        self.say(r"At the wall $\vec{H}$ drives a surface current $\vec{J}_s$, which radiates the reflected wave.",
                 extra=[FadeIn(jl)])
        self.until(c[2])
        e0 = VGroup(S.M(r"E = 0 \ \text{at the wall}", size=36, color=S.E_COLOR),
                    S.M(r"H = 2H_i \ \text{at the wall}", size=36, color=S.H_COLOR)).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        e0.next_to(jl, DOWN, aligned_edge=LEFT, buff=0.25)
        self.say(r"Incident and reflected waves add to a standing wave: $E$ peaks where $H$ is zero.",
                 extra=[FadeIn(e0), FadeOut(VGroup(el, hl))])
        self.until(c[3] - 0.9)
        self.play(FadeOut(VGroup(zl, ml)), run_time=0.8)
        js = S.M(r"\vec{J}_s = \hat{n}\times\vec{H}", size=42, color=self.CURRENT).move_to(jl, aligned_edge=LEFT)
        self.say(r"The current flows at right angles to $\vec{H}$, and its size in A/m equals $H$ at the surface.",
                 extra=[FadeOut(jl), FadeIn(js)])
        self.until(TR.FADE[0] - 2.0)
        self.end()


# ================================================================== 32 (overlay)
class SlotLeakageOverlay(Timed):
    """Captions, slot label, SE(l) graph with a moving operating point, and the 1 GHz example."""

    def construct(self):
        self.load_labels(f"{LAB}/slot_leakage_labels.json")
        c = TS.CAPS
        ax = Axes(x_range=[-2, np.log10(0.5), 1], y_range=[0, 40, 10], x_length=4.4, y_length=3.2,
                  axis_config={"color": LABEL, "stroke_width": 3, "include_tip": False, "include_ticks": False})
        ax.move_to([4.55, 0.75, 0])
        ax.y_axis.set_opacity(0)  # the default y axis would sit at log10(l/lambda) = 0, off the right end
        yax = Line(ax.c2p(-2, 0), ax.c2p(-2, 40), color=LABEL, stroke_width=3)
        grid = VGroup(*[Line(ax.c2p(-2, k), ax.c2p(np.log10(0.5), k), color=GRID, stroke_width=1.5) for k in (10, 20, 30, 40)],
                      *[Line(ax.c2p(np.log10(v), 0), ax.c2p(np.log10(v), 40), color=GRID, stroke_width=1.5)
                        for v in (0.1, 0.5)])
        xl = VGroup(*[S.M(lab, size=24, color=LABEL).next_to(ax.c2p(np.log10(v), 0), DOWN, buff=0.12)
                      for v, lab in ((0.01, r"0.01"), (0.1, r"0.1"), (0.5, r"0.5"))])
        yl = VGroup(*[S.M(rf"{k}", size=24, color=LABEL).next_to(ax.c2p(-2, k), LEFT, buff=0.1) for k in (0, 20, 40)])
        xt = S.M(r"l/\lambda", size=28, color=LABEL).next_to(xl, DOWN, buff=0.1)
        yt = S.T(r"SE (dB)", 24, color=LABEL).rotate(PI / 2).next_to(yl, LEFT, buff=0.12)
        cv = ax.plot(lambda x: 20 * np.log10(1 / (2 * 10 ** x)), x_range=[-2, np.log10(0.5)], color=S.TOTAL,
                     stroke_width=6)
        dot = always_redraw(lambda: Dot(ax.c2p(TS.log_l(self.now()), TS.se_db(self.now())), radius=0.1, color=S.INK))
        fl = S.M(r"SE \approx 20\log_{10}\frac{\lambda}{2l}", size=38).next_to(ax, UP, buff=0.35)
        ll = self.label("l", "l", size=32)
        el = self.label(r"\vec{E}", "E", color=S.E_COLOR, size=34)
        self.say(r"A plane wave strikes a metal shield that has a slot of length $l$.", extra=[FadeIn(ll), FadeIn(el)])
        self.until(c[1])
        self.say(r"The slot acts as an antenna: currents flowing round it re-radiate on the far side.",
                 extra=[FadeIn(VGroup(grid, ax, yax, xl, yl, xt, yt, fl)), Create(cv)])
        self.add(dot)
        self.until(c[2])
        self.say(r"As $l$ approaches $\lambda/2$ the leakage rises sharply and the shielding vanishes.")
        self.until(c[3])
        ex = S.T(r"\mbox{At 1 GHz ($\lambda = 30$ cm) a 15 cm slot leaks fully; $l < \lambda/20$ keeps 20 dB.}", 28,
                 color=LABEL)
        ex.add_background_rectangle(color=S.BG, opacity=0.92, buff=0.1).move_to([0.0, -2.75, 0])
        self.say(r"So the longest seam or slot, not the metal, usually limits a real enclosure.", extra=[FadeIn(ex)])
        self.until(TS.FADE[0] - 2.0)
        self.end()
