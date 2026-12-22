"""LaTeX overlays for the Blender versions of the Tutorial 7 videos (Reading a Weak Signal).

    LABELS=/tmp/bl uv run manim -qh --transparent --frame_rate 30 eng3023/t7_overlays.py ShieldFrequencyOverlay
"""

import os
import sys

from manim import DOWN, LEFT, RIGHT, DecimalNumber, FadeIn, FadeOut, Rectangle, VGroup

import style as S
from overlay import LABEL, Timed

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "blender"))

LAB = os.environ.get("LABELS", "/tmp/bl")


class T7(Timed):
    CAPTION_BACK = 1.0

    def text(self, tex, name, color=LABEL, size=30, offset=(0.0, 0.0), back=False):
        m = S.T(tex, size, color)
        return self.follow(S.bg(m, 1.0) if back else m, name, offset)

    def show(self, *mobs, t=1.0):
        self.play(*[FadeIn(m) for m in mobs], run_time=t)

    def drop(self, *mobs, t=0.8):
        self.play(*[FadeOut(m) for m in mobs], run_time=t)

    def readout(self, func, right, size=46, color=S.INK, units=None):
        """Live number whose digits end at `right`. `units`: [(limit, divisor, places, unit), ...]; the first
        entry whose limit exceeds the value is used."""
        x, y = right
        unit_m = [S.T(u[3], size * 0.78, color).move_to([x + 0.16, y, 0], aligned_edge=LEFT) for u in units]

        def pick():
            v = func()
            return v, next((i for i, u in enumerate(units) if abs(v) < u[0]), len(units) - 1)

        # one number per format; only the active one is visible
        nums = [DecimalNumber(1.0, num_decimal_places=u[2], font_size=size, color=color) for u in units]
        g = VGroup(*nums, *unit_m)

        def refresh(m):
            v, k = pick()
            for i, u in enumerate(units):
                if i == k:
                    nums[i].set_value(v / u[1])
                    nums[i].move_to([x, y, 0], aligned_edge=RIGHT)
                nums[i].set_opacity(1.0 if i == k else 0.0)
                unit_m[i].set_opacity(1.0 if i == k else 0.0)

        refresh(g)
        g.refresh = refresh
        return g

    def panel(self, rows, center, width, height):
        """White card with a heading and a live number per row: [(heading, readout group), ...]."""
        r = Rectangle(width=width, height=height, stroke_width=1.5, stroke_color="#BDBDBD", fill_color=S.BG, fill_opacity=1.0)
        return VGroup(r.move_to([*center, 0]), *[m for row in rows for m in row])

    def live(self, *groups):
        """Start updating the readouts (after they have faded in)."""
        for g in groups:
            g.add_updater(lambda m: m.refresh(m))


# ================================================================== T7-4
class ShieldFrequencyOverlay(T7):
    def construct(self):
        from tl_t7 import Shield as TL

        self.load_labels(f"{LAB}/shield_frequency_labels.json")
        c = TL.CAPS
        f = lambda: TL.freq(self.now())
        x, w = 5.25, 3.3
        rows = [(r"frequency", self.readout(f, (5.35, 2.72), units=[(1e3, 1, 0, "Hz"), (1e4, 1e3, 1, "kHz"), (1e9, 1e3, 0, "kHz")])),
                (r"skin depth", self.readout(lambda: 1e3 * TL.skin(f()), (5.35, 1.42), units=[(1, 1, 2, "mm"), (1e9, 1, 1, "mm")])),
                (r"shielding effectiveness", self.readout(lambda: TL.se(f()), (5.35, 0.12), color=S.TOTAL, units=[(10, 1, 1, "dB"), (1e9, 1, 0, "dB")]))]
        heads = [S.T(h, 27, LABEL if i < 2 else S.TOTAL).move_to([x, y, 0]) for i, ((h, _), y) in enumerate(zip(rows, (3.25, 1.95, 0.65)))]
        card = self.panel([(h, r[1]) for h, r in zip(heads, rows)], (x, 1.62), w, 4.0)
        wall = self.text(r"aluminium, 1 mm wall", "wall", LABEL, 28, offset=(0.0, 0.55), back=True)
        self.until(c[0] + 0.2)
        self.say(r"A detector sits inside a hollow aluminium shield. The 50 Hz magnetic field of mains wiring surrounds it.",
                 extra=[FadeIn(card), FadeIn(wall)])
        self.live(*[r[1] for r in rows])
        self.until(3.6)
        fl = self.text(r"$\vec{H}$", "field", S.H_COLOR, 40, back=True)
        self.show(fl)
        self.until(c[1] - 0.9)
        self.drop(wall, fl)
        self.until(c[1])
        self.say(r"Raise the frequency: by Faraday's law, the changing field drives currents round the wall.")
        self.until(c[2])
        self.say(r"The field of these currents opposes the applied field inside and pushes the lines around the shield.")
        self.until(c[3])
        self.say(r"At 100 kHz the wall is several skin depths thick, and almost no field reaches the detector.")
        self.until(c[4])
        self.say(r"The same shield does very little at 40 Hz, so the detection frequency decides whether it helps.")
        self.until(TL.FADE[0] - 2.0)
        self.end()


