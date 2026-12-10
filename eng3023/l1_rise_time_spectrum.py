"""ENG3023 Lecture 1, video 2: rise time sets the emission spectrum.

Render (1080p60):
    uv run manim -qh --format=mp4 eng3023/l1_rise_time_spectrum.py RiseTimeSpectrum

Physics (Paul, Introduction to EMC, ch. 3): a periodic trapezoidal pulse with
period T, amplitude A, 50 % width tau and equal rise/fall time t_r has one-sided
harmonic amplitudes

    c_n = 2 A (tau/T) |sinc(n pi tau / T)| |sinc(n pi t_r / T)|,  sinc x = sin x / x,

whose envelope is flat up to f1 = 1/(pi tau), falls at -20 dB/decade up to
f2 = 1/(pi t_r), then at -40 dB/decade. Every number shown is computed here.
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from manim import *  # noqa: E402,F403

import style as S  # noqa: E402

S.setup()

# ------------------------------------------------------------------ signal
A = 1.0  # V
T = 10e-9  # 100 MHz clock
TAU = 5e-9  # 50 % duty cycle
F0 = 1 / T
TR_FAST = 0.5e-9
TR_SLOW = 2.0e-9
N_MAX = 99  # harmonics up to 9.9 GHz
F_PROBE = 1e9

# spectrum plot ranges (log10 Hz, dB)
LF_MIN, LF_MAX = 7.0, 10.0
DB_MIN, DB_MAX = -70.0, 10.0


def sinc(x):
    return np.sinc(x / np.pi)  # numpy sinc is sin(pi x)/(pi x)


def harmonic(n, tr):
    return 2 * A * (TAU / T) * abs(sinc(n * np.pi * TAU / T)) * abs(sinc(n * np.pi * tr / T))


def envelope(f, tr):
    """Paul's bounding envelope (linear amplitude)."""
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
    """One period: 50 % rise crossing at T/4, fall crossing at T/4 + tau."""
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


def fmt_f(f):
    return f"{f / 1e9:.2f} GHz" if f >= 1e9 else f"{f / 1e6:.0f} MHz"


