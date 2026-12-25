"""Lines of the calculated return current in the ground plane, for the pictures of Tutorial 5
(eng3023/blender/t5_pictures.py). Each line carries the same share of the current. Needs numpy, contourpy."""

import math

import contourpy
import numpy as np
import return_current as rc

XM = 100.0  # as in boards.py, which needs KiCad to import


def through_current(ix):
    """Current passing between the top edge and each point: its contours are the lines of current."""
    psi = np.vstack([np.zeros((1, ix.shape[1])), np.cumsum(ix.real, axis=0)])
    return rc.X0 + np.arange(rc.NX) + 0.5, rc.Y0 - 0.5 + np.arange(rc.NY + 2.0), psi


def whole_plane_paths(freq, n):
    """Lines of current in the whole plane, each carrying 1/n of it, traced both ways from the middle of the board.
    Each is a list of points (mm), from the chip to the clock."""
    ix, iy, _, _ = rc.solve(freq, False)
    ix, iy = ix.real, iy.real

    def bilinear(a, u, v):
        u, v = min(max(u, 0), a.shape[1] - 1.001), min(max(v, 0), a.shape[0] - 1.001)
        i, j = int(u), int(v)
        f, g = u - i, v - j
        return ((1 - g) * ((1 - f) * a[j, i] + f * a[j, i + 1]) + g * ((1 - f) * a[j + 1, i] + f * a[j + 1, i + 1]))

    def direction(q):
        x, y = q[0] - rc.X0, q[1] - rc.Y0
        v = np.array([bilinear(ix, x - 0.5, y), bilinear(iy, x, y - 0.5)])
        return v / np.hypot(*v)

    x, y, psi = through_current(ix)
    mid = np.argmin(np.abs(x - XM))
    o = []
    for level in (np.arange(n) + 0.5) / n:
        start = np.array([x[mid], np.interp(level, -psi[:, mid], y)])
        halves = []
        for sign, via in ((1, rc.PATH[0]), (-1, rc.PATH[-1])):  # downstream to the clock, upstream to the chip
            q, line = start.copy(), [start]
            for _ in range(1200):
                q = q + sign * 0.25 * direction(q + sign * 0.125 * direction(q))
                line.append(q)
                if math.dist(q, via) < 1.5:
                    break
            halves.append(line)
        whole = halves[1][::-1] + halves[0][1:]
        o.append(np.array(whole[::8] + [whole[-1]]))
    return o


def cut_plane_paths(freq, n):
    """Lines of current in the cut plane, from the contours of the current above each point."""
    x, y, psi = through_current(rc.solve(freq, True)[0])
    gx, gy = np.meshgrid(x, y)
    cut = np.zeros_like(psi, bool)  # below each ground via the sum steps by the full current
    for vx, vy in (rc.PATH[0], rc.PATH[-1]):
        cut |= (np.abs(gx - vx) < 0.6) & (gy > vy - 0.5)
    gen = contourpy.contour_generator(x, y, np.ma.array(psi, mask=cut))
    lines = [q for level in -(np.arange(n) + 0.5) / n for q in gen.lines(level) if len(q) >= 4]
    lines = [q if q[0][0] > q[-1][0] else q[::-1] for q in lines]  # the current returns towards -x
    return [np.vstack([q[::3], q[-1:]]) if len(q) > 60 else q for q in lines]
