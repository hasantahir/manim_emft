"""LaTeX overlays for videos whose 3D layer is rendered in Blender (see blender/).

Each overlay is rendered with a transparent background at the Blender layer's frame rate and keyed to the
same timeline module, then composited on top of the Blender frames:

    uv run manim -qh --transparent --frame_rate 30 eng3023/l6_overlays.py RadiationPatternOverlay
    eng3023/blender/composite_rp.sh
"""

import json
import os
import sys

import numpy as np
from manim import DOWN, RIGHT, UP, Create, DashedLine, FadeIn, VGroup

import style as S
from common import Base
from l6_antennas import polar_curve, polar_grid

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "blender"))
import timeline_rp as TL  # noqa: E402

PROJ = os.environ.get("RP_PROJ", "/tmp/bl/rp_proj.json")


class Timed(Base):
    def until(self, t):
        dt = t - self.renderer.time
        if dt > 1e-3:
            self.wait(dt)


# ================================================================== 55 (overlay)
class RadiationPatternOverlay(Timed):
    """Captions, z label and the dB polar plot for the Blender version of video 55."""

    def construct(self):
        zpos = json.load(open(PROJ))["z_label"]

        def at(m):
            k = min(int(round(self.renderer.time * TL.FPS)), len(zpos) - 1)
            m.move_to([zpos[k][0], zpos[k][1], 0])

        zl = S.M("z", size=30, color=S.MUTED)
        at(zl)
        zl.add_updater(at)
        self.add(zl)

        self.say(r"A short dipole along $z$: in its E-plane the pattern is $\sin^2\theta$, zero along the axis.")
        self.until(4.5)
        self.say(r"In the H-plane, around the axis, it is the same in every direction: a circle.")
        self.until(9.3)
        self.say(r"Sweep the E-plane cut round the axis and it fills a doughnut, $U \propto \sin^2\theta$.")
        self.until(18.6)

        PC, PR = np.array([4.2, 0.4, 0]), 2.2
        rings = polar_grid(PC, PR, rings=(1 / 3, 2 / 3, 1.0), spokes=12)
        rl = VGroup(S.M(r"0\,\mathrm{dB}", size=20, color=S.MUTED).next_to(PC + UP * PR, UP, buff=0.08),
                    *[S.M(t, size=20, color=S.MUTED).next_to(PC + RIGHT * PR * r + DOWN * 0.17, RIGHT, buff=0.05)
                      for r, t in ((2 / 3, r"-10"), (1 / 3, r"-20"))])

        def db(t):
            v = max(np.sin(t) ** 2, 1e-3)
            return max(0.0, 1 + 10 * np.log10(v) / 30)

        dbc = polar_curve(PC, PR, db, S.POYNTING, 4)
        hp = VGroup(*[DashedLine(PC, PC + PR * 1.05 * np.array([np.sin(a), np.cos(a), 0]), color=S.REFLECTED,
                                 stroke_width=2.5) for a in (45 * np.pi / 180, 135 * np.pi / 180)])
        hpl = S.M(r"-3\,\mathrm{dB}:\ 90^\circ", size=26, color=S.REFLECTED).next_to(rings, DOWN, buff=0.15)
        self.say(r"On a decibel polar plot the nulls deepen and the half-power beamwidth reads $90^\circ$.",
                 extra=[FadeIn(rings), FadeIn(rl), Create(dbc)])
        self.play(Create(hp), FadeIn(hpl), run_time=1.2)
        self.until(TL.FADE_OUT[0] - 2.0)
        self.end()
