"""LaTeX overlays for the videos whose 3D layer is rendered in Blender (blender/).

An overlay is rendered with a transparent background at the Blender frame rate, keyed to the same timeline
module, and composited on top of the Blender frames by blender/composite.sh. Labels that sit on 3D
objects follow screen positions that the Blender script exports (`--project`).
"""

import json

from manim import DOWN, FadeIn, FadeOut, Mobject

import style as S
from common import Base

GRID = "#9E9E9E"  # grid lines: darker than style.FAINT so they survive a projector
LABEL = "#424242"


class Timed(Base):
    """Base for overlays: `until(t)` waits to an absolute time on the shared timeline."""

    FPS = 30
    CAPTION = "#3A3A3A"  # darker than style.MUTED for projection
    CAPTION_BACK = 0.92  # opacity of the white box behind a caption

    def say(self, text, extra=(), hold=0.0):
        new = S.T(r"\mbox{" + text + "}", size=30, color=self.CAPTION)
        if new.width > 13.2:
            new.scale_to_fit_width(13.2)
        new.add_background_rectangle(color=S.BG, opacity=self.CAPTION_BACK, buff=0.1)
        new.to_edge(DOWN, buff=0.35).set_z_index(10)
        if self.caption_mob is not None:
            self.play(FadeOut(self.caption_mob), run_time=0.8)
        self.play(FadeIn(new, run_time=S.FADE), *extra)
        self.caption_mob = new
        if hold:
            self.wait(hold)

    def setup(self):
        # renderer.time only advances at the end of each play/wait, so updaters read this per-frame clock
        self._clock = 0.0
        clock = Mobject()

        def tick(m, dt):
            self._clock += dt

        clock.add_updater(tick)
        self.add(clock)

    def now(self):
        return self._clock

    def until(self, t):
        dt = t - self.renderer.time
        if dt > 1e-3:
            self.wait(dt)
        self._clock = self.renderer.time

    def load_labels(self, path):
        self._labels = json.load(open(path))["labels"]

    def follow(self, mob, name, offset=(0.0, 0.0)):
        """Keep `mob` at the projected screen position of the 3D label point `name`."""
        pts = self._labels[name]

        def at(m):
            k = min(int(round(self.now() * self.FPS)), len(pts) - 1)
            m.move_to([pts[k][0] + offset[0], pts[k][1] + offset[1], 0])

        at(mob)
        mob.add_updater(at)
        return mob

    def label(self, tex, name, color=LABEL, size=32, offset=(0.0, 0.0)):
        return self.follow(S.M(tex, size=size, color=color), name, offset)
