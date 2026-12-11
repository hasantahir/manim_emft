"""Timelines (s) for videos 57 (HalfWaveDipole) and 59 (TwoElementArray), Blender layer + overlays."""
import math

FPS = 30

# 57
HW_T = [(0.0, 3.0, 0.0, 2 * math.pi), (3.0, 4.2, 2 * math.pi, 3 * math.pi), (4.7, 6.7, 3 * math.pi, 4 * math.pi)]
HW_INTRO = (0.0, 3.0)
HW_SHORT_IN = (7.5, 8.7)
HW_PAT_IN = (11.5, 12.7)
HW_N = (12.7, 17.7)
HW_NS = [1, 2, 3, 4, 6, 10, 40]
HW_HP_IN = (18.5, 19.7)
HW_CAPS = (3.0, 6.7, 10.7, 17.7)
HW_FADE = (26.7, 27.9)
HW_END = 27.9

# 59
AR_RAY_IN = (0.0, 1.2)
AR_PH_IN = (3.0, 4.2)
AR_PHI = [(4.2, 11.2, 0.0, 2 * math.pi), (16.2, 21.2, 2 * math.pi, 2 * math.pi + math.pi / 4)]
AR_ALPHA = [(16.2, 21.2, 0.0, -math.pi), (21.2, 23.7, -math.pi, -math.pi / 2)]
AR_FULL = 12.0  # trace replaced by the full pattern
AR_PAT_IN = (12.0, 13.2)
AR_CAPS = (0.0, 2.2, 11.2, 14.2)
AR_FADE = (27.7, 28.9)
AR_END = 28.9


def smooth(x):
    x = min(max(x, 0.0), 1.0)
    return x * x * x * (x * (6 * x - 15) + 10)


def pw(t, segs, smooth_segments=False):
    v = segs[0][2]
    for t0, t1, v0, v1 in segs:
        if t < t0:
            return v
        if t <= t1:
            u = (t - t0) / (t1 - t0)
            return v0 + (v1 - v0) * (smooth(u) if smooth_segments else u)
        v = v1
    return v


def hw_n(t):
    a, b = HW_N
    k = int(min(max((t - a) / (b - a), 0.0), 1.0) * (len(HW_NS) - 1))
    return HW_NS[k]


def ar_phi(t):
    return pw(t, AR_PHI[:1]) if t < AR_PHI[1][0] else pw(t, AR_PHI[1:], True)


def ar_alpha(t):
    return pw(t, AR_ALPHA, True)


def halfwave_field(N):
    """Normalised far field of a lambda/2 wire made of N equal elements with I = cos kz (as l6_antennas)."""
    zs = [((k + 0.5) / N * 0.5 - 0.25) for k in range(N)]
    w = [math.cos(2 * math.pi * z) for z in zs]

    def F(th):
        re = sum(wi * math.cos(2 * math.pi * z * math.cos(th)) for wi, z in zip(w, zs))
        im = sum(wi * math.sin(2 * math.pi * z * math.cos(th)) for wi, z in zip(w, zs))
        return math.hypot(re, im) * abs(math.sin(th))

    peak = F(math.pi / 2)
    return lambda th: F(th) / peak
