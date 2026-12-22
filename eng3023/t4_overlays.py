"""LaTeX overlays for the Blender versions of the Tutorial 4 videos (USB 3.0 meets Wi-Fi).

    LABELS=/tmp/bl uv run manim -qh --transparent --frame_rate 30 eng3023/t4_overlays.py DataSpectrumOverlay
"""

import os
import sys

import numpy as np
from manim import DOWN, LEFT, RIGHT, DecimalNumber, DoubleArrow, FadeIn, FadeOut, Rectangle, VGroup, always_redraw

import style as S
from overlay import LABEL, Timed

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "blender"))

LAB = os.environ.get("LABELS", "/tmp/bl")


class T4(Timed):
    """Tick labels, text that follows a 3D point, and live numbers."""

    CAPTION_BACK = 1.0

    def text(self, tex, name, color=LABEL, size=30, offset=(0.0, 0.0), back=False):
        m = S.T(tex, size, color)
        return self.follow(S.bg(m, 1.0) if back else m, name, offset)

    def ticks(self, items, size=26):
        return [self.label(tex, name, size=size) for name, tex in items]

    def number(self, func, pos, places=0, size=56, color=S.INK, unit=""):
        """A number that follows `func()` with its unit; right edge of the digits at `pos`."""
        num = DecimalNumber(func(), num_decimal_places=places, font_size=size, color=color).move_to(pos, aligned_edge=RIGHT)
        num.add_updater(lambda m: m.set_value(func()).move_to(pos, aligned_edge=RIGHT))
        return VGroup(num, S.T(unit, size * 0.75, color).move_to([pos[0] + 0.18, pos[1], 0], aligned_edge=LEFT))

    def panel(self, head, num):
        """White backing behind a heading and its live number."""
        g = VGroup(head, num)
        r = Rectangle(width=max(g.width, 2.4) + 0.4, height=g.height + 0.35, stroke_width=0, fill_color=S.BG, fill_opacity=1.0)
        return VGroup(r.move_to(g), g)

    def show(self, *mobs, t=1.0):
        self.play(*[FadeIn(m) for m in mobs], run_time=t)

    def drop(self, *mobs, t=0.8):
        self.play(*[FadeOut(m) for m in mobs], run_time=t)


# ================================================================== T4-1
class DataSpectrumOverlay(T4):
    def construct(self):
        from tl_t4 import Spectrum as TL

        self.load_labels(f"{LAB}/data_spectrum_labels.json")
        c = TL.CAPS
        rate = S.T(r"5 Gbit/s: $T_b = 0.2$ ns", 34).move_to([3.0, 3.1, 0])
        self.until(c[0] + 0.2)
        self.say(r"A USB 3.0 lane sends 5 billion random-looking bits each second.", extra=[FadeIn(rate)])
        self.until(c[1] - 0.9)
        self.play(FadeOut(rate), run_time=0.8)
        self.until(c[1])
        self.say(r"The power of random data spreads over a $\mathrm{sinc}^2$ spectrum, first null at $1/T_b = 5$ GHz.")
        ax = self.ticks([("f0", "0"), ("f1", "2.45"), ("f2", "5"), ("f3", "7.5"), ("f4", "10"), ("d0", "-40"),
                         ("d1", "-20"), ("d2", "0")])
        ax += [self.text("GHz", "ghz", size=28, offset=(0.4, -0.05)), self.text("dB", "db", size=28)]
        self.show(*ax)
        self.until(c[2])
        b24 = self.text(r"2.4 GHz band", "b24", S.TOTAL, 32)
        self.say(r"The 2.4 GHz radio band lies inside the main lobe, only 3.7 dB below the peak.", extra=[FadeIn(b24)])
        self.until(TL.MARK[0])
        mk = self.follow(S.bg(S.M(r"-3.7\ \mathrm{dB}", size=38)), "mark", (1.15, 0.45))
        self.show(mk)
        self.until(c[3] - 0.8)
        self.drop(mk)
        self.until(c[3])
        r = [self.text(r"5 Gbit/s", "r1", size=28, offset=(0.55, 0.0)),
             self.text(r"480 Mbit/s", "r0", size=28, offset=(0.8, 0.3))]
        self.say(r"Slow the data to the USB 2.0 rate: the main lobe shrinks away from the band.")
        self.play(FadeIn(r[0]), FadeOut(ax[5]), FadeOut(ax[6]), run_time=1.0)  # the surface grows over these ticks
        self.until(TL.DOWN[1] - 1.0)
        self.show(r[1])
        self.until(c[4])
        b5 = self.text(r"5 GHz Wi-Fi", "b5", S.TOTAL, 32)
        self.say(r"Double the data rate to 10 Gbit/s: now the main lobe covers the 5 GHz Wi-Fi band as well.",
                 extra=[FadeIn(b5)])
        self.until(TL.UP[1] - 1.0)
        self.show(self.text(r"10 Gbit/s", "r2", size=28, offset=(0.75, 0.05)), ax[5], ax[6])
        self.until(c[5])
        self.say(r"The data rate, not a faulty device, decides which radio bands receive the noise.")
        self.until(TL.FADE[0] - 2.0)
        self.end()


