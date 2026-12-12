"""Timeline (s) for video 7, FluxIntegral (Blender layer + overlay)."""
FPS = 30
FIELD_IN = (0.0, 1.5)
SURF_IN = (1.5, 2.7)
NORM_IN = (6.0, 7.2)
EQ_IN = (9.7, 10.9)
READ_IN = (10.9, 12.1)
TILT = [(14.1, 18.1, 0.0, 60.0), (22.1, 25.1, 60.0, 90.0)]  # degrees, smooth
CAPS = (1.5, 5.2, 12.1, 20.1)
FADE_OUT = (30.1, 31.3)
END = 31.3


def smooth(x):
    x = min(max(x, 0.0), 1.0)
    return x * x * x * (x * (6 * x - 15) + 10)


def theta(t):
    v = TILT[0][2]
    for t0, t1, v0, v1 in TILT:
        if t < t0:
            return v
        if t <= t1:
            return v0 + (v1 - v0) * smooth((t - t0) / (t1 - t0))
        v = v1
    return v
