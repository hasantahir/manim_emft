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
    from manim import DOWN, RIGHT, UP, DecimalNumber, VGroup

    num = DecimalNumber(fn(), num_decimal_places=places, unit=unit, font_size=size, color=color or S.INK,
                        group_with_commas=False)
    suf = S.M(suffix, size=size, color=color or S.INK) if suffix else None
    cam = scene.renderer.camera
    fixed = hasattr(cam, "add_fixed_in_frame_mobjects")

    def upd(m):
        m.set_value(fn())
        m.next_to(label, RIGHT, buff=buff)
        if suf is not None:
            suf.next_to(m, RIGHT, buff=0.04 if suffix.startswith("^") else 0.12)
            suf.align_to(m, UP if suffix.startswith("^") else DOWN)
        if fixed:
            cam.add_fixed_in_frame_mobjects(m)

    num.add_updater(upd)
    upd(num)
    if suf is None:
        return num
    if fixed:
        cam.add_fixed_in_frame_mobjects(suf)
    return VGroup(num, suf)


# ------------------------------------------------------------------ potential maps
def heat_image(Z, x0, x1, y0, y1, c_low="#FFFFFF", c_high=None, vmin=None, vmax=None, opacity=1.0):
    """ImageMobject of a scalar grid Z[iy, ix] (iy=0 at the bottom) placed over [x0,x1]x[y0,y1]."""
    from manim import RESAMPLING_ALGORITHMS, ImageMobject, ManimColor

    c_high = c_high or S.REFLECTED
    vmin = np.min(Z) if vmin is None else vmin
    vmax = np.max(Z) if vmax is None else vmax
    t = np.clip((Z - vmin) / (vmax - vmin + 1e-12), 0, 1)[::-1, :, None]
    a = np.array(ManimColor(c_low).to_rgb())[None, None, :]
    b = np.array(ManimColor(c_high).to_rgb())[None, None, :]
    rgb = (1 - t) * a + t * b
    rgb = 1 - opacity * (1 - rgb)  # blend over white
    img = ImageMobject((rgb * 255).astype(np.uint8))
    img.set_resampling_algorithm(RESAMPLING_ALGORITHMS["bilinear"])
    img.stretch_to_fit_width(x1 - x0)
    img.stretch_to_fit_height(y1 - y0)
    img.move_to([(x0 + x1) / 2, (y0 + y1) / 2, 0])
    return img


def contour_segments(Z, xs, ys, level):
    """Marching squares on Z[iy, ix]: list of ((x,y),(x,y)) segments at `level`."""
    segs = []
    ny, nx = Z.shape
    above = Z > level
    for j in range(ny - 1):
        for i in range(nx - 1):
            c = (above[j, i], above[j, i + 1], above[j + 1, i + 1], above[j + 1, i])
            if all(c) or not any(c):
                continue
            pts = []
            corners = [(i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)]
            for k in range(4):
                (ia, ja), (ib, jb) = corners[k], corners[(k + 1) % 4]
                za, zb = Z[ja, ia], Z[jb, ib]
                if (za > level) != (zb > level):
                    f = (level - za) / (zb - za)
                    pts.append((xs[ia] + f * (xs[ib] - xs[ia]), ys[ja] + f * (ys[jb] - ys[ja])))
            if len(pts) == 2:
                segs.append((pts[0], pts[1]))
            elif len(pts) == 4:
                segs.append((pts[0], pts[1]))
                segs.append((pts[2], pts[3]))
    return segs


def contour_mobject(Z, xs, ys, levels, color=None, sw=2.0, opacity=1.0):
    from manim import VMobject

    vm = VMobject(stroke_color=color or S.INK, stroke_width=sw, stroke_opacity=opacity)
    for lv in levels:
        for (a, b) in contour_segments(Z, xs, ys, lv):
            vm.start_new_path(np.array([a[0], a[1], 0.0]))
            vm.add_line_to(np.array([b[0], b[1], 0.0]))
    return vm


def trace_field_line(field, start, step=0.03, nmax=2000, stop=None, sign=1.0):
    """Follow a 2D field (callable p -> vector) from start; stop(p) returns True to end."""
    p = np.array(start, dtype=float)
    pts = [p.copy()]
    for _ in range(nmax):
        v = field(p)
        n = np.linalg.norm(v)
        if n < 1e-9:
            break
        k1 = sign * v / n
        v2 = field(p + 0.5 * step * k1)
        k2 = sign * v2 / (np.linalg.norm(v2) + 1e-12)
        p = p + step * k2
        pts.append(p.copy())
        if stop is not None and stop(p):
            break
    return np.array(pts)


def contour_fast(Z, xs, ys, levels, color=None, sw=2.0, opacity=1.0):
    """Vectorised marching squares: one VMobject of straight segments for all `levels`."""
    from manim import VMobject

    X, Y = np.meshgrid(xs, ys)
    out = []
    for lv in levels:
        a = Z[:-1, :-1] - lv  # (i, j)
        b = Z[:-1, 1:] - lv  # (i+1, j)
        c = Z[1:, 1:] - lv  # (i+1, j+1)
        d = Z[1:, :-1] - lv  # (i, j+1)
        pa = np.stack([X[:-1, :-1], Y[:-1, :-1]], -1)
        pb = np.stack([X[:-1, 1:], Y[:-1, 1:]], -1)
        pc = np.stack([X[1:, 1:], Y[1:, 1:]], -1)
        pd = np.stack([X[1:, :-1], Y[1:, :-1]], -1)
        edges = [(a, b, pa, pb), (b, c, pb, pc), (c, d, pc, pd), (d, a, pd, pa)]
        cross = np.stack([(u > 0) != (v > 0) for u, v, _, _ in edges], -1)  # (ny-1, nx-1, 4)
        pts = np.stack([pu + (u / (u - v + 1e-300))[..., None] * (pv - pu) for u, v, pu, pv in edges], -2)
        n = cross.sum(-1)
        m2 = n == 2
        if np.any(m2):
            cr, pp = cross[m2], pts[m2]
            order = np.argsort(~cr, axis=1, kind="stable")[:, :2]
            p0 = np.take_along_axis(pp, order[:, :1, None], 1)[:, 0]
            p1 = np.take_along_axis(pp, order[:, 1:2, None], 1)[:, 0]
            out.append(np.stack([p0, p1], 1))
        m4 = n == 4
        if np.any(m4):
            pp = pts[m4]
            out.append(np.stack([pp[:, 0], pp[:, 1]], 1))
            out.append(np.stack([pp[:, 2], pp[:, 3]], 1))
    vm = VMobject(stroke_color=color or S.INK, stroke_width=sw, stroke_opacity=opacity)
    if out:
        seg = np.concatenate(out, 0)  # (N, 2, 2)
        p0 = np.concatenate([seg[:, 0], np.zeros((len(seg), 1))], 1)
        p1 = np.concatenate([seg[:, 1], np.zeros((len(seg), 1))], 1)
        quad = np.stack([p0, p0 + (p1 - p0) / 3, p0 + 2 * (p1 - p0) / 3, p1], 1).reshape(-1, 3)
        vm.set_points(quad)
    return vm
