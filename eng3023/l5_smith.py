"""ENG3023 Part 5 (Smith chart for matching networks), ~30 s each.

    uv run manim -qh --format=mp4 eng3023/l5_smith.py ReflectionOnLine
    uv run manim -qh --format=mp4 eng3023/l5_smith.py MobiusMap
    uv run manim -qh --format=mp4 eng3023/l5_smith.py ReadingTheChart
    uv run manim -qh --format=mp4 eng3023/l5_smith.py LineRotation
    uv run manim -qh --format=mp4 eng3023/l5_smith.py AdmittanceChart
    uv run manim -qh --format=mp4 eng3023/l5_smith.py ElementMoves
    uv run manim -qh --format=mp4 eng3023/l5_smith.py LNetworkMatch
    uv run manim -qh --format=mp4 eng3023/l5_smith.py SingleStubMatch
    uv run manim -qh --format=mp4 eng3023/l5_smith.py MatchBandwidth
    uv run manim -qh --format=mp4 eng3023/l5_smith.py TutorialMatch

Every point is computed from Gamma = (z - 1)/(z + 1); the chart grid is the
image of the lines Re z = r and Im z = x under that map. Matching values
(L-network, stub) are solved in closed form and converted to pF / nH at the
design frequency. Colours: chart grid grey, admittance grid green, Gamma and
moves amber (reflected quantity); no red or blue (reserved for E and H).
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from manim import *  # noqa: E402,F403

import style as S  # noqa: E402
from common import Base, live_number  # noqa: E402

S.setup()

Z0 = 50.0
GRID = "#9E9E9E"
YGRID = S.TOTAL


def gam(z):
    z = np.asarray(z, dtype=complex)
    return (z - 1) / (z + 1)


def zof(g):
    return (1 + g) / (1 - g)


def cfmt(z, places=2, j="j"):
    """LaTeX for a complex number a + jb."""
    a, b = float(np.real(z)), float(np.imag(z))
    sgn = "+" if b >= 0 else "-"
    return f"{a:.{places}f} {sgn} {j}{abs(b):.{places}f}"


class Smith:
    """Maps the Gamma plane to the screen and draws the chart."""

    def __init__(self, center=ORIGIN, R=3.0):
        self.c = np.array(center, dtype=float)
        self.R = R

    def p(self, g):
        g = complex(g)
        return self.c + self.R * np.array([g.real, g.imag, 0.0])

    def zp(self, z):
        return self.p(gam(z))

    def r_circle(self, r, color=GRID, sw=1.6, flip=False, opacity=1.0):
        cx = r / (1 + r)
        return Circle(radius=self.R / (1 + r), color=color, stroke_width=sw, stroke_opacity=opacity).move_to(
            self.p(-cx if flip else cx))

    def x_arc(self, x, color=GRID, sw=1.6, flip=False, opacity=1.0):
        ts = np.linspace(0, 0.997, 240)
        rr = ts / (1 - ts)
        s = -1 if flip else 1
        pts = [self.p(s * gam(r + 1j * x)) for r in rr] + [self.p(s * 1.0)]
        return VMobject(stroke_color=color, stroke_width=sw, stroke_opacity=opacity).set_points_smoothly(pts)

    def grid(self, rs=(0.2, 0.5, 1, 2, 5), xs=(0.2, 0.5, 1, 2, 5), color=GRID, sw=1.6, flip=False, opacity=1.0,
             rim=True):
        g = VGroup()
        g.add(Line(self.p(-1), self.p(1), color=color, stroke_width=sw, stroke_opacity=opacity))
        for r in rs:
            g.add(self.r_circle(r, color, sw, flip, opacity))
        for x in xs:
            g.add(self.x_arc(x, color, sw, flip, opacity), self.x_arc(-x, color, sw, flip, opacity))
        if rim:
            g.add(Circle(radius=self.R, color=S.INK, stroke_width=3).move_to(self.c))
        return g

    def labels(self, rs=(0.2, 0.5, 1, 2, 5), xs=(0.2, 0.5, 1, 2, 5), size=18, color=S.MUTED, flip=False):
        g = VGroup()
        s = -1 if flip else 1
        for r in rs:
            g.add(S.M(f"{r:g}", size=size, color=color).next_to(self.p(s * gam(r)), UP + (LEFT if not flip else RIGHT),
                                                               buff=0.04))
        for x in xs:
            for sg in (1, -1):
                q = s * gam(1j * sg * x)
                u = np.array([q.real, q.imag, 0])
                txt = f"{'' if sg > 0 else '-'}j{x:g}"
                g.add(S.M(txt, size=size, color=color).move_to(self.p(q) + 0.28 * u))
        return g

    def path(self, gammas, color=S.REFLECTED, sw=4):
        return VMobject(stroke_color=color, stroke_width=sw).set_points_smoothly([self.p(g) for g in gammas])


def point(chart, g, color=S.INK, r=0.09):
    return Dot(chart.p(g), radius=r, color=color).set_z_index(6)


def panel(*rows, size=30, buff=0.22):
    """Right-hand column of LaTeX rows (with white backing)."""
    g = VGroup(*[S.M(r, size=size) if isinstance(r, str) else r for r in rows]).arrange(DOWN, aligned_edge=LEFT, buff=buff)
    return g


def element_value(kind, dval, f):
    """Component value from a normalised reactance/susceptance change at frequency f."""
    w = TAU * f
    if kind == "series":
        X = dval * Z0
        return ("L", X / w * 1e9, "nH") if X > 0 else ("C", -1 / (w * X) * 1e12, "pF")
    B = dval / Z0
    return ("C", B / w * 1e12, "pF") if B > 0 else ("L", -1 / (w * B) * 1e9, "nH")


def shunt_first(zl):
    """Both L-section solutions with the shunt element next to the load (needs g_L <= 1)."""
    yl = 1 / zl
    g, b0 = yl.real, yl.imag
    bt = np.sqrt(max(g - g * g, 0.0))
    sols = []
    for b1 in (bt, -bt):
        z1 = 1 / complex(g, b1)
        sols.append(dict(b0=b0, b1=b1, db=b1 - b0, z1=z1, dx=-z1.imag))
    return sols


def shunt_path(g, b0, b1, n=120):
    return [gam(1 / complex(g, b)) for b in np.linspace(b0, b1, n)]


def series_path(r, x0, x1, n=120):
    return [gam(complex(r, x)) for x in np.linspace(x0, x1, n)]


# ================================================================== 41
class ReflectionOnLine(Base):
    """Gamma_L is one complex number; moving towards the generator rotates it by 2 beta d."""

    def construct(self):
        zl = 2 + 1j  # 100 + j50 ohm on a 50 ohm line
        GL = complex(gam(zl))
        XL, XG = 2.4, -6.4  # screen x of load and generator
        LAM = (XL - XG) / 1.5  # screen units per wavelength
        YA = 1.6  # wave axis
        AMP = 0.85
        t = ValueTracker(0.0)
        show_tot = ValueTracker(0.0)
        dtr = ValueTracker(0.0)

        def zpos(x):
            return (x - XL) / LAM  # position in wavelengths (load at 0, negative towards generator)

        xs = np.linspace(XG, XL, 260)

        def waves():
            ph = TAU * zpos(xs)
            w = TAU * t.get_value() * 0.5
            inc = np.real(np.exp(1j * (w - ph)))
            ref = np.real(GL * np.exp(1j * (w + ph)))
            o = 1 - show_tot.get_value()
            g = VGroup(
                VMobject(stroke_color=S.INCIDENT, stroke_width=3, stroke_opacity=0.25 + 0.75 * o).set_points_smoothly(
                    [[x, YA + AMP * v, 0] for x, v in zip(xs, inc)]),
                VMobject(stroke_color=S.REFLECTED, stroke_width=3, stroke_opacity=0.25 + 0.75 * o).set_points_smoothly(
                    [[x, YA + AMP * v, 0] for x, v in zip(xs, ref)]),
            )
            if show_tot.get_value() > 0.01:
                g.add(VMobject(stroke_color=S.TOTAL, stroke_width=5, stroke_opacity=show_tot.get_value())
                      .set_points_smoothly([[x, YA + AMP * v, 0] for x, v in zip(xs, inc + ref)]))
            return g

        axis = Line([XG, YA, 0], [XL, YA, 0], color=S.FAINT, stroke_width=2)
        top = Line([XG, -0.45, 0], [XL, -0.45, 0], color=S.COPPER, stroke_width=5)
        bot = Line([XG, -0.95, 0], [XL, -0.95, 0], color=S.COPPER, stroke_width=5)
        load = Rectangle(width=0.32, height=0.5, stroke_color=S.INK, stroke_width=3, fill_color=S.BG, fill_opacity=1)
        load.move_to([XL, -0.7, 0])
        gen = VGroup(Circle(radius=0.28, color=S.INK, stroke_width=3), S.M(r"\sim", size=34)).move_to([XG, -0.7, 0])
        gen[0].set_fill(S.BG, 1)
        zll = S.M(r"Z_L", size=32).next_to(load, RIGHT, buff=0.15)
        z0l = S.M(r"Z_0", size=30, color=S.MUTED).move_to([(XG + XL) / 2 + 2.0, -0.2, 0])
        leg = VGroup(S.T("incident", 24, color=S.INCIDENT), S.T("reflected", 24, color=S.REFLECTED),
                     S.T("sum", 24, color=S.TOTAL)).arrange(RIGHT, buff=0.4).move_to([XG + 2.2, 3.35, 0])

        # Gamma plane
        GC, GR = np.array([4.95, 1.4, 0]), 1.35
        ch = Smith(GC, GR)
        unit = Circle(radius=GR, color=S.INK, stroke_width=2.5).move_to(GC)
        ax_g = VGroup(Line(GC + LEFT * GR * 1.12, GC + RIGHT * GR * 1.12, color=S.FAINT, stroke_width=1.5),
                      Line(GC + DOWN * GR * 1.12, GC + UP * GR * 1.12, color=S.FAINT, stroke_width=1.5))
        gpl = S.T(r"$\Gamma$ plane", 26, color=S.MUTED).next_to(unit, UP, buff=0.12)

        def gnow():
            return GL * np.exp(-1j * 4 * np.pi * dtr.get_value())

        garrow = always_redraw(lambda: Arrow(GC, ch.p(gnow()), buff=0, color=S.REFLECTED, stroke_width=5,
                                             tip_length=0.18, max_tip_length_to_length_ratio=0.35))
        trace = always_redraw(lambda: ch.path([GL * np.exp(-1j * 4 * np.pi * s) for s in
                                               np.linspace(0, max(dtr.get_value(), 1e-4), 80)], sw=2.5)
                              .set_stroke(opacity=0.5))
        gl_eq = S.bg(S.M(r"\Gamma_L = \frac{Z_L - Z_0}{Z_L + Z_0}", size=32)).move_to([4.95, -0.65, 0])
        gl_val = S.M(r"= " + cfmt(GL), size=30).next_to(gl_eq, DOWN, buff=0.15)

        def xd():
            return XL - dtr.get_value() * LAM

        marker = always_redraw(lambda: VGroup(
            DashedLine([xd(), YA + 1.1, 0], [xd(), -1.15, 0], color=S.MUTED, stroke_width=2, dash_length=0.08),
            DoubleArrow([xd(), -1.45, 0], [XL, -1.45, 0], buff=0, color=S.MUTED, stroke_width=2.5, tip_length=0.14)
            if dtr.get_value() > 0.03 else VMobject(),
        ))
        dl = S.M("d", size=30, color=S.MUTED)
        dl.add_updater(lambda m: m.move_to([(xd() + XL) / 2, -1.75, 0]))
        dlab = S.M(r"d/\lambda =", size=30).move_to([3.9, -2.1, 0], aligned_edge=LEFT)
        dnum = live_number(self, dlab, lambda: dtr.get_value(), places=3, size=30)

        wv = always_redraw(waves)
        t.add_updater(lambda m, dt: m.increment_value(dt))
        self.add(t)
        self.play(FadeIn(top), FadeIn(bot), FadeIn(load), FadeIn(gen), FadeIn(zll), FadeIn(z0l), Create(axis),
                  run_time=1.2)
        self.say(r"A line of impedance $Z_0$ ends in a load $Z_L \neq Z_0$.", extra=[FadeIn(wv), FadeIn(leg[:2])],
                 hold=2.0)
        self.say(r"Part of the incident wave is reflected; the sum is what a probe would measure.",
                 extra=[FadeIn(leg[2])])
        self.play(show_tot.animate.set_value(1.0), run_time=2.0)
        self.wait(1.5)
        self.say(r"The reflected-to-incident ratio at the load is one complex number, $\Gamma_L$.",
                 extra=[FadeIn(unit), FadeIn(ax_g), FadeIn(gpl), FadeIn(garrow), FadeIn(gl_eq), FadeIn(gl_val)],
                 hold=2.0)
        self.add(trace, marker, dl)
        self.say(r"Seen from a distance $d$ towards the generator, $\Gamma(d) = \Gamma_L e^{-j2\beta d}$: it turns clockwise.",
                 extra=[FadeIn(dlab), FadeIn(dnum), FadeIn(dl)])
        self.play(dtr.animate.set_value(0.5), run_time=6, rate_func=linear)
        self.say(r"Half a wavelength is one full turn. The Smith chart is drawn on this $\Gamma$ plane.", hold=3.0)
        dnum.clear_updaters()
        self.end()


# ================================================================== 42
class MobiusMap(Base):
    """The map Gamma = (z - 1)/(z + 1) bends the grid of the right half z-plane into the Smith chart."""

    def construct(self):
        ZO, SC = np.array([-5.6, 0.1, 0]), 0.85  # z-plane origin and scale
        ch = Smith([0.6, 0.2, 0], 2.9)
        XM, RM = 3.4, 5.4

        def zscreen(z):
            return ZO + SC * np.array([z.real, z.imag, 0])

        def vline(r, n=220):
            return [complex(r, x) for x in np.linspace(-XM, XM, n)]

        def hline(x, n=220):
            return [complex(r, x) for r in np.linspace(0, RM, n)]

        specs = []
        for r in (0, 0.5, 1, 2, 4):
            specs.append((vline(r), S.TOTAL if r == 1 else (S.INK if r == 0 else GRID), 4 if r in (0, 1) else 2))
        for x in (-2, -1, -0.5, 0, 0.5, 1, 2):
            specs.append((hline(x), S.INK if x == 0 else GRID, 3 if x == 0 else 2))

        zgrid = VGroup(*[VMobject(stroke_color=c, stroke_width=w).set_points_smoothly([zscreen(z) for z in zs])
                         for zs, c, w in specs])
        mapped = VGroup(*[VMobject(stroke_color=c, stroke_width=w).set_points_smoothly([ch.zp(z) for z in zs])
                          for zs, c, w in specs])
        zax = VGroup(S.M(r"r = \mathrm{Re}\,z", size=26, color=S.MUTED).next_to(zscreen(complex(RM, 0)), RIGHT, buff=0.15),
                     S.M(r"x = \mathrm{Im}\,z", size=26, color=S.MUTED).next_to(zscreen(complex(0, XM)), UP, buff=0.1))
        for r in (0.5, 1, 2, 4):
            zax.add(S.M(f"{r:g}", size=20, color=S.MUTED).next_to(zscreen(complex(r, -XM)), DOWN, buff=0.08))
        for x in (-2, -1, 1, 2):
            zax.add(S.M(f"{x:g}", size=20, color=S.MUTED).next_to(zscreen(complex(0, x)), LEFT, buff=0.1))
        eq = S.bg(S.M(r"\Gamma = \frac{z - 1}{z + 1}", size=40)).move_to([5.3, 2.4, 0])
        marks = [(0, "short", r"z = 0"), (1, "match", r"z = 1"), (1e6, "open", r"z = \infty")]
        zdots = VGroup(*[Dot(zscreen(complex(min(z, RM), 0)), radius=0.08, color=S.REFLECTED) for z, _, _ in marks[:2]])
        full = ch.grid(rs=(0.5, 1, 2, 4), xs=(0.5, 1, 2), opacity=0.9)
        cdots = VGroup(*[Dot(ch.zp(z), radius=0.09, color=S.REFLECTED).set_z_index(5) for z, _, _ in marks])
        clabs = VGroup(
            S.bg(S.T("short", 24)).next_to(cdots[0], LEFT, buff=0.12),
            S.bg(S.T("match", 24)).next_to(cdots[1], DOWN + RIGHT, buff=0.06),
            S.bg(S.T("open", 24)).next_to(cdots[2], RIGHT, buff=0.12),
        )

        self.play(Create(zgrid, run_time=2.0), FadeIn(zax))
        self.say(r"The right half of the $z = r + jx$ plane: every passive normalised impedance lives here.",
                 extra=[FadeIn(zdots)], hold=1.5)
        self.say(r"Map every point through $\Gamma = (z-1)/(z+1)$.", extra=[FadeIn(eq)], hold=0.5)
        self.play(ReplacementTransform(zgrid, mapped), FadeOut(zax), FadeOut(zdots), run_time=4.5)
        self.wait(1.0)
        self.add(full, mapped)
        self.say(r"Lines of constant $r$ become circles; lines of constant $x$ become arcs; all inside $|\Gamma| \le 1$.",
                 extra=[FadeIn(full)], hold=2.0)
        self.say(r"The imaginary axis becomes the rim, $z = 1$ the centre, and the real axis the horizontal diameter.",
                 extra=[FadeIn(cdots), FadeIn(clabs)], hold=3.0)
        self.say(r"That is the Smith chart: an impedance grid drawn on the $\Gamma$ plane.", hold=2.5)
        self.end()


# ================================================================== 43
class ReadingTheChart(Base):
    """Plot loads; read |Gamma|, VSWR and return loss from the constant-|Gamma| circle."""

    def construct(self):
        ch = Smith([-2.6, 0.2, 0], 3.0)
        grid = ch.grid()
        labs = ch.labels()
        ZL = 60 + 30j
        z = ZL / Z0
        G = complex(gam(z))
        mag = abs(G)
        vswr = (1 + mag) / (1 - mag)
        rl = -20 * np.log10(mag)

        self.play(Create(grid, run_time=2.0), FadeIn(labs))
        pts = [(0, "short"), (1, r"$50\,\Omega$"), (1e9, "open")]
        dots = VGroup(*[point(ch, gam(zz), S.INK) for zz, _ in pts])
        dl = VGroup(S.bg(S.T("short", 24)).next_to(dots[0], DOWN + RIGHT, buff=0.08),
                    S.bg(S.T(r"$50\,\Omega$", 24)).next_to(dots[1], DOWN + RIGHT, buff=0.08),
                    S.bg(S.T("open", 24)).next_to(dots[2], RIGHT, buff=0.12))
        self.say(r"Normalise each load, $z = Z_L/Z_0$, and plot it: a short, a match and an open.",
                 extra=[FadeIn(dots), FadeIn(dl)], hold=3.0)
        rc = ch.r_circle(z.real, S.TOTAL, 3)
        xa = ch.x_arc(z.imag, S.TOTAL, 3)
        dz = point(ch, G, S.REFLECTED, 0.11)
        zl_lab = S.bg(S.M(r"z = 1.2 + j0.6", size=28)).next_to(dz, UP + RIGHT, buff=0.08)
        self.say(r"$Z_L = 60 + j30\,\Omega$ gives $z = 1.2 + j0.6$: where the $r = 1.2$ circle meets the $x = 0.6$ arc.",
                 extra=[Create(rc), Create(xa)], hold=0.5)
        self.play(FadeIn(dz), FadeIn(zl_lab), run_time=1.0)
        self.wait(1.0)
        rad = Line(ch.p(0), ch.p(G), color=S.REFLECTED, stroke_width=4)
        circ = DashedVMobject(Circle(radius=ch.R * mag, color=S.REFLECTED, stroke_width=3).move_to(ch.c), num_dashes=60)
        p1 = panel(r"|\Gamma| = " + f"{mag:.2f}", size=34)
        p1.move_to([2.0, 2.2, 0], aligned_edge=LEFT)
        self.say(r"Set a compass at the centre: the radius to the point is $|\Gamma|$.",
                 extra=[FadeOut(rc), FadeOut(xa), Create(rad), FadeIn(p1)], hold=0.5)
        self.play(Create(circ), run_time=2.5)
        vp = point(ch, mag, S.REFLECTED, 0.1)
        rows = panel(r"\mathrm{VSWR} = \frac{1 + |\Gamma|}{1 - |\Gamma|} = " + f"{vswr:.2f}",
                     r"\mathrm{RL} = -20\log_{10}|\Gamma| = " + f"{rl:.1f}" + r"\ \mathrm{dB}", size=32)
        rows.next_to(p1, DOWN, aligned_edge=LEFT, buff=0.45)
        vl = S.bg(S.M(r"r = " + f"{vswr:.2f}", size=26)).next_to(vp, DOWN, buff=0.35)
        self.say(r"Where the circle crosses the right-hand axis, $r$ equals the VSWR.",
                 extra=[FadeIn(vp), FadeIn(vl), FadeIn(rows[0])], hold=1.5)
        self.say(r"Every load on this circle has the same $|\Gamma|$, VSWR and return loss.", extra=[FadeIn(rows[1])],
                 hold=4.5)
        self.end()


# ================================================================== 44
class LineRotation(Base):
    """Moving along a line turns the point clockwise at constant |Gamma|; lambda/4 inverts z."""

    def construct(self):
        ch = Smith([-2.6, 0.2, 0], 3.0)
        grid, labs = ch.grid(), ch.labels()
        z = 1.2 + 0.6j
        GL = complex(gam(z))
        d = ValueTracker(0.0)

        def g():
            return GL * np.exp(-1j * 4 * np.pi * d.get_value())

        circ = DashedVMobject(Circle(radius=ch.R * abs(GL), color=S.REFLECTED, stroke_width=2).move_to(ch.c),
                              num_dashes=60).set_stroke(opacity=0.6)
        trace = always_redraw(lambda: ch.path([GL * np.exp(-1j * 4 * np.pi * s)
                                               for s in np.linspace(0, max(d.get_value(), 1e-4), 120)], sw=4))
        dot = always_redraw(lambda: point(ch, g(), S.INK, 0.11))
        zl = S.bg(S.M(r"z_L", size=30)).next_to(ch.p(GL), UP + RIGHT, buff=0.06)
        tg = VGroup(Arc(radius=ch.R + 0.55, start_angle=72 * DEGREES, angle=-42 * DEGREES, arc_center=ch.c,
                        color=S.MUTED, stroke_width=3).add_tip(tip_length=0.18),
                    S.T("towards generator", 24, color=S.MUTED))
        tg[1].move_to([0.9, 3.35, 0], aligned_edge=LEFT)
        dlab = S.M(r"d/\lambda =", size=34).move_to([1.6, 1.5, 0], aligned_edge=LEFT)
        dnum = live_number(self, dlab, lambda: d.get_value(), places=3, size=34)
        rot = S.bg(S.M(r"\Gamma(d) = \Gamma_L\,e^{-j2\beta d}", size=34)).next_to(dlab, DOWN, aligned_edge=LEFT, buff=0.4)

        self.add(grid, labs)
        self.play(FadeIn(dot), FadeIn(zl), run_time=1.0)
        self.say(r"The load $z_L = 1.2 + j0.6$ at the end of a line.", extra=[FadeIn(circ)], hold=1.5)
        self.add(trace)
        self.say(r"Moving towards the generator multiplies $\Gamma$ by $e^{-j2\beta d}$: a clockwise turn at constant $|\Gamma|$.",
                 extra=[FadeIn(tg), FadeIn(dlab), FadeIn(dnum), FadeIn(rot)])
        self.play(d.animate.set_value(0.25), run_time=5, rate_func=smooth)
        zin = 1 / z
        qw = S.bg(S.M(r"z_{in} = \frac{1}{z_L} = " + cfmt(zin), size=32)).next_to(rot, DOWN, aligned_edge=LEFT, buff=0.4)
        zil = S.bg(S.M(r"z_{in}", size=30)).next_to(ch.p(gam(zin)), DOWN + LEFT, buff=0.06)
        self.say(r"A quarter wavelength is a half-turn, so $z_{in} = 1/z_L$: the quarter-wave transformer.",
                 extra=[FadeIn(qw), FadeIn(zil)], hold=2.0)
        hw = S.bg(S.M(r"z_{in} = z_L = " + cfmt(z), size=32)).next_to(rot, DOWN, aligned_edge=LEFT, buff=0.4)
        self.say(r"Half a wavelength brings the point back: the input impedance repeats every $\lambda/2$.",
                 extra=[FadeOut(qw), FadeOut(zil)])
        self.play(d.animate.set_value(0.5), run_time=4, rate_func=smooth)
        self.play(FadeIn(hw), run_time=1.0)
        self.wait(1.5)
        dnum.clear_updaters()
        self.end()


# ================================================================== 45
class AdmittanceChart(Base):
    """y = 1/z is a half-turn about the centre; the same half-turn of the grid gives the Y chart."""

    def construct(self):
        ch = Smith([-2.6, 0.2, 0], 3.0)
        grid, labs = ch.grid(), ch.labels()
        z = 1.2 + 0.6j
        y = 1 / z
        Gz = complex(gam(z))
        dz = point(ch, Gz, S.INK, 0.11)
        zl = S.bg(S.M(r"z = 1.2 + j0.6", size=28)).next_to(dz, UP + RIGHT, buff=0.06)
        self.add(grid, labs)
        self.play(FadeIn(dz), FadeIn(zl), run_time=1.0)
        eqs = panel(r"y = \frac{1}{z}", r"\Gamma_y = \frac{y - 1}{y + 1} = -\Gamma", size=34)
        eqs.move_to([1.7, 2.1, 0], aligned_edge=LEFT)
        self.say(r"An admittance $y = 1/z$ sits at $-\Gamma$: a half-turn about the centre.", extra=[FadeIn(eqs)], hold=1.0)
        moving = dz.copy().set_color(S.TOTAL)
        arc = ArcBetweenPoints(ch.p(Gz), ch.p(-Gz), angle=PI, color=S.TOTAL, stroke_width=3)
        self.play(MoveAlongPath(moving, arc), Create(arc), run_time=2.5)
        yl = S.bg(S.M(r"y = " + cfmt(y), size=28, color=S.TOTAL)).next_to(moving, DOWN + LEFT, buff=0.06)
        self.play(FadeIn(yl), run_time=1.0)
        self.wait(1.5)
        ygrid = ch.grid(color=YGRID, sw=1.8, rim=False, opacity=0.8)
        self.say(r"Or keep the point and turn the whole grid by $180^\circ$: that is the admittance (Y) chart.",
                 extra=[FadeOut(moving), FadeOut(arc), FadeOut(yl)])
        self.add(ygrid)
        self.play(Rotate(ygrid, PI, about_point=ch.c), run_time=3.5)
        gc = ch.r_circle(y.real, YGRID, 4, flip=True)
        rc = ch.r_circle(z.real, S.INK, 3)
        rows = panel(r"\text{grey: } r = 1.2,\ x = 0.6",
                     S.M(r"\text{green: } g = " + f"{y.real:.2f}" + r",\ b = " + f"{y.imag:.2f}", size=32,
                         color=YGRID), size=32)
        rows.next_to(eqs, DOWN, aligned_edge=LEFT, buff=0.5)
        self.say(r"The same dot reads $z$ on the grey grid and $y$ on the green one.",
                 extra=[Create(gc), Create(rc), FadeIn(rows)], hold=3.0)
        self.say(r"Matching uses both: series parts move on the Z grid, shunt parts on the Y grid.", hold=4.5)
        self.end()


# ================================================================== 46
class ElementMoves(Base):
    """One series or shunt L or C moves the point along one circle, in a set direction."""

    def construct(self):
        ch = Smith([-2.6, 0.2, 0], 3.0)
        grid, labs = ch.grid(), ch.labels()
        ygrid = ch.grid(color=YGRID, sw=1.4, flip=True, rim=False, opacity=0.35)
        z0 = 0.5 + 0j
        y0 = 1 / z0
        self.add(grid, labs)
        dz = point(ch, gam(z0), S.INK, 0.11)
        self.play(FadeIn(ygrid), FadeIn(dz), run_time=1.0)
        self.say(r"Start at $z = 0.5$. A single lossless component moves the point along one circle.", hold=1.0)
        rc = ch.r_circle(z0.real, S.INK, 3)
        gc = ch.r_circle(y0.real, YGRID, 3, flip=True)
        moves = [
            ("series", 1.0, r"\text{series } L:\ +jx", UR),
            ("series", -1.0, r"\text{series } C:\ -jx", DR),
            ("shunt", 1.0, r"\text{shunt } C:\ +jb", DOWN),
            ("shunt", -1.0, r"\text{shunt } L:\ -jb", UP),
        ]
        caps = [r"A series inductor adds $+jx = j\omega L/Z_0$: clockwise along the constant-$r$ circle.",
                r"A series capacitor adds $-jx$: anticlockwise along the same circle.",
                r"Shunt parts add susceptance: along the constant-$g$ circle of the Y grid. A capacitor turns clockwise,",
                r"and a shunt inductor anticlockwise."]
        tbl = VGroup()
        for i, (kind, v, lab, corner) in enumerate(moves):
            if kind == "series":
                gs = series_path(z0.real, 0, v)
                circle = rc
            else:
                gs = shunt_path(y0.real, 0, v)
                circle = gc
            pth = ch.path(gs, S.REFLECTED, 4)
            tip = arrow_tip(ch, gs)
            mov = dz.copy()
            extra = [Create(circle)] if i in (0, 2) else []
            self.say(caps[i], extra=extra)
            self.play(Create(pth), MoveAlongPath(mov, pth), run_time=2.2)
            self.add(tip)
            ll = S.bg(S.M(lab, size=26)).next_to(ch.p(gs[-1]), corner, buff=0.08 if kind == "series" else 0.25)
            self.play(FadeIn(ll), FadeOut(mov), run_time=0.8)
            tbl.add(S.M(lab, size=30))
            self.wait(0.6)
        rule = panel(r"\text{clockwise: series } L,\ \text{shunt } C",
                     r"\text{anticlockwise: series } C,\ \text{shunt } L", size=32)
        rule.move_to([1.5, 1.0, 0], aligned_edge=LEFT)
        self.play(FadeIn(rule), run_time=1.2)
        self.wait(2.5)
        self.end()


def arrow_tip(ch, gs, color=S.REFLECTED, size=0.22):
    a, b = ch.p(gs[-3]), ch.p(gs[-1])
    d = b - a
    ang = np.arctan2(d[1], d[0])
    return Triangle(fill_color=color, fill_opacity=1, stroke_width=0).scale(size / 2).rotate(ang - PI / 2).move_to(b)


# ================================================================== 47
class LNetworkMatch(Base):
    """Two moves to the centre: a shunt move onto r = 1, then a series move along it. Two solutions."""

    def construct(self):
        f0 = 1e9
        ZL = 20 + 40j
        z = ZL / Z0
        ch = Smith([-2.6, 0.2, 0], 3.0)
        grid, labs = ch.grid(), ch.labels()
        ygrid = ch.grid(color=YGRID, sw=1.4, flip=True, rim=False, opacity=0.3)
        self.add(grid, labs, ygrid)
        dz = point(ch, gam(z), S.INK, 0.11)
        zl = S.bg(S.M(r"z_L = 0.4 + j0.8", size=28)).next_to(dz, RIGHT, buff=0.15)
        self.play(FadeIn(dz), FadeIn(zl), run_time=1.0)
        self.say(r"Match $Z_L = 20 + j40\,\Omega$ to $50\,\Omega$ at $1$ GHz with two lossless parts.", hold=1.5)
        r1 = ch.r_circle(1, S.INK, 4)
        gL = ch.r_circle((1 / z).real, YGRID, 4, flip=True)
        self.say(r"The last move must run along the $r = 1$ circle into the centre.", extra=[Create(r1)], hold=1.0)
        self.say(r"So the first, a shunt part, slides along the load's $g$ circle until it meets $r = 1$.",
                 extra=[Create(gL)], hold=0.5)
        sols = shunt_first(z)
        cols = [S.REFLECTED, S.POYNTING]
        rows = VGroup()
        for i, s in enumerate(sols):
            p1 = ch.path(shunt_path((1 / z).real, s["b0"], s["b1"]), cols[i], 4)
            p2 = ch.path(series_path(1.0, s["z1"].imag, 0.0), cols[i], 4)
            m = dz.copy().set_color(cols[i])
            self.play(Create(p1), MoveAlongPath(m, p1), run_time=2.0)
            self.play(Create(p2), MoveAlongPath(m, p2), run_time=1.8)
            k1, v1, u1 = element_value("shunt", s["db"], f0)
            k2, v2, u2 = element_value("series", s["dx"], f0)
            rows.add(S.M(rf"{i + 1}:\ \text{{shunt }} {k1}\ {v1:.2f}\,\mathrm{{{u1}}},\ \ \text{{series }} {k2}\ {v2:.2f}"
                         rf"\,\mathrm{{{u2}}}", size=28, color=cols[i]))
            if i == 0:
                self.say(r"There are two crossings, so two networks do the job.")
        rows.arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to([1.1, -1.6, 0], aligned_edge=LEFT)
        self.say(r"Each move converts to a component value at the design frequency.", extra=[FadeIn(rows)], hold=5.0)
        self.end()


# ================================================================== 48
class SingleStubMatch(Base):
    """Rotate y_L to the g = 1 circle, then cancel the susceptance with a shorted stub."""

    def construct(self):
        ch = Smith([-2.6, 0.2, 0], 3.0)
        grid, labs = ch.grid(), ch.labels()
        zl = 2 + 1j  # 100 + j50 ohm
        yl = 1 / zl
        Gy = complex(gam(yl))  # admittance plotted on the chart read as a Y chart
        ds = np.linspace(0, 0.5, 20001)
        ys = zof(Gy * np.exp(-1j * 4 * np.pi * ds))
        k = int(np.argmax(np.real(ys) >= 1.0 - 1e-9))
        k = k if k > 0 else int(np.argmin(np.abs(np.real(ys) - 1)))
        d1 = ds[k]
        b1 = ys[k].imag
        lstub = np.arctan2(1, b1) / TAU  # shorted stub: cot(beta l) = b1, 0 < beta l < pi
        d = ValueTracker(0.0)

        def g():
            return Gy * np.exp(-1j * 4 * np.pi * d.get_value())

        hdr = S.T(r"chart read as admittance: $g + jb$", 26, color=S.MUTED).move_to([2.9, 3.3, 0])
        dy = point(ch, Gy, S.INK, 0.11)
        yll = S.bg(S.M(r"y_L = " + cfmt(yl), size=28)).next_to(dy, DOWN + RIGHT, buff=0.06)
        self.add(grid, labs)
        self.play(FadeIn(hdr), FadeIn(dy), FadeIn(yll), run_time=1.0)
        self.say(r"Shunt stubs add admittances, so plot $y_L = 1/z_L$ for $Z_L = 100 + j50\,\Omega$.", hold=2.5)
        g1 = ch.r_circle(1, S.TOTAL, 4)
        circ = DashedVMobject(Circle(radius=ch.R * abs(Gy), color=S.REFLECTED, stroke_width=2).move_to(ch.c),
                              num_dashes=60).set_stroke(opacity=0.6)
        trace = always_redraw(lambda: ch.path([Gy * np.exp(-1j * 4 * np.pi * s)
                                               for s in np.linspace(0, max(d.get_value(), 1e-4), 120)], sw=4))
        dot = always_redraw(lambda: point(ch, g(), S.INK, 0.11))
        dlab = S.M(r"d/\lambda =", size=32).move_to([1.6, 2.3, 0], aligned_edge=LEFT)
        dnum = live_number(self, dlab, lambda: d.get_value(), places=3, size=32)
        self.remove(dy)
        self.add(trace, dot)
        self.say(r"Step 1: move towards the generator (clockwise) until the point reaches the $g = 1$ circle.",
                 extra=[Create(g1), FadeIn(circ), FadeIn(dlab), FadeIn(dnum)])
        self.play(d.animate.set_value(d1), run_time=4, rate_func=smooth)
        yb = S.bg(S.M(r"y = 1 " + ("+" if b1 >= 0 else "-") + rf" j{abs(b1):.2f}", size=30)).next_to(
            dlab, DOWN, aligned_edge=LEFT, buff=0.35)
        self.play(FadeIn(yb), run_time=1.0)
        self.wait(2.0)
        p2 = ch.path(shunt_like_g1(b1), S.TOTAL, 5)
        m = point(ch, g(), S.TOTAL, 0.11)
        stub = VGroup(S.M(r"\text{stub: } {-}j" + f"{abs(b1):.2f}" if b1 > 0 else r"\text{stub: } {+}j" + f"{abs(b1):.2f}",
                          size=30),
                      S.M(r"\text{shorted: } \cot\beta\ell = " + f"{b1:.2f}", size=30),
                      S.M(r"\ell/\lambda = " + f"{lstub:.3f}", size=30)).arrange(DOWN, aligned_edge=LEFT, buff=0.22)
        stub.next_to(yb, DOWN, aligned_edge=LEFT, buff=0.45)
        self.say(r"Step 2: a shunt stub adds the opposite susceptance and the point slides to the centre.",
                 extra=[FadeIn(stub[0])])
        self.play(Create(p2), MoveAlongPath(m, p2), run_time=2.5)
        self.say(r"A short-circuited stub gives $y = -j\cot\beta\ell$, which fixes its length.",
                 extra=[FadeIn(stub[1]), FadeIn(stub[2])], hold=4.5)
        dnum.clear_updaters()
        self.end()


def shunt_like_g1(b1, n=100):
    return [gam(complex(1.0, b)) for b in np.linspace(b1, 0, n)]


# ================================================================== 49
class MatchBandwidth(Base):
    """Sweep frequency through an L-network match: the locus curls past the centre; VSWR <= 2 sets the band."""

    def construct(self):
        f0 = 1e9
        R, XL0 = 20.0, 40.0
        Lload = XL0 / (TAU * f0)
        s = shunt_first((R + 1j * XL0) / Z0)[0]
        Cp = s["db"] / Z0 / (TAU * f0)  # shunt C (db > 0)
        Ls = s["dx"] * Z0 / (TAU * f0)  # series L (dx > 0)

        def zin(f):
            w = TAU * f
            zl = R + 1j * w * Lload
            return (1j * w * Ls + 1 / (1j * w * Cp + 1 / zl)) / Z0

        fs = np.linspace(0.6e9, 1.4e9, 401)
        Gs = gam(zin(fs))
        ok = np.abs(Gs) <= 1 / 3
        idx = np.where(ok)[0]
        f1, f2 = fs[idx[0]], fs[idx[-1]]
        ch = Smith([-2.8, 0.2, 0], 3.0)
        grid, labs = ch.grid(), ch.labels()
        self.add(grid, labs)
        v2 = DashedVMobject(Circle(radius=ch.R / 3, color=S.REFLECTED, stroke_width=3).move_to(ch.c), num_dashes=40)
        v2l = S.bg(S.M(r"\mathrm{VSWR} = 2", size=26, color=S.REFLECTED)).next_to(ch.p(-1j / 3), DOWN, buff=0.1)
        self.say(r"The network from the last video matches $20 + j40\,\Omega$ exactly, but only at $1$ GHz.",
                 extra=[FadeIn(point(ch, 0, S.INK, 0.08))], hold=2.0)
        self.say(r"Inside the dashed circle, $|\Gamma| \le 1/3$: VSWR $\le 2$, a common target.",
                 extra=[Create(v2), FadeIn(v2l)], hold=2.0)

        k = ValueTracker(0)
        locus = always_redraw(lambda: ch.path(Gs[: max(int(k.get_value()), 2)], S.INK, 3))
        dot = always_redraw(lambda: point(ch, Gs[max(int(k.get_value()) - 1, 0)], S.TOTAL, 0.11))
        ax = Axes(x_range=[0.6, 1.4, 0.2], y_range=[1, 5, 1], x_length=4.6, y_length=2.6,
                  axis_config={"color": S.MUTED, "stroke_width": 2, "include_tip": False})
        ax.move_to([4.0, 1.4, 0])
        nums = VGroup(*[S.M(f"{v:.1f}", size=22, color=S.MUTED).next_to(ax.c2p(v, 1), DOWN, buff=0.12)
                        for v in (0.6, 1.0, 1.4)],
                      *[S.M(f"{v}", size=22, color=S.MUTED).next_to(ax.c2p(0.6, v), LEFT, buff=0.12) for v in (1, 2, 3, 4, 5)])
        xl = S.M(r"f\ (\mathrm{GHz})", size=24, color=S.MUTED).next_to(ax.c2p(1.4, 1), DOWN, buff=0.5)
        yl = S.M(r"\mathrm{VSWR}", size=24, color=S.MUTED).next_to(ax.y_axis, UP, buff=0.3)
        vs = (1 + np.abs(Gs)) / (1 - np.abs(Gs))
        nmax = int(np.argmax(vs > 5)) if np.any(vs[len(vs) // 2:] > 5) else len(vs)
        two = DashedLine(ax.c2p(0.6, 2), ax.c2p(1.4, 2), color=S.REFLECTED, stroke_width=2)
        curve = always_redraw(lambda: VMobject(stroke_color=S.INK, stroke_width=3).set_points_as_corners(
            [ax.c2p(f / 1e9, v) for f, v in zip(fs[: max(min(int(k.get_value()), nmax), 2)],
                                                vs[: max(min(int(k.get_value()), nmax), 2)])]))
        flab = S.M(r"f =", size=30).move_to([1.9, -1.2, 0], aligned_edge=LEFT)
        fnum = live_number(self, flab, lambda: fs[max(int(k.get_value()) - 1, 0)] / 1e9, places=2, size=30,
                           suffix=r"\ \mathrm{GHz}")
        self.add(locus, dot, curve)
        self.say(r"Sweep the frequency from $0.6$ to $1.4$ GHz and follow the input impedance.",
                 extra=[Create(ax), FadeIn(nums), FadeIn(xl), FadeIn(yl), Create(two), FadeIn(flab), FadeIn(fnum)])
        self.play(k.animate.set_value(len(fs)), run_time=7, rate_func=linear)
        band = Line(ax.c2p(f1 / 1e9, 1), ax.c2p(f2 / 1e9, 1), color=S.TOTAL, stroke_width=10)
        inside = ch.path(Gs[idx[0]: idx[-1] + 1], S.TOTAL, 6)
        bw = 100 * (f2 - f1) / f0
        res = S.M(rf"\mathrm{{VSWR}} \le 2:\ {f1 / 1e9:.2f}\text{{--}}{f2 / 1e9:.2f}\ \mathrm{{GHz}}\ ({bw:.0f}\%)", size=30)
        res.move_to([1.9, -1.95, 0], aligned_edge=LEFT)
        self.say(r"The part of the trace inside the circle is the usable band.",
                 extra=[Create(inside), Create(band), FadeIn(res)], hold=5.5)
        fnum.clear_updaters()
        self.end()


# ================================================================== 50
def inductor(a, b, n=4, color=S.INK, sw=3):
    a, b = np.array(a, dtype=float), np.array(b, dtype=float)
    L = np.linalg.norm(b - a)
    u = (b - a) / L
    v = np.array([-u[1], u[0], 0])
    g = VGroup()
    seg = L / n
    for i in range(n):
        c = a + u * seg * (i + 0.5)
        g.add(Arc(radius=seg / 2, start_angle=np.arctan2(u[1], u[0]) + PI, angle=-PI, arc_center=c, color=color,
                  stroke_width=sw))
    return g


def capacitor(a, b, color=S.INK, sw=3, w=0.4, gap=0.14):
    a, b = np.array(a, dtype=float), np.array(b, dtype=float)
    L = np.linalg.norm(b - a)
    u = (b - a) / L
    v = np.array([-u[1], u[0], 0])
    m = (a + b) / 2
    return VGroup(Line(a, m - u * gap / 2, color=color, stroke_width=sw), Line(m + u * gap / 2, b, color=color, stroke_width=sw),
                  Line(m - u * gap / 2 - v * w / 2, m - u * gap / 2 + v * w / 2, color=color, stroke_width=sw + 1),
                  Line(m + u * gap / 2 - v * w / 2, m + u * gap / 2 + v * w / 2, color=color, stroke_width=sw + 1))


class TutorialMatch(Base):
    """Worked tutorial example: 60 + j30 ohm matched to 50 ohm at 1 GHz with an L-section."""

    def construct(self):
        f0 = 1e9
        ZL = 60 + 30j
        z = ZL / Z0
        y = 1 / z
        s = shunt_first(z)[0]
        k1, v1, u1 = element_value("shunt", s["db"], f0)
        k2, v2, u2 = element_value("series", s["dx"], f0)
        ch = Smith([-3.1, 0.15, 0], 3.0)
        grid, labs = ch.grid(), ch.labels()
        ygrid = ch.grid(color=YGRID, sw=1.4, flip=True, rim=False, opacity=0.3)
        self.add(grid, labs, ygrid)

        steps = VGroup(
            S.M(r"z_L = \frac{60 + j30}{50} = 1.2 + j0.6", size=30),
            S.M(r"y_L = 1/z_L = " + cfmt(y), size=30, color=YGRID),
            S.M(rf"\text{{shunt }} {k1}:\ b: {s['b0']:.2f} \to {s['b1']:+.2f}", size=30),
            S.M(rf"\text{{series }} {k2}:\ x: {s['z1'].imag:.2f} \to 0", size=30),
            S.M(rf"{k1} = \frac{{\Delta b}}{{\omega Z_0}} = {v1:.2f}\ \mathrm{{{u1}}}", size=30),
            S.M(rf"{k2} = \frac{{x Z_0}}{{\omega}} = {v2:.2f}\ \mathrm{{{u2}}}", size=30),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        steps.move_to([0.75, 0, 0], aligned_edge=LEFT).to_edge(UP, buff=0.3)

        dz = point(ch, gam(z), S.INK, 0.11)
        self.say(r"Tutorial: match $60 + j30\,\Omega$ to $50\,\Omega$ at $1$ GHz. First normalise.",
                 extra=[FadeIn(steps[0]), FadeIn(dz)], hold=2.5)
        gL = ch.r_circle(y.real, YGRID, 4, flip=True)
        self.say(r"Read $y_L$ on the green grid. Since $g_L < 1$, start with a shunt part.",
                 extra=[FadeIn(steps[1]), Create(gL)], hold=2.0)
        r1 = ch.r_circle(1, S.INK, 4)
        p1 = ch.path(shunt_path(y.real, s["b0"], s["b1"]), S.REFLECTED, 4)
        p2 = ch.path(series_path(1.0, s["z1"].imag, 0.0), S.REFLECTED, 4)
        m = dz.copy().set_color(S.REFLECTED)
        self.say(r"Shunt capacitor: along the $g$ circle until the point lands on $r = 1$.",
                 extra=[Create(r1), FadeIn(steps[2])])
        self.play(Create(p1), MoveAlongPath(m, p1), run_time=2.5)
        self.say(r"Series inductor: along $r = 1$, cancelling $x$, into the centre.", extra=[FadeIn(steps[3])])
        self.play(Create(p2), MoveAlongPath(m, p2), run_time=2.5)

        # schematic: source side -- series L -- node -- shunt C -- load
        y0 = -1.2
        xa, xb, xc, xd = 1.6, 2.5, 3.6, 5.6
        src = VGroup(Circle(radius=0.25, color=S.INK, stroke_width=3), S.M(r"\sim", size=28)).move_to([xa, y0 - 0.45, 0])
        sch = VGroup(
            src,
            Line([xa, y0, 0], [xa, y0 - 0.2, 0], color=S.INK, stroke_width=3),
            Line([xa, y0 - 0.7, 0], [xa, y0 - 0.9, 0], color=S.INK, stroke_width=3),
            Line([xa, y0, 0], [xb, y0, 0], color=S.INK, stroke_width=3),
            inductor([xb, y0, 0], [xb + 1.0, y0, 0]),
            Line([xb + 1.0, y0, 0], [xd, y0, 0], color=S.INK, stroke_width=3),
            capacitor([xc + 0.4, y0, 0], [xc + 0.4, y0 - 0.9, 0]),
            Line([xa, y0 - 0.9, 0], [xd, y0 - 0.9, 0], color=S.INK, stroke_width=3).set_z_index(-1),
            Rectangle(width=0.3, height=0.9, stroke_color=S.INK, stroke_width=3, fill_color=S.BG, fill_opacity=1)
            .move_to([xd, y0 - 0.45, 0]),
            S.M(r"50\,\Omega", size=24).next_to(src, LEFT, buff=0.1),
            S.M(r"Z_L", size=26).next_to([xd + 0.15, y0 - 0.45, 0], RIGHT, buff=0.1),
            S.M(rf"{v2:.2f}\ \mathrm{{{u2}}}", size=22).next_to([xb + 0.5, y0 + 0.2, 0], UP, buff=0.02),
            S.M(rf"{v1:.2f}\ \mathrm{{{u1}}}", size=22).next_to([xc + 0.65, y0 - 0.45, 0], RIGHT, buff=0.05),
        )
        self.say(r"Convert at $\omega = 2\pi \times 1$ GHz to get the component values.",
                 extra=[FadeIn(steps[4]), FadeIn(steps[5])], hold=1.0)
        self.play(FadeIn(sch), run_time=1.5)
        self.wait(4.5)
        self.end()
