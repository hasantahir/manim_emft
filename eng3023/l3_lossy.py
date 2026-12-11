"""ENG3023 Part 3 (plane waves): lossy media and skin depth, ~30 s each.

    uv run manim -qh --format=mp4 eng3023/l3_lossy.py PropagationSpiral
    uv run manim -qh --format=mp4 eng3023/l3_lossy.py LossTangent
    uv run manim -qh --format=mp4 eng3023/l3_lossy.py SkinDepth

Skin depth delta = 1 / sqrt(pi f mu0 sigma) for copper (sigma = 5.8e7 S/m), computed.
Loss tangent for seawater (sigma = 4 S/m, eps_r = 80), computed.
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from manim import *  # noqa: E402,F403

import style as S  # noqa: E402
from common import Base, Base3D, live_number  # noqa: E402

S.setup()

EPS0 = 8.854e-12
MU0 = 4e-7 * np.pi
SIG_CU = 5.8e7


def delta_cu(f):
    return 1.0 / np.sqrt(np.pi * f * MU0 * SIG_CU)


def fmt_len(m):
    if m >= 1e-3:
        return rf"{m * 1e3:.1f}\ \text{{mm}}"
    return rf"{m * 1e6:.1f}\ \mu\text{{m}}" if m < 1e-5 else rf"{m * 1e6:.0f}\ \mu\text{{m}}"


# ================================================================== 25
class PropagationSpiral(Base3D):
    """exp(-gamma z) drawn as a shrinking helix: beta turns it, alpha shrinks it; its real part is the wave."""

    def construct(self):
        self.set_camera_orientation(phi=72 * DEGREES, theta=-68 * DEGREES, zoom=0.85)
        t = ValueTracker(0.0)
        al = ValueTracker(0.0)
        BETA, Z0, Z1, R = TAU / 2.5, -6.0, 5.5, 1.4

        def pt(z, re, im):
            return np.array([z, -im, re])  # Re up, Im towards the viewer

        axis = Line(pt(Z0, 0, 0), pt(Z1 + 0.4, 0, 0), color=S.MUTED, stroke_width=2)
        zl = S.M("z", size=32, color=S.MUTED).move_to(pt(Z1 + 0.8, 0, 0))
        rl = S.M(r"\mathrm{Re}", size=28, color=S.MUTED).move_to(pt(Z0 - 0.3, 1.8, 0))
        il = S.M(r"\mathrm{Im}", size=28, color=S.MUTED).move_to(pt(Z0 - 0.3, 0, 1.9))
        self.add_fixed_orientation_mobjects(zl, rl, il)

        def phasor(z):
            d = z - Z0
            return R * np.exp(-al.get_value() * d) * np.exp(1j * (TAU * t.get_value() / 2.0 - BETA * d))

        zs = np.linspace(Z0, Z1, 400)

        def helix():
            v = phasor(zs)
            return VMobject(stroke_color=S.INCIDENT, stroke_width=3).set_points_smoothly(
                [pt(z, c.real, c.imag) for z, c in zip(zs, v)])

        def spokes():
            g = VGroup()
            for z in np.linspace(Z0, Z1, 24):
                c = phasor(z)
                g.add(Line(pt(z, 0, 0), pt(z, c.real, c.imag), color=S.INCIDENT, stroke_width=1.5, stroke_opacity=0.6))
            return g

        def shadow():
            v = phasor(zs)
            return VMobject(stroke_color=S.E_COLOR, stroke_width=4).set_points_smoothly(
                [pt(z, c.real, 0) for z, c in zip(zs, v)])

        def envelope():
            env = R * np.exp(-al.get_value() * (zs - Z0))
            return VGroup(*[DashedVMobject(VMobject(stroke_color=S.E_COLOR, stroke_width=2).set_points_smoothly(
                [pt(z, s * e, 0) for z, e in zip(zs[::8], env[::8])]), num_dashes=40, dashed_ratio=0.5)
                for s in (1, -1)]).set_opacity(0.6)

        hx, sp, sh = always_redraw(helix), always_redraw(spokes), always_redraw(shadow)
        self.add(axis, hx, sp)
        self.say(r"The phasor $e^{-\gamma z}$ with $\gamma = \alpha + j\beta$, drawn at every $z$ as a complex number.",
                 extra=[FadeIn(axis), FadeIn(hx), FadeIn(sp)])
        self.play(t.animate.set_value(2.0), run_time=3, rate_func=linear)
        self.say(r"Lossless, $\alpha = 0$: the phasor only turns, by $\beta$ radians per metre.")
        self.play(t.animate.set_value(4.0), run_time=3, rate_func=linear)

        self.add(sh)
        self.say(r"The field is the real part: its shadow on the vertical plane is $\cos(\omega t - \beta z)$.",
                 extra=[FadeIn(sh)])
        self.play(t.animate.set_value(6.0), run_time=3, rate_func=linear)
        env = always_redraw(envelope)
        self.add(env)
        gl = S.M(r"e^{-\gamma z} = e^{-\alpha z}\, e^{-j\beta z}", size=42).to_corner(UL, buff=0.45)
        self.add_fixed_in_frame_mobjects(gl)
        gl.set_opacity(0)
        self.say(r"Add loss, $\alpha > 0$: the spiral shrinks by $e^{-\alpha z}$ (nepers per metre) as it turns.",
                 extra=[al.animate.set_value(0.17), gl.animate.set_opacity(1), t.animate(rate_func=linear).set_value(7.2)])
        self.play(t.animate.set_value(10.0), run_time=4.5, rate_func=linear)
        self.say(r"$\alpha$ sets how fast the wave dies away, $\beta$ how fast its phase turns.")
        self.play(t.animate.set_value(13.0), run_time=4.5, rate_func=linear)
        self.end()


# ================================================================== 26
class LossTangent(Base):
    """Conduction and displacement current at right angles; tan(delta) classifies the medium."""

    def construct(self):
        sig, er = 4.0, 80.0
        lf = ValueTracker(6.0)

        def tand():
            return sig / (TAU * 10 ** lf.get_value() * er * EPS0)

        O = np.array([-5.6, -1.9, 0])
        LJ = 3.6

        def diagram():
            d = np.arctan(tand())  # angle of J from the J_d axis... measured here from the vertical
            jc = LJ * np.sin(d)
            jd = LJ * np.cos(d)
            g = VGroup(
                Arrow(O, O + RIGHT * jc, buff=0, color=S.COPPER, stroke_width=6, tip_length=0.2,
                      max_tip_length_to_length_ratio=0.15),
                Arrow(O, O + UP * jd, buff=0, color=S.TOTAL, stroke_width=6, tip_length=0.2,
                      max_tip_length_to_length_ratio=0.15),
                Arrow(O, O + RIGHT * jc + UP * jd, buff=0, color=S.INK, stroke_width=6, tip_length=0.22,
                      max_tip_length_to_length_ratio=0.15),
                DashedLine(O + RIGHT * jc, O + RIGHT * jc + UP * jd, color=S.FAINT, stroke_width=2),
                DashedLine(O + UP * jd, O + RIGHT * jc + UP * jd, color=S.FAINT, stroke_width=2),
            )
            if d > 0.05:
                g.add(Arc(radius=0.9, start_angle=PI / 2 - d, angle=d, arc_center=O, color=S.INK, stroke_width=2.5))
                g.add(S.M(r"\delta", size=32).move_to(O + 1.2 * np.array([np.sin(d / 2), np.cos(d / 2), 0])))
            return g

        labels = VGroup(S.M(r"\vec{J}_c = \sigma\vec{E}", size=32, color=S.COPPER),
                        S.M(r"\vec{J}_d = j\omega\varepsilon\vec{E}", size=32, color=S.TOTAL),
                        S.M(r"\vec{J}", size=32))
        labels.arrange(DOWN, aligned_edge=LEFT, buff=0.15).move_to(O + np.array([1.4, 4.6, 0]), aligned_edge=LEFT)

        # classification strip on a log axis of tan(delta)
        strip = NumberLine(x_range=[-3, 3, 1], length=6.0, color=S.MUTED, include_ticks=True, stroke_width=2)
        strip.move_to([3.4, -1.0, 0])
        tl = VGroup(*[S.M(rf"10^{{{k}}}", size=24, color=S.MUTED).next_to(strip.n2p(k), DOWN, buff=0.15)
                      for k in range(-3, 4)])
        bands = VGroup()
        for a, b, name in ((-3, -2, r"good\\dielectric"), (-2, 2, r"lossy medium"), (2, 3, r"good\\conductor")):
            r = Rectangle(width=strip.n2p(b)[0] - strip.n2p(a)[0], height=0.5, stroke_width=1, stroke_color=S.FAINT,
                          fill_color=S.DIELECTRIC, fill_opacity=0.8)
            r.move_to((strip.n2p(a) + strip.n2p(b)) / 2 + UP * 0.35)
            lab = Tex(r"\begin{tabular}{c}" + name + r"\end{tabular}", font_size=22, color=S.INK).next_to(r, UP, buff=0.1)
            bands.add(VGroup(r, lab))
        sl = S.M(r"\tan\delta = \frac{\sigma}{\omega\varepsilon}", size=36).next_to(bands, UP, buff=0.35)

        def marker():
            x = np.clip(np.log10(tand()), -3, 3)
            return Triangle(color=S.INK, fill_opacity=1).scale(0.13).move_to(strip.n2p(x) + DOWN * 0.78)

        fl = S.M(r"f =", size=34).move_to([1.2, 2.6, 0], aligned_edge=LEFT)
        tdl = S.M(r"\tan\delta =", size=34).next_to(fl, DOWN, aligned_edge=LEFT, buff=0.25)

        def fval():
            return 10 ** lf.get_value() / 1e9

        dg = always_redraw(diagram)
        mk = always_redraw(marker)
        mat = S.T(r"Seawater: $\sigma = 4$ S/m, $\varepsilon_r = 80$", 30).to_corner(UR, buff=0.4)
        self.play(FadeIn(dg), FadeIn(labels), FadeIn(mat), run_time=1.5)
        self.say(r"Current density in a medium has two parts at right angles: $\sigma\vec{E}$ and $j\omega\varepsilon\vec{E}$.",
                 hold=1.5)
        fn = live_number(self, fl, fval, places=3, size=34, suffix=r"\text{GHz}")
        tn = live_number(self, tdl, tand, places=3, size=34)
        self.say(r"The loss tangent $\tan\delta = \sigma/\omega\varepsilon$ is the ratio of the two.",
                 extra=[FadeIn(strip), FadeIn(tl), FadeIn(bands), FadeIn(sl), FadeIn(mk), FadeIn(fl), FadeIn(tdl),
                        FadeIn(fn), FadeIn(tn)], hold=1.0)
        self.say(r"Raise the frequency: the displacement current grows and $\delta$ closes.")
        self.play(lf.animate.set_value(8.0), run_time=4, rate_func=smooth)
        self.wait(1)
        self.play(lf.animate.set_value(9.0), run_time=3, rate_func=smooth)
        self.wait(1)
        self.say(r"Seawater moves from good conductor, through lossy, towards good dielectric.")
        self.play(lf.animate.set_value(11.15), run_time=4, rate_func=smooth)
        self.say(r"The class decides which approximations for $\alpha$, $\beta$ and $\eta$ are valid.", hold=2.5)
        fn.clear_updaters()
        tn.clear_updaters()
        self.end()


# ================================================================== 27
class SkinDepth(Base):
    """In copper the field falls to 1/e in one skin depth; delta shrinks as 1/sqrt(f)."""

    def construct(self):
        X0, SC = -3.2, 1.6  # copper surface and scene units per skin depth
        t = ValueTracker(0.0)
        cu = Rectangle(width=7.0 - X0 + 0.2, height=5.75, stroke_width=0, fill_color=S.COPPER, fill_opacity=0.14)
        cu.move_to([(X0 + 7.2) / 2, 0.375, 0])
        surf = Line([X0, -2.5, 0], [X0, 3.25, 0], color=S.COPPER, stroke_width=4)
        air = S.T("air", 30, color=S.MUTED).move_to([X0 - 1.6, 2.7, 0])
        cul = S.T(r"copper, $\sigma = 5.8\times10^{7}$ S/m", 30, color=S.COPPER).move_to([X0 + 0.25, 2.75, 0],
                                                                                   aligned_edge=LEFT)
        Y0, A = 0.0, 1.6

        def E(x, tt):
            d = (x - X0) / SC
            return A * np.exp(-d) * np.cos(TAU * tt - d)

        def wave():
            xs = np.linspace(X0, 7.0, 300)
            return VMobject(stroke_color=S.E_COLOR, stroke_width=4).set_points_smoothly(
                [[x, Y0 + E(x, t.get_value()), 0] for x in xs])

        xs = np.linspace(X0, 7.0, 120)
        env = VGroup(*[DashedVMobject(VMobject().set_points_smoothly(
            [[x, Y0 + s * A * np.exp(-(x - X0) / SC), 0] for x in xs]).set_stroke(S.E_COLOR, 2), num_dashes=40)
            for s in (1, -1)]).set_opacity(0.6)
        base = Line([X0, Y0, 0], [7.0, Y0, 0], color=S.FAINT, stroke_width=1.5)
        ticks = VGroup()
        for k in range(1, 6):
            x = X0 + k * SC
            ticks.add(Line([x, -1.95, 0], [x, -1.75, 0], color=S.INK, stroke_width=2))
            ticks.add(S.M(rf"{k}\delta", size=28).next_to([x, -1.95, 0], DOWN, buff=0.08))
        mark = DashedLine([X0 + SC, Y0, 0], [X0 + SC, Y0 + A * np.exp(-1), 0], color=S.INK, stroke_width=2)
        mlab = S.M(r"e^{-1} \approx 37\%", size=30).next_to([X0 + SC, Y0 + A * np.exp(-1), 0], UR, buff=0.08)

        wv = always_redraw(wave)
        self.add(cu, surf, base)
        self.play(FadeIn(air), FadeIn(cul), run_time=1.0)
        self.add(wv)
        self.say(r"A wave entering copper: $E = E_0\,e^{-z/\delta}\cos(\omega t - z/\delta)$.",
                 extra=[FadeIn(wv), t.animate(rate_func=linear).set_value(1.0)])
        self.play(t.animate.set_value(2.0), FadeIn(env), run_time=2.5, rate_func=linear)
        self.say(r"After one skin depth $\delta$ the amplitude has fallen to $1/e$, about $37\%$.",
                 extra=[FadeIn(ticks), Create(mark), FadeIn(mlab), t.animate(rate_func=linear).set_value(3.0)])
        self.play(t.animate.set_value(4.5), run_time=2.5, rate_func=linear)

        dl = S.M(r"\delta = \frac{1}{\sqrt{\pi f \mu \sigma}}", size=40)
        rows = VGroup()
        for f, name in ((50, r"50\ \text{Hz}"), (1e6, r"1\ \text{MHz}"), (1e9, r"1\ \text{GHz}")):
            rows.add(S.M(rf"f = {name}:\quad \delta = {fmt_len(delta_cu(f))}", size=34))
        panel = VGroup(dl, *rows).arrange(DOWN, aligned_edge=LEFT, buff=0.22)
        pb = S.bg(panel, opacity=0.92).to_corner(UR, buff=0.3)
        for r in rows:
            r.set_opacity(0)
        self.say(r"The skin depth shrinks as $1/\sqrt{f}$:", extra=[FadeIn(pb), t.animate(rate_func=linear).set_value(5.5)])
        for r in rows:
            self.play(r.animate.set_opacity(1), t.animate.set_value(t.get_value() + 1.6), run_time=1.6, rate_func=linear)
        t1 = 1e-3 / delta_cu(1e6)
        self.say(rf"A $1$ mm copper sheet is ${1e-3 / delta_cu(50):.2f}\,\delta$ thick at 50 Hz but ${t1:.0f}\,\delta$ at 1 MHz.",
                 extra=[t.animate(rate_func=linear).set_value(t.get_value() + 1.2)])
        self.play(t.animate.set_value(t.get_value() + 3.5), run_time=3.5, rate_func=linear)
        self.say(r"Fields and currents stay within a few skin depths of the surface: the basis of shielding.")
        self.play(t.animate.set_value(t.get_value() + 3.5), run_time=3.5, rate_func=linear)
        self.end()
