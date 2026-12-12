"""ENG3023 Lecture 1: the four coupling paths, one ~30 s video each.

Render (1080p60), one at a time:
    uv run manim -qh --format=mp4 eng3023/l1_coupling.py CommonImpedanceCoupling
    uv run manim -qh --format=mp4 eng3023/l1_coupling.py ElectricFieldCoupling
    uv run manim -qh --format=mp4 eng3023/l1_coupling.py MagneticFieldCoupling
    uv run manim -qh --format=mp4 eng3023/l1_coupling.py RadiatedCoupling

Physics
-------
* Field-coupling scenes are 2-D cross-sections of conductor 1 (generator
  circuit) and conductor 2 (receptor circuit) above a ground plane. The plane is
  replaced by images. E lines are traced numerically from +lambda and its image;
  B lines are the exact flux contours psi = ln(r_image / r_1) = const, equally
  spaced in psi (equal flux between neighbouring lines). Conductor 2 is treated
  as a probe: its own perturbation of the field is neglected.
* Mutual inductance per unit length of the loop (conductor 2 + plane):
  M = (mu0 / 2 pi) psi(conductor 2)  [H/m], computed live.
* Radiated scene: far field of a short vertical dipole,
  E_theta ~ sin(theta) cos(k r - w t) / r,  H_phi = E_theta / eta,
  so E is tangential to the wavefront, H points into / out of the page and
  S = E x H points radially outward.
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from manim import *  # noqa: E402,F403

import style as S  # noqa: E402

S.setup()

MU0_2PI = 2e-7  # mu0 / (2 pi), H/m

YG = -2.0  # ground-plane surface
C1 = np.array([-1.2, YG + 1.7, 0.0])  # conductor 1
C2_X = 1.2
C2_H0, C2_H1 = 1.3, 0.5  # conductor 2 height above the plane
WIRE_R = 0.2
X_LIM = 7.5
Y_TOP = 3.2


# ------------------------------------------------------------------ helpers
class Base(Scene):
    caption_mob = None

    def say(self, text, extra=()):
        """Swap the bottom caption, slowly."""
        new = S.caption(text)
        if self.caption_mob is not None:
            self.play(FadeOut(self.caption_mob), run_time=0.8)
        self.play(FadeIn(new, run_time=S.FADE), *extra)
        self.caption_mob = new

    def end(self):
        self.wait(2)
        self.play(FadeOut(Group(*self.mobjects)), run_time=S.FADE)


def arrow_head(point, direction, color, size=0.14, opacity=1.0):
    d = np.array(direction, dtype=float)
    d /= np.linalg.norm(d) + 1e-12
    tri = Triangle(color=color, fill_color=color, fill_opacity=opacity, stroke_width=0).scale(size / 2)
    return tri.rotate(np.arctan2(d[1], d[0]) - PI / 2).move_to(point)


def wire(center, r=WIRE_R):
    return Circle(radius=r, stroke_width=0, fill_color=S.COPPER, fill_opacity=1).move_to(center)


def dot_symbol(center, color, r=0.13, sw=2.5):
    """Out of the page."""
    return VGroup(Circle(radius=r, color=color, stroke_width=sw).move_to(center), Dot(center, radius=r * 0.3, color=color))


def cross_symbol(center, color, r=0.13, sw=2.5):
    """Into the page."""
    k = r * 0.7
    c = np.array(center)
    return VGroup(
        Circle(radius=r, color=color, stroke_width=sw).move_to(c),
        Line(c + [-k, -k, 0], c + [k, k, 0], color=color, stroke_width=sw),
        Line(c + [-k, k, 0], c + [k, -k, 0], color=color, stroke_width=sw),
    )


def ground_plane():
    g = Rectangle(width=2 * X_LIM, height=0.35, stroke_width=0, fill_color=S.METAL, fill_opacity=1)
    g.move_to([0, YG - 0.175, 0])
    lab = S.T("ground plane", 24).move_to([5.3, YG - 0.55, 0])
    return VGroup(g, lab)


def conductor_labels(c2):
    return VGroup(
        S.bg(S.T("conductor 1", 26)).next_to(C1, LEFT, buff=0.3),
        S.bg(S.T("conductor 2", 26)).next_to(c2, RIGHT, buff=0.3),
    ).set_z_index(5)


# ------------------------------------------------------------------ E lines
def e_field(p):
    qi = np.array([C1[0], 2 * YG - C1[1], 0.0])
    d1, d2 = p - C1, p - qi
    return d1 / (d1 @ d1) - d2 / (d2 @ d2)


def trace_e_lines(c2, n_lines=40):
    out = []
    for phi in np.linspace(0, TAU, n_lines, endpoint=False) + PI / n_lines:
        p = C1 + (WIRE_R + 0.02) * np.array([np.cos(phi), np.sin(phi), 0])
        pts, end = [p.copy()], "out"
        for _ in range(3000):
            e = e_field(p)
            p = p + 0.025 * e / np.linalg.norm(e)
            pts.append(p.copy())
            if p[1] <= YG:
                pts[-1][1] = YG
                end = "ground"
                break
            if np.linalg.norm(p - c2) < WIRE_R:
                end = "c2"
                break
            if abs(p[0]) > X_LIM or p[1] > Y_TOP + 1.5:
                break
        out.append((np.array(pts), end))
    return out


# ------------------------------------------------------------------ B lines
H1 = C1[1] - YG
DU = 0.09
U_VALUES = np.arange(DU, 1.6, DU)


def psi(p):
    qi = np.array([C1[0], 2 * YG - C1[1], 0.0])
    return np.log(np.linalg.norm(p - qi) / np.linalg.norm(p - C1))


def b_line(u, linked):
    r = H1 / np.sinh(u)
    cy = YG + H1 / np.tanh(u)
    op = 1.0 if linked else 0.3
    c = Circle(radius=r, stroke_color=S.H_COLOR, stroke_width=3.2 if linked else 2.0, stroke_opacity=op)
    grp = VGroup(c.move_to([C1[0], cy, 0]))
    left = np.array([C1[0] - r, cy, 0])
    if abs(left[0]) < X_LIM and left[1] < Y_TOP:
        # current out of the page -> B anticlockwise -> downward at the left-most point
        grp.add(arrow_head(left, DOWN, S.H_COLOR, opacity=op))
    return grp


# ================================================================== 1
class CommonImpedanceCoupling(Base):
    """Two circuits share a return conductor of impedance Z_c."""

    def construct(self):
        yt, yb = 1.7, -1.3
        xs, x1, x2 = -5.0, -1.2, 3.4
        zx0, zx1 = -3.8, -2.5

        def block(x, label, w=2.0):
            r = RoundedRectangle(corner_radius=0.12, width=w, height=1.3, stroke_color=S.INK, stroke_width=2.5,
                                 fill_color=S.DIELECTRIC, fill_opacity=1).move_to([x, 0.2, 0])
            return VGroup(r, S.T(label, 28).move_to(r))

        supply = block(xs, "Supply", 1.7)
        ckt1 = block(x1, "Circuit 1")
        ckt2 = block(x2, "Circuit 2")
        cu = dict(color=S.COPPER, stroke_width=5)
        wires = VGroup(
            Line([xs, 0.85, 0], [xs, yt, 0], **cu), Line([xs, yt, 0], [x2, yt, 0], **cu),
            Line([x1, yt, 0], [x1, 0.85, 0], **cu), Line([x2, yt, 0], [x2, 0.85, 0], **cu),
            Line([xs, -0.45, 0], [xs, yb, 0], **cu), Line([x1, -0.45, 0], [x1, yb, 0], **cu),
            Line([x2, -0.45, 0], [x2, yb, 0], **cu),
            Line([xs, yb, 0], [zx0, yb, 0], **cu), Line([zx1, yb, 0], [x2, yb, 0], **cu),
        )
        zig = VMobject(stroke_color=S.INK, stroke_width=4).set_points_as_corners(
            [[zx0, yb, 0]]
            + [[zx0 + (i + 0.5) * (zx1 - zx0) / 6, yb + (0.18 if i % 2 == 0 else -0.18), 0] for i in range(6)]
            + [[zx1, yb, 0]]
        )
        zlab = S.M(r"Z_c", size=36).next_to(zig, DOWN, buff=0.2)
        self.play(FadeIn(VGroup(supply, ckt1, ckt2, wires, zig, zlab)), run_time=1.5)
        self.say(r"Both circuits return their current through a common conductor of impedance $Z_c$.")
        self.wait(S.HOLD)

        # return current i_1 flows from circuit 1 back through Z_c
        t = ValueTracker(0)
        cur_arrow = Arrow([x1 - 0.2, yb + 0.35, 0], [zx1 + 0.2, yb + 0.35, 0], buff=0, color=S.INK, stroke_width=4,
                          tip_length=0.18)
        i1 = S.M(r"i_1", size=32).next_to(cur_arrow, UP, buff=0.05)

        ax = Axes(x_range=[0, 4, 1], y_range=[-1, 1, 1], x_length=3.2, y_length=1.0,
                  axis_config={"color": S.MUTED, "include_tip": False, "include_ticks": False}).move_to([x2 + 0.4, -2.5, 0])
        ax_lab = S.M(r"v_2(t)", size=30).next_to(ax, LEFT, buff=0.2)

        def trace():
            tt = t.get_value()
            xs_ = np.linspace(0, tt, 240)
            def v(x):
                ph = x % 1.0 - 0.05
                return 0.9 * np.exp(-ph * 14) * np.cos(ph * 34) if ph > 0 else 0.0
            pts = [ax.c2p(x, v(x)) for x in xs_] if tt > 0 else [ax.c2p(0, 0), ax.c2p(0.001, 0)]
            return VMobject(stroke_color=S.REFLECTED, stroke_width=3).set_points_as_corners(pts)

        tr = always_redraw(trace)
        self.play(GrowArrow(cur_arrow), FadeIn(i1), FadeIn(ax), FadeIn(ax_lab), run_time=S.FADE)
        self.add(tr)
        self.say(r"Each switching edge of $i_1$ develops a voltage across $Z_c$ that circuit 2 also sees.",
                 extra=[t.animate(run_time=S.FADE, rate_func=linear).set_value(0.3)])
        self.play(t.animate.set_value(4.0), run_time=6, rate_func=linear)
        eq = S.bg(S.M(r"v_2 = i_1 Z_c", size=44)).to_corner(UR, buff=0.6)
        self.play(FadeIn(eq), run_time=S.FADE)
        self.say(r"Common-impedance coupling: reduce $Z_c$ or give each circuit its own return.")
        self.wait(S.HOLD + 1)
        self.end()


# ================================================================== 2
class ElectricFieldCoupling(Base):
    """Capacitive coupling between two conductors above a ground plane."""

    def build(self, c2, sign):
        lines, heads, charges = VGroup(), VGroup(), VGroup()
        for pts, end in trace_e_lines(c2):
            hit = end == "c2"
            m = VMobject(stroke_color=S.E_COLOR, stroke_width=3.4 if hit else 2.2, stroke_opacity=1 if hit else 0.75)
            m.set_points_smoothly(pts[:: max(1, len(pts) // 60)].tolist() + [pts[-1].tolist()])
            lines.add(m)
            k = min(len(pts) - 2, max(8, int(len(pts) * 0.45)))
            heads.add(arrow_head(pts[k], sign * (pts[k + 1] - pts[k]), S.E_COLOR))
            if end == "ground":
                charges.add(S.M("-" if sign > 0 else "+", size=24).move_to(pts[-1] + [0, -0.17, 0]))
        charges.add(S.M("+" if sign > 0 else "-", size=36, color=S.BG).move_to(C1))
        q2 = S.M("-" if sign > 0 else "+", size=30, color=S.BG).move_to(c2)
        charges.add(q2)
        return lines, heads, charges

    def construct(self):
        c2 = np.array([C2_X, YG + C2_H0, 0])
        gp = ground_plane()
        w1, w2 = wire(C1), wire(c2)
        labels = conductor_labels(c2)
        self.play(FadeIn(gp), FadeIn(w1), FadeIn(w2), FadeIn(labels), run_time=1.5)

        lines, heads, charges = self.build(c2, +1)
        _, heads_n, charges_n = self.build(c2, -1)
        charges.set_z_index(3)
        self.say(r"Electric field $\vec{E}$ of conductor 1, held at voltage $V_1$ above the ground plane.",
                 extra=[LaggedStart(*[Create(l) for l in lines], lag_ratio=0.03, run_time=3)])
        self.play(FadeIn(heads), FadeIn(charges), run_time=S.FADE)
        self.wait(2)

        cm = S.bg(S.M(r"C_m", size=40, color=S.E_COLOR)).move_to((C1 + c2) / 2 + 0.65 * UP).set_z_index(5)
        self.say(r"Field lines that end on conductor 2 represent the mutual capacitance $C_m$.", extra=[FadeIn(cm)])
        self.wait(S.HOLD)

        eq = S.bg(S.M(r"i_2 = C_m \frac{dV_1}{dt}", size=44)).to_corner(UR, buff=0.6).set_z_index(5)
        self.say(r"When $V_1$ changes, the induced charge on conductor 2 changes, so a current $i_2$ flows.",
                 extra=[FadeIn(eq)])
        for h, q in ((heads_n, charges_n), (heads, charges), (heads_n, charges_n)):
            self.play(Transform(heads, h.copy()), Transform(charges, q.copy().set_z_index(3)), run_time=1.5)
            self.wait(0.8)
        self.wait(2)
        self.end()


# ================================================================== 3
class MagneticFieldCoupling(Base):
    """Inductive coupling: flux of I_1 linking the loop of conductor 2."""

    def construct(self):
        h = ValueTracker(C2_H0)

        def c2():
            return np.array([C2_X, YG + h.get_value(), 0])

        gp = ground_plane()
        w1 = wire(C1)
        w2 = wire(c2())
        w2.add_updater(lambda m: m.move_to(c2()))
        sym = dot_symbol(C1, S.BG, r=0.14).set_z_index(5)
        ret = VGroup()
        for x in np.linspace(-2.4, 2.4, 7):
            dens = H1**2 / (H1**2 + x**2)
            ret.add(cross_symbol([C1[0] + x, YG - 0.18, 0], S.INK, r=0.05 + 0.06 * dens, sw=2))
        lab1 = S.bg(S.M(r"I_1\ \text{(out of page)}", size=30)).move_to(C1 + [-2.4, 0.75, 0]).set_z_index(5)
        lab2 = S.bg(S.T("conductor 2", 26)).set_z_index(5)
        lab2.add_updater(lambda m: m.next_to(c2(), RIGHT, buff=0.3).shift(0.25 * UP))
        self.play(FadeIn(gp), FadeIn(w1), FadeIn(w2), FadeIn(sym), FadeIn(lab1), FadeIn(lab2), run_time=1.5)

        def field():
            pv = psi(c2())
            return VGroup(*[b_line(u, u < pv) for u in U_VALUES])

        static = field()
        self.say(r"Magnetic field $\vec{B}$ of current $I_1$; the return current flows in the ground plane.",
                 extra=[Create(static, run_time=3), FadeIn(ret)])
        self.remove(static)
        b = always_redraw(field)
        self.add(b)
        self.wait(1.5)

        def loop():
            p = c2()
            return Rectangle(width=0.55, height=p[1] - YG, stroke_width=0, fill_color=S.H_COLOR,
                             fill_opacity=0.12).move_to([p[0], (p[1] + YG) / 2, 0])

        la = always_redraw(loop)

        def m_read():
            mv = MU0_2PI * psi(c2()) * 1e9
            return S.bg(S.M(rf"M \approx {mv:.0f}\ \mathrm{{nH/m}}", size=36, color=S.H_COLOR)) \
                .to_corner(UR, buff=0.6).shift(1.0 * DOWN).set_z_index(5)

        eq = S.bg(S.M(r"v_2 = M\,\frac{dI_1}{dt}", size=44)).to_corner(UR, buff=0.6).set_z_index(5)
        mr = always_redraw(m_read)
        self.say(r"The bold lines pass through the loop formed by conductor 2 and the plane.",
                 extra=[FadeIn(la), FadeIn(eq), FadeIn(mr)])
        self.wait(S.HOLD)
        self.say(r"Lowering conductor 2 reduces the loop area, the linked flux and the mutual inductance $M$.")
        self.wait(1)
        self.play(h.animate.set_value(C2_H1), run_time=5, rate_func=smooth)
        self.wait(S.HOLD)
        w2.clear_updaters()
        lab2.clear_updaters()
        self.end()


# ================================================================== 4
class RadiatedCoupling(Base):
    """Far field of a short dipole reaching a receiving antenna."""

    def construct(self):
        src = np.array([-5.4, -0.3, 0])
        rcv = np.array([5.2, -0.3, 0])
        lam = 2.0
        k = TAU / lam
        c = 1.0
        w = k * c
        t = ValueTracker(0)

        def antenna(p):
            return VGroup(
                Line(p + 0.08 * UP, p + 0.9 * UP, color=S.COPPER, stroke_width=7),
                Line(p + 0.08 * DOWN, p + 0.9 * DOWN, color=S.COPPER, stroke_width=7),
                Dot(p, radius=0.07, color=S.INK),
            )

        ant_s, ant_r = antenna(src), antenna(rcv)
        lab_s = S.T("transmitting antenna", 24).next_to(ant_s, UP, buff=0.2)
        lab_r = S.T("receiving antenna", 24).next_to(ant_r, UP, buff=0.2)
        self.play(FadeIn(VGroup(ant_s, ant_r, lab_s, lab_r)), run_time=1.5)

        R0, L0 = 1.0, 0.75
        rays = np.deg2rad([60, 75, 90, 105, 120])  # polar angle from the dipole axis
        radii = np.arange(1.0, 10.2, lam / 8)

        def amp(r, th, tt):
            return 0.0 if r > c * tt else np.sin(th) * np.cos(k * r - w * tt) * R0 / r

        def e_arrows():
            tt = t.get_value()
            g = VGroup()
            for th in rays:
                rh = np.array([np.sin(th), np.cos(th), 0])
                thh = np.array([np.cos(th), -np.sin(th), 0])
                for r in radii:
                    p = src + r * rh
                    if p[0] > rcv[0] - 0.4 or abs(p[1]) > 3.0:
                        continue
                    a = L0 * amp(r, th, tt)
                    if abs(a) < 0.04:
                        continue
                    g.add(Arrow(p - a / 2 * thh, p + a / 2 * thh, buff=0, color=S.E_COLOR, stroke_width=3,
                                tip_length=0.1, max_tip_length_to_length_ratio=0.4))
            return g

        def h_marks():
            tt = t.get_value()
            g = VGroup()
            for r in radii[::2]:
                p = src + r * RIGHT + 1.05 * DOWN
                if p[0] > rcv[0] - 0.4:
                    continue
                f = amp(r, PI / 2, tt)
                if abs(f) < 0.05:
                    continue
                rad = 0.05 + 0.09 * min(abs(f), 1)
                # +phi is into the page here: E along +theta (down) with H into the page gives S outward
                g.add(cross_symbol(p, S.H_COLOR, r=rad) if f > 0 else dot_symbol(p, S.H_COLOR, r=rad))
            return g

        def fronts():
            # thin grey arcs = wavefronts (surfaces of constant phase, at the crests)
            tt = t.get_value()
            g = VGroup()
            for m in range(14):
                r = (w * tt - TAU * m) / k
                if 0.3 < r < 10.6:
                    g.add(Arc(radius=r, start_angle=np.deg2rad(-40), angle=np.deg2rad(80), arc_center=src,
                              stroke_color=S.FAINT, stroke_width=1.8, fill_opacity=0))
            return g

        def received():
            tt = t.get_value()
            r = np.linalg.norm(rcv - src)
            f = amp(r, PI / 2, tt) * r / R0
            return Line(rcv + 0.25 * RIGHT, rcv + 0.25 * RIGHT + 0.8 * f * DOWN, color=S.REFLECTED, stroke_width=9)

        fr, ea, hm, rs = (always_redraw(f) for f in (fronts, e_arrows, h_marks, received))
        self.add(fr, ea, hm, rs)
        self.play(t.animate.set_value(4.0), run_time=4, rate_func=linear)

        legend = VGroup(
            VGroup(Arrow(LEFT * 0.3, RIGHT * 0.3, buff=0, color=S.E_COLOR, stroke_width=3, tip_length=0.12),
                   S.M(r"\vec{E}", size=30)).arrange(RIGHT, buff=0.18),
            VGroup(VGroup(dot_symbol(ORIGIN, S.H_COLOR, 0.09), cross_symbol(ORIGIN, S.H_COLOR, 0.09)).arrange(RIGHT, buff=0.06),
                   S.M(r"\vec{H}\ \text{(out of / into page)}", size=28)).arrange(RIGHT, buff=0.18),
            VGroup(Arrow(LEFT * 0.3, RIGHT * 0.3, buff=0, color=S.POYNTING, stroke_width=4, tip_length=0.14),
                   S.M(r"\vec{S}=\vec{E}\times\vec{H}", size=28)).arrange(RIGHT, buff=0.18),
            VGroup(Arc(radius=0.4, start_angle=-0.5, angle=1.0, stroke_color=S.FAINT, stroke_width=2).scale(0.8),
                   S.T("wavefront", 26)).arrange(RIGHT, buff=0.18),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.16).to_corner(UR, buff=0.4)
        legend.add_to_back(BackgroundRectangle(legend, color=S.BG, fill_opacity=0.92, buff=0.12))
        legend.set_z_index(5)
        s_arrow = Arrow(src + [2.2, -1.75, 0], src + [5.0, -1.75, 0], buff=0, color=S.POYNTING, stroke_width=5,
                        tip_length=0.2)
        self.say(r"$\vec{E}$ and $\vec{H}$ are perpendicular to each other and to the direction of propagation.",
                 extra=[FadeIn(legend), GrowArrow(s_arrow), t.animate(run_time=S.FADE, rate_func=linear).set_value(4 + S.FADE)])
        self.play(t.animate.set_value(10.0), run_time=10 - 4 - S.FADE, rate_func=linear)
        self.say(r"Far field: amplitude $\propto \sin\theta / r$; no conductive path is needed.",
                 extra=[t.animate(run_time=S.FADE, rate_func=linear).set_value(10 + S.FADE)])
        self.play(t.animate.set_value(15.0), run_time=5 - S.FADE, rate_func=linear)
        self.say(r"The incident $\vec{E}$ induces a voltage at the terminals of the receiving antenna.",
                 extra=[t.animate(run_time=S.FADE, rate_func=linear).set_value(15 + S.FADE)])
        self.play(t.animate.set_value(21.0), run_time=6 - S.FADE, rate_func=linear)
        self.end()
