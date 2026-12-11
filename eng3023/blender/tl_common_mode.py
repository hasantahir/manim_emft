"""Timeline (s) for video 60 (CommonModeRadiation), Blender layer + overlay."""

FPS = 30
PAIR_IN = (0.0, 1.2)
DM_PAT_IN = (5.0, 6.8)  # differential-mode pattern grows from nothing
MORPH = (12.5, 15.5)  # I2 goes from -I to +I: differential mode becomes common mode
CAPS = (0.0, 4.5, 11.5, 18.5, 25.0)
EQ_D, EQ_C = 6.0, 13.0
R_D, R_C = 20.5, 22.0
FADE = (29.4, 30.6)
END = 30.6

KS = 0.6  # k s drawn (spacing exaggerated so the differential-mode pattern is visible)


def smooth(x):
    x = min(max(x, 0.0), 1.0)
    return x * x * x * (x * (6 * x - 15) + 10)


def i2(t):
    """Current on the second wire relative to the first: -1 (differential) to +1 (common)."""
    a, b = MORPH
    return -1.0 + 2.0 * smooth((t - a) / (b - a))
