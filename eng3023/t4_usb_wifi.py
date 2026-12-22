"""ENG3023 Tutorial 4 (case study): USB 3.0 noise in the 2.4 GHz Wi-Fi band, ~35 s each.

Core concept: noise that falls inside the receiver's own band cannot be filtered
out, so it has to be stopped at the source or along the path, and every decibel
of noise rise is a decibel lost from the link budget.

    uv run manim -qh --format=mp4 eng3023/t4_usb_wifi.py DataSpectrum
    uv run manim -qh --format=mp4 eng3023/t4_usb_wifi.py NoiseFloor
    uv run manim -qh --format=mp4 eng3023/t4_usb_wifi.py ConnectorLeak
    uv run manim -qh --format=mp4 eng3023/t4_usb_wifi.py RangeLoss

Measured levels (noise floor up by nearly 20 dB with a USB 3.0 drive, connector
fixes worth at least 10 dB): Intel, "USB 3.0 Radio Frequency Interference Impact
on 2.4 GHz Wireless Devices", document 327216, 2012.

Models used here
* Random data of bit time T_b: power spectral density proportional to
  T_b sinc^2(pi f T_b), square edges, same voltage swing at both data rates.
* Example link: -60 dBm in a 20 MHz channel over a -95 dBm floor
  (-174 dBm/Hz + 73 dB + 6 dB noise figure).
* Connector leak: 2D model of a long, straight cable shield meeting a flat
  chassis wall at a right angle, driven by the voltage V across the gap at 2.45 GHz.
  Each side of the cable is a 90 degree corner of perfect conductor, for which the
  exact solution is a cylindrical wave, H_z proportional to H0^(2)(kr) and E_phi
  to H1^(2)(kr). The red lines are contours of the stream function of E, so they
  are true field lines. The receiving antenna is drawn but not part of the solution.
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from manim import *  # noqa: E402,F403
from scipy.special import hankel2  # noqa: E402

import style as S  # noqa: E402
from common import Base, heat_image  # noqa: E402

S.setup()

C0 = 299792458.0
F_USB3, F_USB2 = 5.0, 0.48  # Gbit/s


def polyline(xs, ys, color, sw=4, opacity=1.0):
    m = VMobject(stroke_color=color, stroke_width=sw, stroke_opacity=opacity)
    m.set_points_as_corners(np.stack([xs, ys, np.zeros_like(xs)], 1))
    return m


def psd_db(f, rate):
    """Spectral density of random data (f in GHz, rate in Gbit/s), dB relative to 5 Gbit/s at f = 0."""
    lin = (F_USB3 / rate) * np.sinc(f / rate) ** 2
    return 10 * np.log10(lin + 1e-12)


class Plot:
    """Minimal axes in screen coordinates (linear in both variables)."""

    def __init__(self, x0, x1, y0, y1, f0, f1, d0, d1):
        self.x0, self.x1, self.y0, self.y1 = x0, x1, y0, y1
        self.f0, self.f1, self.d0, self.d1 = f0, f1, d0, d1

    def x(self, f):
        return self.x0 + (f - self.f0) / (self.f1 - self.f0) * (self.x1 - self.x0)

    def y(self, d):
        return self.y0 + (d - self.d0) / (self.d1 - self.d0) * (self.y1 - self.y0)

    def axes(self):
        kw = dict(buff=0, color=S.MUTED, stroke_width=3, tip_length=0.18)
        return VGroup(
            Arrow([self.x0, self.y0, 0], [self.x1 + 0.3, self.y0, 0], **kw),
            Arrow([self.x0, self.y0, 0], [self.x0, self.y1 + 0.3, 0], **kw),
        )

    def xticks(self, items, size=24):
        g = VGroup()
        for v, t in items:
            g.add(Line([self.x(v), self.y0, 0], [self.x(v), self.y0 - 0.09, 0], color=S.MUTED, stroke_width=2))
            g.add(S.M(t, size=size, color=S.MUTED).move_to([self.x(v), self.y0 - 0.3, 0]))
        return g

    def yticks(self, vals, size=24):
        g = VGroup()
        for v in vals:
            g.add(Line([self.x0 - 0.09, self.y(v), 0], [self.x0, self.y(v), 0], color=S.MUTED, stroke_width=2))
            lab = S.M(f"{v:g}", size=size, color=S.MUTED)
            g.add(lab.move_to([self.x0 - 0.18 - lab.width / 2, self.y(v), 0]))
        return g

    def band(self, fa, fb, color, opacity=0.25):
        return Rectangle(width=self.x(fb) - self.x(fa), height=self.y1 - self.y0, stroke_width=0, fill_color=color,
                         fill_opacity=opacity).move_to([(self.x(fa) + self.x(fb)) / 2, (self.y0 + self.y1) / 2, 0])


# ================================================================== T4-1
class DataSpectrum(Base):
    """A 5 Gbit/s random bit stream fills DC to 5 GHz, straight across the 2.4 GHz band."""

    def construct(self):
        rng = np.random.default_rng(4)
        bits = rng.integers(0, 2, 60) * 2 - 1
        bits[:8] = [1, -1, 1, 1, -1, -1, 1, -1]
        rate = ValueTracker(F_USB3)

        # ---- waveform, 4 ns window
        WX0, WX1, WY, WA = -5.2, 5.6, 2.75, 0.5
        t = np.linspace(0, 4.0, 1600)

        def wave():
            Tb = 1 / rate.get_value()
            u = t / Tb
            n = np.floor(u).astype(int)
            fr = u - n
            tr = 0.06 / Tb  # 60 ps edges
            prev = bits[np.maximum(n - 1, 0)]
            v = np.where(fr < tr, prev + (bits[n] - prev) * fr / tr, bits[n])
            return polyline(WX0 + (WX1 - WX0) * t / 4.0, WY + WA * v, S.INCIDENT, sw=4)

        taxis = Arrow([WX0, WY - 0.85, 0], [WX1 + 0.3, WY - 0.85, 0], buff=0, color=S.MUTED, stroke_width=3,
                      tip_length=0.18)
        tlab = S.T(r"4 ns", 26, S.MUTED).next_to(taxis, DOWN, buff=0.08).align_to(taxis, RIGHT)
        vlab = S.M("v(t)", size=32).move_to([WX0 - 0.75, WY, 0])
        rlab = S.T(r"5 Gbit/s: $T_b = 0.2$ ns", 30).move_to([WX0, 3.65, 0], aligned_edge=LEFT)
        wv = always_redraw(wave)
        self.play(FadeIn(taxis), FadeIn(tlab), FadeIn(vlab), run_time=1.0)
        self.play(Create(wv), FadeIn(rlab), run_time=1.8)
        self.say(r"A USB 3.0 lane sends 5 billion random-looking bits each second.", hold=1.5)

        # ---- spectrum
        P = Plot(WX0, WX1, -2.45, 1.0, 0, 10, -40, 12)
        f = np.linspace(0.0, 10, 2400)

        def spec():
            return polyline(P.x(f), P.y(np.maximum(psd_db(f, rate.get_value()), -40)), S.REFLECTED, sw=4)

        sp = always_redraw(spec)
        ax = P.axes()
        xt = P.xticks([(0, "0"), (2.45, "2.45"), (5, "5"), (7.5, "7.5"), (10, "10")])
        yt = P.yticks([0, -20, -40])
        xl = S.T(r"GHz", 26, S.MUTED).next_to(ax[0], RIGHT, buff=0.1)
        yl = S.T(r"dB", 26, S.MUTED).move_to([P.x0 - 0.75, P.y1 + 0.1, 0])
        self.say(r"The power of random data spreads over a $\mathrm{sinc}^2$ spectrum, first null at $1/T_b = 5$ GHz.",
                 extra=[FadeIn(ax), FadeIn(xt), FadeIn(yt), FadeIn(xl), FadeIn(yl)])
        self.play(Create(sp), run_time=2.5)
        self.wait(1.0)

        b24 = P.band(2.4, 2.5, S.TOTAL, 0.45)
        l24 = S.bg(S.T(r"2.4 GHz band", 28, S.TOTAL)).move_to([P.x(2.45), P.y1 + 0.3, 0])
        dot = Dot([P.x(2.45), P.y(psd_db(2.45, 5)), 0], radius=0.09, color=S.INK).set_z_index(5)
        dlab = S.bg(S.M(r"-3.7\ \mathrm{dB}", size=34)).next_to(dot, RIGHT, buff=0.25).shift(UP * 0.22)
        self.say(r"The 2.4 GHz radio band lies inside the main lobe, only 3.7 dB below the peak.",
                 extra=[FadeIn(b24), FadeIn(l24)], hold=0.3)
        self.play(FadeIn(dot), FadeIn(dlab), run_time=1.0)
        self.wait(2.0)

        # ---- USB 2.0
        rlab2 = S.T(r"480 Mbit/s: $T_b = 2.1$ ns", 30).move_to(rlab, aligned_edge=LEFT)
        self.say(r"Slow the data to the USB 2.0 rate: the main lobe shrinks away from the band.",
                 extra=[FadeOut(dot), FadeOut(dlab), FadeOut(rlab)])
        self.play(rate.animate.set_value(F_USB2), run_time=4.0, rate_func=smooth)
        d2 = S.bg(S.T(r"at least 10 dB lower in the band", 28)).move_to([P.x(5.4), P.y(3), 0])
        self.play(FadeIn(rlab2), FadeIn(d2), run_time=1.0)
        self.wait(2.0)

        self.play(FadeOut(d2), FadeOut(rlab2), run_time=0.8)
        self.play(rate.animate.set_value(F_USB3), run_time=3.0, rate_func=smooth)
        b5 = P.band(5.15, 5.85, S.TOTAL, 0.25)
        l5 = S.bg(S.T(r"5 GHz Wi-Fi", 28, S.TOTAL)).move_to([P.x(5.65), P.y1 + 0.3, 0])
        self.say(r"The data rate, not a faulty device, puts the noise in the 2.4 GHz band. 5 GHz Wi-Fi sits by the null.",
                 extra=[FadeIn(b5), FadeIn(l5), FadeIn(rlab)], hold=3.5)
        sp.clear_updaters()
        wv.clear_updaters()
        self.end(1.0)


# ================================================================== T4-2
class NoiseFloor(Base):
    """Core concept: in-band noise passes the channel filter together with the signal."""

    def construct(self):
        P = Plot(-5.0, 3.0, -2.2, 3.1, 2.40, 2.475, -105, -45)
        fc, half = 2.437, 0.010
        sig, floor0 = -60.0, -95.0
        rng = np.random.default_rng(7)
        f = np.linspace(2.40, 2.475, 420)
        jitter = [np.convolve(rng.normal(0, 1.5, f.size + 4), np.ones(5) / 2.2, "valid") for _ in range(24)]
        tick = ValueTracker(0.0)
        rise = ValueTracker(0.0)
        filt = ValueTracker(0.0)  # 0: no filter, 1: full filter

        def gain_db():
            # steep-sided channel filter, 60 dB of stop-band rejection
            out = np.clip((np.abs(f - fc) - half - 0.0005) / 0.0025, 0, 1)
            return -60 * out * filt.get_value()

        def noise():
            k = tick.get_value() % 24
            i, w = int(k), k - int(k)
            j = jitter[i] * (1 - w) + jitter[(i + 1) % 24] * w
            return np.maximum(floor0 + rise.get_value() + j + gain_db(), -105)

        def signal():
            edge = np.clip((np.abs(f - fc) - half) / 0.0012, 0, 1)
            return np.maximum(sig - 50 * edge, -105)

        def area(vals, color, op):
            xs, ys = P.x(f), P.y(vals)
            m = VMobject(stroke_width=0, fill_color=color, fill_opacity=op)
            pts = np.stack([np.r_[xs[0], xs, xs[-1], xs[0]], np.r_[P.y0, ys, P.y0, P.y0], np.zeros(f.size + 3)], 1)
            m.set_points_as_corners(pts)
            return m

        nz = always_redraw(lambda: VGroup(area(noise(), S.REFLECTED, 0.35), polyline(P.x(f), P.y(noise()), S.REFLECTED, 3)))
        keep = signal() > -104.9
        sg = VGroup(area(signal(), S.INCIDENT, 0.12), polyline(P.x(f[keep]), P.y(signal()[keep]), S.INCIDENT, 4))
        ax = P.axes()
        xt = P.xticks([(2.40, "2.40"), (2.42, "2.42"), (2.437, "2.437"), (2.46, "2.46")])
        yt = P.yticks([-100, -80, -60])
        xl = S.T(r"GHz", 26, S.MUTED).next_to(ax[0], RIGHT, buff=0.1)
        yl = S.T(r"dBm in 20 MHz", 26, S.MUTED).next_to(ax[1], UP, buff=0.08).shift(RIGHT * 0.5)
        sgl = S.T(r"Wi-Fi signal", 26, S.INCIDENT).move_to([P.x(fc), P.y(-56), 0])
        ticker = Mobject()
        ticker.add_updater(lambda m, dt: tick.increment_value(6 * dt))
        self.add(ticker, tick)
        self.play(FadeIn(ax), FadeIn(xt), FadeIn(yt), FadeIn(xl), FadeIn(yl), run_time=1.2)
        self.play(FadeIn(nz), FadeIn(sg), FadeIn(sgl), run_time=1.2)
        self.say(r"What a Wi-Fi receiver sees: its channel, standing above the noise floor.", hold=1.0)

        # ---- signal-to-noise ratio
        XB = P.x(fc)

        def snr_bar():
            a, b = P.y(floor0 + rise.get_value()) + 0.05, P.y(sig) - 0.05
            return DoubleArrow([XB, a, 0], [XB, b, 0], buff=0, color=S.TOTAL, stroke_width=6, tip_length=0.2)

        bar = always_redraw(snr_bar)
        head = S.T(r"signal-to-noise ratio", 30, S.TOTAL).move_to([5.0, 2.6, 0])
        num = DecimalNumber(35, num_decimal_places=0, font_size=64, color=S.TOTAL).move_to([4.75, 1.95, 0])
        num.add_updater(lambda m: m.set_value(sig - floor0 - rise.get_value()).move_to([4.75, 1.95, 0]))
        unit = S.T(r"dB", 40, S.TOTAL).move_to([5.6, 1.95, 0])
        self.say(r"What matters is the ratio of the two: here 35 dB.",
                 extra=[FadeIn(bar), FadeIn(head), FadeIn(num), FadeIn(unit)], hold=1.5)

        usb = S.T(r"USB 3.0 drive connected", 28, S.REFLECTED).move_to([5.0, 0.9, 0])
        self.say(r"Connect a USB 3.0 drive: the floor rises by up to 20 dB. The signal has not changed.",
                 extra=[FadeIn(usb)])
        self.play(rise.animate.set_value(20.0), run_time=3.5, rate_func=smooth)
        self.wait(2.0)

        # ---- filter
        xs_f = [2.40, fc - half - 0.003, fc - half - 0.0005, fc + half + 0.0005, fc + half + 0.003, 2.475]
        ys_f = [-103, -103, -51, -51, -103, -103]
        fl = polyline(np.array([P.x(v) for v in xs_f]), np.array([P.y(v) for v in ys_f]), S.POYNTING, 5)
        fll = S.T(r"channel filter", 28, S.POYNTING).move_to([5.0, 0.3, 0])
        self.say(r"Try a filter that passes only the channel.", extra=[Create(fl), FadeIn(fll)])
        self.play(filt.animate.set_value(1.0), run_time=2.5, rate_func=smooth)
        self.wait(1.0)
        self.say(r"The noise outside is gone, but the noise inside passes with the signal: still 15 dB.", hold=3.0)
        res = VGroup(S.T(r"In-band noise", 30, bold=True), S.T(r"cannot be filtered out.", 30, bold=True))
        res.arrange(DOWN, buff=0.15).move_to([5.05, -0.85, 0])
        self.say(r"It must be stopped before it reaches the antenna: at the source or along the path.",
                 extra=[FadeIn(res)], hold=3.5)
        ticker.clear_updaters()
        num.clear_updaters()
        for m in (nz, bar):
            m.clear_updaters()
        self.end(0.8)


# ================================================================== T4-3
def leak_field(xs, ys, scale, f0=2.45e9):
    """Phasors of |H_z| and E_phi outside a gap at the origin, driven by the bond voltage.

    xs, ys are screen coordinates measured from the gap, `scale` screen units per metre."""
    X, Y = np.meshgrid(xs, ys)
    kr = 2 * np.pi * f0 / C0 * np.maximum(np.hypot(X, Y) / scale, 2e-3)
    return hankel2(0, kr), hankel2(1, kr)


class ConnectorLeak(Base):
    """A poor bond between connector shell and chassis turns the cable shield into an antenna."""

    def construct(self):
        SC = 33.0  # screen units per metre: 12 cm -> 3.96 units
        XW, YC = -2.9, -1.35  # chassis wall, cable axis
        TOP, BOT, RIGHT_X = 4.0, -2.65, 7.1
        xs, ys = np.linspace(XW, RIGHT_X, 260), np.linspace(BOT, TOP, 180)
        _, E = leak_field(xs - XW, ys - YC, SC)
        rad = np.linspace(0.1, 11.5, 2300)  # radii on screen
        psi = leak_field(rad, np.zeros(1), SC)[0][0] / 1j  # stream function: E lines are its contours
        kr3 = 2 * np.pi * 2.45e9 / C0 * 0.12  # normalise at the antenna, 12 cm away
        psi = psi / abs(hankel2(0, kr3)) * 1.2
        E = E / abs(hankel2(1, kr3)) * 0.55
        levels = [v for v in np.arange(-2.75, 3.0, 0.5)]

        ph = ValueTracker(0.0)
        amp = ValueTracker(0.0)

        th = np.linspace(0, PI, 181)  # angle from the wall, above and below the cable

        def heat():
            c = np.exp(1j * ph.get_value()) * amp.get_value()
            m = np.abs((E * c).real)
            return heat_image(np.clip(m, 0, 1), xs[0], xs[-1], ys[0], ys[-1], c_high=S.E_COLOR, vmin=0, vmax=1,
                              opacity=0.42)

        def flines():
            c = np.exp(1j * ph.get_value()) * amp.get_value()
            v = (psi * c).real
            segs = []
            for lv in levels:  # by symmetry each line is an arc from the wall to the cable
                k = np.nonzero((v[:-1] > lv) != (v[1:] > lv))[0]
                for q in rad[k] + (lv - v[k]) / (v[k + 1] - v[k]) * (rad[1] - rad[0]):
                    pts = np.stack([XW + q * np.sin(th), YC + q * np.cos(th), 0 * th], 1)
                    a, b = pts[:-1], pts[1:]
                    ok = (np.abs(a[:, 1] + b[:, 1] - 2 * YC) > 0.05) & (a[:, 1] < TOP + 0.3) & (a[:, 1] > BOT - 0.3)
                    ok &= a[:, 0] < RIGHT_X + 0.3  # nothing inside the cable or far off screen
                    a, b = a[ok], b[ok]
                    segs.append(np.stack([a, a + (b - a) / 3, a + 2 * (b - a) / 3, b], 1).reshape(-1, 3))
            m = VMobject(stroke_color=S.E_COLOR, stroke_width=2.6)
            if segs:
                m.set_points(np.concatenate(segs))
            return m

        # ---- laptop, port, cable, antenna
        body = Rectangle(width=XW + 7.2, height=TOP - BOT, stroke_width=0, fill_color=S.DIELECTRIC, fill_opacity=1)
        foot = Rectangle(width=14.6, height=1.5, stroke_width=0, fill_color=S.BG, fill_opacity=1)
        foot.move_to([0, BOT - 0.75, 0])
        # field first, so that the metal and every label are drawn over it (zero until amp rises)
        ht = always_redraw(heat)
        fl = always_redraw(flines)
        self.add(ht, fl, foot)
        body.move_to([(XW - 7.2) / 2, (TOP + BOT) / 2, 0])
        wall = Line([XW, BOT, 0], [XW, TOP, 0], color=S.METAL, stroke_width=12)
        shell = Rectangle(width=1.25, height=0.34, stroke_color=S.INK, stroke_width=3, fill_color=S.METAL, fill_opacity=1)
        shell.move_to([XW - 0.55, YC, 0])
        cable = Rectangle(width=RIGHT_X - XW + 0.3, height=0.2, stroke_width=0, fill_color=S.COPPER, fill_opacity=1)
        cable.move_to([XW + 0.2, YC, 0], aligned_edge=LEFT)
        l_body = S.T(r"laptop chassis", 28, S.MUTED).move_to([-5.1, 3.55, 0])
        l_port = S.T(r"USB 3.0 port", 28).next_to(shell, DOWN, buff=0.2).shift(LEFT * 0.7)
        l_cab = S.bg(S.T(r"cable shield", 28, S.COPPER)).move_to([4.9, YC - 0.45, 0])
        YA = YC + 0.12 * SC
        ant = VGroup(Line([XW + 0.06, YA, 0], [XW + 0.75, YA, 0], color=S.TOTAL, stroke_width=10),
                     Dot([XW + 0.8, YA, 0], radius=0.1, color=S.TOTAL))
        l_ant = S.bg(S.T(r"2.4 GHz antenna", 28, S.TOTAL)).next_to(ant, RIGHT, buff=0.25)
        dist = DoubleArrow([XW - 0.35, YC + 0.2, 0], [XW - 0.35, YA, 0], buff=0, color=S.MUTED, stroke_width=3,
                           tip_length=0.16)
        l_dist = S.T(r"12 cm", 26, S.MUTED).next_to(dist, LEFT, buff=0.1)
        l_one = S.T(r"one bond", 26, S.MUTED).next_to(l_port, DOWN, buff=0.1)
        l_four = S.T(r"four bonds", 26, S.MUTED).move_to(l_one)
        self.play(FadeIn(body), FadeIn(wall), FadeIn(shell), FadeIn(cable), FadeIn(l_body), FadeIn(l_port),
                  FadeIn(l_cab), run_time=1.3)
        self.play(FadeIn(ant), FadeIn(l_ant), FadeIn(dist), FadeIn(l_dist), run_time=1.0)
        self.say(r"The connector shell should be joined to the chassis all the way round.", hold=1.5)

        eq = S.M(r"V = j\omega L\, I", size=42).move_to([-5.25, 1.75, 0])
        l_L = S.T(r"$L$: inductance", 26, S.MUTED).next_to(eq, DOWN, buff=0.18)
        l_L2 = S.T(r"of the bond", 26, S.MUTED).next_to(l_L, DOWN, buff=0.1)
        self.say(r"If the bond is poor, noise current through its inductance leaves a voltage between them.",
                 extra=[FadeIn(eq), FadeIn(l_L), FadeIn(l_L2), FadeIn(l_one)], hold=1.5)

        self.say(r"That voltage drives the cable shield as an antenna: $\vec{E}$ spreads out at 2.45 GHz.",
                 extra=[amp.animate.set_value(1.0), ph.animate(rate_func=linear).set_value(0.8 * PI)])
        self.play(ph.animate.set_value(5 * PI), run_time=6, rate_func=linear)

        lab = S.T(r"noise at antenna", 28, S.REFLECTED).move_to([-5.15, 0.15, 0])
        num = DecimalNumber(0, num_decimal_places=0, font_size=48, color=S.REFLECTED).move_to([-5.35, -0.4, 0])
        num.add_updater(lambda m: m.set_value(20 * np.log10(max(amp.get_value(), 1e-3))).move_to([-5.35, -0.4, 0]))
        unit = S.T(r"dB", 34, S.REFLECTED).move_to([-4.6, -0.4, 0])
        self.say(r"Four bonds in parallel instead of one: a quarter of the inductance, a quarter of the voltage.",
                 extra=[FadeIn(lab), FadeIn(num), FadeIn(unit), FadeOut(l_one), FadeIn(l_four), ph.animate(rate_func=linear).set_value(5.8 * PI)])
        self.play(ph.animate(rate_func=linear).set_value(8.8 * PI), amp.animate(rate_func=smooth).set_value(0.25),
                  run_time=4.5)
        self.say(r"The field falls by 12 dB everywhere. The metal was never the weak point: the joint was.",
                 extra=[ph.animate(rate_func=linear).set_value(9.6 * PI)])
        self.play(ph.animate.set_value(12.6 * PI), run_time=4.5, rate_func=linear)
        for m in (ht, fl, num):
            m.clear_updaters()
        self.end(0.6)


# ================================================================== T4-4
class RangeLoss(Base):
    """Decibels of noise become metres of range: 20 dB costs a factor of ten."""

    def construct(self):
        # example link: -60 dBm at 1 m in free space, floor -95 dBm, 15 dB needed
        p1, floor0, need = -60.0, -95.0, 15.0
        P = Plot(-5.0, 4.0, -2.1, 3.1, np.log10(0.3), np.log10(30), -100, -45)
        rise = ValueTracker(0.0)
        level = lambda d: p1 - 20 * np.log10(d)  # noqa: E731
        reach = lambda: 10 ** ((p1 - (floor0 + rise.get_value() + need)) / 20)  # noqa: E731

        ax = P.axes()
        xt = P.xticks([(np.log10(v), f"{v:g}") for v in (0.3, 1, 3, 10, 30)])
        yt = P.yticks([-100, -80, -60])
        xl = S.T(r"distance (m)", 26, S.MUTED).next_to(ax[0], RIGHT, buff=0.12)
        yl = S.T(r"dBm", 26, S.MUTED).next_to(ax[1], UP, buff=0.08)
        self.play(FadeIn(ax), FadeIn(xt), FadeIn(yt), FadeIn(xl), FadeIn(yl), run_time=1.2)
        sline = Line([P.x(np.log10(0.3)), P.y(level(0.3)), 0], [P.x(np.log10(30)), P.y(level(30)), 0],
                     color=S.INCIDENT, stroke_width=5)
        sl = S.T(r"received signal", 28, S.INCIDENT).move_to([P.x(np.log10(0.95)) + 1.0, P.y(-52.5), 0])
        self.say(r"Friis: the received signal falls by 20 dB for every factor of ten in distance.",
                 extra=[Create(sline), FadeIn(sl)], hold=2.0)

        def bands():
            nf = floor0 + rise.get_value()
            g = VGroup()
            g.add(Rectangle(width=P.x1 - P.x0, height=max(P.y(nf) - P.y0, 0.01), stroke_width=0, fill_color=S.REFLECTED,
                            fill_opacity=0.3).move_to([(P.x0 + P.x1) / 2, (P.y0 + P.y(nf)) / 2, 0]))
            g.add(Line([P.x0, P.y(nf), 0], [P.x1, P.y(nf), 0], color=S.REFLECTED, stroke_width=5))
            g.add(DashedLine([P.x0, P.y(nf + need), 0], [P.x1, P.y(nf + need), 0], color=S.TOTAL, stroke_width=4))
            return g

        bd = always_redraw(bands)
        nl = S.T(r"noise floor", 28, S.REFLECTED)
        nl.add_updater(lambda m: m.move_to([P.x1 + 0.15, P.y(floor0 + rise.get_value()), 0], aligned_edge=LEFT))
        tl = S.T(r"needed for data", 28, S.TOTAL)
        tl.add_updater(lambda m: m.move_to([P.x1 + 0.15, P.y(floor0 + rise.get_value() + need), 0], aligned_edge=LEFT))
        self.play(FadeIn(bd), FadeIn(nl), FadeIn(tl), run_time=1.2)

        def marker():
            d = reach()
            px, py = P.x(np.log10(d)), P.y(level(d))
            return VGroup(Dot([px, py, 0], radius=0.11, color=S.INK),
                          DashedLine([px, py, 0], [px, P.y0, 0], color=S.INK, stroke_width=3))

        mk = always_redraw(marker)
        rl = S.T(r"range", 32).move_to([4.75, 3.45, 0])
        num = DecimalNumber(10, num_decimal_places=1, font_size=56, color=S.INK).move_to([4.6, 2.85, 0])
        num.add_updater(lambda m: m.set_value(reach()).move_to([4.6, 2.85, 0]))
        un = S.T(r"m", 40).move_to([5.45, 2.85, 0])
        self.say(r"The link works while the signal stays 15 dB above the noise: here, out to 10 m.",
                 extra=[FadeIn(mk), FadeIn(rl), FadeIn(num), FadeIn(un)], hold=2.0)
        self.say(r"USB 3.0 raises the floor by 20 dB. The range falls by the same factor of ten, to 1 m.")
        self.play(rise.animate.set_value(20.0), run_time=4.5, rate_func=smooth)
        self.wait(2.5)
        self.say(r"A better bonded connector takes 10 dB off the noise: the range grows 3.2 times.")
        self.play(rise.animate.set_value(10.0), run_time=3.5, rate_func=smooth)
        self.wait(1.5)
        res = S.bg(S.M(r"\frac{d_2}{d_1} = 10^{-\Delta N/20}", size=42)).move_to([0.95, 1.95, 0])
        self.say(r"Every decibel of noise removed along the path comes back as range.", extra=[FadeIn(res)], hold=3.5)
        for m in (bd, mk, nl, tl, num):
            m.clear_updaters()
        self.end(0.6)
