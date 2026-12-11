"""Timeline (s) for video 32 (SlotLeakage), Blender layer + overlay."""
import math

FPS = 30
LAM = 3.2  # wavelength drawn (world units)
SPEED = 1.0 / 1.3  # wavelengths per second
LEAK_IN = (4.5, 5.7)
GROW = [(9.0, 14.0, -2.0, -1.0), (15.5, 20.5, -1.0, math.log10(0.5))]  # log10(l / lambda)
CAPS = (0.0, 4.5, 14.0, 21.5)
GRAPH_IN = (4.5, 5.7)
EX_IN = 21.5
FADE = (28.6, 29.8)
END = 29.8


def smooth(x):
    x = min(max(x, 0.0), 1.0)
    return x * x * x * (x * (6 * x - 15) + 10)


def log_l(t):
    v = GROW[0][2]
    for t0, t1, a, b in GROW:
        if t < t0:
            return v
        if t <= t1:
            return a + (b - a) * smooth((t - t0) / (t1 - t0))
        v = b
    return v


def l_over_lambda(t):
    return 10 ** log_l(t)


def se_db(t):
    return max(0.0, 20 * math.log10(1 / (2 * l_over_lambda(t))))


def leak_amp(t):
    """Leaked field relative to the incident field, 10^(-SE/20) = 2l/lambda (capped at 1)."""
    return min(1.0, 2 * l_over_lambda(t))
