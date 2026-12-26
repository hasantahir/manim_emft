"""LaTeX overlays for the Blender videos of Tutorial 6 (satellite radio noise and radio astronomy).

    LABELS=/tmp/bl uv run manim -qh --transparent --frame_rate 30 eng3023/t6_overlays.py ConstellationSumOverlay
"""

import math

import numpy as np
from manim import (DOWN, LEFT, RIGHT, UP, Arrow, DashedLine, DoubleArrow, FadeIn, FadeOut, Line, Rectangle, VGroup, VMobject,
                   always_redraw)

import style as S
from overlay import LABEL
from t4_overlays import LAB, T4

AXIS = "#616161"


class T6(T4):
    def card(self, w, h, centre):
        """White card behind a small plot."""
        return Rectangle(width=w, height=h, stroke_color="#B0BEC5", stroke_width=1.5, fill_color=S.BG, fill_opacity=1.0).move_to([*centre, 0])


# ================================================================== T6-1
class SatelliteCableOverlay(T6):
    def construct(self):
        from tl_t6 import Cable as TL

        self.load_labels(f"{LAB}/satellite_cable_labels.json")
        c = TL.CAPS
        self.until(0.3)
        body = self.text(r"electronics", "body", size=32, offset=(0.0, -0.75))
        wing = self.text(r"solar array", "wing", "#FFFFFF", size=34)
        self.say(r"A satellite's power supplies and clocks switch millions of times each second.", extra=[FadeIn(body), FadeIn(wing)])
        self.until(c[1] - 1.0)
        self.drop(body, wing)
        self.until(c[1])
        self.say(r"The switching drives noise current on its cables, at every harmonic of the clock.")
        lab = self._labels

        def dim():
            k = min(int(round(self.now() * self.FPS)), len(lab["a"]) - 1)
            return DoubleArrow([*lab["a"][k], 0], [*lab["b"][k], 0], buff=0, color=LABEL, stroke_width=4, tip_length=0.18)

        d = always_redraw(dim)
        dl = self.text(r"1 m $= \lambda/2$ at 150 MHz", "ab", size=32, back=True, offset=(-1.2, -0.6))
        cur = self.follow(S.bg(S.M("I", size=42, color=S.REFLECTED), 1.0), "cur", (0.1, 0.55))
        self.show(d, dl, cur)
        self.until(TL.PULL[0] - 0.8)
        self.drop(d, dl, cur)
        self.until(c[2])
        self.say(r"At half a wavelength the cable is an efficient antenna, although nobody designed it as one.")
        eh = VGroup(S.bg(S.T(r"$\vec{E}$: along the cable", 34, S.E_COLOR), 1.0), S.bg(S.T(r"$\vec{H}$: around the cable", 34, S.H_COLOR), 1.0))
        eh.arrange(DOWN, aligned_edge=LEFT, buff=0.15).move_to([5.0, 3.1, 0])
        self.show(eh)
        self.until(c[3])
        eq = S.bg(S.M(r"\frac{|\vec{E}|}{|\vec{H}|} = 377\ \Omega, \quad |\vec{E}| \propto \frac{1}{d}", size=38), 1.0).move_to([4.6, 1.75, 0])
        self.say(r"The fields travel outwards together. In space, nothing stands between them and the ground.", extra=[FadeIn(eq)])
        self.until(TL.FADE[0] - 2.0)
        self.end()


