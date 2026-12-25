"""Props for the Tutorial 6 videos: a flat communications satellite and a dish radio telescope.

House rule: red is E and blue is H, so the solar cells are drawn charcoal instead of blue."""

import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bl_common as B  # noqa: E402  (imports bpy first)
import t4_models as P  # noqa: E402


def mats():
    M = P.mats()
    M["cell"] = B.solid("cells", "#2B3238", rough=0.25, emit=0.03, coat=0.5)
    M["bus"] = B.solid("bus", "#B0BEC5", rough=0.4, metallic=0.25, emit=0.05)
    M["foil"] = B.solid("foil", "#C99A2E", rough=0.35, metallic=0.6, emit=0.12)
    M["frame"] = B.solid("frame", "#78909C", rough=0.4, metallic=0.4, emit=0.06)
    M["dish"] = B.solid("dish", "#ECEFF1", rough=0.5, emit=0.14)
    M["amber"] = B.solid("amber", B.REFLECTED, rough=0.4, emit=0.35)
    return M


def satellite(M, parent, s=1.0, gap=2.0, cells=(10, 4)):
    """Flat bus (x < -gap/2) joined by a boom of length `gap` to one solar wing (x > gap/2), in the plane z = 0.
    With s = 1 one unit is 0.5 m: bus 2.8 x 1.4 m, wing 6 x 2.4 m."""
    L, W, T = 5.6 * s, 2.9 * s, 0.42 * s
    x0 = -gap * s / 2
    P.rbox((L, W, T), (x0 - L / 2, 0, 0), M["bus"], 0.06 * s, parent)
    for i in range(3):  # antenna panels on the face towards the Earth, electronics boxes on the other
        P.rbox((1.35 * s, 2.3 * s, 0.05 * s), (x0 - (1.2 + 1.6 * i) * s, 0, -T / 2 - 0.02 * s), M["mid"], 0.02 * s, parent)
    P.rbox((1.5 * s, 1.1 * s, 0.34 * s), (x0 - 1.4 * s, 0.55 * s, T / 2 + 0.15 * s), M["frame"], 0.05 * s, parent)
    P.rbox((0.9 * s, 0.8 * s, 0.42 * s), (x0 - 1.3 * s, -0.8 * s, T / 2 + 0.2 * s), M["dark"], 0.05 * s, parent)
    P.rbox((1.5 * s, 1.9 * s, 0.24 * s), (x0 - 3.8 * s, 0, T / 2 + 0.1 * s), M["foil"], 0.05 * s, parent)
    LW, WW = 12.0 * s, 4.8 * s
    x1 = gap * s / 2
    P.rbox((LW, WW, 0.07 * s), (x1 + LW / 2, 0, 0), M["frame"], 0.02 * s, parent)
    nx, ny = cells
    for i in range(nx):
        for j in range(ny):
            P.rbox((LW / nx * 0.93, WW / ny * 0.92, 0.03 * s),
                   (x1 + (i + 0.5) * LW / nx, (j + 0.5) * WW / ny - WW / 2, 0.045 * s), M["cell"], 0.0, parent)
    for y in (-0.9, 0.9):  # boom struts beside the cable
        ob = B.static("boom", [B.tube([(x0 - 0.05 * s, y * 0.5 * s, 0), (x1 + 0.05 * s, y * s, 0)], 0.045 * s, sides=10)], M["frame"])
        ob.parent = parent


def dish(M, parent, s=1.0, up=(0.0, 0.0, 1.0)):
    """Radio telescope of diameter 2 s; the centre of the reflector is at the origin of `parent` and it points to +z.
    Returns the object that holds the reflector, so that it can be tilted."""
    h = P.empty("reflector", parent)
    r, a = np.linspace(0, 1, 16), np.linspace(0, 2 * np.pi, 56, endpoint=False)
    for name, off, mat in (("front", 0.0, "dish"), ("back", -0.035, "frame")):
        X = np.stack([s * r[:, None] * np.cos(a), s * r[:, None] * np.sin(a), s * (0.42 * r[:, None] ** 2 + off + 0 * a)], -1)
        B.static(name, [B.grid_surface(X, closed_v=True)], M[mat]).parent = h
    rim = np.stack([s * np.cos(a), s * np.sin(a), 0 * a + 0.41 * s], 1)
    parts = [B.tube(rim, 0.022 * s, sides=8, closed=True)]
    f = np.array([0, 0, 0.66 * s])
    for k in range(3):
        q = 2 * math.pi * k / 3 + 0.5
        parts.append(B.tube([(0.86 * s * math.cos(q), 0.86 * s * math.sin(q), 0.3 * s), tuple(f)], 0.018 * s, sides=8))
    B.static("struts", parts, M["frame"]).parent = h
    P.rbox((0.16 * s, 0.16 * s, 0.16 * s), tuple(f), M["dark"], 0.03 * s, h)
    P.rbox((0.42 * s, 0.42 * s, 0.24 * s), (0, 0, -0.14 * s), M["frame"], 0.05 * s, h)
    cone = B.tube([(0, 0, -1.25 * s), (0, 0, -0.2 * s)], np.array([0.34 * s, 0.2 * s]), sides=28)
    B.static("tower", [cone], M["bus"]).parent = parent
    P.rbox((0.95 * s, 0.95 * s, 0.1 * s), (0, 0, -1.25 * s), M["mid"], 0.03 * s, parent)
    return h
