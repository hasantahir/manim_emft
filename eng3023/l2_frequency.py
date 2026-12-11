"""ENG3023 Part 2 (Maxwell's equations): phasors, conduction vs displacement current,
and which Maxwell equation sits behind each coupling path. ~30 s each.

    uv run manim -qh --format=mp4 eng3023/l2_frequency.py Phasors
    uv run manim -qh --format=mp4 eng3023/l2_frequency.py ConductionDisplacement
    uv run manim -qh --format=mp4 eng3023/l2_frequency.py MaxwellCouplingMap

Conduction vs displacement: |J_c|/|E| = sigma and |J_d|/|E| = omega epsilon;
they are equal at f = sigma / (2 pi epsilon), computed for seawater and copper.
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from manim import *  # noqa: E402,F403

import style as S  # noqa: E402
from common import Base  # noqa: E402

S.setup()

EPS0 = 8.854e-12


# ================================================================== 17
class Phasors(Base):
    """A rotating phasor whose real part is the field; d/dt rotates it by 90 degrees: jw."""

    def construct(self):
        R = 1.5
        P0 = np.array([-4.6, 0.4, 0])
        tt = ValueTracker(0.0)
        PHI = 0.35
        DER = ValueTracker(0.0)  # 1 once the derivative phasor is shown

        def scr(z):
            # complex plane drawn with Re up and Im to the left (a rotation), so Re is a height
            return P0 + R * np.array([-z.imag, z.real, 0])

        def z_of(t):
            return np.exp(1j * (TAU * t + PHI))

        plane = VGroup(
            Line(P0 + DOWN * (R + 0.4), P0 + UP * (R + 0.5), color=S.MUTED, stroke_width=2),
            Line(P0 + RIGHT * (R + 0.4), P0 + LEFT * (R + 0.5), color=S.MUTED, stroke_width=2),
            Circle(radius=R, color=S.FAINT, stroke_width=2).move_to(P0),
        )
        plane.add(S.M(r"\mathrm{Re}", size=28, color=S.MUTED).next_to(plane[0], UP, buff=0.1),
                  S.M(r"\mathrm{Im}", size=28, color=S.MUTED).next_to(plane[1], LEFT, buff=0.1))

        ax = Axes(x_range=[0, 2.15, 0.5], y_range=[-1.25, 1.25, 1], x_length=7.4, y_length=2.5 * R,
                  axis_config={"color": S.MUTED, "stroke_width": 2, "include_ticks": False})
        ax.shift(P0 + RIGHT * (R + 1.2) - ax.c2p(0, 0) + RIGHT * 0.0)
        tl = S.M("t", size=30, color=S.MUTED).next_to(ax.x_axis, RIGHT, buff=0.1)

        def ph_e():
            return Arrow(P0, scr(z_of(tt.get_value())), buff=0, color=S.E_COLOR, stroke_width=6, tip_length=0.22,
                         max_tip_length_to_length_ratio=0.2)

        def ph_d():
            if DER.get_value() < 0.5:
                return VMobject()
            z = 1j * z_of(tt.get_value()) * 0.75
            return Arrow(P0, scr(z), buff=0, color=S.INCIDENT, stroke_width=6, tip_length=0.2,
                         max_tip_length_to_length_ratio=0.25)

        def proj(zf, col, scale=1.0):
            def draw():
                p = scr(zf() * scale)
                t = tt.get_value()
                q = ax.c2p(min(t, 2.0), (zf() * scale).real)
                return VGroup(DashedLine(p, q, color=col, stroke_width=2, dash_length=0.08, stroke_opacity=0.7),
                              Dot(q, radius=0.06, color=col))
            return draw

        def trace(fn, col, t0):
            def draw():
                t = tt.get_value()
                if t - t0 < 1e-3:
                    return VMobject()
                xs = np.linspace(t0, min(t, 2.0), max(int((t - t0) * 150), 2))
                return VMobject(stroke_color=col, stroke_width=4).set_points_as_corners(
                    [ax.c2p(x, fn(x)) for x in xs])
            return draw

        e_ph, d_ph = always_redraw(ph_e), always_redraw(ph_d)
        e_pr = always_redraw(proj(lambda: z_of(tt.get_value()), S.E_COLOR))
        e_tr = always_redraw(trace(lambda x: z_of(x).real, S.E_COLOR, 0.0))
        lab_e = S.M(r"\tilde{E}\,e^{j\omega t}", size=34, color=S.E_COLOR)
        lab_e.add_updater(lambda m: m.move_to(scr(z_of(tt.get_value()) * 1.32)))

        self.play(FadeIn(plane), FadeIn(ax), FadeIn(tl), run_time=1.2)
        self.add(e_ph, lab_e)
        self.say(r"A phasor $\tilde{E}$ is a fixed complex number; $e^{j\omega t}$ makes it rotate.",
                 extra=[FadeIn(e_ph), FadeIn(lab_e)], hold=0.5)
        self.add(e_pr, e_tr)
        self.say(r"The field is its real part: $E(t) = \mathrm{Re}\{\tilde{E}\,e^{j\omega t}\}$.")
        self.play(tt.animate.set_value(1.0), run_time=5, rate_func=linear)

        t1 = 1.0
        DER.set_value(1)
        self.add(d_ph)
        d_pr = always_redraw(proj(lambda: 1j * z_of(tt.get_value()), S.INCIDENT, scale=0.75))
        d_tr = always_redraw(trace(lambda x: (0.75j * z_of(x)).real, S.INCIDENT, t1))
        lab_d = S.M(r"j\omega\tilde{E}", size=34, color=S.INCIDENT)
        lab_d.add_updater(lambda m: m.move_to(scr(0.75j * z_of(tt.get_value()) * 1.45)))
        self.add(d_pr, d_tr, lab_d)
        self.say(r"Its time derivative is the phasor turned $90^\circ$ ahead and scaled by $\omega$ (drawn to scale $0.75$).")
        self.play(tt.animate.set_value(2.0), run_time=5, rate_func=linear)
        lab_e.clear_updaters()
        lab_d.clear_updaters()

        rule = S.bg(S.M(r"\frac{\partial}{\partial t}\;\longrightarrow\; j\omega", size=46)).to_corner(UR, buff=0.5)
        self.say(r"So every $\partial/\partial t$ in Maxwell's equations becomes multiplication by $j\omega$.",
                 extra=[FadeIn(rule)], hold=1.5)
        ph = S.bg(S.M(r"\nabla\times\vec{E} = -j\omega\mu\vec{H}, \qquad "
                      r"\nabla\times\vec{H} = (\sigma + j\omega\varepsilon)\vec{E}", size=40))
        ph.to_edge(UP, buff=0.35).shift(LEFT * 1.6)
        self.say(r"In phasor form the curl equations contain no time derivatives: calculus becomes algebra.", extra=[FadeOut(rule), FadeIn(ph)], hold=3.0)
        self.end()


# ================================================================== 18
class ConductionDisplacement(Base):
    """sigma E versus omega epsilon E: where a material stops behaving as a conductor."""

    def construct(self):
        sig, er = 4.0, 80.0
        fc = sig / (TAU * er * EPS0)
        fcu = 5.8e7 / (TAU * EPS0)
        ax = Axes(x_range=[6, 11, 1], y_range=[-3, 3, 1], x_length=8.6, y_length=4.2,
                  axis_config={"color": S.MUTED, "stroke_width": 2, "include_ticks": True, "tick_size": 0.06,
                               "include_tip": False})
        ax.shift(RIGHT * 0.4 + DOWN * 0.05)
        ax.x_axis.set_opacity(0)  # the x axis would sit at 10^0: draw it along the bottom instead
        base = Line(ax.c2p(6, -3), ax.c2p(11, -3), color=S.MUTED, stroke_width=2)
        ticks = VGroup(*[Line(ax.c2p(k, -3), ax.c2p(k, -3) + UP * 0.12, color=S.MUTED, stroke_width=2)
                         for k in range(6, 12)])
        xl = VGroup(*[S.M(rf"10^{{{k}}}", size=26, color=S.MUTED).next_to(ax.c2p(k, -3), DOWN, buff=0.15)
                      for k in range(6, 12)])
        yl = VGroup(*[S.M(rf"10^{{{k}}}", size=26, color=S.MUTED).next_to(ax.c2p(6, k), LEFT, buff=0.15)
                      for k in range(-3, 4)])
        xt = S.T(r"frequency $f$ (Hz)", 28, color=S.MUTED).next_to(xl, DOWN, buff=0.15)
        yt = S.T(r"$|J|/|E|$ (S/m)", 28, color=S.MUTED).rotate(PI / 2).next_to(yl, LEFT, buff=0.15)

        jc = ax.plot(lambda x: np.log10(sig), x_range=[6, 11], color=S.COPPER, stroke_width=5)
        jd = ax.plot(lambda x: np.log10(TAU * 10**x * er * EPS0), x_range=[6, 11], color=S.TOTAL, stroke_width=5)
        lc = S.M(r"\sigma", size=36, color=S.COPPER).next_to(ax.c2p(6.3, np.log10(sig)), UP, buff=0.12)
        ld = S.M(r"\omega\varepsilon", size=36, color=S.TOTAL).next_to(ax.c2p(10.4, np.log10(TAU * 10**10.4 * er * EPS0)),
                                                                       LEFT, buff=0.2)
        mat = S.bg(S.T(r"Seawater: $\sigma = 4$ S/m, $\varepsilon_r = 80$", 30)).to_corner(UL, buff=0.4)

        self.play(Create(ax), Create(base), FadeIn(ticks), FadeIn(xl), FadeIn(yl), FadeIn(xt), FadeIn(yt), FadeIn(mat), run_time=1.5)
        self.say(r"In a material, $\nabla\times\vec{H} = \sigma\vec{E} + j\omega\varepsilon\vec{E}$: "
                 r"conduction plus displacement current.", hold=1.0)
        self.say(r"The conduction term is flat in frequency; the displacement term grows with $\omega$.",
                 extra=[Create(jc), Create(jd), FadeIn(lc), FadeIn(ld)], hold=1.0)

        lf = ValueTracker(6.3)
        mk = always_redraw(lambda: DashedLine(ax.c2p(lf.get_value(), -3), ax.c2p(lf.get_value(), 3), color=S.MUTED,
                                             stroke_width=2, dash_length=0.08))
        rd = VGroup(S.M(r"\tan\delta = \frac{\sigma}{\omega\varepsilon} =", size=36),
                    DecimalNumber(1.0, num_decimal_places=2, font_size=38, color=S.INK))
        rd.arrange(RIGHT, buff=0.15)
        rd[0].move_to([2.2, 3.35, 0], aligned_edge=LEFT)

        def upd(m):
            v = sig / (TAU * 10 ** lf.get_value() * er * EPS0)
            m.set_value(v)
            m.next_to(rd[0], RIGHT, buff=0.15)

        rd[1].add_updater(upd)
        upd(rd[1])
        self.add(mk)
        self.say(r"The loss tangent compares them: at low frequency seawater behaves as a conductor.",
                 extra=[FadeIn(mk), FadeIn(rd)], hold=0.5)
        self.play(lf.animate.set_value(np.log10(fc)), run_time=4, rate_func=smooth)
        cross = Dot(ax.c2p(np.log10(fc), np.log10(sig)), radius=0.09, color=S.INK).set_z_index(5)
        fl = S.bg(S.M(rf"f = \frac{{\sigma}}{{2\pi\varepsilon}} \approx {fc / 1e9:.1f}\ \text{{GHz}}", size=34))
        fl.next_to(cross, DR, buff=0.2)
        self.say(r"They are equal where $\omega\varepsilon = \sigma$.", extra=[FadeIn(cross), FadeIn(fl)])
        self.wait(1.5)
        self.say(r"Above that, displacement current dominates and seawater behaves as a lossy dielectric.")
        self.play(lf.animate.set_value(10.8), run_time=3, rate_func=smooth)
        rd[1].clear_updaters()
        cu = S.bg(S.T(rf"Copper: $\omega\varepsilon_0 = \sigma$ only at $f \approx 10^{{{int(np.floor(np.log10(fcu)))}}}$ Hz",
                      30)).next_to(mat, DOWN, aligned_edge=LEFT, buff=0.2)
        self.say(r"For metals the crossover is far beyond any EMC frequency: they are always good conductors.",
                 extra=[FadeIn(cu)], hold=3.0)
        self.end()


# ================================================================== 19
class MaxwellCouplingMap(Base):
    """Which term of Maxwell's equations describes each coupling path from Lecture 1."""

    def construct(self):
        eqs = VGroup(
            S.M(r"\oint_C \vec{E}\cdot d\vec{l}", "=", r"-\frac{d}{dt}\iint_S \vec{B}\cdot d\vec{A}", size=36),
            S.M(r"\oint_C \vec{H}\cdot d\vec{l}", "=", "I", "+", r"\frac{d}{dt}\iint_S \vec{D}\cdot d\vec{A}", size=36),
            S.M(r"\oint_S \vec{D}\cdot d\vec{A}", "=", "Q", size=36),
            S.M(r"\oint_S \vec{B}\cdot d\vec{A}", "=", "0", size=36),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.6).to_edge(LEFT, buff=0.6).shift(UP * 0.3)
        names = VGroup(*[S.T(n, 26, color=S.MUTED) for n in ("Faraday", r"Amp\`ere--Maxwell", "Gauss", r"Gauss ($\vec{B}$)")])
        for n, e in zip(names, eqs):
            n.next_to(e, UP, buff=0.06, aligned_edge=LEFT)
        paths = VGroup(*[S.T(p, 30) for p in ("Common-impedance coupling", "Electric field coupling",
                                               "Magnetic field coupling", "Radiated coupling")])
        paths.arrange(DOWN, aligned_edge=LEFT, buff=0.75).to_edge(RIGHT, buff=0.6).shift(UP * 0.4)

        self.play(LaggedStart(*[FadeIn(VGroup(n, e)) for n, e in zip(names, eqs)], lag_ratio=0.25), run_time=2.5)
        self.play(LaggedStart(*[FadeIn(p) for p in paths], lag_ratio=0.25), run_time=2.0)

        def link(term, path):
            box = SurroundingRectangle(term, color=S.TOTAL, stroke_width=3, buff=0.08)
            row = next(e for e in eqs if any(term is m for m in e))
            a = CurvedArrow(row.get_right() + RIGHT * 0.25, path.get_left() + LEFT * 0.1, angle=-0.25, color=S.TOTAL,
                            stroke_width=3, tip_length=0.18)
            return VGroup(box, a)

        steps = [
            ([eqs[1][2]], 0, r"Common impedance: conduction current $I$ through a shared conductor and its impedance."),
            ([eqs[1][4], eqs[2][0]], 1, r"Electric field coupling: charge sets up $\vec{D}$; its change drives current through $C_m$."),
            ([eqs[0][2]], 2, r"Magnetic field coupling: changing flux $\Phi_B$ through the second loop induces an emf ($M$)."),
            ([eqs[0][2], eqs[1][4]], 3, r"Radiated coupling: each changing field regenerates the other, so the wave travels."),
        ]
        shown = None
        for terms, k, text in steps:
            g = VGroup(*[link(t, paths[k]) for t in terms])
            anims = [Create(g), paths[k].animate.set_color(S.TOTAL)]
            if shown is not None:
                anims += [FadeOut(shown[0]), shown[1].animate.set_color(S.INK)]
            self.say(text, extra=anims, hold=3.2)
            shown = (g, paths[k])
        self.end()