class RiseTimeSpectrum(Scene):
    def construct(self):
        tr = ValueTracker(TR_FAST * 1e9)  # in ns

        # ------------------------------------------------------ title
        card = S.title_card(
            "Lecture 1", "Rise time sets the emission spectrum", "Why slower edges radiate less"
        ).move_to(ORIGIN)
        self.play(FadeIn(card, shift=0.3 * UP), run_time=1.2)
        self.wait(1.5)
        self.play(FadeOut(card))

        heading = S.section_label("A clock signal is a trapezoid")
        self.play(FadeIn(heading))

        # ------------------------------------------------------ time domain
        tax = Axes(
            x_range=[0, 20, 2.5],
            y_range=[0, 1.2, 1],
            x_length=5.6,
            y_length=2.6,
            axis_config={"color": S.MUTED, "stroke_width": 2, "include_tip": False},
        ).move_to([-3.6, 0.3, 0])
        tlabels = VGroup(
            S.T("t (ns)", 20, S.MUTED).next_to(tax.x_axis, DOWN, buff=0.15).align_to(tax.x_axis, RIGHT),
            S.T("v(t)", 20, S.MUTED).next_to(tax.y_axis, UP, buff=0.1),
        )
        tticks = VGroup(
            *[
                S.T(str(v), 18, S.MUTED).next_to(tax.c2p(v, 0), DOWN, buff=0.12)
                for v in (0, 5, 10, 15, 20)
            ]
        )

        def wave():
            trv = tr.get_value() * 1e-9
            ts = np.unique(
                np.concatenate(
                    [
                        np.linspace(0, 20e-9, 400),
                        *[
                            np.array([T / 4 - trv / 2, T / 4 + trv / 2, T / 4 + TAU - trv / 2, T / 4 + TAU + trv / 2])
                            + k * T
                            for k in range(2)
                        ],
                    ]
                )
            )
            pts = [tax.c2p(t * 1e9, trapezoid(t, trv)) for t in ts if t <= 20e-9]
            return VMobject(stroke_color=S.INCIDENT, stroke_width=4).set_points_as_corners(pts)

        sig = always_redraw(wave)
        self.play(Create(tax), FadeIn(tlabels), FadeIn(tticks))
        self.play(Create(sig), run_time=2)

        # annotations: period and rise time
        p_l, p_r = tax.c2p(2.5, 1.12), tax.c2p(12.5, 1.12)
        per = VGroup(
            DoubleArrow(p_l, p_r, buff=0, stroke_width=2, color=S.MUTED, tip_length=0.15),
            S.M(r"T = 10\,\text{ns}", size=26, color=S.MUTED),
        )
        per[1].next_to(per[0], UP, buff=0.08)

        def rise_marker():
            trv = tr.get_value()
            a, b = tax.c2p(2.5 - trv / 2, -0.12), tax.c2p(2.5 + trv / 2, -0.12)
            br = VGroup(
                Line(tax.c2p(2.5 - trv / 2, 0), tax.c2p(2.5 - trv / 2, -0.18), color=S.TOTAL, stroke_width=2),
                Line(tax.c2p(2.5 + trv / 2, 0), tax.c2p(2.5 + trv / 2, -0.18), color=S.TOTAL, stroke_width=2),
                Line(a, b, color=S.TOTAL, stroke_width=3),
            )
            lab = S.M(rf"t_r = {trv:.1f}\,\text{{ns}}", size=26, color=S.TOTAL)
            lab.next_to(tax.c2p(2.5, -0.18), DOWN, buff=0.35)
            return VGroup(br, lab)

        rise = always_redraw(rise_marker)
        self.play(FadeOut(tticks), FadeIn(per), FadeIn(rise))
        sub = S.caption("100 MHz clock, 50 % duty cycle, 1 V swing")
        self.play(FadeIn(sub))
        self.wait(1.5)

        # ------------------------------------------------------ spectrum axes
        sax = Axes(
            x_range=[LF_MIN, LF_MAX, 1],
            y_range=[DB_MIN, DB_MAX, 10],
            x_length=5.6,
            y_length=4.4,
            axis_config={"color": S.MUTED, "stroke_width": 2, "include_tip": False},
        ).move_to([3.4, 0.1, 0])
        sax.x_axis.set_opacity(0)  # x-axis would sit at 0 dB; draw it at the bottom instead
        sax.add(Line(sax.c2p(LF_MIN, DB_MIN), sax.c2p(LF_MAX, DB_MIN), color=S.MUTED, stroke_width=2))
        # log grid
        grid = VGroup()
        for dec in (7, 8, 9):
            for m in range(1, 10):
                x = dec + np.log10(m)
                if x > LF_MAX:
                    continue
                grid.add(
                    Line(sax.c2p(x, DB_MIN), sax.c2p(x, DB_MAX), color=S.FAINT,
                         stroke_width=2 if m == 1 else 0.8)
                )
        for d in range(int(DB_MIN), 1, 10):
            grid.add(Line(sax.c2p(LF_MIN, d), sax.c2p(LF_MAX, d), color=S.FAINT, stroke_width=0.8))
        xl = VGroup(
            *[
                S.T(s, 18, S.MUTED).next_to(sax.c2p(v, DB_MIN), DOWN, buff=0.12)
                for v, s in ((7, "10 MHz"), (8, "100 MHz"), (9, "1 GHz"), (10, "10 GHz"))
            ]
        )
        yl = VGroup(
            *[S.T(f"{d}", 18, S.MUTED).next_to(sax.c2p(LF_MIN, d), LEFT, buff=0.12) for d in range(-60, 1, 20)]
        )
        ytitle = S.T("harmonic amplitude (dB re 1 V)", 18, S.MUTED).rotate(PI / 2).next_to(yl, LEFT, buff=0.15)
        xtitle = S.T("frequency (log scale)", 18, S.MUTED).next_to(xl, DOWN, buff=0.1)

        self.play(FadeOut(sub), Transform(heading, S.section_label("Its spectrum: harmonics of 100 MHz")))
        self.play(FadeIn(grid), Create(sax), FadeIn(xl), FadeIn(yl), FadeIn(ytitle), FadeIn(xtitle))

        ns = np.arange(1, N_MAX + 1, 2)  # odd harmonics only at 50 % duty

        def stems():
            trv = tr.get_value() * 1e-9
            g = VGroup()
            for n in ns:
                lf = np.log10(n * F0)
                d = max(db(harmonic(n, trv)), DB_MIN)
                g.add(Line(sax.c2p(lf, DB_MIN), sax.c2p(lf, d), color=S.REFLECTED, stroke_width=3))
                g.add(Dot(sax.c2p(lf, d), radius=0.035, color=S.REFLECTED))
            return g

        static_stems = stems()
        self.play(
            LaggedStart(*[GrowFromEdge(m, DOWN) if isinstance(m, Line) else FadeIn(m) for m in static_stems],
                        lag_ratio=0.02),
            run_time=3,
        )
        self.remove(static_stems, *static_stems.submobjects)
        stem_mob = always_redraw(stems)
        self.add(stem_mob)
        self.play(FadeIn(S.caption("Only odd harmonics: a 50 % duty cycle cancels the even ones").set_z_index(1),
                         rate_func=there_and_back_with_pause, run_time=4))

        # ------------------------------------------------------ envelope
        def env_curve():
            trv = tr.get_value() * 1e-9
            lfs = np.linspace(LF_MIN, LF_MAX, 300)
            pts = [sax.c2p(x, max(db(envelope(10 ** x, trv)), DB_MIN)) for x in lfs]
            return DashedVMobject(
                VMobject(stroke_color=S.INK, stroke_width=3).set_points_as_corners(pts), num_dashes=60
            )

        env = always_redraw(env_curve)
        self.play(Transform(heading, S.section_label("The envelope has two corners")))
        self.play(Create(env), run_time=2)

        f1 = 1 / (np.pi * TAU)

        def corner(f, tex, col, side):
            p = sax.c2p(np.log10(f), DB_MIN)
            ln = DashedLine(p, sax.c2p(np.log10(f), DB_MAX), color=col, stroke_width=2, dash_length=0.08)
            lab = S.M(tex, size=26, color=col)
            lab.next_to(sax.c2p(np.log10(f), DB_MAX), UP, buff=0.12)
            lab.shift(side * (lab.width / 2 + 0.05) * RIGHT)
            return VGroup(ln, lab)

        c1 = corner(f1, r"f_1=\tfrac{1}{\pi\tau}", S.MUTED, -1)
        c2 = always_redraw(lambda: corner(1 / (np.pi * tr.get_value() * 1e-9), r"f_2=\tfrac{1}{\pi t_r}", S.TOTAL, 1))
        def slope_label(tex, lf):
            d = db(envelope(10 ** lf, TR_FAST))
            return S.M(tex, size=22, color=S.INK).next_to(sax.c2p(lf, d), UR, buff=0.08)

        slopes = VGroup(
            slope_label(r"-20\,\text{dB/dec}", 8.25),
            slope_label(r"-40\,\text{dB/dec}", 9.3),
        )
        self.play(FadeIn(c1))
        self.play(FadeIn(c2))
        self.play(FadeIn(slopes))
        explain = S.caption("Pulse width sets f₁.  Rise time sets f₂, where the steep roll-off starts.")
        self.play(FadeIn(explain))
        self.wait(2.5)

        # ------------------------------------------------------ probe at 1 GHz
        probe_x = np.log10(F_PROBE)

        def probe():
            trv = tr.get_value() * 1e-9
            d = db(envelope(F_PROBE, trv))
            dot = Dot(sax.c2p(probe_x, d), radius=0.07, color=S.INK)
            lab = S.T(f"{d:.1f} dB", 22, S.INK, weight="BOLD").next_to(dot, RIGHT, buff=0.12)
            lab.add_background_rectangle(color=S.BG, opacity=0.85, buff=0.04)
            return VGroup(dot, lab)

        pr = always_redraw(probe)
        self.play(FadeOut(slopes), FadeIn(pr))
        start_db = db(envelope(F_PROBE, TR_FAST))
        self.wait(1)

        # ------------------------------------------------------ slow the edges
        self.play(
            Transform(heading, S.section_label("Now slow the edges")),
            FadeOut(explain),
        )
        self.play(tr.animate.set_value(TR_SLOW * 1e9), run_time=6, rate_func=smooth)
        end_db = db(envelope(F_PROBE, TR_SLOW))
        self.wait(1)

        delta = start_db - end_db
        ratio = TR_SLOW / TR_FAST
        res = VGroup(
            S.T(f"{ratio:.0f}× slower edge", 30, S.TOTAL, weight="BOLD"),
            S.T(f"{delta:.0f} dB less at 1 GHz", 30, S.TOTAL, weight="BOLD"),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        res.move_to([-3.6, -2.6, 0])
        self.play(FadeOut(per), FadeIn(res, shift=0.2 * UP))
        note = S.caption("Above f₂ the envelope falls as 1/f², so it scales with tᵣ: 20·log₁₀(4) ≈ 12 dB")
        self.play(FadeIn(note))
        self.wait(3)

        # ------------------------------------------------------ take-away
        everything = Group(*[m for m in self.mobjects])
        self.play(FadeOut(everything))
        take = VGroup(
            S.T("Suppress emission at the source", 44, weight="BOLD"),
            S.T("Slower rise and fall times remove high-frequency harmonics,", 30),
            S.T("so less energy is available to couple or radiate.", 30),
            S.T("Trade-off: edges must stay fast enough to meet timing.", 30, S.MUTED),
        ).arrange(DOWN, buff=0.35)
        take[0].shift(0.25 * UP)
        self.play(FadeIn(take[0], shift=0.2 * UP))
        self.play(FadeIn(take[1:], lag_ratio=0.4), run_time=2)
        self.wait(3)
        self.play(FadeOut(take))
