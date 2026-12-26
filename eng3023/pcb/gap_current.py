"""Return current for gaps of 0 to 55 mm in the ground plane: writes slides/utils/live/gapCurrent.ts, the numbers of
the live figure on the slide "A gap in the ground plane" of Tutorial 5. Needs numpy, contourpy. About a minute.

    python3 gap_current.py
"""

import json
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import current_lines as cl
import numpy as np
import return_current as rc

FREQ = 1e8
LENGTHS = (0, 5, 10, 20, 30, 40, 50, 55)  # mm
LINES, POINTS = 10, 41  # each line carries a tenth of the current
XMIN, XMAX = 61, 139  # the part of the board in the figure (mm)
OUT = Path(__file__).resolve().parents[2] / "slides/utils/live/gapCurrent.ts"


def limits(length, cell):
    """Ends of the gap (y in mm), on the grid, with the clock track at y = 28 in its middle as far as the board allows."""
    lo = 2.5 if length == 55 else 28 - length / 2
    lo = np.floor(lo) + 0.5 if cell == 1 else lo
    return float(lo), float(lo + length)


def solve(length, cell):
    rc.D, rc.NX, rc.NY = cell, int(rc.WP / cell), int(rc.HP / cell)
    if length:
        rc.SLOT = (99.0, 101.0, *limits(length, cell))
    return rc.solve(FREQ, length > 0)[2]


def lines(length):
    """The lines of current as arrays of POINTS points, from right to left, with more points near the gap."""
    solve(0, 1.0)  # sets the 1 mm grid that current_lines.py expects
    if length:
        rc.SLOT = (99.0, 101.0, *limits(length, 1.0))
    paths = cl.cut_plane_paths(FREQ, LINES) if length else cl.whole_plane_paths(FREQ, LINES)
    out = sorted((resample(np.array(q), limits(length, 1.0) if length else None) for q in paths), key=lambda a: a[0, 1])
    assert len(out) == LINES
    return [[int(round(10 * v)) for v in (*a[:, 0], *a[:, 1])] for a in out]


def resample(q, gap):
    q = q if q[0, 0] > q[-1, 0] else q[::-1]
    fine = np.vstack([a + (b - a) * np.linspace(0, 1, max(2, int(np.hypot(*(b - a)) / 0.1)), endpoint=False)[:, None]
                      for a, b in zip(q, q[1:])])
    fine = fine[(fine[:, 0] >= XMIN) & (fine[:, 0] <= XMAX)]
    s = np.r_[0, np.cumsum(np.hypot(*np.diff(fine, axis=0).T))]
    u = np.linspace(0, s[-1], 600)
    g = np.pad(np.c_[np.interp(u, s, fine[:, 0]), np.interp(u, s, fine[:, 1])], ((7, 7), (0, 0)), mode="reflect",
               reflect_type="odd")
    k = np.hanning(15) / np.hanning(15).sum()  # removes the steps of the 1 mm cells
    g = np.c_[np.convolve(g[:, 0], k, "valid"), np.convolve(g[:, 1], k, "valid")]
    w = 1 + 4 * np.exp(-((g[:, 0] - 100) / 7) ** 2)
    c = np.r_[0, np.cumsum((w[1:] + w[:-1]) / 2)]
    g = g[np.interp(np.linspace(0, c[-1], POINTS), c, np.arange(600)).round().astype(int)]
    for p in g if gap else ():  # the smoothing may move a point into the gap, at most by 1.1 mm: back to its nearest side
        x, y = p
        if 98.7 < x < 101.3 and gap[0] - 0.3 < y < gap[1] + 0.3:
            p[:] = min((x - 98.7, 98.7, y), (101.3 - x, 101.3, y), (y - gap[0] + 0.3, x, gap[0] - 0.3),
                       (gap[1] + 0.3 - y, x, gap[1] + 0.3))[1:]
    return g


def inductance(length):
    return solve(length, 0.25) * 1e9


if __name__ == "__main__":
    with ProcessPoolExecutor(4) as pool:
        rows, nh = list(pool.map(lines, LENGTHS)), list(pool.map(inductance, LENGTHS))
    middle = [28 if not v else sum(limits(v, 1.0)) / 2 for v in LENGTHS]
    OUT.write_text(f"""// The return current in the ground plane of the two-layer board of Tutorial 5 at 100 MHz, for a gap of 0 to 55 mm in the plane.
// Written by eng3023/pcb/gap_current.py; do not edit by hand. Used by tutorial5.ts.

/** Length of the gap in mm. */
export const LENGTHS = {json.dumps(LENGTHS)}
/** Middle of the gap across the board (y in mm); the clock track is at y = 28. */
export const MIDDLE = {json.dumps(middle)}
/** Inductance in nH that the gap adds to the loop. */
export const ADDED = {json.dumps([round(v - nh[0], 2) for v in nh])}
/** For each length ten lines, each with one tenth of the current: 41 values of x, then 41 values of y, in 0.1 mm. */
export const LINES: number[][][] = [
{"".join("  [" + ", ".join(json.dumps(a, separators=(",", ":")) for a in r) + "]," + chr(10) for r in rows)}]
""")