# ================================================================== T6-2
class ConstellationSumOverlay(T6):
    X, Y0, Y1 = 4.75, -2.1, 2.6  # level scale: position and ends (0.1 to 100 times the limit)

    def y(self, s):
        return self.Y0 + (math.log10(max(s, 0.1)) + 1) / 3 * (self.Y1 - self.Y0)

    def construct(self):
        from tl_t6 import Sky as TL

        self.load_labels(f"{LAB}/constellation_sum_labels.json")
        tab = {}

        def data():
            """(number in view, total relative to the telescope's limit) at the present frame."""
            k = int(round(self.now() * self.FPS))
            if k not in tab:
                _, up, s = TL.seen(k / self.FPS)
                tab.clear()
                tab[k] = (int(up.sum()), float(s.sum()) / TL.LIMIT)
            return tab[k]

        c = TL.CAPS
        X = self.X
        back = Rectangle(width=4.3, height=7.05, stroke_width=0, fill_color=S.BG, fill_opacity=1.0).move_to([5.0, 0.42, 0])

        def bar():
            s = data()[1]
            h = max(self.y(s) - self.Y0, 0.01)
            col = S.REFLECTED if s > 1 else "#90A4AE"
            return Rectangle(width=0.62, height=h, stroke_width=0, fill_color=col, fill_opacity=1.0).move_to([X, self.Y0 + h / 2, 0])

        b = always_redraw(bar)
        ax = VGroup(Line([X - 0.42, self.Y0, 0], [X - 0.42, self.Y1, 0], color=AXIS, stroke_width=3))
        for v, n in ((0.1, "0.1"), (1, "1"), (10, "10"), (100, "100")):
            yv = self.y(v)
            ax.add(Line([X - 0.54, yv, 0], [X - 0.3, yv, 0], color=AXIS, stroke_width=3),
                   S.T(n, 28, LABEL).move_to([X - 0.65, yv, 0], aligned_edge=RIGHT))
        yl = self.y(1)
        lim = VGroup(DashedLine([X - 0.42, yl, 0], [X + 0.75, yl, 0], color=S.POYNTING, stroke_width=5, dash_length=0.12),
                     S.lines(r"telescope's", r"limit", size=28, color=S.POYNTING, buff=0.08).move_to([X + 0.85, yl, 0], aligned_edge=LEFT))
        head = S.T(r"power at the telescope", 32).move_to([5.0, 3.6, 0])
        num = self.number(lambda: data()[1], [4.55, 3.05, 0], places=1, size=50, unit=r"$\times$ limit")
        self.until(0.3)
        self.add(back)
        self.say(r"One satellite that meets the household limit stays below the telescope's limit.",
                 extra=[FadeIn(m) for m in (b, ax, lim, head)])
        self.add(num)  # its digits change, so it cannot be faded in
        self.until(c[1])
        add = S.T(r"satellites", 32, LABEL).move_to([-5.4, 3.45, 0], aligned_edge=LEFT)
        cnt = self.number(lambda: TL.present(self.now()), [-5.6, 3.45, 0], size=44, color=LABEL)
        self.say(r"Now add the rest of a constellation of 4,408, each one meeting the same limit.", extra=[FadeIn(add)])
        self.add(cnt)
        self.until(c[2])
        seen = self.number(lambda: data()[0], [-5.6, 2.85, 0], size=44, color=S.REFLECTED)
        sl = S.T(r"above the horizon", 32, S.REFLECTED).move_to([-5.4, 2.85, 0], aligned_edge=LEFT)
        hz = self.text(r"horizon", "ring", S.TOTAL, 32, offset=(0.0, -0.35))
        self.say(r"Only those above the horizon count: about 4\%, or 175 on average.", extra=[FadeIn(sl)])
        self.add(seen)
        self.until(TL.CAP[1])
        self.show(hz)
        self.until(c[3])
        over = S.T(r"11 dB over", 34, S.REFLECTED).move_to([X + 0.62, self.y(9.5), 0], aligned_edge=LEFT)
        self.say(r"Together they reach about 14 times the limit, although each one alone is below it.", extra=[FadeIn(over)])
        self.until(TL.FADE[0] - 2.0)
        for g in (num, cnt, seen):
            g[0].clear_updaters()
        self.end()


