"""Timeline and exact fields of video 28 (reflection at a metal wall), shared by the Blender layer and the
LaTeX overlay.

Physical axes: z is the direction of propagation, E along x (up), H along y (towards the camera). Air fills
z < 0 and a perfect conductor z > 0. H is plotted as eta*H. A wave f(t - z/c) switched on at z = -L meets the
wall; with Gamma = -1 the exact solution is
    E = f(t1) - f(t2),   H = f(t1) + f(t2),   t1 = t - (z + L)/c,   t2 = t - (L - z)/c,
and the surface current is J_s = n x H = (-z) x (H y) = +x H(0, t), parallel to E and equal to H in A/m."""

import numpy as np

FPS, END = 30, 27.0
FADE = (25.8, 27.0)
L, LAM, C = 9.0, 4.5, 2.25  # units, units, units/s (period 2 s)
PERIOD = LAM / C
E0 = 0.85
ON = 1.0  # the wave leaves the left edge
HIT = ON + L / C  # 5 s: it reaches the wall
STEADY = HIT + L / C + 1.0  # 10 s: standing wave everywhere
CAPS = (0.0, HIT - 0.2, 11.0, 17.8)
ENV = (11.4, 12.6)  # envelopes fade in ...
ENV_OUT = (17.6, 18.6)  # ... and out
TURN = (17.6, 20.6)  # camera moves round to face the wall


def f(tau):
    """Sine that is switched on smoothly over half a period."""
    tau = np.asarray(tau, float)
    r = np.clip(tau / (0.5 * PERIOD), 0, 1)
    return E0 * r * r * (3 - 2 * r) * np.sin(2 * np.pi * tau / PERIOD)


def fields(z, t):
    a, b = f(t - ON - (z + L) / C), f(t - ON - (L - z) / C)
    return a - b, a + b


def current(t):
    """J_s in the same units as H, positive along +x."""
    return float(fields(np.array(0.0), t)[1])
