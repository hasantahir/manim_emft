"""ENG3023 Part 3 (plane waves): reflection and shielding, ~30 s each.

    uv run manim -qh --format=mp4 eng3023/l3_shielding.py ReflectionBoundary
    uv run manim -qh --format=mp4 eng3023/l3_shielding.py ReflectionLoss
    uv run manim -qh --format=mp4 eng3023/l3_shielding.py AbsorptionLoss
    uv run manim -qh --format=mp4 eng3023/l3_shielding.py ShieldingEffectiveness
    uv run manim -qh --format=mp4 eng3023/l3_shielding.py SlotLeakage

All numbers are computed: Gamma = (eta2 - eta1)/(eta2 + eta1); copper
|eta_s| = sqrt(w mu / sigma); R = 20 log10(|Z_w| / 4|eta_s|) with Z_w = eta0
for a plane wave and Z_w = j w mu0 r for the near field of a small loop (B needs its phase);
A = 8.686 t / delta; B = 20 log10 |1 - q^2 exp(-2 gamma t)|; slot SE = 20 log10(lambda / 2 l).
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from manim import *  # noqa: E402,F403

import style as S  # noqa: E402
from common import Base, live_number  # noqa: E402

S.setup()

ETA0 = 376.73
MU0 = 4e-7 * np.pi
SIG_CU = 5.8e7


def eta_s(f):
    """Intrinsic impedance of copper (complex)."""
    w = TAU * f
    return (1 + 1j) * np.sqrt(w * MU0 / (2 * SIG_CU))


def delta_cu(f):
    return 1.0 / np.sqrt(np.pi * f * MU0 * SIG_CU)


def shield_terms(f, t, zw):
    es = eta_s(f)
    d = delta_cu(f)
    R = 20 * np.log10(abs(zw) / (4 * abs(es)))
    A = 8.686 * t / d
    q = (zw - es) / (zw + es)
    B = 20 * np.log10(abs(1 - q * q * np.exp(-2 * (1 + 1j) * t / d)))
    return R, A, B


# ================================================================== 28
class ReflectionBoundary(Base):
    """Incident + reflected = standing-wave pattern; Gamma = (eta2 - eta1)/(eta2 + eta1)."""

    def construct(self):
        t = ValueTracker(0.0)
        r = ValueTracker(1.0)  # eta2 / eta1
        XB, XL, XR, Y0 = 1.2, -7.0, 7.0, -0.3
        K1 = TAU / 3.0
        A = 1.0

        def gam():
            return (r.get_value() - 1) / (r.get_value() + 1)

        def k2():
            return K1 / max(r.get_value(), 0.18)

        def inc(x, tt):
            return A * np.cos(TAU * tt - K1 * (x - XB))

        def ref(x, tt):
            return A * gam() * np.cos(TAU * tt + K1 * (x - XB))

        def tra(x, tt):
            return A * (1 + gam()) * np.cos(TAU * tt - k2() * (x - XB))

        def curve(fn, x0, x1, col, sw, op=1.0):
            xs = np.linspace(x0, x1, 260)
            tt = t.get_value()
            return VMobject(stroke_color=col, stroke_width=sw, stroke_opacity=op).set_points_smoothly(
                [[x, Y0 + fn(x, tt), 0] for x in xs])

        def scene_waves():
            g = VGroup(curve(inc, XL, XB, S.INCIDENT, 2.5, 0.8))
            if abs(gam()) > 0.01:
                g.add(curve(ref, XL, XB, S.REFLECTED, 2.5, 0.9))
            g.add(curve(lambda x, tt: inc(x, tt) + ref(x, tt), XL, XB, S.TOTAL, 5))
            if 1 + gam() > 0.01:
                g.add(curve(tra, XB, XR, S.TOTAL, 5))
            return g

        def envelope():
            xs = np.linspace(XL, XB, 200)
            env = A * np.abs(1 + gam() * np.exp(-2j * K1 * (XB - xs)))
            return VGroup(*[DashedVMobject(VMobject().set_points_smoothly([[x, Y0 + s * e, 0] for x, e in zip(xs, env)])
                                           .set_stroke(S.MUTED, 2), num_dashes=60) for s in (1, -1)])

        def medium2():
            rr = r.get_value()
            col = interpolate_color(ManimColor(S.METAL), ManimColor(S.DIELECTRIC), min(1.0, rr / 0.5))
            return Rectangle(width=XR - XB, height=3.6, stroke_width=0, fill_color=col, fill_opacity=0.7).move_to(
                [(XB + XR) / 2, Y0, 0])

        m2 = always_redraw(medium2)
        bnd = Line([XB, Y0 - 1.8, 0], [XB, Y0 + 1.8, 0], color=S.INK, stroke_width=3)
        l1 = S.M(r"\eta_1 = 377\,\Omega", size=32, color=S.MUTED).move_to([XL + 1.3, Y0 + 2.2, 0])
        l2v = S.M(r"\eta_2 =", size=32, color=S.MUTED).move_to([XB + 0.9, Y0 + 2.2, 0])
        l2n = live_number(self, l2v, lambda: r.get_value() * ETA0, places=0, size=32, color=S.MUTED, suffix=r"\Omega")
        legend = VGroup(
            VGroup(Line(ORIGIN, RIGHT * 0.5, color=S.INCIDENT, stroke_width=3), S.T("incident", 24)).arrange(RIGHT, buff=0.12),
            VGroup(Line(ORIGIN, RIGHT * 0.5, color=S.REFLECTED, stroke_width=3), S.T("reflected", 24)).arrange(RIGHT, buff=0.12),
            VGroup(Line(ORIGIN, RIGHT * 0.5, color=S.TOTAL, stroke_width=5), S.T("total", 24)).arrange(RIGHT, buff=0.12),
        ).arrange(RIGHT, buff=0.45).move_to([XL + 3.6, 3.4, 0])

        # Gamma readouts
        gl = S.M(r"\Gamma = \frac{\eta_2 - \eta_1}{\eta_2 + \eta_1} =", size=34).move_to([3.0, 3.25, 0], aligned_edge=LEFT)
        gn = live_number(self, gl, gam, places=2, size=34)
        tl = S.M(r"\tau = 1 + \Gamma =", size=34).next_to(gl, DOWN, aligned_edge=LEFT, buff=0.2)
        tn = live_number(self, tl, lambda: 1 + gam(), places=2, size=34)
        panel = VGroup(gl, gn, tl, tn)
        pb = BackgroundRectangle(panel, color=S.BG, fill_opacity=0.9, buff=0.1)

        wv = always_redraw(scene_waves)
        self.add(m2, bnd)
        self.play(FadeIn(m2), FadeIn(bnd), FadeIn(l1), FadeIn(l2v), FadeIn(l2n), FadeIn(legend), run_time=1.2)
        self.add(wv)
        self.add(pb, panel)
        self.say(r"A wave meets a boundary between two media with the same $\eta$: nothing reflects.",
                 extra=[FadeIn(wv), FadeIn(pb), FadeIn(panel), t.animate(rate_func=linear).set_value(1.0)])
        self.play(t.animate.set_value(2.5), run_time=2.5, rate_func=linear)
        en = always_redraw(envelope)
        self.add(en)
        self.say(r"Make medium 2 a dielectric with $\varepsilon_r = 4$: $\eta_2$ halves and part of the wave reflects.",
                 extra=[r.animate.set_value(0.5), t.animate(rate_func=linear).set_value(3.7)])
        self.play(t.animate.set_value(6.5), run_time=3.5, rate_func=linear)
        self.say(r"Incident plus reflected: the total no longer travels cleanly, it has a standing-wave envelope.")
        self.play(t.animate.set_value(9.5), run_time=3.5, rate_func=linear)
        self.say(r"A perfect conductor, $\eta_2 = 0$: $\Gamma = -1$, nothing enters and the wave fully stands.",
                 extra=[r.animate.set_value(0.0), t.animate(rate_func=linear).set_value(10.7)])
        self.play(t.animate.set_value(14.0), run_time=4, rate_func=linear)
        self.say(r"Same algebra as a line: $\Gamma = (Z_L - Z_0)/(Z_L + Z_0)$ in Labs 2 and 3.",
                 extra=[t.animate(rate_func=linear).set_value(15.2)])
        self.play(t.animate.set_value(17.5), run_time=2.5, rate_func=linear)
        for m in (gn, tn, l2n):
            m.clear_updaters()
        self.end()


# ================================================================== 29
class ReflectionLoss(Base):
    """377 ohms against milliohms: almost all the wave is reflected at the first face of a metal shield."""

    def construct(self):
        f = 1e6
        es = abs(eta_s(f))
        g1 = (eta_s(f) - ETA0) / (eta_s(f) + ETA0)
        t1 = abs(2 * eta_s(f) / (eta_s(f) + ETA0))
        t2 = abs(2 * ETA0 / (eta_s(f) + ETA0))
        R = 20 * np.log10(ETA0 / (4 * es))

        sheet = Rectangle(width=1.6, height=4.0, stroke_width=0, fill_color=S.COPPER, fill_opacity=0.35).move_to([0, -0.1, 0])
        sl = S.T(r"copper", 28, color=S.COPPER).next_to(sheet, UP, buff=0.12)
        air1 = S.M(r"\text{air: } \eta_0 = 377\,\Omega", size=30, color=S.MUTED).move_to([-4.6, 2.2, 0])
        air2 = S.M(r"\text{air}", size=30, color=S.MUTED).move_to([4.6, 2.2, 0])
        etl = S.bg(S.M(rf"|\eta_s| = \sqrt{{\omega\mu/\sigma}} = {es * 1e3:.2f}\ \text{{m}}\Omega\ \ (1\ \text{{MHz}})", size=30))
        etl.move_to([-3.4, -2.4, 0])

        def bar(x, h, col, label, scale_note=None):
            b = Rectangle(width=0.7, height=max(h, 0.02), stroke_width=0, fill_color=col, fill_opacity=0.9)
            b.move_to([x, -1.6 + max(h, 0.02) / 2, 0])
            lab = S.M(label, size=28).next_to(b, UP, buff=0.12)
            g = VGroup(b, lab)
            if scale_note:
                g.add(S.T(scale_note, 22, color=S.MUTED).next_to(lab, UP, buff=0.06))
            return g

        base = Line([-7, -1.6, 0], [7, -1.6, 0], color=S.FAINT, stroke_width=2)
        H = 2.6
        b_inc = bar(-5.9, H, S.INCIDENT, r"E_i = 1")
        b_ref = bar(-3.7, H * abs(g1), S.REFLECTED, rf"|E_r| = {abs(g1):.6f}")
        b_in = bar(-0.35, H * t1 * 2.5e5, S.TOTAL, rf"{t1:.1e}".replace("e-0", r"\times10^{-") + "}", r"bar $\times 2.5\times10^{5}$")
        b_out = bar(3.6, H * t1 * t2 * 2.5e5, S.TOTAL, rf"{t1 * t2:.1e}".replace("e-0", r"\times10^{-") + "}",
                    r"bar $\times 2.5\times10^{5}$")

        self.play(FadeIn(sheet), FadeIn(sl), FadeIn(air1), FadeIn(air2), Create(base), run_time=1.2)
        self.say(r"A plane wave in air meets a copper sheet. Copper's intrinsic impedance is tiny.",
                 extra=[FadeIn(etl), FadeIn(b_inc)], hold=2.5)
        self.say(r"At the first face $\Gamma = (\eta_s - \eta_0)/(\eta_s + \eta_0) \approx -1$: nearly everything reflects.",
                 extra=[FadeIn(b_ref, shift=LEFT * 0.3)], hold=3.0)
        f1 = S.bg(S.M(r"\tau_1 = \frac{2\eta_s}{\eta_0 + \eta_s} \approx \frac{2\eta_s}{\eta_0}", size=34)).move_to([-0.6, 3.25, 0])
        self.say(r"Only $\tau_1 \approx 2\eta_s/\eta_0$ of the field enters the metal (bar magnified).",
                 extra=[FadeIn(b_in), FadeIn(f1)], hold=3.0)
        f2 = S.bg(S.M(r"\tau_2 = \frac{2\eta_0}{\eta_0 + \eta_s} \approx 2", size=34)).move_to([4.4, 3.25, 0])
        self.say(r"At the second face, metal to air, the field doubles: $\tau_2 \approx 2$.",
                 extra=[FadeIn(b_out), FadeIn(f2)], hold=2.5)
        rr = S.bg(S.M(rf"R = 20\log_{{10}}\frac{{\eta_0}}{{4|\eta_s|}} \approx {R:.0f}\ \text{{dB}}", size=36))
        rr.move_to([3.4, -2.4, 0])
        self.say(r"Together the two faces pass $4\eta_s/\eta_0$: the reflection loss $R$ of the shield.",
                 extra=[FadeIn(rr)], hold=4.5)
        self.end()


# ================================================================== 30
class AbsorptionLoss(Base):
    """Inside the metal every skin depth costs another 8.686 dB."""

    def construct(self):
        tk = ValueTracker(0.3)  # thickness in skin depths
        tt = ValueTracker(0.0)
        X0, SC, Y0 = -6.4, 0.9, 0.6  # sheet front face, scene units per delta, wave axis

        def sheet():
            return Rectangle(width=tk.get_value() * SC, height=3.6, stroke_width=0, fill_color=S.COPPER,
                             fill_opacity=0.3).move_to([X0 + tk.get_value() * SC / 2, Y0, 0])

        def wave():
            xs = np.linspace(X0, X0 + tk.get_value() * SC, 200)
            d = (xs - X0) / SC
            ys = 1.5 * np.exp(-d) * np.cos(TAU * tt.get_value() - d)
            return VMobject(stroke_color=S.E_COLOR, stroke_width=4).set_points_smoothly(
                [[x, Y0 + y, 0] for x, y in zip(xs, ys)])

        ax = Axes(x_range=[0, 6, 1], y_range=[-55, 0, 10], x_length=5.6, y_length=4.2,
                  axis_config={"color": S.MUTED, "stroke_width": 2, "include_tip": False, "include_ticks": True,
                               "tick_size": 0.05}).move_to([3.3, 0.5, 0])
        xl = VGroup(*[S.M(rf"{k}", size=26, color=S.MUTED).next_to(ax.c2p(k, -55), DOWN, buff=0.12) for k in range(0, 7)])
        yl = VGroup(*[S.M(rf"{k}", size=26, color=S.MUTED).next_to(ax.c2p(0, k), LEFT, buff=0.12) for k in range(0, -60, -10)])
        xt = S.M(r"t/\delta", size=30, color=S.MUTED).next_to(xl, DOWN, buff=0.1)
        yt = S.T(r"field (dB)", 26, color=S.MUTED).rotate(PI / 2).next_to(yl, LEFT, buff=0.12)
        ax.x_axis.set_opacity(0)
        top = Line(ax.c2p(0, -55), ax.c2p(6, -55), color=S.MUTED, stroke_width=2)
        line = ax.plot(lambda x: -8.686 * x, x_range=[0, 6], color=S.TOTAL, stroke_width=4)
        dot = always_redraw(lambda: Dot(ax.c2p(tk.get_value(), -8.686 * tk.get_value()), radius=0.08, color=S.INK))

        al = S.M(r"A = 8.686\,\frac{t}{\delta} =", size=36).move_to([-6.6, 3.2, 0], aligned_edge=LEFT)
        an = live_number(self, al, lambda: 8.686 * tk.get_value(), places=1, size=36, suffix=r"\text{dB}")

        sh, wv = always_redraw(sheet), always_redraw(wave)
        face = Line([X0, Y0 - 1.8, 0], [X0, Y0 + 1.8, 0], color=S.COPPER, stroke_width=4)
        self.add(sh, face, wv)
        self.say(r"The field that enters a metal sheet decays as $e^{-z/\delta}$ while it crosses it.",
                 extra=[FadeIn(sh), FadeIn(face), tk.animate.set_value(1.0), tt.animate(rate_func=linear).set_value(1.0)])
        self.play(Create(ax), Create(top), FadeIn(xl), FadeIn(yl), FadeIn(xt), FadeIn(yt), Create(line), FadeIn(dot),
                  tt.animate(rate_func=linear).set_value(2.0), run_time=1.5)
        self.say(r"In decibels that is a straight line: each skin depth of metal adds $20\log_{10}e \approx 8.7$ dB.",
                 extra=[FadeIn(al), FadeIn(an)])
        self.play(tk.animate.set_value(6.0), tt.animate.set_value(7.0), run_time=7, rate_func=linear)
        self.wait(0.5)
        d = delta_cu(1e6)
        t = 0.5e-3
        ex = S.bg(S.M(rf"1\ \text{{MHz}}:\ \delta = {d * 1e6:.0f}\ \mu\text{{m}},\ t = 0.5\ \text{{mm}} = {t / d:.1f}\,\delta"
                      rf"\ \Rightarrow\ A = {8.686 * t / d:.0f}\ \text{{dB}}", size=30)).move_to([0, -2.78, 0])
        self.say(r"Tutorial check: copper at 1 MHz.", extra=[FadeIn(ex), tt.animate(rate_func=linear).set_value(8.0)], hold=4.0)
        self.say(r"Absorption grows with thickness and with $\sqrt{f}$: thin shields absorb little at low frequency.", hold=4.0)
        an.clear_updaters()
        self.end()


# ================================================================== 31
class ShieldingEffectiveness(Base):
    """SE = R + A + B across frequency, for a plane wave and for a low-frequency magnetic source."""

    def construct(self):
        T = 0.5e-3
        RLOOP = 0.1
        freqs = [1e2, 1e3, 1e4, 1e5, 1e6]
        names = ["100\\ \\text{Hz}", "1\\ \\text{kHz}", "10\\ \\text{kHz}", "100\\ \\text{kHz}", "1\\ \\text{MHz}"]
        pw = [shield_terms(f, T, ETA0) for f in freqs]
        mg = [shield_terms(f, T, 1j * TAU * f * MU0 * RLOOP) for f in freqs]

        ax = Axes(x_range=[0, 5, 1], y_range=[-20, 200, 20], x_length=8.4, y_length=5.0,
                  axis_config={"color": S.MUTED, "stroke_width": 2, "include_tip": False, "include_ticks": True,
                               "tick_size": 0.05}).move_to([0.6, 0.35, 0])
        ax.x_axis.set_opacity(0)
        zero = Line(ax.c2p(0, 0), ax.c2p(5, 0), color=S.MUTED, stroke_width=2)
        yl = VGroup(*[S.M(rf"{k}", size=24, color=S.MUTED).next_to(ax.c2p(0, k), LEFT, buff=0.1) for k in range(0, 201, 40)])
        yt = S.T(r"SE (dB)", 26, color=S.MUTED).rotate(PI / 2).next_to(yl, LEFT, buff=0.2)
        xl = VGroup(*[S.M(n, size=24, color=S.MUTED).move_to(ax.c2p(i + 0.5, -32)) for i, n in enumerate(names)])

        def bars(terms):
            g, labs = VGroup(), VGroup()
            for i, (R, A, B) in enumerate(terms):
                x0, x1 = i + 0.22, i + 0.78
                w = ax.c2p(x1, 0)[0] - ax.c2p(x0, 0)[0]
                cx = ax.c2p((x0 + x1) / 2, 0)[0]

                def rect(y0, y1, col):
                    h = max(abs(ax.c2p(0, y1)[1] - ax.c2p(0, y0)[1]), 0.005)
                    return Rectangle(width=w, height=h, stroke_width=0, fill_color=col, fill_opacity=0.9).move_to(
                        [cx, (ax.c2p(0, y0)[1] + ax.c2p(0, y1)[1]) / 2, 0])

                se = R + A + B
                g.add(VGroup(rect(0, R, S.REFLECTED), rect(R, R + A, S.TOTAL), rect(0, min(B, 0), S.MUTED),
                             Line([cx - w / 2 - 0.06, ax.c2p(0, se)[1], 0], [cx + w / 2 + 0.06, ax.c2p(0, se)[1], 0],
                                  color=S.INK, stroke_width=4)))
                labs.add(S.M(rf"{se:.0f}", size=24).next_to([cx, ax.c2p(0, max(se, R + A))[1], 0], UP, buff=0.1))
            return g, labs

        legend = VGroup(
            VGroup(Square(0.22, stroke_width=0, fill_color=S.REFLECTED, fill_opacity=0.9), S.T("$R$ reflection", 24)),
            VGroup(Square(0.22, stroke_width=0, fill_color=S.TOTAL, fill_opacity=0.9), S.T("$A$ absorption", 24)),
            VGroup(Square(0.22, stroke_width=0, fill_color=S.MUTED, fill_opacity=0.9), S.T("$B$ re-reflections", 24)),
            VGroup(Line(ORIGIN, RIGHT * 0.3, color=S.INK, stroke_width=4), S.T("$SE$", 24)),
        )
        for g in legend:
            g.arrange(RIGHT, buff=0.12)
        legend.arrange(DOWN, aligned_edge=LEFT, buff=0.12).to_corner(UR, buff=0.35)
        title = S.bg(S.M(r"SE = R + A + B", size=40)).to_corner(UL, buff=0.35)
        case = S.bg(S.T(r"0.5 mm copper, plane wave", 30)).next_to(title, DOWN, aligned_edge=LEFT, buff=0.15)

        b1, n1 = bars(pw)
        self.play(FadeIn(ax), FadeIn(zero), FadeIn(yl), FadeIn(yt), FadeIn(xl), FadeIn(title), FadeIn(legend), FadeIn(case),
                  run_time=1.2)
        self.say(r"Shielding effectiveness adds reflection, absorption and a correction for re-reflections.",
                 extra=[LaggedStart(*[FadeIn(VGroup(b, n), shift=UP * 0.2) for b, n in zip(b1, n1)], lag_ratio=0.2,
                                   run_time=2.5)], hold=1.5)
        self.say(r"For a plane wave $R$ is large at every frequency; $A$ takes over as frequency rises.", hold=3.0)
        b2, n2 = bars(mg)
        case2 = S.bg(S.T(r"0.5 mm copper, magnetic source at 10 cm", 30)).move_to(case, aligned_edge=LEFT)
        self.say(r"Near a low-frequency magnetic source the wave impedance is small, so $R$ collapses.",
                 extra=[Transform(b1, b2), FadeOut(n1), FadeIn(n2), FadeOut(case), FadeIn(case2)], hold=2.5)
        self.say(rf"At 100 Hz this sheet gives only about {sum(mg[0]):.0f} dB: thin shields fail against low-frequency $\vec{{H}}$.",
                 hold=3.5)
        self.say(r"There thick or high-$\mu$ material, which raises $A$, is the remedy.", hold=2.5)
        self.end()


# ================================================================== 32
class SlotLeakage(Base):
    """A slot leaks as a slot antenna: SE = 20 log10(lambda / 2l), zero at l = lambda/2."""

    def construct(self):
        lr = ValueTracker(-2.0)  # log10(l / lambda)
        tt = ValueTracker(0.0)
        WX = -3.4  # shield wall
        LAM = 1.4  # wavelength drawn on screen

        def lrat():
            return 10 ** lr.get_value()

        def se():
            return max(0.0, 20 * np.log10(1 / (2 * lrat())))

        def wall():
            gap = min(lrat(), 0.5) * 2 * 3.2  # l/lambda = 0.5 opens a 3.2-unit slot
            HH = 2.5
            top = Rectangle(width=0.22, height=max(HH - gap / 2, 0.01), stroke_width=0, fill_color=S.METAL, fill_opacity=1)
            top.move_to([WX, 0.5 + gap / 2 + (HH - gap / 2) / 2, 0])
            bot = top.copy().move_to([WX, 0.5 - gap / 2 - (HH - gap / 2) / 2, 0])
            return VGroup(top, bot)

        def incident():
            g = VGroup()
            ph = (tt.get_value() * 1.0) % 1.0
            for k in range(-1, 4):
                x = -7.0 + (k + ph) * LAM
                if -7.0 < x < WX - 0.15:
                    g.add(Line([x, -2.0, 0], [x, 3.0, 0], color=S.FAINT, stroke_width=2.5))
            return g

        def leak():
            g = VGroup()
            amp = 10 ** (-se() / 20)  # leaked field relative to incident
            if amp < 0.02:
                return g
            ph = (tt.get_value() * 1.0) % 1.0
            for k in range(0, 4):
                rad = (k + ph) * LAM
                if 0.1 < rad < 2.9:
                    g.add(Arc(radius=rad, start_angle=-PI / 2, angle=PI, arc_center=[WX + 0.11, 0.5, 0], color=S.INCIDENT,
                              stroke_width=2.5, stroke_opacity=min(1.0, amp) * (1 - rad / 3.3)))
            return g

        ax = Axes(x_range=[-2, np.log10(0.5), 1], y_range=[0, 40, 10], x_length=5.0, y_length=3.6,
                  axis_config={"color": S.MUTED, "stroke_width": 2, "include_tip": False, "include_ticks": True,
                               "tick_size": 0.05}).move_to([3.6, 0.6, 0])
        xl = VGroup(*[S.M(lab, size=24, color=S.MUTED).next_to(ax.c2p(np.log10(v), 0), DOWN, buff=0.12)
                      for v, lab in ((0.01, r"0.01"), (0.1, r"0.1"), (0.5, r"0.5"))])
        yl = VGroup(*[S.M(rf"{k}", size=24, color=S.MUTED).next_to(ax.c2p(-2, k), LEFT, buff=0.1) for k in (0, 20, 40)])
        xt = S.M(r"l/\lambda", size=28, color=S.MUTED).next_to(xl, DOWN, buff=0.1)
        yt = S.T(r"SE (dB)", 24, color=S.MUTED).rotate(PI / 2).next_to(yl, LEFT, buff=0.1)
        ax.y_axis.set_opacity(0)  # the default y axis would sit at log10(l/lambda) = 0, off the right end
        yax = VGroup(Line(ax.c2p(-2, 0), ax.c2p(-2, 40), color=S.MUTED, stroke_width=2),
                     *[Line(ax.c2p(-2, k), ax.c2p(-2, k) + RIGHT * 0.1, color=S.MUTED, stroke_width=2) for k in (10, 20, 30, 40)])
        cv = ax.plot(lambda x: 20 * np.log10(1 / (2 * 10**x)), x_range=[-2, np.log10(0.5)], color=S.TOTAL, stroke_width=4)
        dot = always_redraw(lambda: Dot(ax.c2p(lr.get_value(), se()), radius=0.08, color=S.INK))
        fl = S.bg(S.M(r"SE \approx 20\log_{10}\frac{\lambda}{2l}", size=38)).next_to(ax, UP, buff=0.35)

        wl, inc, lk = always_redraw(wall), always_redraw(incident), always_redraw(leak)
        side = S.bg(S.T(r"shield (side view)", 24, color=S.MUTED)).move_to([WX, 3.3, 0])
        self.add(inc, wl)
        self.play(FadeIn(side), tt.animate.set_value(1.0), run_time=1.5, rate_func=linear)
        self.say(r"A wave hits a shield with a slot of length $l$. Wavefronts are drawn as thin grey lines.",
                 extra=[tt.animate(rate_func=linear).set_value(2.2)])
        self.add(lk)
        self.play(FadeIn(ax), FadeIn(yax), FadeIn(xl), FadeIn(yl), FadeIn(xt), FadeIn(yt), Create(cv), FadeIn(dot), FadeIn(fl),
                  tt.animate.set_value(3.5), run_time=1.5, rate_func=linear)
        self.say(r"The slot acts as an antenna: currents flowing round it re-radiate on the far side.",
                 extra=[tt.animate(rate_func=linear).set_value(4.7)])
        self.play(lr.animate.set_value(-1.0), tt.animate.set_value(9.0), run_time=5, rate_func=linear)
        self.say(r"As $l$ approaches $\lambda/2$ the leakage rises sharply and the shielding vanishes.",
                 extra=[tt.animate(rate_func=linear).set_value(10.2)])
        self.play(lr.animate.set_value(np.log10(0.5)), tt.animate.set_value(14.5), run_time=4.5, rate_func=linear)
        ex = S.bg(S.T(r"\mbox{At 1 GHz ($\lambda = 30$ cm) a 15 cm slot leaks fully; $l < \lambda/20$ keeps 20 dB.}",
                      28)).move_to([0.4, -2.72, 0])
        self.say(r"So the longest seam or slot, not the metal, usually limits a real enclosure.",
                 extra=[FadeIn(ex), tt.animate(rate_func=linear).set_value(15.7)])
        self.play(tt.animate.set_value(19.5), run_time=4, rate_func=linear)
        self.end()
