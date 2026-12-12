"""ENG3023 Lecture 1: spectrum of a digital clock, two ~30 s videos.

Render (1080p60), one at a time:
    uv run manim -qh --format=mp4 eng3023/l1_spectrum.py TrapezoidSpectrum
    uv run manim -qh --format=mp4 eng3023/l1_spectrum.py RiseTimeEffect

Physics (C. R. Paul, Introduction to EMC, ch. 3): a periodic trapezoidal pulse
train with period T, amplitude A, 50 % width tau and equal rise and fall time
t_r has one-sided harmonic amplitudes

    c_n = 2 A (tau/T) |sinc(n pi tau / T)| |sinc(n pi t_r / T)|,  sinc x = sin x / x,

with a bounding envelope that is flat up to f1 = 1/(pi tau), falls at
-20 dB/decade up to f2 = 1/(pi t_r) and at -40 dB/decade above. Every number
shown on screen is computed here.
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from manim import *  # noqa: E402,F403

import style as S  # noqa: E402

S.setup()

A = 1.0
T = 10e-9  # 100 MHz clock
TAU = 5e-9  # 50 % duty cycle
F0 = 1 / T
TR_FAST, TR_SLOW = 0.5e-9, 2.0e-9
N_MAX = 99
F_PROBE = 1e9
LF_MIN, LF_MAX = 7.0, 10.0
DB_MIN, DB_MAX = -70.0, 10.0


def sinc(x):
    return np.sinc(x / np.pi)


def harmonic(n, tr):
    return 2 * A * (TAU / T) * abs(sinc(n * np.pi * TAU / T)) * abs(sinc(n * np.pi * tr / T))


def envelope(f, tr):
    f1, f2 = 1 / (np.pi * TAU), 1 / (np.pi * tr)
    a = 2 * A * TAU / T
    if f <= f1:
        return a
    if f <= f2:
        return a * f1 / f
    return a * f1 / f * f2 / f


def db(x):
    return 20 * np.log10(max(x, 1e-12))


def trapezoid(t, tr):
    t = t % T
    r0 = T / 4 - tr / 2
    f0 = T / 4 + TAU - tr / 2
    if t < r0:
        return 0.0
    if t < r0 + tr:
        return A * (t - r0) / tr
    if t < f0:
        return A
    if t < f0 + tr:
        return A * (1 - (t - f0) / tr)
    return 0.0


class SpectrumBase(Scene):
    caption_mob = None

    def say(self, text, extra=()):
        new = S.caption(text)
        if self.caption_mob is not None:
            self.play(FadeOut(self.caption_mob), run_time=0.8)
        self.play(FadeIn(new, run_time=S.FADE), *extra)
        self.caption_mob = new

    def end(self):
        self.wait(2)
        self.play(FadeOut(Group(*self.mobjects)), run_time=S.FADE)

    # ------------------------------------------------------------ figure parts
    def setup_figure(self, tr):
        """Time-domain axes + spectrum axes; tr is a ValueTracker in ns."""
        self.tr = tr
        ax_cfg = {"color": S.MUTED, "stroke_width": 2, "include_tip": False}
        tax = Axes(x_range=[0, 20, 2.5], y_range=[0, 1.2, 1], x_length=5.6, y_length=2.6, axis_config=ax_cfg)
        tax.move_to([-3.6, 0.6, 0])
        self.tax = tax
        tlab = VGroup(
            S.M(r"t\ (\mathrm{ns})", size=28, color=S.MUTED).next_to(tax.x_axis, DOWN, buff=0.15).align_to(tax.x_axis, RIGHT),
            S.M(r"v(t)", size=28, color=S.MUTED).next_to(tax.y_axis, UP, buff=0.1),
        )

        def wave():
            trv = tr.get_value() * 1e-9
            ts = np.unique(np.concatenate([np.linspace(0, 20e-9, 400)] + [
                np.array([T / 4 - trv / 2, T / 4 + trv / 2, T / 4 + TAU - trv / 2, T / 4 + TAU + trv / 2]) + k * T
                for k in range(2)]))
            pts = [tax.c2p(t * 1e9, trapezoid(t, trv)) for t in ts if t <= 20e-9]
            return VMobject(stroke_color=S.INCIDENT, stroke_width=4).set_points_as_corners(pts)

        per = VGroup(DoubleArrow(tax.c2p(2.5, 1.12), tax.c2p(12.5, 1.12), buff=0, stroke_width=2, color=S.MUTED,
                                 tip_length=0.15))
        per.add(S.M(r"T = 10\ \mathrm{ns}", size=28, color=S.MUTED).next_to(per[0], UP, buff=0.08))

        def rise():
            trv = tr.get_value()
            g = VGroup(
                Line(tax.c2p(2.5 - trv / 2, 0), tax.c2p(2.5 - trv / 2, -0.18), color=S.TOTAL, stroke_width=2),
                Line(tax.c2p(2.5 + trv / 2, 0), tax.c2p(2.5 + trv / 2, -0.18), color=S.TOTAL, stroke_width=2),
                Line(tax.c2p(2.5 - trv / 2, -0.12), tax.c2p(2.5 + trv / 2, -0.12), color=S.TOTAL, stroke_width=3),
            )
            g.add(S.M(rf"t_r = {trv:.1f}\ \mathrm{{ns}}", size=30, color=S.TOTAL).next_to(tax.c2p(2.5, -0.18), DOWN, buff=0.3))
            return g

        sax = Axes(x_range=[LF_MIN, LF_MAX, 1], y_range=[DB_MIN, DB_MAX, 10], x_length=5.6, y_length=4.4,
                   axis_config=ax_cfg).move_to([3.4, 0.3, 0])
        sax.x_axis.set_opacity(0)
        sax.add(Line(sax.c2p(LF_MIN, DB_MIN), sax.c2p(LF_MAX, DB_MIN), color=S.MUTED, stroke_width=2))
        self.sax = sax
        grid = VGroup()
        for dec in (7, 8, 9):
            for m in range(1, 10):
                grid.add(Line(sax.c2p(dec + np.log10(m), DB_MIN), sax.c2p(dec + np.log10(m), DB_MAX), color=S.FAINT,
                              stroke_width=1.6 if m == 1 else 0.7))
        for d in range(int(DB_MIN), 1, 10):
            grid.add(Line(sax.c2p(LF_MIN, d), sax.c2p(LF_MAX, d), color=S.FAINT, stroke_width=0.7))
        xl = VGroup(*[S.T(s, 24, S.MUTED).next_to(sax.c2p(v, DB_MIN), DOWN, buff=0.12)
                      for v, s in ((7, "10 MHz"), (8, "100 MHz"), (9, "1 GHz"), (10, "10 GHz"))])
        yl = VGroup(*[S.M(f"{d}", size=24, color=S.MUTED).next_to(sax.c2p(LF_MIN, d), LEFT, buff=0.12)
                      for d in range(-60, 1, 20)])
        ytitle = S.T("amplitude (dB re 1 V)", 24, S.MUTED).rotate(PI / 2).next_to(yl, LEFT, buff=0.15)
        xtitle = S.T("frequency", 24, S.MUTED).next_to(xl, DOWN, buff=0.08)
        return dict(tax=tax, tlab=tlab, wave=always_redraw(wave), per=per, rise=always_redraw(rise),
                    sax=sax, grid=grid, saxlab=VGroup(xl, yl, ytitle, xtitle))

    def stems(self):
        trv = self.tr.get_value() * 1e-9
        g = VGroup()
        for n in range(1, N_MAX + 1, 2):  # 50 % duty cycle: odd harmonics only
            lf = np.log10(n * F0)
            d = max(db(harmonic(n, trv)), DB_MIN)
            g.add(Line(self.sax.c2p(lf, DB_MIN), self.sax.c2p(lf, d), color=S.REFLECTED, stroke_width=3))
            g.add(Dot(self.sax.c2p(lf, d), radius=0.035, color=S.REFLECTED))
        return g

    def env_curve(self):
        trv = self.tr.get_value() * 1e-9
        pts = [self.sax.c2p(x, max(db(envelope(10 ** x, trv)), DB_MIN)) for x in np.linspace(LF_MIN, LF_MAX, 300)]
        return DashedVMobject(VMobject(stroke_color=S.INK, stroke_width=3).set_points_as_corners(pts), num_dashes=70)

    def corner(self, f, tex, col, side):
        x = np.log10(f)
        ln = DashedLine(self.sax.c2p(x, DB_MIN), self.sax.c2p(x, DB_MAX), color=col, stroke_width=2, dash_length=0.08)
        lab = S.M(tex, size=30, color=col).next_to(self.sax.c2p(x, DB_MAX), UP, buff=0.12)
        lab.shift(side * (lab.width / 2 + 0.05) * RIGHT)
        return VGroup(ln, lab)


# ================================================================== 1
class TrapezoidSpectrum(SpectrumBase):
    """A 100 MHz trapezoidal clock, its odd harmonics and the bounding envelope."""

    def construct(self):
        tr = ValueTracker(TR_FAST * 1e9)
        fig = self.setup_figure(tr)
        self.play(Create(fig["tax"]), FadeIn(fig["tlab"]), run_time=1.2)
        self.play(Create(fig["wave"]), FadeIn(fig["per"]), FadeIn(fig["rise"]), run_time=1.8)
        self.say(r"A $100\ \mathrm{MHz}$ clock with $50\,\%$ duty cycle is a periodic trapezoidal pulse.")
        self.wait(S.HOLD - 1)

        self.play(FadeIn(fig["grid"]), Create(fig["sax"]), FadeIn(fig["saxlab"]), run_time=1.5)
        st = self.stems()
        self.say(r"Its spectrum contains only the odd harmonics of $f_0 = 1/T = 100\ \mathrm{MHz}$.",
                 extra=[LaggedStart(*[GrowFromEdge(m, DOWN) if isinstance(m, Line) else FadeIn(m) for m in st],
                                    lag_ratio=0.02, run_time=3)])
        self.wait(S.HOLD - 2)

        f1, f2 = 1 / (np.pi * TAU), 1 / (np.pi * TR_FAST)
        env = self.env_curve()
        c1 = self.corner(f1, r"f_1 = \frac{1}{\pi\tau}", S.MUTED, -1)
        c2 = self.corner(f2, r"f_2 = \frac{1}{\pi t_r}", S.TOTAL, 1)
        self.say(r"The amplitudes lie under an envelope with two corner frequencies.",
                 extra=[Create(env, run_time=2.5)])
        self.play(FadeIn(c1), FadeIn(c2), run_time=S.FADE)
        self.wait(2)

        def slope(tex, lf):
            d = db(envelope(10 ** lf, TR_FAST))
            return S.bg(S.M(tex, size=28)).next_to(self.sax.c2p(lf, d), UR, buff=0.08)

        slopes = VGroup(slope(r"-20\ \mathrm{dB/decade}", 8.25), slope(r"-40\ \mathrm{dB/decade}", 9.1))
        self.say(r"Flat up to $f_1$, then $-20\ \mathrm{dB/decade}$ up to $f_2$, then $-40\ \mathrm{dB/decade}$.",
                 extra=[FadeIn(slopes)])
        self.wait(S.HOLD + 1)
        self.end()


# ================================================================== 2
class RiseTimeEffect(SpectrumBase):
    """Slowing the edges moves f2 down and lowers the high-frequency harmonics."""

    def construct(self):
        tr = ValueTracker(TR_FAST * 1e9)
        fig = self.setup_figure(tr)
        st = always_redraw(self.stems)
        env = always_redraw(self.env_curve)
        f1 = 1 / (np.pi * TAU)
        c1 = self.corner(f1, r"f_1 = \frac{1}{\pi\tau}", S.MUTED, -1)
        c2 = always_redraw(lambda: self.corner(1 / (np.pi * tr.get_value() * 1e-9), r"f_2 = \frac{1}{\pi t_r}", S.TOTAL, 1))

        def probe():
            d = db(envelope(F_PROBE, tr.get_value() * 1e-9))
            dot = Dot(self.sax.c2p(9, d), radius=0.07, color=S.INK)
            lab = S.bg(S.M(rf"{d:.1f}\ \mathrm{{dB}}", size=30)).next_to(dot, RIGHT, buff=0.12)
            return VGroup(dot, lab).set_z_index(5)

        pr = always_redraw(probe)
        self.play(FadeIn(VGroup(fig["tax"], fig["tlab"], fig["per"], fig["sax"], fig["grid"], fig["saxlab"])),
                  FadeIn(fig["wave"]), FadeIn(fig["rise"]), FadeIn(st), FadeIn(env), FadeIn(c1), FadeIn(c2),
                  run_time=1.5)
        self.say(r"Envelope at $1\ \mathrm{GHz}$ for a rise time $t_r = 0.5\ \mathrm{ns}$.", extra=[FadeIn(pr)])
        self.wait(S.HOLD)

        self.say(r"Increase $t_r$ from $0.5$ to $2\ \mathrm{ns}$: $f_2 = 1/(\pi t_r)$ moves down in frequency.")
        self.play(tr.animate.set_value(TR_SLOW * 1e9), run_time=7, rate_func=smooth)
        self.wait(1.5)

        delta = db(envelope(F_PROBE, TR_FAST)) - db(envelope(F_PROBE, TR_SLOW))
        ratio = TR_SLOW / TR_FAST
        res = S.M(rf"{ratio:.0f}\times\ t_r \;\Rightarrow\; {delta:.0f}\ \mathrm{{dB}}\ \text{{lower at }} 1\ \mathrm{{GHz}}",
                  size=38, color=S.TOTAL).move_to([-3.6, -2.4, 0])
        self.say(r"Above $f_2$ the envelope falls as $1/(t_r f^2)$, so it scales with $1/t_r$: $20\log_{10}4 \approx 12\ \mathrm{dB}$.",
                 extra=[FadeIn(res)])
        self.wait(S.HOLD + 1)
        self.end()
