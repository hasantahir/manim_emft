"""Timeline (s) for video 12, FaradayLaw (Blender layer + overlay). t is in periods of B(t) = sin(2 pi t)."""
import math

FPS = 30
LOOP_IN = (0.0, 1.5)
E_ON = 3.7
GRAPH_IN = (3.7, 4.9)
T1 = [(0.0, 1.5, 0.08, 0.12), (6.9, 13.9, 0.12, 1.0)]
SWITCH = 15.9  # second run: t restarts at 0 with twice the loop area
T2 = [(17.9, 23.4, 0.0, 0.9)]
W = [(16.7, 17.7, 1.8, 3.6)]
CAPS = (1.5, 4.9, 13.9, 15.9, 23.4)
FADE_OUT = (30.4, 31.6)
END = 31.6
HGT = 2.6


def pw(t, segs):
    v = segs[0][2]
    for t0, t1, v0, v1 in segs:
        if t < t0:
            return v
        if t <= t1:
            return v0 + (v1 - v0) * (t - t0) / (t1 - t0)
        v = v1
    return v


def tt(t):
    return pw(t, T1) if t < SWITCH else pw(t, T2)


def width(t):
    return pw(t, W)


def bval(x):
    return math.sin(2 * math.pi * x)


def emf(x, w):
    return -(w / 1.8) * math.cos(2 * math.pi * x)  # -dPhi/dt, normalised