# ================================================================== T4-2
class NoiseFloorOverlay(T4):
    def construct(self):
        from tl_t4 import Noise as TL

        self.load_labels(f"{LAB}/noise_floor_labels.json")
        c = TL.CAPS
        ax = self.ticks([("f0", "2.40"), ("f1", "2.42"), ("f2", "2.437"), ("f3", "2.46"), ("d0", "-100"), ("d1", "-80"),
                         ("d2", "-60")])
        ax += [self.text("GHz", "ghz", size=28), self.text(r"dBm in 20 MHz", "dbm", size=28, offset=(0.75, 0.0)),
               self.text(r"time", "time", size=28, offset=(0.3, 0.0))]
        wifi = self.text(r"Wi-Fi signal", "wifi", LABEL, 32)
        self.until(c[0] + 0.2)
        self.say(r"What a Wi-Fi receiver sees: its channel, standing above the noise floor.",
                 extra=[FadeIn(m) for m in ax + [wifi]])
        self.until(c[1])
        snr = lambda: TL.SIG - TL.floor(self.now())  # noqa: E731
        head = S.T(r"signal-to-noise ratio", 32, S.TOTAL).move_to([4.95, 3.35, 0])
        num = self.number(snr, [5.0, 2.65, 0], size=64, color=S.TOTAL, unit="dB")
        self.say(r"What matters is the ratio of the two: here 35 dB.", extra=[FadeIn(head), FadeIn(num)])
        self.until(c[2])
        usb = self.text(r"USB 3.0 drive", "usb", LABEL, 28)
        self.say(r"Connect a USB 3.0 drive: the floor rises by up to 20 dB. The signal has not changed.")
        self.show(usb)
        self.until(c[3])
        fil = self.text(r"channel filter", "filter", S.POYNTING, 32)
        self.say(r"Try a filter that passes only the channel.", extra=[FadeOut(wifi), FadeOut(ax[-1])])
        self.until(TL.FILTER[1] - 0.8)
        self.show(fil)
        self.until(c[4])
        self.say(r"The noise outside is gone, but the noise inside passes with the signal: still 15 dB.")
        self.until(c[4] + 3.0)
        self.until(c[5])
        self.say(r"In-band noise cannot be filtered out. Stop it at the source or along the path.")
        self.until(TL.FADE[0] - 2.0)
        self.end()


# ================================================================== T4-3
class ConnectorLeakOverlay(T4):
    def construct(self):
        from tl_t4 import Leak as TL

        self.load_labels(f"{LAB}/connector_leak_labels.json")
        c = TL.CAPS
        panel = self.text(r"PC back panel", "plate", size=30)
        shell = self.text(r"connector shell", "shell", size=30, back=True)
        self.until(c[0] + 0.2)
        self.say(r"The connector shell should be joined to the chassis all the way round.")
        bond = self.text(r"bond", "bond", size=30, back=True, offset=(-0.9, 0.35))
        self.show(panel, shell)
        self.show(bond)
        self.until(c[1])
        eq = S.bg(S.M(r"V = j\omega L\, I", size=46), 1.0).move_to([4.7, 3.2, 0])
        sub = S.bg(S.T(r"$L$: inductance of the bond", 28, LABEL), 1.0).next_to(eq, DOWN, buff=0.18)
        e = S.bg(S.M(r"\vec{E}", size=42, color=S.E_COLOR), 1.0)
        self.follow(e, "gap", (-0.75, 0.1))
        cur = S.bg(S.M(r"I", size=42, color=S.REFLECTED), 1.0)
        self.follow(cur, "current", (0.55, 0.0))
        self.say(r"With a single bond, noise current through its inductance leaves a voltage across the gap.",
                 extra=[FadeOut(panel), FadeOut(shell), FadeIn(cur)])
        self.show(eq, sub, e)
        self.until(TL.PULL[0] - 0.4)
        self.drop(bond, e, cur, eq, sub)
        self.until(c[2])
        ant = self.text(r"2.4 GHz antenna", "ant", S.TOTAL, 30, back=True, offset=(1.9, 0.1))
        self.say(r"That voltage drives the cable shield as an antenna: $\vec{E}$ and $\vec{H}$ spread out together at 2.45 GHz.")
        lab = self._labels

        def dim():
            k = min(int(round(self.now() * self.FPS)), len(lab["d0"]) - 1)
            a, b = np.array([*lab["d0"][k], 0.0]), np.array([*lab["d1"][k], 0.0])
            return DoubleArrow(a, b, buff=0, color=LABEL, stroke_width=4, tip_length=0.18)

        d = always_redraw(dim)
        dl = self.text(r"12 cm", "dm", size=30, back=True, offset=(-0.65, 0.0))
        eh = VGroup(S.bg(S.T(r"$\vec{E}$: panel to cable", 34, S.E_COLOR), 1.0),
                    S.bg(S.T(r"$\vec{H}$: around the cable", 34, S.H_COLOR), 1.0))
        eh.arrange(DOWN, aligned_edge=LEFT, buff=0.15).move_to([5.2, 3.1, 0])
        self.show(eh)
        self.show(ant, d, dl)
        self.until(TL.PUSH[0] - 0.9)
        self.drop(ant, d, dl, eh)
        self.until(c[3])
        self.say(r"Four bonds in parallel instead of one: a quarter of the inductance, a quarter of the voltage.")
        eq4 = S.bg(S.M(r"L \to \frac{L}{4}", size=46), 1.0).move_to([4.7, 3.0, 0])
        self.until(TL.BONDS[0])
        self.show(eq4)
        self.until(TL.PULL2[0] - 0.4)
        self.drop(eq4)
        self.until(TL.METER[0] - 0.8)
        head = S.T(r"noise at the antenna", 32, S.REFLECTED).move_to([4.9, 3.35, 0])
        val = self.number(lambda: 20 * np.log10(TL.amp(self.now())), [4.95, 2.65, 0], size=64, color=S.REFLECTED, unit="dB")
        meter = self.panel(head, val)
        self.until(c[4])
        self.say(r"Both fields fall by 12 dB everywhere. The metal was never the weak point: the joint was.",
                 extra=[FadeIn(meter), FadeIn(ant)])
        self.until(TL.FADE[0] - 2.0)
        self.end()