# ================================================================== T6-3
class BeamCrossingOverlay(T6):
    # plot of the received power against time; 1 is the level from the side (0 dBi). Ends: 0.1 to 10,000
    X0, X1, Y0, Y1 = 0.75, 6.55, -1.95, 2.75

    def y(self, s):
        return self.Y0 + (math.log10(max(s, 0.1)) + 1) / 5 * (self.Y1 - self.Y0)

    def construct(self):
        from tl_t6 import Beam as TL

        self.load_labels(f"{LAB}/beam_crossing_labels.json")
        c = TL.CAPS
        ta, tb = TL.TRACE
        px = lambda t: self.X0 + (t - ta) / (tb - ta) * (self.X1 - self.X0)  # noqa: E731
        ts = np.arange(ta, tb, 1 / 30)
        lv = np.array([TL.level(t) for t in ts]) / (TL.S * 10 ** (-TL.G0 / 10))
        pts = np.array([[px(t), self.y(v), 0] for t, v in zip(ts, lv)])

        def cuts():
            g = VGroup()
            k = int(np.clip((self.now() - ta) * 30, 0, len(ts)))
            bad = lv[:k] > 10
            i = 0
            while i < k:
                if bad[i]:
                    j = i
                    while j < k and bad[j]:
                        j += 1
                    a, b = px(ts[i]), px(ts[j - 1])
                    if b - a > 0.02:
                        g.add(Rectangle(width=b - a, height=self.Y1 - self.Y0, stroke_width=0, fill_color="#CFD8DC", fill_opacity=1.0)
                              .move_to([(a + b) / 2, (self.Y0 + self.Y1) / 2, 0]))
                    i = j
                else:
                    i += 1
            return g

        def trace():
            k = int(np.clip((self.now() - ta) * 30, 2, len(ts)))
            return VMobject(color=S.REFLECTED, stroke_width=6).set_points_as_corners(pts[:k])

        self.until(0.3)
        self.say(r"A radio telescope is a very directional antenna: this is the gain of a 25 m dish at 150 MHz.")
        pk = self.text(r"gain 30 dB, beam 5.4$^\circ$ wide", "peak", S.TOTAL, 32, offset=(2.6, -0.1))
        self.until(3.6)
        self.show(pk, t=0.8)
        self.until(c[1] - 0.9)
        self.drop(pk, t=0.7)
        ax = VGroup(Arrow([self.X0, self.Y0, 0], [self.X1 + 0.35, self.Y0, 0], buff=0, color=AXIS, stroke_width=4, max_tip_length_to_length_ratio=0.03),
                    Line([self.X0, self.Y0, 0], [self.X0, self.Y1, 0], color=AXIS, stroke_width=3))
        for v, n in ((1, "1"), (10, "10"), (100, "100"), (1000, "1000")):
            ax.add(Line([self.X0 - 0.1, self.y(v), 0], [self.X0 + 0.1, self.y(v), 0], color=AXIS, stroke_width=3),
                   S.T(n, 28, LABEL).move_to([self.X0 - 0.2, self.y(v), 0], aligned_edge=RIGHT))
        ax.add(S.T("time", 28, LABEL).move_to([self.X1 + 0.1, self.Y0 - 0.3, 0]))
        head = S.T(r"received power (1 = from the side)", 32).move_to([3.75, 3.35, 0])
        self.until(c[1])
        back = Rectangle(width=7.1, height=6.2, stroke_width=0, fill_color=S.BG, fill_opacity=1.0).move_to([3.5, 0.75, 0])
        self.say(r"A satellite passes. It needs about 7 seconds to cross the beam (shown 4 times faster).",
                 extra=[FadeIn(back), FadeIn(ax), FadeIn(head)])
        self.add(always_redraw(trace))
        self.until(c[2])
        self.say(r"In the beam, the telescope receives 1000 times more power from it than from the side.")
        self.until(c[3])
        self.say(r"More satellites follow, and each crossing spoils the reading again.")
        self.until(c[4])
        cut = always_redraw(cuts).set_z_index(-1)
        back.set_z_index(-2)
        self.add(cut)
        dl = S.T(r"deleted data", 30, LABEL).move_to([3.75, 2.95, 0])
        self.say(r"The spoiled readings are deleted. The more satellites there are, the less time is left.", extra=[FadeIn(dl)])
        self.until(TL.FADE[0] - 2.0)
        self.end()


# ================================================================== T6-4
class DataLossOverlay(T6):
    def construct(self):
        from tl_t6 import Data as TL

        self.load_labels(f"{LAB}/data_loss_labels.json")
        assert round(100 * (1 - TL.arrays()[3].mean())) == 61  # quoted in a caption
        c = TL.CAPS
        ax = self.ticks([(f"f{f}", str(f)) for f in (140, 145, 150, 155, 160)])
        ax += [self.text("MHz", "mhz", size=28), self.text("time", "time", size=28)]
        avg = self.text(r"average over time, enlarged", "avg", size=28)
        self.until(0.3)
        self.say(r"One hour of simulated telescope data. At any one moment, the signal is lost in the noise.",
                 extra=[FadeIn(m) for m in ax + [avg]])
        sig = self.text(r"signal", "sig", S.TOTAL, 32)
        self.until(4.4)
        self.show(sig)
        self.until(c[1] - 0.6)
        self.play(FadeOut(sig), FadeOut(avg), run_time=0.5)
        self.until(c[1])
        self.say(r"Satellites cross the beam. Each one raises a ridge across every frequency.")
        off = self.text(r"average: off the scale", "avg", S.REFLECTED, 28, offset=(0.0, -0.6))
        self.play(FadeIn(off), run_time=0.8)
        self.until(c[2])
        self.say(r"The spoiled data are deleted: here, 61\% of the hour.")
        self.until(TL.CLEAR[1] - 0.6)
        less = self.text(r"average of what is left: noisier", "avg", size=28)
        self.play(FadeOut(off), FadeIn(less), FadeIn(sig), run_time=0.8)
        self.until(c[3])
        rfi = self.text(r"interference", "rfi", S.REFLECTED, 32)
        self.say(r"Some interference is weaker than the noise. It goes unnoticed, so it is not deleted.")
        self.until(TL.RESID[1] - 0.6)
        self.show(rfi)
        self.until(c[4])
        self.say(r"It survives the averaging and looks like a signal. Only the source can prevent this.")
        self.until(TL.FADE[0] - 2.0)
        self.end()
