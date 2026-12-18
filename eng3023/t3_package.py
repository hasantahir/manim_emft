"""ENG3023 Tutorial 3 (case study): EMC inside a quantum processor package, ~30 s each.

Based on Molavi et al., "Extracting Electromagnetic Bare Mode Couplings in Large
Superconducting Quantum Processors", arXiv:2609.22442. Core concept: a qubit's two
pads pick up the *difference* of the enclosure mode's field, so the coupling follows
the slope of the mode, not the mode itself.

    uv run manim -qh --format=mp4 eng3023/t3_package.py BoxMode
    uv run manim -qh --format=mp4 eng3023/t3_package.py DifferentialPickup
    uv run manim -qh --format=mp4 eng3023/t3_package.py CouplingMap
    uv run manim -qh --format=mp4 eng3023/t3_package.py AvoidedCrossing

Box 30 mm x 30 mm x 3 mm, silicon chip 0.5 mm (eps_r = 11.9). TM110 mode:
Ez = sin(pi x/a) sin(pi y/b); H from Faraday's law, a quarter period later.
Coupling profile g = A cos(pi x/a) sin(pi y/b), A/2pi = 15.6 MHz (paper, Eq. 14).
Avoided crossing: minimum splitting 2|g|/2pi = 12.6 MHz (paper, qubit (1,1)).
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from manim import *  # noqa: E402,F403

import style as S  # noqa: E402
from common import Base, arrow_head, cross_symbol, dot_symbol, heat_image  # noqa: E402

S.setup()


def box_outline(cx, cy, side, sw=6):
    sq = Square(side_length=side, color=S.METAL, stroke_width=sw).move_to([cx, cy, 0])
    return sq


def mode_grid(n=120):
    u = (np.arange(n) + 0.5) / n
    X, Y = np.meshgrid(u, u)  # X[iy, ix], iy = 0 at the bottom
    return X, Y


# ================================================================== T3-1
class BoxMode(Base):
    """The shield is a cavity: TM110 standing wave, frequency from the box size, pulled down by the chip."""

    def construct(self):
        side, cx, cy = 5.4, -3.2, 0.35
        x0, x1, y0, y1 = cx - side / 2, cx + side / 2, cy - side / 2, cy + side / 2
        X, Y = mode_grid()
        EZ = np.sin(np.pi * X) * np.sin(np.pi * Y)

        box = box_outline(cx, cy, side)
        dim_a = S.M(r"a = 30\ \text{mm}", size=30, color=S.MUTED).next_to(box, UP, buff=0.18)
        dim_b = S.M(r"b = 30\ \text{mm}", size=30, color=S.MUTED).rotate(PI / 2).next_to(box, LEFT, buff=0.18)
        self.play(Create(box), FadeIn(dim_a), FadeIn(dim_b), run_time=1.5)
        self.say(r"Seen from above: the metal box around a quantum chip, 3 mm tall.", hold=1.0)

        ph = ValueTracker(0.0)

        def emap():
            c = np.cos(ph.get_value())
            return heat_image(EZ * abs(c), x0, x1, y0, y1, c_high=S.E_COLOR, vmin=0, vmax=1, opacity=0.85)

        img = always_redraw(emap)
        sym_out = dot_symbol([cx, cy, 0], S.INK, r=0.2, sw=3)
        sym_in = cross_symbol([cx, cy, 0], S.INK, r=0.2, sw=3)
        sym_out[1].set_fill(opacity=1)

        def show(m, on):
            o = 1.0 if on else 0.0
            for part in m:
                part.set_stroke(opacity=o)
            if m is sym_out:
                m[1].set_fill(opacity=o)

        sym_out.add_updater(lambda m: show(m, np.cos(ph.get_value()) >= 0))
        sym_in.add_updater(lambda m: show(m, np.cos(ph.get_value()) < 0))
        ez_lab = S.bg(S.M(r"E_z = E_0 \sin\frac{\pi x}{a}\,\sin\frac{\pi y}{b}\,\cos\omega t", size=34, color=S.E_COLOR))
        ez_lab.move_to([3.3, 2.5, 0])
        self.add(img, box, sym_out, sym_in)
        self.say(r"Its lowest resonance: a standing wave of vertical $\vec{E}$, zero at every wall.",
                 extra=[FadeIn(ez_lab)])
        self.play(ph.animate.set_value(2 * PI), run_time=4, rate_func=linear)

        # magnetic field, a quarter period later
        kx = ky = np.pi / side

        def hfield():
            s = -np.sin(ph.get_value())
            g = VGroup()
            for i in range(6):
                for j in range(6):
                    u, v = (i + 0.5) / 6, (j + 0.5) / 6
                    hx = ky * np.sin(np.pi * u) * np.cos(np.pi * v)
                    hy = -kx * np.cos(np.pi * u) * np.sin(np.pi * v)
                    vec = s * np.array([hx, hy, 0]) / ky * 0.55
                    p = np.array([x0 + u * side, y0 + v * side, 0])
                    L = np.linalg.norm(vec)
                    op = 1.0 if L > 0.06 else 0.0
                    vec = vec if L > 0.06 else np.array([0.06, 0, 0])
                    g.add(Line(p - vec / 2, p + vec / 2, color=S.H_COLOR, stroke_width=4, stroke_opacity=op))
                    g.add(arrow_head(p + vec / 2, vec, S.H_COLOR, size=0.16, opacity=op))
            return g

        hf = always_redraw(hfield)
        h_lab = S.bg(S.M(r"\vec{H} \text{ circulates, } 90^\circ \text{ later}", size=32, color=S.H_COLOR))
        h_lab.next_to(ez_lab, DOWN, buff=0.35)
        self.add(hf)
        self.say(r"$\vec{H}$ circles the centre, a quarter period behind $\vec{E}$: energy swaps between them.",
                 extra=[FadeIn(h_lab)])
        self.play(ph.animate.set_value(4 * PI), run_time=5, rate_func=linear)

        f1 = S.M(r"f_{110} = \frac{c}{2}\sqrt{\frac{1}{a^2}+\frac{1}{b^2}}", size=38)
        f2 = S.M(r"= 7.07\ \text{GHz (empty)}", size=36)
        f3 = S.M(r"\varepsilon_{\text{eff}} \approx 1.18 \;\Rightarrow\; f \approx 6.5\ \text{GHz}", size=36,
                 color=S.TOTAL)
        fq = VGroup(f1, f2, f3).arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to([3.4, -0.7, 0])
        self.say(r"Its frequency is set by the box size alone.",
                 extra=[FadeIn(f1), FadeIn(f2), ph.animate(rate_func=linear).set_value(5 * PI)], hold=0.0)
        self.play(ph.animate.set_value(6 * PI), run_time=2.5, rate_func=linear)
        self.say(r"The silicon chip loads it to about 6.5 GHz: right inside the qubits' band.",
                 extra=[FadeIn(f3), ph.animate(rate_func=linear).set_value(7 * PI)])
        self.play(ph.animate.set_value(9 * PI), run_time=4, rate_func=linear)
        img.clear_updaters()
        hf.clear_updaters()
        sym_in.clear_updaters()
        sym_out.clear_updaters()
        self.end(1.0)


# ================================================================== T3-2
class DifferentialPickup(Base):
    """Core concept: two pads see the difference of the mode field, so coupling follows its slope."""

    def construct(self):
        XL, XR = -4.6, 4.6  # box walls (x = 0 .. a)
        W = XR - XL
        FLOOR, LID = 0.2, 1.6
        CHIP = FLOOR + 0.22
        s = 1.0  # pad separation (exaggerated)
        k = np.pi / W

        def xc(X):  # screen x -> fraction of a
            return (X - XL) / W

        ez = lambda X: np.sin(np.pi * xc(X))  # noqa: E731
        dv_scale = 1.0 / (2 * np.sin(np.pi * s / (2 * W)))

        # ---- cross-section of the box
        walls = VGroup(
            Line([XL, FLOOR, 0], [XR, FLOOR, 0], color=S.METAL, stroke_width=8),
            Line([XL, LID, 0], [XR, LID, 0], color=S.METAL, stroke_width=8),
            Line([XL, FLOOR, 0], [XL, LID, 0], color=S.METAL, stroke_width=8),
            Line([XR, FLOOR, 0], [XR, LID, 0], color=S.METAL, stroke_width=8),
        )
        chip = Rectangle(width=W, height=CHIP - FLOOR, stroke_width=0, fill_color=S.DIELECTRIC,
                         fill_opacity=1).move_to([0, (FLOOR + CHIP) / 2, 0])
        chip_lab = S.T(r"silicon chip", 22, S.MUTED).next_to(chip, DOWN, buff=0.1).align_to(chip, LEFT).shift(RIGHT * 0.1)
        side_lab = S.T(r"side view, cut through the middle", 24, S.MUTED).move_to([0, LID + 0.32, 0])

        ph = ValueTracker(0.0)
        xs_lines = np.linspace(XL + 0.4, XR - 0.4, 23)

        def efield():
            c = np.cos(ph.get_value())
            g = VGroup()
            for X in xs_lines:
                a = ez(X) * c
                op = min(1.0, abs(a)) * 0.95
                y_a, y_b = (CHIP + 0.04, LID - 0.06) if a >= 0 else (LID - 0.06, CHIP + 0.04)
                g.add(Line([X, y_a, 0], [X, y_b, 0], color=S.E_COLOR, stroke_width=1 + 4 * abs(a), stroke_opacity=op))
                g.add(arrow_head([X, y_b - 0.06 * np.sign(y_b - y_a), 0], [0, y_b - y_a, 0], S.E_COLOR, size=0.14,
                                 opacity=op))
            return g

        ef = always_redraw(efield)
        self.play(FadeIn(chip), Create(walls), FadeIn(side_lab), FadeIn(chip_lab), run_time=1.5)
        self.add(ef)
        self.say(r"Side view of the box mode: vertical $\vec{E}$, strongest at the centre, zero at the walls.")
        self.play(ph.animate.set_value(2 * PI), run_time=3, rate_func=linear)

        # ---- profile plot above
        PY0, PA = 2.35, 1.15
        axis_p = Line([XL, PY0, 0], [XR, PY0, 0], color=S.MUTED, stroke_width=2)
        curve = ParametricFunction(lambda t: [t, PY0 + PA * ez(t), 0], t_range=[XL, XR], color=S.E_COLOR,
                                   stroke_width=5)
        plab = S.M(r"E_z(x)", size=32, color=S.E_COLOR).move_to([XL - 0.85, PY0 + 0.6, 0])
        self.play(Create(axis_p), Create(curve), FadeIn(plab), run_time=1.5)

        # ---- qubit (two pads + junction)
        xq = ValueTracker(XL + 1.2)

        def qubit():
            X = xq.get_value()
            g = VGroup()
            for sgn in (-1, 1):
                g.add(Rectangle(width=0.62, height=0.09, stroke_width=0, fill_color=S.COPPER, fill_opacity=1)
                      .move_to([X + sgn * s / 2, CHIP + 0.045, 0]))
            g.add(Line([X - s / 2 + 0.31, CHIP + 0.045, 0], [X + s / 2 - 0.31, CHIP + 0.045, 0], color=S.INK,
                       stroke_width=3))
            g.add(S.M(r"\times", size=26).move_to([X, CHIP + 0.05, 0]))
            return g

        def probes():
            X = xq.get_value()
            g = VGroup()
            for sgn in (-1, 1):
                xp = X + sgn * s / 2
                g.add(DashedLine([xp, CHIP + 0.1, 0], [xp, PY0 + PA * ez(xp), 0], color=S.FAINT, stroke_width=2,
                                 dash_length=0.08))
                g.add(Dot([xp, PY0 + PA * ez(xp), 0], radius=0.07, color=S.INK))
            ya, yb = PY0 + PA * ez(X - s / 2), PY0 + PA * ez(X + s / 2)
            xr = X + s / 2 + 0.2
            g.add(Line([xr - 0.08, ya, 0], [xr + 0.08, ya, 0], color=S.REFLECTED, stroke_width=4))
            g.add(Line([xr - 0.08, yb, 0], [xr + 0.08, yb, 0], color=S.REFLECTED, stroke_width=4))
            g.add(Line([xr, ya, 0], [xr, yb, 0], color=S.REFLECTED, stroke_width=5))
            return g

        qb = always_redraw(qubit)
        pr = always_redraw(probes)
        q_lab = S.T(r"qubit: two pads and a junction", 24, S.INK)
        q_lab.add_updater(lambda m: m.move_to([np.clip(xq.get_value(), XL + 2, XR - 2), FLOOR - 0.65, 0]))
        self.play(FadeIn(qb), FadeIn(q_lab), run_time=1.2)
        self.add(pr)
        self.say(r"Each pad takes on a potential set by the field above it.")
        self.wait(1.5)
        dv_lab = S.bg(S.M(r"\Delta V \approx s\,\frac{\partial E_z}{\partial x}", size=38, color=S.REFLECTED))
        dv_lab.scale(0.8).move_to([5.95, 1.0, 0])
        self.say(r"The junction feels only the difference between its pads.", extra=[FadeIn(dv_lab)], hold=1.5)

        # ---- coupling trace below
        GY0, GA = -1.75, 0.95
        axis_g = Line([XL, GY0, 0], [XR, GY0, 0], color=S.MUTED, stroke_width=2)
        glab = S.M(r"g \propto \Delta V", size=32, color=S.REFLECTED).move_to([XL - 0.95, GY0 + 0.55, 0])
        ticks = VGroup(*[
            S.M(t, size=26, color=S.MUTED).move_to([X, GY0 - 0.3, 0])
            for t, X in ((r"0", XL), (r"a/2", 0.0), (r"a", XR))
        ])
        g_of = lambda X: (ez(X + s / 2) - ez(X - s / 2)) * dv_scale  # noqa: E731
        trace = always_redraw(lambda: ParametricFunction(
            lambda t: [t, GY0 + GA * g_of(t), 0], t_range=[XL + 0.6, max(xq.get_value(), XL + 0.62)],
            color=S.REFLECTED, stroke_width=5))
        q_lab.clear_updaters()
        self.play(FadeOut(q_lab), FadeIn(axis_g), FadeIn(glab), FadeIn(ticks), run_time=1.2)
        self.add(trace)
        self.say(r"Slide the qubit across the box and record the difference.")
        self.play(xq.animate.set_value(0.0), run_time=5, rate_func=smooth)
        self.say(r"At the centre the field is flat: both pads agree, so the coupling is zero.", hold=1.0)
        self.play(xq.animate.set_value(XR - 1.2), run_time=4, rate_func=smooth)
        res = S.bg(S.M(r"g \propto \cos\frac{\pi x}{a}", size=40, color=S.REFLECTED)).move_to([3.4, GY0 + 0.9, 0])
        self.say(r"Coupling follows the slope of the mode: strongest near the walls, zero at the centre.",
                 extra=[FadeIn(res)], hold=2.0)
        for m in (ef, qb, pr, trace):
            m.clear_updaters()
        self.end(1.0)


# ================================================================== T3-3
class CouplingMap(Base):
    """10 x 10 qubit array: the field map and the coupling map (its x-derivative); rotating the qubits."""

    def construct(self):
        side = 4.6
        LC, RC, cy = (-3.5, 0.3), (3.5, 0.3), 0.3
        X, Y = mode_grid()
        EZ = np.sin(np.pi * X) * np.sin(np.pi * Y)
        GX = np.abs(np.cos(np.pi * X) * np.sin(np.pi * Y))
        GY = np.abs(np.sin(np.pi * X) * np.cos(np.pi * Y))

        def place(c, Z, col, op=0.85):
            return heat_image(Z, c[0] - side / 2, c[0] + side / 2, c[1] - side / 2, c[1] + side / 2, c_high=col,
                              vmin=0, vmax=1, opacity=op)

        left = place(LC, EZ, S.E_COLOR)
        lbox = box_outline(*LC, side)
        ltitle = S.M(r"E_z:\ \text{the mode}", size=32, color=S.E_COLOR).next_to(lbox, UP, buff=0.2)
        left.set_z_index(-1)
        self.play(FadeIn(left), Create(lbox), FadeIn(ltitle), run_time=1.5)
        self.say(r"The box mode seen from above, with a 10 by 10 array of qubits at 3 mm pitch.")

        ang = ValueTracker(0.0)
        pts = [((i + 0.5) / 10, (j + 0.5) / 10) for i in range(10) for j in range(10)]

        def qubits(c, weight=None):
            th = ang.get_value()
            d = 0.07 * np.array([np.cos(th), np.sin(th), 0])
            g = VGroup()
            for (u, v) in pts:
                p = np.array([c[0] - side / 2 + u * side, c[1] - side / 2 + v * side, 0])
                if weight is None:
                    col, op = S.INK, 0.7
                else:
                    w = weight(u, v, th)
                    col, op = S.INK, 0.15 + 0.85 * w
                for sg in (-1, 1):
                    g.add(Square(side_length=0.075, stroke_width=0, fill_color=col, fill_opacity=op)
                          .move_to(p + sg * d))
            return g

        lq = always_redraw(lambda: qubits(LC))
        self.play(FadeIn(lq), run_time=1.5)
        self.wait(1.5)

        def wfun(u, v, th):
            # pads along direction th: the qubit feels the slope of Ez along th
            sx, sy = np.cos(th), np.sin(th)
            return abs(sx * np.cos(np.pi * u) * np.sin(np.pi * v) + sy * np.sin(np.pi * u) * np.cos(np.pi * v))

        rbox = box_outline(*RC, side)
        right = place(RC, GX, S.REFLECTED, op=0.7).set_z_index(-1)
        rtitle = S.M(r"|g| \propto \left|\frac{\partial E_z}{\partial x}\right|", size=32, color=S.REFLECTED)
        rtitle.next_to(rbox, UP, buff=0.12)
        arr = Arrow([LC[0] + side / 2 + 0.15, cy, 0], [RC[0] - side / 2 - 0.15, cy, 0], buff=0, color=S.INK,
                    stroke_width=5, max_tip_length_to_length_ratio=0.3)
        arr_lab = S.M(r"\partial/\partial x", size=28).next_to(arr, UP, buff=0.1)
        rq = always_redraw(lambda: qubits(RC, wfun))
        self.say(r"Each qubit's pads lie along $x$, so it feels the slope of the mode along $x$.",
                 extra=[Create(rbox), FadeIn(rtitle), GrowArrow(arr), FadeIn(arr_lab)])
        self.play(FadeIn(right), FadeIn(rq), run_time=2.0)
        self.wait(1.5)

        cbar = heat_image(np.tile(np.linspace(0, 1, 200), (8, 1)), RC[0] - 1.6, RC[0] + 1.6, -2.4, -2.22,
                          c_high=S.REFLECTED, vmin=0, vmax=1, opacity=0.7)
        cb0 = S.M(r"0", size=26, color=S.MUTED).next_to(cbar, LEFT, buff=0.12)
        cb1 = S.M(r"15.6\ \text{MHz}", size=26, color=S.MUTED).next_to(cbar, RIGHT, buff=0.12)
        cbl = S.M(r"|g|/2\pi", size=26, color=S.MUTED).next_to(cb0, LEFT, buff=0.2)
        self.say(r"A pale band down the middle feels nothing; qubits by the left and right walls feel most.",
                 extra=[FadeIn(cbar), FadeIn(cb0), FadeIn(cb1), FadeIn(cbl)], hold=2.0)

        right_y = place(RC, GY, S.REFLECTED, op=0.7).set_z_index(-1)
        rtitle_y = S.M(r"|g| \propto \left|\frac{\partial E_z}{\partial y}\right|", size=32, color=S.REFLECTED)
        rtitle_y.move_to(rtitle)
        self.say(r"Turn every qubit by $90^\circ$ and the map turns with it: orientation is a design choice.")
        self.play(ang.animate.set_value(PI / 2), FadeOut(right), FadeIn(right_y), Transform(rtitle, rtitle_y),
                  Transform(arr_lab, S.M(r"\partial/\partial y", size=28).move_to(arr_lab)), run_time=3.0)
        self.wait(3.0)
        lq.clear_updaters()
        rq.clear_updaters()
        self.end(1.0)


# ================================================================== T3-4
class AvoidedCrossing(Base):
    """Two coupled resonators repel: the minimum gap between the branches is 2g."""

    def construct(self):
        fm = 6.480  # GHz, box mode
        g = 0.0063  # GHz, |g|/2pi for qubit (1,1)
        lo, hi = fm - 0.05, fm + 0.05

        OX, OY, AW, AH = -5.2, -2.0, 8.6, 4.6
        sx = lambda f: OX + (f - lo) / (hi - lo) * AW  # noqa: E731
        sy = lambda f: OY + (f - lo) / (hi - lo) * AH  # noqa: E731

        axes = VGroup(
            Arrow([OX, OY, 0], [OX + AW + 0.3, OY, 0], buff=0, color=S.MUTED, stroke_width=3,
                  max_tip_length_to_length_ratio=0.04),
            Arrow([OX, OY, 0], [OX, OY + AH + 0.3, 0], buff=0, color=S.MUTED, stroke_width=3,
                  max_tip_length_to_length_ratio=0.05),
        )
        xl = S.T(r"qubit tuning, $f_q$ (GHz)", 26, S.MUTED).next_to(axes[0], DOWN, buff=0.45)
        yl = S.T(r"resonance (GHz)", 26, S.MUTED).rotate(PI / 2).next_to(axes[1], LEFT, buff=0.55)
        ticks = VGroup()
        for f in (6.44, 6.48, 6.52):
            ticks.add(S.M(f"{f:.2f}", size=22, color=S.MUTED).move_to([sx(f), OY - 0.25, 0]))
            ticks.add(S.M(f"{f:.2f}", size=22, color=S.MUTED).move_to([OX - 0.45, sy(f), 0]))
        self.play(FadeIn(axes), FadeIn(xl), FadeIn(yl), FadeIn(ticks), run_time=1.5)

        box_line = DashedLine([sx(lo), sy(fm), 0], [sx(hi), sy(fm), 0], color=S.MUTED, stroke_width=3)
        q_line = DashedLine([sx(lo), sy(lo), 0], [sx(hi), sy(hi), 0], color=S.MUTED, stroke_width=3)
        bl = S.T(r"box mode", 24, S.MUTED).move_to([sx(hi) + 0.75, sy(fm), 0])
        ql = S.T(r"qubit", 24, S.MUTED).move_to([sx(hi) + 0.55, sy(hi) - 0.1, 0])
        self.say(r"Without coupling: a fixed box mode and a qubit we can tune. The lines would simply cross.",
                 extra=[Create(box_line), Create(q_line), FadeIn(bl), FadeIn(ql)], hold=1.0)

        def branch(sign, f0, f1):
            def p(t):
                d = (t - fm) / 2
                return [sx(t), sy((t + fm) / 2 + sign * np.sqrt(d * d + g * g)), 0]
            return ParametricFunction(p, t_range=[f0, f1], color=S.TOTAL, stroke_width=6)

        fq = ValueTracker(lo)
        up = always_redraw(lambda: branch(+1, lo, max(fq.get_value(), lo + 1e-4)))
        dn = always_redraw(lambda: branch(-1, lo, max(fq.get_value(), lo + 1e-4)))
        self.add(up, dn)
        self.say(r"With coupling $g$, tune the qubit through the box mode and track both resonances.")
        self.play(fq.animate.set_value(hi), run_time=6, rate_func=linear)
        up.clear_updaters()
        dn.clear_updaters()

        self.say(r"Coupled resonators never cross: they repel and swap identities.", hold=1.5)
        gap = VGroup(
            Line([sx(fm), sy(fm - g), 0], [sx(fm), sy(fm + g), 0], color=S.REFLECTED, stroke_width=6),
            Line([sx(fm) - 0.12, sy(fm - g), 0], [sx(fm) + 0.12, sy(fm - g), 0], color=S.REFLECTED, stroke_width=5),
            Line([sx(fm) - 0.12, sy(fm + g), 0], [sx(fm) + 0.12, sy(fm + g), 0], color=S.REFLECTED, stroke_width=5),
        )
        eq = VGroup(
            S.M(r"\Delta f_{\min} = 2|g| = 12.6\ \text{MHz}", size=36, color=S.REFLECTED),
            S.M(r"\Rightarrow\ |g|/2\pi = 6.3\ \text{MHz}", size=36, color=S.REFLECTED),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        eq = S.bg(eq).move_to([-2.0, 2.3, 0])
        gl = S.bg(S.M(r"2g", size=34, color=S.REFLECTED)).next_to(gap, LEFT, buff=0.15)
        self.say(r"The smallest gap between the branches is $2g$: a direct measurement of the coupling.",
                 extra=[Create(gap), FadeIn(gl), FadeIn(eq)], hold=3.0)
        self.end(1.0)
