"""LaTeX overlays for videos whose 3D layer is rendered in Blender (see blender/).

Each overlay is rendered with a transparent background at the Blender layer's frame rate and keyed to the
same timeline module, then composited on top of the Blender frames:

    uv run manim -qh --transparent --frame_rate 30 eng3023/l6_overlays.py RadiationPatternOverlay
    eng3023/blender/build.sh  (see the README)
"""

import os
import sys

import numpy as np
from manim import (DOWN, LEFT, ORIGIN, PI, RIGHT, TAU, UP, Arrow, Create, DashedLine, FadeIn, FadeOut, Line, VGroup,
                   always_redraw)

import style as S
from common import live_number
from l6_antennas import polar_curve, polar_grid
from overlay import GRID, LABEL, Timed

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "blender"))
import timeline_rp as TL  # noqa: E402
import tl_radiated_power as TL56  # noqa: E402
import tl_dipoles as TD  # noqa: E402
import tl_common_mode as TC  # noqa: E402

LAB = os.environ.get("LABELS", "/tmp/bl")


# ================================================================== 55 (overlay)
class RadiationPatternOverlay(Timed):
    """Captions, z label and the dB polar plot for the Blender version of video 55."""

    def construct(self):
        self.load_labels(f"{LAB}/radiation_pattern_labels.json")
        self.add(self.label("z", "z"))

        self.say(r"A short dipole along $z$: in its E-plane the pattern is $\sin^2\theta$, zero along the axis.")
        self.until(4.5)
        self.say(r"In the H-plane, around the axis, it is the same in every direction: a circle.")
        self.until(9.3)
        self.say(r"Sweep the E-plane cut round the axis and it fills a doughnut, $U \propto \sin^2\theta$.")
        self.until(18.6)

        PC, PR = np.array([4.2, 0.4, 0]), 2.2
        rings = polar_grid(PC, PR, rings=(1 / 3, 2 / 3, 1.0), spokes=12, color=GRID).set_stroke(width=2)
        rl = VGroup(S.M(r"0\,\mathrm{dB}", size=24, color=LABEL).next_to(PC + UP * PR, UP, buff=0.08),
                    *[S.M(t, size=24, color=LABEL).next_to(PC + RIGHT * PR * r + DOWN * 0.17, RIGHT, buff=0.05)
                      for r, t in ((2 / 3, r"-10"), (1 / 3, r"-20"))])

        def db(t):
            v = max(np.sin(t) ** 2, 1e-3)
            return max(0.0, 1 + 10 * np.log10(v) / 30)

        dbc = polar_curve(PC, PR, db, S.POYNTING, 6)
        hp = VGroup(*[DashedLine(PC, PC + PR * 1.05 * np.array([np.sin(a), np.cos(a), 0]), color=S.REFLECTED,
                                 stroke_width=4) for a in (45 * np.pi / 180, 135 * np.pi / 180)])
        hpl = S.M(r"-3\,\mathrm{dB}:\ 90^\circ", size=30, color=S.REFLECTED).next_to(rings, DOWN, buff=0.15)
        self.say(r"On a decibel polar plot the nulls deepen and the half-power beamwidth reads $90^\circ$.",
                 extra=[FadeIn(rings), FadeIn(rl), Create(dbc)])
        self.play(Create(hp), FadeIn(hpl), run_time=1.2)
        self.until(TL.FADE_OUT[0] - 2.0)
        self.end()


# ================================================================== 56 (overlay)
class RadiatedPowerOverlay(Timed):
    """Running strip sum, 8 pi / 3, P and R_rad for the Blender version of video 56."""

    def construct(self):
        nb = TL56.NB
        edges = np.linspace(0, PI, nb + 1)
        mids = (edges[:-1] + edges[1:]) / 2
        partial = np.cumsum(TAU * np.sin(mids) ** 3 * (edges[1] - edges[0]))
        a, b = TL56.BANDS
        slot = (b - a) / nb

        def done():
            return int(np.clip(np.floor((self.now() - a) / slot + 0.5), 0, nb))

        lab = S.M(r"\oint \sin^2\theta\, d\Omega \approx", size=36).move_to([1.2, 2.5, 0], aligned_edge=LEFT)
        num = live_number(self, lab, lambda: partial[done() - 1] if done() >= 1 else 0.0, places=3, size=36)
        self.say(r"Surround the dipole with a sphere and cut it into strips of constant $\theta$.")
        self.until(TL56.CAPS[1])
        self.say(r"Each strip receives $S \propto \sin^2\theta$ over its area $2\pi r^2\sin\theta\,d\theta$.",
                 extra=[FadeIn(lab), FadeIn(num)])
        self.until(TL56.CAPS[2])
        exact = S.M(r"= \frac{8\pi}{3} = " + f"{8 * PI / 3:.3f}", size=36).next_to(lab, DOWN, aligned_edge=LEFT,
                                                                                    buff=0.3)
        rows = VGroup(S.M(r"P = 40\pi^2 I_0^2 \left(\frac{d\ell}{\lambda}\right)^2", size=36),
                      S.M(r"R_{rad} = \frac{2P}{I_0^2} = 80\pi^2 \left(\frac{d\ell}{\lambda}\right)^2", size=36),
                      S.M(r"d\ell = \lambda/50:\ R_{rad} = " + f"{80 * PI ** 2 / 2500:.2f}" + r"\,\Omega", size=36,
                          color=S.POYNTING)).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        rows.next_to(exact, DOWN, aligned_edge=LEFT, buff=0.45)
        self.say(r"The strips sum to $8\pi/3$: that, times the peak intensity, is the total radiated power.",
                 extra=[FadeIn(exact), FadeIn(rows[0])])
        self.until(TL56.CAPS[3])
        self.say(r"Equating it to $\tfrac12 I_0^2 R_{rad}$ defines the radiation resistance.", extra=[FadeIn(rows[1])])
        self.until(TL56.CAPS[4])
        self.say(r"A short element is a poor radiator: well under an ohm for $d\ell = \lambda/50$.",
                 extra=[FadeIn(rows[2])])
        self.until(TL56.FADE_OUT[0] - 2.0)
        num[0].clear_updaters() if isinstance(num, VGroup) else num.clear_updaters()
        self.end()


