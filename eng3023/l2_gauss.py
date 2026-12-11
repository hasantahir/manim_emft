"""ENG3023 Part 2 (Maxwell's equations): flux and Gauss's laws, ~30 s each.

    uv run manim -qh --format=mp4 eng3023/l2_gauss.py FluxIntegral
    uv run manim -qh --format=mp4 eng3023/l2_gauss.py GaussLaw
    uv run manim -qh --format=mp4 eng3023/l2_gauss.py LineChargeGauss
    uv run manim -qh --format=mp4 eng3023/l2_gauss.py GaussMagnetic

Every count and number shown is computed: flux readouts from the geometry,
net line counts from signed crossings of field lines with the closed curve.
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from manim import *  # noqa: E402,F403

import style as S  # noqa: E402
from common import Base, Base3D, arrow_head, cross_symbol, dot_symbol, points_inside, polyline_crossings  # noqa: E402

S.setup()


# ================================================================== 7
class FluxIntegral(Base3D):
    """Flux as a sum of E . n dA over small patches; tilting gives cos(theta)."""

    def construct(self):
        self.set_camera_orientation(phi=64 * DEGREES, theta=-50 * DEGREES, zoom=0.95)
        th = ValueTracker(0.0)
        N, side = 4, 3.0
        h = side / N

        def rot(p):
            # tilt about the x axis by theta
            t = th.get_value()
            x, y, z = p
            return np.array([x, y * np.cos(t) - z * np.sin(t), y * np.sin(t) + z * np.cos(t)])

        def surface():
            g = VGroup()
            c = np.cos(th.get_value())
            for i in range(N):
                for j in range(N):
                    x0, y0 = -side / 2 + i * h, -side / 2 + j * h
                    corners = [rot([x0, y0, 0]), rot([x0 + h, y0, 0]), rot([x0 + h, y0 + h, 0]), rot([x0, y0 + h, 0])]
                    g.add(Polygon(*corners, stroke_color=S.INK, stroke_width=1.5, fill_color=S.TOTAL,
                                  fill_opacity=0.12 + 0.45 * max(c, 0)))
            return g

        def normals():
            g = VGroup()
            n = rot([0, 0, 1])
            for i in range(N):
                for j in range(N):
                    p = rot([-side / 2 + (i + 0.5) * h, -side / 2 + (j + 0.5) * h, 0])
                    g.add(Line(p, p + 0.7 * n, color=S.INK, stroke_width=3))
                    g.add(Dot3D(p + 0.7 * n, radius=0.035, color=S.INK))
            return g

        # uniform E along +z: field lines through the region
        field = VGroup()
        for x in np.linspace(-1.5, 1.5, 4):
            for y in np.linspace(-1.5, 1.5, 4):
                field.add(Line([x + 0.2, y + 0.2, -2.2], [x + 0.2, y + 0.2, 2.2], color=S.E_COLOR, stroke_width=2.5))
                field.add(Cone(base_radius=0.06, height=0.18, direction=OUT, fill_color=S.E_COLOR, fill_opacity=1,
                               stroke_width=0, resolution=8).move_to([x + 0.2, y + 0.2, 2.2]))
        surf = always_redraw(surface)
        nrm = always_redraw(normals)

        self.play(Create(field), run_time=1.5)
        self.add(surf)
        self.say(r"Uniform field $\vec{E}$ crossing a flat surface split into small patches $\Delta A$.",
                 extra=[FadeIn(surf)], hold=2.5)
        self.add(nrm)
        self.say(r"Each patch has a unit normal $\hat{n}$ and contributes $\vec{E}\cdot\hat{n}\,\Delta A$.", hold=2.5)

        eq = S.M(r"\Phi = \sum \vec{E}\cdot\hat{n}\,\Delta A \;\to\; \iint_S \vec{E}\cdot d\vec{A}", size=38)
        eq.to_corner(UL, buff=0.5)
        rlab = S.M(r"\Phi / EA = \cos\theta =", size=38).next_to(eq, DOWN, aligned_edge=LEFT, buff=0.3)
        tlab = S.M(r"\theta =", size=38).next_to(rlab, DOWN, aligned_edge=LEFT, buff=0.25)
        cam = self.renderer.camera

        def readout(label, fn, unit=None):
            num = DecimalNumber(fn(), num_decimal_places=2 if unit is None else 0, unit=unit, font_size=38, color=S.INK)

            def upd(m):
                m.set_value(fn())
                m.next_to(label, RIGHT, buff=0.15)
                cam.add_fixed_in_frame_mobjects(m)  # set_value rebuilds the digits

            num.add_updater(upd)
            upd(num)
            return num

        for m in (eq, rlab, tlab):
            self.add_fixed_in_frame_mobjects(m)
            m.set_opacity(0)
        self.play(eq.animate.set_opacity(1), run_time=S.FADE)
        self.play(rlab.animate.set_opacity(1), tlab.animate.set_opacity(1), run_time=S.FADE)
        rnum = readout(rlab, lambda: max(np.cos(th.get_value()), 0.0))
        tnum = readout(tlab, lambda: np.degrees(th.get_value()), unit=r"^\circ")
        self.add_fixed_in_frame_mobjects(rnum, tnum)

        self.say(r"Tilt the surface by $\theta$: every contribution shrinks by $\cos\theta$, so $\Phi = EA\cos\theta$.")
        self.play(th.animate.set_value(60 * DEGREES), run_time=4, rate_func=smooth)
        self.wait(2)
        self.say(r"At $\theta = 90^\circ$ the normal is perpendicular to $\vec{E}$: no field crosses, $\Phi = 0$.")
        self.play(th.animate.set_value(90 * DEGREES), run_time=3, rate_func=smooth)
        self.wait(3)
        self.end()


# ================================================================== 8
class GaussLaw(Base):
    """Net outward line count through a closed curve depends only on the enclosed charge."""

    def construct(self):
        qx = ValueTracker(0.0)
        a = ValueTracker(0.0)
        NL, RMAX = 16, 9.0
        ctr = np.array([-1.5, 0.3, 0])

        def charge_pos():
            return ctr + np.array([qx.get_value(), 0, 0])

        def rays():
            q = charge_pos()
            return [np.array([q + r * np.array([np.cos(p), np.sin(p), 0]) for r in np.linspace(0.18, RMAX, 500)])
                    for p in np.linspace(0, TAU, NL, endpoint=False) + PI / NL]

        def curve_pts():
            t = np.linspace(0, TAU, 240, endpoint=False)
            k = a.get_value()
            r = 2.2 * (1 + k * np.sin(3 * t + 0.6) + 0.6 * k * np.cos(2 * t))
            return np.stack([ctr[0] + r * np.cos(t), ctr[1] + 0.9 * r * np.sin(t), 0 * t], axis=1)

        def field():
            g = VGroup()
            for pts in rays():
                g.add(Line(pts[0], pts[-1], color=S.E_COLOR, stroke_width=2.4))
                g.add(arrow_head(pts[0] + 0.55 * (pts[-1] - pts[0]) / np.linalg.norm(pts[-1] - pts[0]) * 1.6,
                                 pts[-1] - pts[0], S.E_COLOR))
            return g

        def surface():
            return Polygon(*curve_pts(), stroke_color=S.INK, stroke_width=4, fill_color=S.DIELECTRIC, fill_opacity=0.45)

        def marks():
            g = VGroup()
            cp = curve_pts()
            for pts in rays():
                ins = points_inside(pts, cp).astype(int)
                d = np.diff(ins)
                for idx in np.nonzero(d)[0]:
                    col = S.TOTAL if d[idx] == -1 else S.REFLECTED
                    g.add(Dot(pts[idx], radius=0.08, color=col))
            return g

        def net():
            cp = curve_pts()
            return sum(polyline_crossings(p, cp) for p in rays())

        charge = always_redraw(lambda: VGroup(Circle(radius=0.17, stroke_width=0, fill_color=S.COPPER, fill_opacity=1),
                                              S.M("+", size=30, color=S.BG)).move_to(charge_pos()).set_z_index(5))
        surf = always_redraw(surface)
        fl = always_redraw(field)
        mk = always_redraw(marks)
        cnt = VGroup(S.T("net lines out $=$", 30), Integer(NL, font_size=40, color=S.INK))
        cnt.arrange(RIGHT, buff=0.15).to_corner(UR, buff=0.6)
        cnt[1].add_updater(lambda m: m.set_value(net()))
        legend = VGroup(
            VGroup(Dot(radius=0.08, color=S.TOTAL), S.T("leaving", 26)).arrange(RIGHT, buff=0.12),
            VGroup(Dot(radius=0.08, color=S.REFLECTED), S.T("entering", 26)).arrange(RIGHT, buff=0.12),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.12).next_to(cnt, DOWN, aligned_edge=LEFT, buff=0.3)
        bgr = BackgroundRectangle(VGroup(cnt, legend), color=S.BG, fill_opacity=0.9, buff=0.15)

        self.play(FadeIn(charge), FadeIn(fl), run_time=1.5)
        self.say(r"A charge $q$ inside a closed surface, shown in cross-section.", extra=[FadeIn(surf)], hold=2.0)
        self.add(mk)
        self.say(r"Count lines leaving minus lines entering: this net count measures the flux.",
                 extra=[FadeIn(bgr), FadeIn(cnt), FadeIn(legend)], hold=2.0)
        self.say(r"Reshape the surface: the net count does not change.")
        self.play(a.animate.set_value(0.28), run_time=4, rate_func=there_and_back_with_pause)
        self.say(r"Move the charge outside: each line that enters also leaves, so the net flux is zero.")
        self.play(qx.animate.set_value(4.6), run_time=4, rate_func=smooth)
        self.wait(1.5)
        law = S.bg(S.M(r"\oint_S \vec{D}\cdot d\vec{A} = Q_{\text{enc}}", size=46)).to_corner(UL, buff=0.5)
        self.say(r"Gauss's law: the flux of $\vec{D}$ through any closed surface equals the enclosed charge.",
                 extra=[FadeIn(law)], hold=3.5)
        cnt[1].clear_updaters()
        self.end()


# ================================================================== 9
class LineChargeGauss(Base3D):
    """Exercise L2.1: a cylinder makes Gauss's law trivial for a line charge."""

    def construct(self):
        self.set_camera_orientation(phi=70 * DEGREES, theta=-35 * DEGREES, zoom=0.9)
        R, L = 1.4, 3.2
        line = Cylinder(radius=0.05, height=6.5, direction=OUT, fill_color=S.COPPER, fill_opacity=1, stroke_width=0,
                        checkerboard_colors=False, resolution=(4, 12))
        arrows = VGroup()
        for z in (-1.0, 0.0, 1.0):
            for k in range(8):
                ang = k * TAU / 8
                d = np.array([np.cos(ang), np.sin(ang), 0])
                p0 = np.array([0, 0, z]) + 0.2 * d
                arrows.add(Line(p0, p0 + 2.4 * d, color=S.E_COLOR, stroke_width=2.5))
                arrows.add(Cone(base_radius=0.06, height=0.18, direction=d, fill_color=S.E_COLOR, fill_opacity=1,
                                stroke_width=0, resolution=8).move_to(p0 + 2.4 * d))
        self.play(FadeIn(line), Create(arrows), run_time=1.5)
        self.say(r"An infinite line charge $\rho_l$: by symmetry $\vec{E}$ points radially outward.", hold=2.0)

        side = Cylinder(radius=R, height=L, direction=OUT, fill_color=S.DIELECTRIC, fill_opacity=0.35,
                        checkerboard_colors=False, stroke_color=S.INK, stroke_width=0.6, resolution=(2, 32),
                        show_ends=False)
        caps = VGroup(*[Circle(radius=R, stroke_color=S.INK, stroke_width=2, fill_color=S.DIELECTRIC, fill_opacity=0.35)
                        .move_to([0, 0, z]) for z in (-L / 2, L / 2)])
        self.say(r"Choose a cylinder of radius $r$ and length $L$ around the line.",
                 extra=[FadeIn(side), FadeIn(caps)], hold=1.5)
        self.say(r"On the side $\vec{E}\parallel\hat{n}$ and $|\vec{E}|$ is constant; on the caps $\vec{E}\perp\hat{n}$.",
                 extra=[side.animate.set_fill(S.TOTAL, opacity=0.35)], hold=2.0)
        self.move_camera(theta=20 * DEGREES, run_time=3)

        steps = VGroup(
            S.M(r"\oint \vec{D}\cdot d\vec{A} = D\,(2\pi r L) + 0", size=38),
            S.M(r"D\,(2\pi r L) = \rho_l L", size=38),
            S.M(r"E = \frac{\rho_l}{2\pi\varepsilon_0 r}", size=44, color=S.E_COLOR),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).to_corner(UL, buff=0.5)
        for m in steps:
            self.add_fixed_in_frame_mobjects(m)
            m.set_opacity(0)
        for m in steps:
            self.play(m.animate.set_opacity(1), run_time=1.2)
            self.wait(0.6)
        e10 = 1e-7 / (2 * np.pi * 8.854e-12 * 10)
        self.say(rf"Exercise L2.1: $\rho_l = 10^{{-7}}$ C/m at $r = 10$ m gives $E \approx {e10:.0f}$ V/m.", hold=4.0)
        self.end()