# ================================================================== T7-3
AMBER_TEXT = "#B45900"  # amber dark enough to read on white


class LoopPickupOverlay(T7):
    def construct(self):
        from tl_t7 import Loop as TL

        self.load_labels(f"{LAB}/loop_pickup_labels.json")
        c = TL.CAPS
        now = self.now
        self.until(c[0] + 0.2)
        ch = self.text(r"wireless charger", "charger", LABEL, 28, offset=(0.0, -1.55), back=True)
        fl = self.text(r"$\vec{H}$", "field", S.H_COLOR, 40, back=True)
        self.say(r"A wireless charger produces an alternating magnetic field at about 100 kHz.", extra=[FadeIn(ch), FadeIn(fl)])
        self.until(c[1] - 1.2)
        self.drop(ch, fl)
        self.until(c[1])
        self.say(r"Part of its flux passes through the loop between the signal wire and its return.")
        x = -5.2
        area = self.readout(lambda: 1e4 * TL.area(now()), (-5.0, 2.72), units=[(1, 1, 2, r"cm$^2$"), (9.95, 1, 1, r"cm$^2$"), (1e9, 1, 0, r"cm$^2$")])
        volt = self.readout(lambda: 1e6 * TL.volts(now()), (-5.0, 1.42), color=AMBER_TEXT, units=[(1, 1, 2, r"\textmu V"), (9.95, 1, 1, r"\textmu V"), (1e9, 1, 0, r"\textmu V")])
        h1, h2 = S.T(r"loop area", 27, LABEL).move_to([x, 3.25, 0]), S.T(r"induced voltage", 27, AMBER_TEXT).move_to([x, 1.95, 0])
        r = self.panel([], (x, 2.27), 3.2, 2.7)
        dl = [self.text(r"detector", "det", LABEL, 28, offset=(0.0, -1.62), back=True), self.text(r"digitiser", "dig", LABEL, 28, offset=(0.0, 0.35), back=True)]
        self.until(10.4)
        self.show(r, h1, area, *dl)
        self.live(area)
        self.until(c[2])
        eq = S.M(r"V = 2\pi f B A", size=42).move_to([-1.3, 3.2, 0])
        S.bg(eq, 1.0)
        self.say(r"The changing flux induces a voltage: 63~\textmu V for 0.1~\textmu T at 100 kHz through 10~cm$^2$.",
                 extra=[FadeIn(h2), FadeIn(volt), FadeIn(eq)])
        self.live(volt)
        self.until(c[3] - 0.9)
        self.drop(*dl)
        self.until(c[3])
        self.say(r"Twist the two wires together: neighbouring half-turns pick up opposite voltages, which cancel.")
        self.until(c[4])
        self.say(r"The pickup falls by 40 dB, although the charger and its field have not changed.")
        self.until(TL.FADE[0] - 2.0)
        self.end()