# ================================================================== 57 (overlay)
class HalfWaveDipoleOverlay(Timed):
    def construct(self):
        self.load_labels(f"{LAB}/halfwave_dipole_labels.json")
        c = TD.HW_CAPS
        il = self.label(r"I(z) = I_0 \cos kz", "I", color=S.INK, size=32)
        ll = self.label(r"\lambda/2", "lam", color=LABEL, size=30)
        self.play(FadeIn(il), FadeIn(ll), run_time=TD.HW_INTRO[1])
        self.say(r"A half-wave dipole carries a standing wave of current, largest at the feed and zero at the ends.")
        self.until(c[1])
        leg = VGroup(VGroup(DashedLine(ORIGIN, RIGHT * 0.6, color="#616161", stroke_width=4), S.T("short dipole", 26))
                     .arrange(RIGHT, buff=0.15),
                     VGroup(Line(ORIGIN, RIGHT * 0.6, color=S.POYNTING, stroke_width=6), S.T(r"$\lambda/2$ dipole", 26))
                     .arrange(RIGHT, buff=0.15)).arrange(DOWN, aligned_edge=LEFT, buff=0.15).move_to([5.4, 3.2, 0])
        self.say(r"Treat it as many short elements, each with its own current and path phase.", extra=[FadeIn(leg[0])])
        self.until(c[2])
        nlab = S.M(r"\text{elements } N =", size=32).move_to([1.0, -2.7, 0], aligned_edge=LEFT)
        nnum = live_number(self, nlab, lambda: TD.hw_n(self.now()), places=0, size=32)
        self.say(r"Adding their fields gives a power pattern sharper than one short element.",
                 extra=[FadeIn(leg[1]), FadeIn(nlab), FadeIn(nnum)])
        self.until(c[3])
        res = VGroup(S.M(r"\text{beamwidth: } 90^\circ \to 78^\circ", size=32, color=S.REFLECTED),
                     S.M(r"R_{rad} \approx 73\,\Omega", size=32)).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        res.move_to([-3.2, -2.5, 0], aligned_edge=LEFT)
        self.say(r"Its half-power beamwidth narrows to $78^\circ$ and its input resistance is about $73\,\Omega$.",
                 extra=[FadeIn(res)])
        self.until(TD.HW_FADE[0] - 2.0)
        nnum.clear_updaters()
        self.end()