# ================================================================== 10
def b_lines_pair(h, du=0.16, umax=2.0):
    """Closed B lines of two antiparallel line currents at (+-h, 0): psi = ln(r2/r1) = const circles."""
    out = []
    for u in np.arange(du, umax, du):
        for s in (1, -1):
            r = h / np.sinh(u)
            cx = s * h / np.tanh(u)
            t = np.linspace(0, TAU, 220)
            out.append((s, np.stack([cx + r * np.cos(t), r * np.sin(t), 0 * t], axis=1)))
    return out


class GaussMagnetic(Base):
    """Every B line closes, so the net flux through any closed surface is zero."""

    def construct(self):
        h = 1.6
        shift = np.array([-0.8, 0.4, 0])
        a = ValueTracker(0.0)
        lines = b_lines_pair(h)
        field = VGroup()
        for s, pts in lines:
            pts = pts + shift
            field.add(VMobject(stroke_color=S.H_COLOR, stroke_width=2.2).set_points_smoothly(pts))
            top = pts[np.argmax(pts[:, 1])]
            # s=-1 circles surround the left wire (current out of page): B anticlockwise, so LEFT at the top
            field.add(arrow_head(top, LEFT if s == -1 else RIGHT, S.H_COLOR))
        wires = VGroup(
            Circle(radius=0.18, stroke_width=0, fill_color=S.COPPER, fill_opacity=1).move_to(shift + [-h, 0, 0]),
            Circle(radius=0.18, stroke_width=0, fill_color=S.COPPER, fill_opacity=1).move_to(shift + [h, 0, 0]),
        )
        syms = VGroup(dot_symbol(shift + [-h, 0, 0], S.BG, r=0.12), cross_symbol(shift + [h, 0, 0], S.BG, r=0.12))
        self.play(FadeIn(wires), FadeIn(syms), Create(field), run_time=2)
        self.say(r"$\vec{B}$ of a current loop in cross-section: every field line closes on itself.", hold=2.0)

        c0 = shift + np.array([-h, 0, 0])

        def curve_pts():
            t = np.linspace(0, TAU, 240, endpoint=False)
            k = a.get_value()
            r = 1.3 * (1 + k * np.sin(3 * t) + 0.5 * k * np.cos(2 * t + 1))
            return np.stack([c0[0] + 0.3 + r * np.cos(t), c0[1] + r * np.sin(t), 0 * t], axis=1)

        def surface():
            return Polygon(*curve_pts(), stroke_color=S.INK, stroke_width=4, fill_color=S.DIELECTRIC, fill_opacity=0.35)

        def marks():
            g = VGroup()
            cp = curve_pts()
            for _, pts in lines:
                pts = pts + shift
                ins = points_inside(pts, cp).astype(int)
                d = np.diff(ins)
                for idx in np.nonzero(d)[0]:
                    g.add(Dot(pts[idx], radius=0.07, color=S.TOTAL if d[idx] == -1 else S.REFLECTED))
            return g

        def net():
            cp = curve_pts()
            return sum(polyline_crossings(p + shift, cp) for _, p in lines)

        surf, mk = always_redraw(surface), always_redraw(marks)
        cnt = VGroup(S.T("net lines out $=$", 30), Integer(0, font_size=40, color=S.INK)).arrange(RIGHT, buff=0.15)
        cnt.to_corner(UR, buff=0.6)
        cnt[1].add_updater(lambda m: m.set_value(net()))
        legend = VGroup(
            VGroup(Dot(radius=0.08, color=S.TOTAL), S.T("leaving", 26)).arrange(RIGHT, buff=0.12),
            VGroup(Dot(radius=0.08, color=S.REFLECTED), S.T("entering", 26)).arrange(RIGHT, buff=0.12),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.12).next_to(cnt, DOWN, aligned_edge=LEFT, buff=0.3)
        bgr = BackgroundRectangle(VGroup(cnt, legend), color=S.BG, fill_opacity=0.9, buff=0.15)
        self.add(surf)
        self.add(mk)
        self.say(r"Enclose one wire with a closed surface and count crossings.",
                 extra=[FadeIn(surf), FadeIn(bgr), FadeIn(cnt), FadeIn(legend)], hold=2.0)
        self.say(r"Every line that enters also leaves, whatever the shape: the net flux is zero.")
        self.play(a.animate.set_value(0.25), run_time=5, rate_func=there_and_back_with_pause)
        self.wait(1)
        law = S.bg(S.M(r"\oint_S \vec{B}\cdot d\vec{A} = 0", size=46)).to_corner(UL, buff=0.5)
        self.say(r"There is no magnetic charge for lines to start or end on, unlike Gauss's law for $\vec{E}$.",
                 extra=[FadeIn(law)], hold=4.0)
        cnt[1].clear_updaters()
        self.end()