# ================================================================== T7-2
class PhotomultiplierGainOverlay(T7):
    def construct(self):
        from tl_t7 import Tube as TL

        self.load_labels(f"{LAB}/photomultiplier_labels.json")
        c = TL.CAPS
        now = self.now
        self.until(c[0] + 0.2)
        names = [self.text(r"photocathode", "cathode", LABEL, 27, offset=(0.0, 0.32)), self.text(r"ten dynodes", "dynodes", LABEL, 27, offset=(0.0, 0.32)),
                 self.text(r"anode", "anode", LABEL, 27, offset=(0.0, 0.32))]
        self.say(r"In a photomultiplier tube, a photon frees one electron from the photocathode.", extra=[FadeIn(m) for m in names])
        n = S.M("1", size=50, color=AMBER_TEXT)

        def refresh(m):
            v = int(TL.count(now()))
            tex = f"{v:,}".replace(",", r"\,")
            if getattr(m, "tex", None) != tex:
                m.become(S.M(tex, r"\text{ electron" + ("s}" if v > 1 else "}"), size=46, color=AMBER_TEXT))
                m.tex = tex
            m.move_to([0.0, -2.4, 0])

        refresh(n)
        n.refresh = refresh
        self.until(4.2)
        self.show(n)
        self.live(n)
        self.until(c[1])
        self.say(r"Every electron that strikes a dynode releases about three new ones.")
        self.until(c[2])
        self.say(r"After ten dynodes, one electron has become about 100\,000.")
        self.until(TL.PAN[0] - 1.0)
        n.clear_updaters()
        self.drop(*names, n)
        self.until(c[3])
        self.say(r"The same bead, scanned with 1~nW of light: a photodiode and a 1~M$\Omega$ resistor, then a photomultiplier.")
        a = VGroup(S.T(r"photodiode and 1~M$\Omega$", 28), S.T(rf"signal/noise $= {TL.SNR_PD}$", 28)).arrange(DOWN, buff=0.14)
        b = VGroup(S.T(r"photomultiplier", 28), S.T(rf"signal/noise $= {TL.SNR_PMT}$", 28)).arrange(DOWN, buff=0.14)
        a.move_to([-3.4, 3.53, 0])
        b.move_to([3.3, 3.53, 0])
        self.until(TL.SCAN_PD[0])
        self.show(a)
        self.until(c[4])
        self.say(r"The photomultiplier amplifies before the resistor adds its thermal noise, so the bead is visible.", extra=[FadeIn(b)])
        self.until(TL.FADE[0] - 2.0)
        self.end()


# ================================================================== T7-1
class HotColdPairOverlay(T7):
    def construct(self):
        from tl_t7 import Pair as TL

        self.load_labels(f"{LAB}/hot_cold_labels.json")
        c = TL.CAPS
        now = self.now
        self.until(c[0] + 0.2)
        names = [self.text(r"infrared pulses", "ir", AMBER_TEXT, 28, offset=(1.35, 0.0), back=True),
                 self.text(r"bead, 1~\textmu m", "bead", LABEL, 28, offset=(1.15, 0.0)), self.text(r"microscope objective", "obj", LABEL, 28, offset=(1.75, 0.0))]
        self.say(r"Infrared pulses warm an absorbing bead, and its fluorescence changes by 0.55\%.", extra=[FadeIn(m) for m in names])
        self.until(TL.PAN1[0] - 0.8)
        self.drop(*names)
        self.until(c[1])
        a, b = S.T(r"infrared off", 28), S.T(r"infrared on", 28)
        self.follow(a, "off", (0.0, -0.45))
        self.follow(b, "on", (0.0, -0.45))
        self.say(r"Frames with the infrared off and on look the same: the change is smaller than the noise.")
        self.until(TL.PAN1[1])
        self.show(a, b)
        self.until(TL.PAN2[0] - 0.8)
        self.drop(a, b)
        self.until(c[2])
        self.say(r"Subtraction removes all that the two frames share, but one pair shows only noise.")
        d = self.follow(S.T(r"difference, vertical scale enlarged 90 times", 27), "diff", (0.0, -0.5))
        x = -5.35
        pairs = self.readout(lambda: TL.pairs(now()), (-5.0, 2.72), units=[(1e9, 1, 0, r"")])
        snr = self.readout(lambda: TL.snr(TL.pairs(now())), (-4.85, 1.42), units=[(1, 1, 2, r""), (1e9, 1, 1, r"")])
        r = self.panel([], (x, 2.27), 2.9, 2.7)
        h1, h2 = S.T(r"pairs averaged", 27, LABEL).move_to([x, 3.25, 0]), S.T(r"signal/noise", 27, LABEL).move_to([x, 1.95, 0])
        self.until(TL.SUB[0])
        self.show(d, r, h1, pairs, h2, snr)
        self.live(pairs, snr)
        self.until(c[3])
        self.say(r"Average more pairs: the bead's change stays, while the noise falls as $1/\sqrt{N}$.")
        self.until(c[4] + 1.6)
        self.say(r"After 500 pairs, the bead's change is ten times the noise.")
        self.until(TL.FADE[0] - 2.0)
        self.end()
