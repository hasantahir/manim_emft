"""ENG3023 Lecture 1, video 1: source, path, receptor.

Render (1080p60):
    uv run manim -qh --format=mp4 eng3023/l1_source_path_receptor.py SourcePathReceptor

Physics notes
-------------
* Capacitive and inductive panels are 2-D cross-sections of an aggressor wire
  above a ground plane. The plane is replaced by its image (method of images):
  E lines are traced numerically from the field of +lambda and its image -lambda;
  B lines are the exact flux contours psi = ln(r_image / r_wire) = const,
  spaced equally in psi so equal flux lies between neighbouring lines.
  The small victim conductor is treated as a probe (its own perturbation of
  the field is neglected).
* Mutual inductance per unit length of the victim loop (victim wire + plane):
  M' = (mu0 / 2 pi) * psi(victim)   [H/m]  -- computed, not typed in.
* Radiated panel: far field of a short vertical dipole,
  E_theta ~ sin(theta) cos(k r - w t) / r,  H_phi = E_theta / eta,
  so E is tangential to the wavefront, H points in/out of the page and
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

# cross-section geometry (scene units)
YG = -2.3  # ground-plane surface
AGG = np.array([-1.2, YG + 1.7, 0.0])  # aggressor wire centre
VIC_X = 1.2
VIC_H0 = 1.3  # victim height above plane
VIC_H1 = 0.5
WIRE_R = 0.2
X_LIM = 7.0
Y_TOP = 3.0


# ------------------------------------------------------------------ helpers
def arrow_head(point, direction, color, size=0.13):
    d = np.array(direction, dtype=float)
    d /= np.linalg.norm(d) + 1e-12
    tri = Triangle(color=color, fill_color=color, fill_opacity=1, stroke_width=0).scale(size / 2)
    tri.rotate(np.arctan2(d[1], d[0]) - PI / 2).move_to(point)
    return tri


def wire(center, color=S.COPPER, r=WIRE_R):
    return Circle(radius=r, color=color, fill_color=color, fill_opacity=1, stroke_width=0).move_to(center)


def dot_symbol(center, color, r=0.13):
    """Field/current out of the page."""
    return VGroup(Circle(radius=r, color=color, stroke_width=2.5).move_to(center), Dot(center, radius=r * 0.3, color=color))


def cross_symbol(center, color, r=0.13):
    """Field/current into the page."""
    k = r * 0.7
    c = np.array(center)
    return VGroup(
        Circle(radius=r, color=color, stroke_width=2.5).move_to(c),
        Line(c + [-k, -k, 0], c + [k, k, 0], color=color, stroke_width=2.5),
        Line(c + [-k, k, 0], c + [k, -k, 0], color=color, stroke_width=2.5),
    )


def ground_plane(label=True):
    g = Rectangle(width=2 * X_LIM + 1, height=0.35, stroke_width=0, fill_color=S.METAL, fill_opacity=1)
    g.move_to([0, YG - 0.175, 0])
    grp = VGroup(g)
    if label:
        grp.add(S.T("ground plane", 20, S.INK).move_to([5.6, YG - 0.17, 0]))
    return grp


# ------------------------------------------------------------------ E lines
def e_field(p, q, sign):
    qi = np.array([q[0], 2 * YG - q[1], 0.0])
    d1 = p - q
    d2 = p - qi
    return sign * (d1 / (d1 @ d1) - d2 / (d2 @ d2))


def trace_e_lines(victim, n_lines=40, sign=1):
    lines = []
    for phi in np.linspace(0, TAU, n_lines, endpoint=False) + PI / n_lines:
        p = AGG + (WIRE_R + 0.02) * np.array([np.cos(phi), np.sin(phi), 0])
        pts = [p.copy()]
        end = "out"
        for _ in range(3000):
            e = e_field(p, AGG, 1)
            p = p + 0.025 * e / np.linalg.norm(e)
            pts.append(p.copy())
            if p[1] <= YG:
                pts[-1][1] = YG
                end = "ground"
                break
            if np.linalg.norm(p - victim) < WIRE_R:
                end = "victim"
                break
            if abs(p[0]) > X_LIM or p[1] > Y_TOP + 1.5:
                break
        lines.append((np.array(pts), end))
    return lines


def build_e_panel(victim, sign):
    """Field lines, arrow heads and charges for aggressor polarity `sign`."""
    lines = trace_e_lines(victim)
    g_lines, g_heads, g_charges = VGroup(), VGroup(), VGroup()
    for pts, end in lines:
        m = VMobject(stroke_color=S.E_COLOR, stroke_width=2.4, stroke_opacity=0.9)
        m.set_points_smoothly(pts[:: max(1, len(pts) // 60)].tolist() + [pts[-1].tolist()])
        g_lines.add(m)
        k = min(len(pts) - 2, max(8, int(len(pts) * 0.45)))
        d = pts[k + 1] - pts[k]
        g_heads.add(arrow_head(pts[k], sign * d, S.E_COLOR))
        if end in ("ground", "victim"):
            sym = "-" if sign > 0 else "+"
            pos = pts[-1] + (np.array([0, -0.16, 0]) if end == "ground" else 0.35 * (pts[-1] - victim))
            if end == "victim":
                pos = victim + 0.12 * (pts[-1] - victim) / (np.linalg.norm(pts[-1] - victim) + 1e-9)
            g_charges.add(S.M(sym, size=26, color=S.BG if end == "victim" else S.INK).move_to(pos))
    agg_sym = "+" if sign > 0 else "-"
    g_charges.add(S.M(agg_sym, size=34, color=S.BG).move_to(AGG))
    return VGroup(g_lines, g_heads, g_charges)


# ------------------------------------------------------------------ B lines
def psi(p):
    qi = np.array([AGG[0], 2 * YG - AGG[1], 0.0])
    return np.log(np.linalg.norm(p - qi) / np.linalg.norm(p - AGG))


H_AGG = AGG[1] - YG
DU = 0.09
U_VALUES = np.arange(DU, 1.6, DU)


def b_circle(u, linked, color=S.H_COLOR):
    r = H_AGG / np.sinh(u)
    cy = YG + H_AGG / np.tanh(u)
    c = Circle(radius=r, stroke_color=color, stroke_width=3.0 if linked else 2.0,
               stroke_opacity=1.0 if linked else 0.35).move_to([AGG[0], cy, 0])
    grp = VGroup(c)
    left = np.array([AGG[0] - r, cy, 0])
    if abs(left[0]) < X_LIM and left[1] < Y_TOP:
        # current out of page -> B counter-clockwise -> downward at the left-most point
        grp.add(arrow_head(left, DOWN, color).set_opacity(1.0 if linked else 0.35))
    return grp


# ------------------------------------------------------------------ scene
class SourcePathReceptor(Scene):
    def construct(self):
        self.intro()
        self.triad()
        self.conducted()
        self.capacitive()
        self.inductive()
        self.radiated()
        self.fixes()
        self.definition()

    # -------------------------------------------------------------- 0
    def intro(self):
        card = S.title_card("Lecture 1", "Source, path, receptor", "The three ingredients of every EMC problem")
        card.move_to(ORIGIN)
        self.play(FadeIn(card, shift=0.3 * UP), run_time=1.2)
        self.wait(1.5)
        self.play(FadeOut(card))

    # -------------------------------------------------------------- 1
    def make_triad(self):
        def box(title, sub):
            r = RoundedRectangle(corner_radius=0.2, width=3.4, height=1.6, stroke_color=S.INK,
                                 stroke_width=2.5, fill_color=S.DIELECTRIC, fill_opacity=1)
            t = VGroup(S.T(title, 30, weight="BOLD"), S.T(sub, 22, S.MUTED)).arrange(DOWN, buff=0.15)
            return VGroup(r, t.move_to(r))

        src = box("Source", "emitter")
        path = box("Coupling path", "conducted or radiated")
        rec = box("Receptor", "victim")
        g = VGroup(src, path, rec).arrange(RIGHT, buff=1.1)
        arrows = VGroup(
            Arrow(src.get_right(), path.get_left(), buff=0.1, color=S.INK, stroke_width=4),
            Arrow(path.get_right(), rec.get_left(), buff=0.1, color=S.INK, stroke_width=4),
        )
        return VGroup(g, arrows)

    def triad(self):
        tri = self.make_triad()
        self.play(LaggedStart(*[FadeIn(m, shift=0.2 * UP) for m in tri[0]], lag_ratio=0.4), run_time=2)
        self.play(GrowArrow(tri[1][0]), GrowArrow(tri[1][1]))
        ex = VGroup(
            S.lines("e.g. a clock line, a phone,", "a switching power supply", color=S.MUTED).next_to(tri[0][0], DOWN, buff=0.35),
            S.lines("e.g. a radio receiver,", "aircraft avionics", color=S.MUTED).next_to(tri[0][2], DOWN, buff=0.35),
        )
        self.play(FadeIn(ex))
        cap = S.caption("Interference needs all three. Break any one link and the problem disappears.")
        self.play(FadeIn(cap))
        self.wait(2.5)
        q = S.T("How does energy get from source to receptor?", 34, weight="BOLD").to_edge(UP, buff=0.8)
        self.play(FadeIn(q))
        self.wait(1.5)
        self.play(FadeOut(VGroup(tri, ex, cap, q)))

    # -------------------------------------------------------------- 2
    def conducted(self):
        head = S.section_label("Path 1 · Conducted")
        self.play(FadeIn(head))
        # supply on the left, source and victim share the return conductor
        yt, yb = 1.6, -1.6
        xs, xa, xv = -5.0, -1.2, 3.4
        def block(x, name, w=1.9):
            r = RoundedRectangle(corner_radius=0.15, width=w, height=1.4, stroke_color=S.INK, stroke_width=2.5,
                                 fill_color=S.DIELECTRIC, fill_opacity=1).move_to([x, 0, 0])
            return VGroup(r, S.T(name, 26, weight="BOLD").move_to(r))
        supply = block(xs, "Supply", 1.7)
        src = block(xa, "Source")
        vic = block(xv, "Victim")
        wires = VGroup(
            Line([xs, 0.7, 0], [xs, yt, 0]), Line([xs, yt, 0], [xv, yt, 0]),
            Line([xa, yt, 0], [xa, 0.7, 0]), Line([xv, yt, 0], [xv, 0.7, 0]),
            Line([xs, -0.7, 0], [xs, yb, 0]), Line([xa, -0.7, 0], [xa, yb, 0]),
            Line([xv, -0.7, 0], [xv, yb, 0]),
        ).set_color(S.COPPER).set_stroke(width=5)
        # shared return with impedance Z between source and supply
        zx0, zx1 = -3.7, -2.5
        zig = VMobject(stroke_color=S.INK, stroke_width=4).set_points_as_corners(
            [[zx0, yb, 0]] + [[zx0 + (i + 0.5) * (zx1 - zx0) / 6, yb + (0.18 if i % 2 == 0 else -0.18), 0] for i in range(6)]
            + [[zx1, yb, 0]]
        )
        ret = VGroup(Line([xs, yb, 0], [zx0, yb, 0]), Line([zx1, yb, 0], [xv, yb, 0])).set_color(S.COPPER).set_stroke(width=5)
        zlab = S.M(r"Z_\text{shared}", size=30).next_to(zig, DOWN, buff=0.2)
        self.play(FadeIn(supply), FadeIn(src), FadeIn(vic), Create(wires), Create(ret), Create(zig), FadeIn(zlab))

        # switching current pulses from the source return through Z
        t = ValueTracker(0)
        def pulse():
            ph = (t.get_value() % 1.0)
            x = xa + (zx1 - 0.2 - xa) * ph
            return Dot([x, yb, 0], radius=0.11, color=S.REFLECTED).set_glow_factor(0)
        pd = always_redraw(pulse)
        # victim's ground reference: v = i * Z_shared spikes each time the source switches
        ax = Axes(x_range=[0, 4, 1], y_range=[-1, 1, 1], x_length=3.0, y_length=0.8,
                  axis_config={"color": S.MUTED, "include_tip": False, "include_ticks": False}).move_to([xv + 0.6, -2.45, 0])
        ax_lab = S.T("victim ground voltage", 20, S.MUTED).next_to(ax, LEFT, buff=0.2)
        def bounce():
            tt = t.get_value()
            xs_ = np.linspace(max(0, tt - 4), tt, 200)
            ys = [0.9 * np.exp(-((x % 1.0) - 0.05) * 18) * np.cos(((x % 1.0) - 0.05) * 40) if (x % 1.0) > 0.05 else 0 for x in xs_]
            pts = [ax.c2p(x - max(0, tt - 4), y) for x, y in zip(xs_, ys)]
            return VMobject(stroke_color=S.REFLECTED, stroke_width=3).set_points_as_corners(pts)
        bc = always_redraw(bounce)
        self.add(pd)
        self.play(FadeIn(ax), FadeIn(ax_lab))
        self.add(bc)
        cap = S.caption("The source current returns through a shared impedance, so the victim's ground moves by i·Z.")
        self.play(FadeIn(head), t.animate.set_value(2.0), run_time=2.5, rate_func=linear)
        self.play(FadeIn(cap), t.animate.set_value(4.5), run_time=3.5, rate_func=linear)
        self.wait(0.5)
        self.play(FadeOut(VGroup(supply, src, vic, wires, ret, zig, zlab, ax, ax_lab, cap, head)), FadeOut(pd), FadeOut(bc))

    # -------------------------------------------------------------- 3
    def capacitive(self):
        head = S.section_label("Path 2 · Capacitive (electric field)")
        gp = ground_plane()
        victim = np.array([VIC_X, YG + VIC_H0, 0])
        agg = wire(AGG)
        vic = wire(victim)
        labels = VGroup(
            S.bg(S.T("aggressor", 22)).next_to(AGG, LEFT, buff=0.35),
            S.bg(S.T("victim", 22)).next_to(victim, RIGHT, buff=0.3),
        ).set_z_index(5)
        self.play(FadeIn(head), FadeIn(gp), FadeIn(agg), FadeIn(vic))
        self.play(FadeIn(labels))
        pos = build_e_panel(victim, +1)
        neg = build_e_panel(victim, -1)
        self.play(LaggedStart(*[Create(l) for l in pos[0]], lag_ratio=0.04), run_time=2.5)
        self.play(FadeIn(pos[1]), FadeIn(pos[2]))
        cm = S.bg(S.M(r"C_m", size=36, color=S.E_COLOR)).move_to((AGG + victim) / 2 + 0.6 * UP).set_z_index(5)
        cap = S.caption("A few E-field lines from the aggressor end on the victim: a mutual capacitance Cₘ.")
        self.play(FadeIn(cm), FadeIn(cap))
        self.wait(2)
        eq = S.M(r"i_\text{victim} = C_m\,\frac{dV}{dt}", size=40).to_corner(UR, buff=0.6)
        cap2 = S.caption("When the aggressor switches, the victim's charge must follow, so a noise current flows.")
        eq = S.bg(eq).set_z_index(5)
        self.play(FadeOut(cap), FadeIn(cap2), FadeIn(eq))
        cur = pos
        for nxt in (neg, pos, neg):
            self.play(Transform(cur[1], nxt[1]), Transform(cur[2], nxt[2]), run_time=0.8)
            self.wait(0.3)
        self.wait(1.5)
        self.play(FadeOut(VGroup(cur, cm, cap2, eq, labels, head)))
        self.panel = VGroup(gp, agg, vic)
        self.victim = victim

    # -------------------------------------------------------------- 4
    def inductive(self):
        gp, agg, vic = self.panel
        head = S.section_label("Path 3 · Inductive (magnetic field)")
        sym = dot_symbol(AGG, S.BG, r=0.14).set_z_index(5)
        h = ValueTracker(VIC_H0)

        def victim_pos():
            return np.array([VIC_X, YG + h.get_value(), 0])

        vic.add_updater(lambda m: m.move_to(victim_pos()))

        def field():
            pv = psi(victim_pos())
            return VGroup(*[b_circle(u, u < pv) for u in U_VALUES])

        b = always_redraw(field)
        # return current in the plane, density ~ h / (h^2 + x^2), into the page
        ret = VGroup()
        for x in np.linspace(-2.4, 2.4, 7):
            dens = H_AGG**2 / (H_AGG**2 + x**2)
            ret.add(cross_symbol([AGG[0] + x, YG - 0.18, 0], S.INK, r=0.06 + 0.06 * dens))
        lab = VGroup(
            S.bg(S.T("current I, out of page", 20)).move_to(AGG + [-2.6, 0.9, 0]),
            S.T("return current in the plane, into page", 20, S.INK).move_to([AGG[0], YG - 0.62, 0]),
        ).set_z_index(5)
        self.play(FadeIn(head), FadeIn(sym), FadeIn(lab), FadeIn(ret))
        self.play(Create(b), run_time=2.5)

        def loop_area():
            p = victim_pos()
            return Rectangle(width=0.5, height=p[1] - YG, stroke_width=0, fill_color=S.H_COLOR,
                             fill_opacity=0.12).move_to([p[0], (p[1] + YG) / 2, 0])

        la = always_redraw(loop_area)
        loop_lab = S.bg(S.lines("victim loop", "(wire + plane)", size=20)).set_z_index(5)
        loop_lab.add_updater(lambda m: m.next_to(victim_pos(), RIGHT, buff=0.45).shift(0.3 * DOWN))

        def m_readout():
            mv = MU0_2PI * psi(victim_pos()) * 1e9
            t = S.bg(S.T(f"M ≈ {mv:.0f} nH/m", 30, S.H_COLOR, weight="BOLD"))
            return t.to_corner(UR, buff=0.6).shift(0.9 * DOWN).set_z_index(5)

        eq = S.bg(S.M(r"v_\text{victim} = M\,\frac{dI}{dt}", size=40)).to_corner(UR, buff=0.6).set_z_index(5)
        mr = always_redraw(m_readout)
        cap = S.caption("The bold B lines thread the victim loop. Changing I changes that flux and induces a voltage.")
        self.play(FadeIn(la), FadeIn(loop_lab), FadeIn(eq), FadeIn(mr), FadeIn(cap))
        self.wait(3)
        cap2 = S.caption("Route the victim closer to the plane: smaller loop, less linked flux, less noise.")
        self.play(FadeOut(cap), FadeIn(cap2))
        self.play(h.animate.set_value(VIC_H1), run_time=3, rate_func=smooth)
        self.wait(2)
        vic.clear_updaters()
        loop_lab.clear_updaters()
        self.play(FadeOut(VGroup(gp, agg, vic, sym, b, ret, lab, la, loop_lab, eq, mr, cap2, head)))

    # -------------------------------------------------------------- 5
    def radiated(self):
        head = S.section_label("Path 4 · Radiated (electromagnetic wave)")
        src = np.array([-5.4, -0.5, 0])
        rcv = np.array([5.2, -0.5, 0])
        lam = 2.0
        k = TAU / lam
        c = 1.2  # wave speed in scene units per second
        w = k * c
        t = ValueTracker(0)

        def antenna(p):
            return VGroup(
                Line(p + 0.08 * UP, p + 0.9 * UP, color=S.COPPER, stroke_width=7),
                Line(p + 0.08 * DOWN, p + 0.9 * DOWN, color=S.COPPER, stroke_width=7),
                Dot(p, radius=0.07, color=S.INK),
            )

        ant_s, ant_r = antenna(src), antenna(rcv)
        lab_s = S.T("source antenna", 20).next_to(ant_s, UP, buff=0.2)
        lab_r = S.T("receptor antenna", 20).next_to(ant_r, UP, buff=0.2)
        self.play(FadeIn(head), FadeIn(ant_s), FadeIn(ant_r), FadeIn(lab_s), FadeIn(lab_r))

        R0, L0 = 1.0, 0.75
        rays = np.deg2rad([60, 75, 90, 105, 120])  # theta measured from the dipole (vertical) axis
        radii = np.arange(1.0, 10.2, lam / 8)

        def amp(r, th, tt):
            if r > c * tt:  # the wave has not arrived yet
                return 0.0
            return np.sin(th) * np.cos(k * r - w * tt) * R0 / r

        def e_arrows():
            tt = t.get_value()
            g = VGroup()
            for th in rays:
                rh = np.array([np.sin(th), np.cos(th), 0])
                thh = np.array([np.cos(th), -np.sin(th), 0])  # theta-hat
                for r in radii:
                    p = src + r * rh
                    if p[0] > rcv[0] - 0.4 or abs(p[1]) > 3.2:
                        continue
                    a = L0 * amp(r, th, tt)
                    if abs(a) < 0.04:
                        continue
                    # E is along theta-hat: tangential to the wavefront
                    g.add(Arrow(p - a / 2 * thh, p + a / 2 * thh, buff=0, color=S.E_COLOR, stroke_width=3,
                                tip_length=0.1, max_tip_length_to_length_ratio=0.4))
            return g

        def h_marks():
            # H along phi-hat (into/out of the page), shown on the broadside ray only, just below it
            tt = t.get_value()
            g = VGroup()
            for r in radii[::2]:
                p = src + r * RIGHT + 1.05 * DOWN
                if p[0] > rcv[0] - 0.4:
                    continue
                f = amp(r, PI / 2, tt)
                if abs(f) < 0.05:
                    continue
                rad = 0.05 + 0.09 * min(abs(f) / (R0 / 1.0), 1)
                # on this side +phi points into the page; E-down with H-in gives S outward
                g.add(cross_symbol(p, S.H_COLOR, r=rad) if f > 0 else dot_symbol(p, S.H_COLOR, r=rad))
            return g

        def crests():
            tt = t.get_value()
            g = VGroup()
            for m in range(0, 14):
                r = (w * tt - TAU * m) / k
                if 0.3 < r < 10.6:
                    g.add(Arc(radius=r, start_angle=np.deg2rad(-40), angle=np.deg2rad(80), arc_center=src,
                              color=S.FAINT, stroke_width=1.5))
            return g

        def receiver_signal():
            tt = t.get_value()
            r = np.linalg.norm(rcv - src)
            f = amp(r, PI / 2, tt) * r / R0  # normalised so the bar is visible
            return Line(rcv + 0.25 * RIGHT, rcv + 0.25 * RIGHT + 0.8 * f * DOWN, color=S.REFLECTED, stroke_width=9)

        cr, ea, hm, rs = (always_redraw(f) for f in (crests, e_arrows, h_marks, receiver_signal))
        self.add(cr, ea, hm, rs)
        self.play(t.animate.set_value(4.0), run_time=4, rate_func=linear)

        legend = VGroup(
            VGroup(Arrow(LEFT * 0.3, RIGHT * 0.3, buff=0, color=S.E_COLOR, stroke_width=3, tip_length=0.12),
                   S.T("E, along the wavefront", 20)).arrange(RIGHT, buff=0.15),
            VGroup(VGroup(dot_symbol(ORIGIN, S.H_COLOR, 0.09), cross_symbol(ORIGIN, S.H_COLOR, 0.09)).arrange(RIGHT, buff=0.06),
                   S.T("H, out of / into the page", 20)).arrange(RIGHT, buff=0.15),
            VGroup(Arrow(LEFT * 0.3, RIGHT * 0.3, buff=0, color=S.POYNTING, stroke_width=3, tip_length=0.12),
                   S.M(r"\mathbf{S}=\mathbf{E}\times\mathbf{H}\ \text{(outward)}", size=24)).arrange(RIGHT, buff=0.15),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.16).to_corner(UR, buff=0.45)
        legend.add_to_back(BackgroundRectangle(legend, color=S.BG, fill_opacity=0.92, buff=0.12))
        legend.set_z_index(5)
        s_arrow = Arrow(src + [2.0, -1.75, 0], src + [5.0, -1.75, 0], buff=0, color=S.POYNTING, stroke_width=5,
                        tip_length=0.2)
        s_lab = S.M(r"\mathbf{S}", size=30, color=S.POYNTING).next_to(s_arrow, DOWN, buff=0.08)
        cap = S.caption("No wire needed: E and H travel together, at right angles, carrying power outward.")
        self.play(FadeIn(legend), FadeIn(cap), GrowArrow(s_arrow), FadeIn(s_lab), t.animate.set_value(7.0), run_time=3, rate_func=linear)
        cap2 = S.caption("The receptor's antenna turns the arriving E field back into a noise voltage.")
        self.play(FadeOut(cap), FadeIn(cap2), t.animate.set_value(8.0), run_time=1, rate_func=linear)
        self.play(t.animate.set_value(12.0), run_time=4, rate_func=linear)
        self.play(FadeOut(VGroup(head, ant_s, ant_r, lab_s, lab_r, legend, cap2, s_arrow, s_lab)), FadeOut(cr), FadeOut(ea), FadeOut(hm), FadeOut(rs))

    # -------------------------------------------------------------- 6
    def fixes(self):
        head = S.section_label("Three ways to fix it")
        tri = self.make_triad().shift(1.2 * UP)
        self.play(FadeIn(head), FadeIn(tri))
        src, path, rec = tri[0]
        label_y = -2.4

        def label(rows, box):
            g = S.lines(*rows, size=22, color=S.TOTAL, weight="BOLD")
            return g.move_to([box.get_center()[0], label_y, 0])

        # 1. slow the edges at the source
        ax = Axes(x_range=[0, 4, 1], y_range=[0, 1.2, 1], x_length=2.6, y_length=0.9,
                  axis_config={"color": S.FAINT, "include_tip": False, "include_ticks": False})
        ax.next_to(src, DOWN, buff=0.5)
        tr = ValueTracker(0.05)

        def clock():
            r = tr.get_value()
            pts = []
            for k0 in range(2):
                b = 2 * k0
                pts += [(b, 0), (b + 0.25, 0), (b + 0.25 + r, 1), (b + 1.25, 1), (b + 1.25 + r, 0), (b + 2, 0)]
            return VMobject(stroke_color=S.INCIDENT, stroke_width=3).set_points_as_corners([ax.c2p(x, y) for x, y in pts])

        ck = always_redraw(clock)
        t1 = label(["1. At the source:", "slow the edges"], src)
        self.play(FadeIn(ax), FadeIn(ck), FadeIn(t1))
        self.play(tr.animate.set_value(0.45), run_time=1.5)

        # 2. shield the path: waves heading for the receptor stop at the metal
        shield = RoundedRectangle(corner_radius=0.25, width=rec.width + 0.5, height=rec.height + 0.5,
                                  stroke_color=S.METAL, stroke_width=12).move_to(rec)
        wc = path.get_center() + 0.2 * DOWN
        waves = VGroup(*[Arc(radius=r, start_angle=-0.45, angle=0.9, arc_center=wc, color=S.REFLECTED, stroke_width=3)
                         for r in (0.6, 0.95, 1.3)]).next_to(path, DOWN, buff=0.35)
        t2 = label(["2. On the path: shield,", "separate, shorten"], path)
        self.play(Create(waves), FadeIn(t2))
        self.play(Create(shield), waves.animate.set_opacity(0.2), run_time=1.5)

        # 3. harden the receptor: series inductor + shunt capacitor low-pass filter
        fx = rec.get_bottom() + 1.0 * DOWN
        filt = VGroup(
            Line(fx + 1.0 * LEFT, fx + 0.5 * LEFT),
            ArcBetweenPoints(fx + 0.5 * LEFT, fx + 0.25 * LEFT, angle=-PI),
            ArcBetweenPoints(fx + 0.25 * LEFT, fx, angle=-PI),
            ArcBetweenPoints(fx, fx + 0.25 * RIGHT, angle=-PI),
            Line(fx + 0.25 * RIGHT, fx + 0.9 * RIGHT),
            Line(fx + 0.6 * RIGHT, fx + 0.6 * RIGHT + 0.3 * DOWN),
            Line(fx + 0.6 * RIGHT + 0.3 * DOWN + 0.2 * LEFT, fx + 0.6 * RIGHT + 0.3 * DOWN + 0.2 * RIGHT),
            Line(fx + 0.6 * RIGHT + 0.42 * DOWN + 0.2 * LEFT, fx + 0.6 * RIGHT + 0.42 * DOWN + 0.2 * RIGHT),
        ).set_stroke(S.INK, width=3)
        t3 = label(["3. At the receptor:", "filter its inputs"], rec)
        self.play(Create(filt), FadeIn(t3), run_time=1.5)
        self.wait(3)
        self.play(FadeOut(VGroup(head, tri, ax, t1, shield, waves, t2, filt, t3)), FadeOut(ck))

    # -------------------------------------------------------------- 7
    def definition(self):
        head = S.T("A system is electromagnetically compatible if it", 34, weight="BOLD")
        items = VGroup(
            S.T("1.  does not cause interference with other systems", 30),
            S.T("2.  is not susceptible to emissions from other systems", 30),
            S.T("3.  does not cause interference with itself", 30),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.35)
        g = VGroup(head, items).arrange(DOWN, aligned_edge=LEFT, buff=0.6).move_to(ORIGIN)
        self.play(FadeIn(head, shift=0.2 * UP))
        self.play(LaggedStart(*[FadeIn(i, shift=0.2 * RIGHT) for i in items], lag_ratio=0.5), run_time=2.5)
        self.wait(3)
        self.play(FadeOut(g))
