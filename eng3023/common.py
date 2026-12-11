"""Shared scene helpers for the ENG3023 videos (captions, symbols, crossing counts)."""

import numpy as np
from manim import (
    DOWN,
    PI,
    Circle,
    Dot,
    FadeIn,
    FadeOut,
    Group,
    Line,
    Scene,
    ThreeDScene,
    Triangle,
    VGroup,
)

import style as S


class CaptionMixin:
    caption_mob = None

    def say(self, text, extra=(), hold=0.0):
        """Fade the old caption out, then the new one in (slow, one at a time)."""
        new = S.caption(text)
        if self.caption_mob is not None:
            self.play(FadeOut(self.caption_mob), run_time=0.8)
        if getattr(self, "fixed_caption", False):
            self.add_fixed_in_frame_mobjects(new)
            new.set_opacity(0)
            self.play(new.animate.set_opacity(1), *extra, run_time=S.FADE)
        else:
            self.play(FadeIn(new, run_time=S.FADE), *extra)
        self.caption_mob = new
        if hold:
            self.wait(hold)

    def end(self, pause=2.0):
        self.wait(pause)
        self.play(FadeOut(Group(*self.mobjects)), run_time=S.FADE)


class Base(CaptionMixin, Scene):
    pass


class Base3D(CaptionMixin, ThreeDScene):
    fixed_caption = True


def arrow_head(point, direction, color, size=0.14, opacity=1.0):
    d = np.array(direction, dtype=float)
    d /= np.linalg.norm(d) + 1e-12
    tri = Triangle(color=color, fill_color=color, fill_opacity=opacity, stroke_width=0).scale(size / 2)
    return tri.rotate(np.arctan2(d[1], d[0]) - PI / 2).move_to(point)


def dot_symbol(center, color, r=0.13, sw=2.5):
    """Vector out of the page."""
    return VGroup(Circle(radius=r, color=color, stroke_width=sw).move_to(center), Dot(center, radius=r * 0.3, color=color))


def cross_symbol(center, color, r=0.13, sw=2.5):
    """Vector into the page."""
    k = r * 0.7
    c = np.array(center)
    return VGroup(
        Circle(radius=r, color=color, stroke_width=sw).move_to(c),
        Line(c + [-k, -k, 0], c + [k, k, 0], color=color, stroke_width=sw),
        Line(c + [-k, k, 0], c + [k, -k, 0], color=color, stroke_width=sw),
    )


def points_inside(points, poly):
    """Vectorised even-odd test: which of `points` (N,2+) lie inside polygon `poly` (M,2+)."""
    P = np.asarray(points)[:, :2]
    V = np.asarray(poly)[:, :2]
    x, y = P[:, 0][:, None], P[:, 1][:, None]
    xi, yi = V[:, 0][None, :], V[:, 1][None, :]
    xj, yj = np.roll(V[:, 0], 1)[None, :], np.roll(V[:, 1], 1)[None, :]
    cond = ((yi > y) != (yj > y)) & (x < (xj - xi) * (y - yi) / (yj - yi + 1e-15) + xi)
    return (np.count_nonzero(cond, axis=1) % 2) == 1


def polyline_crossings(path_pts, curve_pts):
    """Signed crossings of a field line with a closed curve: +1 leaving, -1 entering."""
    ins = points_inside(path_pts, curve_pts).astype(int)
    d = np.diff(ins)
    return int(np.sum(d == -1) - np.sum(d == 1))


def live_number(scene, label, fn, places=2, unit=None, size=38, color=None, buff=0.15, suffix=None):
    """A DecimalNumber kept to the right of `label` and updated from fn().

    In a ThreeDScene the digits are re-registered as fixed-in-frame on every
    update, because set_value rebuilds them."""
    from manim import RIGHT, DecimalNumber, VGroup

    num = DecimalNumber(fn(), num_decimal_places=places, unit=unit, font_size=size, color=color or S.INK,
                        group_with_commas=False)
    suf = S.M(suffix, size=size, color=color or S.INK) if suffix else None
    cam = scene.renderer.camera
    fixed = hasattr(cam, "add_fixed_in_frame_mobjects")

    def upd(m):
        m.set_value(fn())
        m.next_to(label, RIGHT, buff=buff)
        if suf is not None:
            suf.next_to(m, RIGHT, buff=0.12)
            suf.align_to(m, DOWN)
        if fixed:
            cam.add_fixed_in_frame_mobjects(m)

    num.add_updater(upd)
    upd(num)
    if suf is None:
        return num
    if fixed:
        cam.add_fixed_in_frame_mobjects(suf)
    return VGroup(num, suf)