# ================================================================== T4-4
class RangeLossOverlay(T4):
    def construct(self):
        from tl_t4 import Range as TL

        self.load_labels(f"{LAB}/range_loss_labels.json")
        c = TL.CAPS
        ax = self.ticks([("m1", "1"), ("m5", "5"), ("m10", "10"), ("p95", "-95"), ("p80", "-80"), ("p60", "-60")])
        ax += [self.text("m", "d", size=28), self.text("dBm", "dbm", size=28)]
        rx = DecimalNumber(TL.P1, num_decimal_places=0, font_size=34, color=S.INK)
        un = S.T("dBm", 32)
        rd = VGroup(rx, un)

        def place(g):
            rx.set_value(TL.P1 - 20 * np.log10(TL.walker(self.now())))
            k = min(int(round(self.now() * self.FPS)), len(self._labels["walk"]) - 1)
            p = self._labels["walk"][k]
            rx.move_to([p[0] - 0.05, p[1], 0], aligned_edge=RIGHT)
            un.move_to([p[0] + 0.05, p[1], 0], aligned_edge=LEFT)

        rd.add_updater(place)
        place(rd)
        self.until(c[0] + 0.2)
        self.say(r"Friis: the received signal falls by 20 dB for every factor of ten in distance.",
                 extra=[FadeIn(m) for m in ax + [rd]])
        self.until(c[1] - 0.8)
        self.drop(rd)
        self.until(c[1])
        reach = lambda: TL.reach(self.now())  # noqa: E731
        head = S.T(r"range", 34, S.TOTAL).move_to([5.45, 3.6, 0])
        num = self.number(reach, [5.65, 3.0, 0], places=1, size=60, color=S.TOTAL, unit="m")
        meter = self.panel(head, num)
        nf = self.text(r"noise floor", "noise", S.INK, 28)
        self.say(r"The link works while the signal stays 15 dB above the noise: here, out to 10 m.", extra=[FadeIn(nf)])
        self.until(TL.CAP[1] - 0.6)
        need = self.text(r"15 dB", "need", S.TOTAL, 28, back=True, offset=(0.55, 0.0))
        self.show(meter, need)
        self.until(c[2])
        self.say(r"USB 3.0 raises the floor by 20 dB. The range falls by the same factor of ten, to 1 m.")
        self.until(c[3])
        self.say(r"A better bonded connector takes 10 dB off the noise: the range grows 3.2 times.")
        self.until(c[4])
        res = S.bg(S.M(r"\frac{d_2}{d_1} = 10^{-\Delta N/20}", size=42)).move_to([-4.9, 3.2, 0])
        self.say(r"Every decibel of noise removed along the path comes back as range.", extra=[FadeIn(res)])
        self.until(TL.FADE[0] - 2.0)
        self.end()
