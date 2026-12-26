"""Geometry shared by the 3D shots and the drawn textures: the 15 cm main trace and the parts on the board (cm)."""

import numpy as np


def rounded(pts, r=0.45, n=8):
    p = [np.array(q, float) for q in pts]
    out = [p[0]]
    for a, b, c in zip(p, p[1:], p[2:]):
        u, v = (a - b) / np.linalg.norm(a - b), (c - b) / np.linalg.norm(c - b)
        s = np.linspace(0, 1, n)[:, None]
        out += list((1 - s) ** 2 * (b + r * u) + 2 * s * (1 - s) * b + s ** 2 * (b + r * v))
    return np.array(out + [p[-1]])


def resample(p, n):
    s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(p, axis=0), axis=1))]
    q = np.linspace(0, s[-1], n)
    return np.stack([np.interp(q, s, p[:, k]) for k in range(p.shape[1])], 1), s[-1]


TRACE = rounded([(-7.1, 1.6), (-3.4, 1.6), (-3.4, -1.9), (2.6, -1.9), (2.6, 1.3), (7.1, 1.3)])


def _parts():
    """(x, y, width, depth, kind, name): two chips on the main trace, five others, and small two-terminal parts."""
    big = [(-7.9, 1.6, 1.5, 1.5, "ic", "U1"), (7.9, 1.3, 1.5, 1.5, "ic", "U2"), (-0.6, 0.6, 1.8, 1.2, "ic", "U3"),
           (-6.2, -2.3, 1.3, 1.2, "ic", "U4"), (5.4, -2.2, 1.8, 1.2, "ic", "U5"), (0.4, 3.1, 2.3, 0.9, "ic", "U6"),
           (-5.2, 3.35, 1.1, 0.8, "ic", "U7")]
    out, rng, n = list(big), np.random.default_rng(3), 0
    pts = resample(TRACE, 300)[0]
    for _ in range(4000):
        x, y = np.round(rng.uniform(-8.9, 8.9), 1), np.round(rng.uniform(-3.9, 3.9), 1)
        if np.hypot(*(pts - (x, y)).T).min() < 0.75 or abs(x) > 8.2 and abs(y) > 3.2 or y < -3.6 and (x < -4 or x > 4.5):
            continue
        if any(abs(x - q[0]) < q[2] / 2 + (0.72 if q[4] == "ic" else 0.5) and abs(y - q[1]) < q[3] / 2 + (0.62 if q[4] == "ic" else 0.42) for q in out):
            continue
        kind = "r" if rng.random() < 0.5 else "c"
        n += 1
        out.append((x, y, 0.36, 0.2, kind, f"{kind.upper()}{n}"))
        if n == 44:
            break
    return out


PARTS = _parts()