# ================================================================== 59 (overlay)
class TwoElementArrayOverlay(Timed):
    def construct(self):
        self.load_labels(f"{LAB}/two_element_array_labels.json")
        c = TD.AR_CAPS
        kd = PI
        PH, SC = np.array([3.4, 0.9, 0]), 1.3

        def phasors():
            psi = kd * np.cos(TD.ar_phi(self.now())) + TD.ar_alpha(self.now())
            a = PH + RIGHT * SC
            b = a + SC * np.array([np.cos(psi), np.sin(psi), 0])
            g = VGroup(Arrow(PH, a, buff=0, color=S.E_COLOR, stroke_width=7, tip_length=0.2),
                       Arrow(a, b, buff=0, color=S.E_COLOR, stroke_width=7, tip_length=0.2))
            if np.linalg.norm(b - PH) > 0.1:
                g.add(Arrow(PH, b, buff=0, color=S.TOTAL, stroke_width=8, tip_length=0.22))
            return g

        dl = self.label(r"d = \lambda/2", "d", color=LABEL, size=30)
        self.say(r"Two equal sources half a wavelength apart, seen from a distant point in direction $\phi$.",
                 extra=[FadeIn(dl)])
        self.until(c[1])
        ph = always_redraw(phasors)
        phl = S.T("phasors at the far point", 26, color=LABEL).move_to(PH + RIGHT * 1.3 + UP * 1.9)
        psil = S.M(r"\psi = kd\cos\phi + \alpha", size=34).move_to([4.0, -1.5, 0])
        afl = S.M(r"AF = |1 + e^{j\psi}| = 2\left|\cos\tfrac{\psi}{2}\right|", size=32).next_to(psil, DOWN, buff=0.25)
        self.say(r"Each contributes a phasor; their phases differ by $\psi = kd\cos\phi + \alpha$.",
                 extra=[FadeIn(ph), FadeIn(phl), FadeIn(psil)])
        self.until(c[2])
        self.say(r"The length of the sum traces the array factor: broadside beams, nulls along the axis.",
                 extra=[FadeIn(afl), FadeOut(dl)])  # the 3D pattern grows over the spacing label
        self.until(c[3])
        al = S.M(r"\alpha =", size=34).move_to([2.6, 3.3, 0], aligned_edge=LEFT)
        an = live_number(self, al, lambda: np.degrees(TD.ar_alpha(self.now())), places=0, size=34, suffix=r"^\circ")
        self.say(r"Feed one element with a phase shift $\alpha$ and the beam swings round: beam steering.",
                 extra=[FadeIn(al), FadeIn(an)])
        self.until(TD.AR_FADE[0] - 2.0)
        an.clear_updaters() if not isinstance(an, VGroup) else an[0].clear_updaters()
        self.end()


# ================================================================== 60 (overlay)
class CommonModeOverlay(Timed):
    """Captions, formulas and Paul's worked example for the Blender version of video 60."""

    def construct(self):
        self.load_labels(f"{LAB}/common_mode_labels.json")
        L, s, f, d = 1.0, 1.27e-3, 30e6, 3.0
        Elim = 100e-6  # 40 dBuV/m
        ID = Elim / (1.316e-14 * f ** 2 * L * s / d)
        IC = Elim / (1.257e-6 * f * L / d)
        c = TC.CAPS
        i1 = self.label(r"I_1", "i1", size=32)
        i2 = self.label(r"I_2", "i2", size=32)
        sl = self.label(r"s", "s", size=30)
        note = self.label(r"\text{far field, equal currents, } s \text{ enlarged}", "pat", size=24)
        self.say(r"A cable pair carries the signal as differential-mode current: $I_2 = -I_1$.",
                 extra=[FadeIn(i1), FadeIn(i2), FadeIn(sl)])
        self.until(c[1])
        X0 = 1.9
        eqD = S.M(r"|E_D| = 1.32\times10^{-14}\,\frac{|I_D|\, f^2 L s}{d}", size=32).move_to([X0, 2.7, 0],
                                                                                         aligned_edge=LEFT)
        eqC = S.M(r"|E_C| = 1.26\times10^{-6}\,\frac{|I_C|\, f L}{d}", size=32).move_to([X0, 0.5, 0],
                                                                                     aligned_edge=LEFT)
        rD = S.M(rf"I_D = {ID * 1e3:.0f}\ \mathrm{{mA}}", size=36, color=S.TOTAL).next_to(eqD, DOWN, aligned_edge=LEFT,
                                                                                       buff=0.3)
        rC = S.M(rf"I_C = {IC * 1e6:.0f}\ \mu\mathrm{{A}}", size=36, color=S.TOTAL).next_to(eqC, DOWN,
                                                                                         aligned_edge=LEFT, buff=0.3)
        ex = VGroup(S.T(r"$L = 1$ m, $s = 1.27$ mm, $f = 30$ MHz,", 26, color=LABEL),
                    S.T(r"$d = 3$ m, limit $40$ dB$\mu$V/m", 26, color=LABEL)).arrange(DOWN, aligned_edge=LEFT,
                                                                                    buff=0.15)
        ex.move_to([X0, -1.75, 0], aligned_edge=LEFT)
        self.say(r"Far away their fields almost cancel: a weak pattern that grows with $s$ and with $f^2$.",
                 extra=[FadeIn(note)])
        self.until(TC.EQ_D)
        self.play(FadeIn(eqD), run_time=1.2)
        self.until(c[2])
        self.say(r"A common-mode current flows the same way on both wires, $I_2 = +I_1$: the fields add.")
        self.until(TC.EQ_C)
        self.play(FadeIn(eqC), run_time=1.2)
        self.until(c[3])
        self.say(r"Current that just reaches a typical radiated-emission limit:", extra=[FadeIn(ex)])
        self.until(TC.R_D)
        self.play(FadeIn(rD), run_time=1.2)
        self.until(TC.R_C)
        self.play(FadeIn(rC), run_time=1.2)
        self.until(c[4])
        self.say(r"Microamps of common-mode current radiate as much as milliamps of signal current.")
        self.until(TC.FADE[0] - 2.0)
        self.end()
