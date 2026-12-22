"""Props for the Tutorial 4 videos (USB plug, drive, laptop, mouse), built from bevelled boxes.

House rule: red is E and blue is H, so the USB 3.0 insert is drawn pale grey instead of its usual blue."""

import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bl_common as B  # noqa: E402  (imports bpy first)
import bpy  # noqa: E402

DARK = "#37474F"
SHELL = "#B0BEC5"
GOLD = "#C99A2E"


def mats():
    """Shared materials (create once per scene)."""
    return {
        "shell": B.solid("shell_metal", SHELL, rough=0.28, metallic=0.85, emit=0.05),
        "dark": B.solid("dark_plastic", DARK, rough=0.5, emit=0.05, coat=0.2),
        "mid": B.solid("mid_plastic", "#78909C", rough=0.45, emit=0.06),
        "pale": B.solid("pale_plastic", "#CFD8DC", rough=0.5, emit=0.08),
        "gold": B.solid("gold", GOLD, rough=0.3, metallic=0.8, emit=0.12),
        "key": B.solid("keys", "#263238", rough=0.6, emit=0.02),
        "screen": B.solid("screen", "#E8EEF0", rough=0.3, emit=0.35),
        "hole": B.solid("hole", "#1C2326", rough=0.9, emit=0.0),
    }


def empty(name, parent=None, loc=(0, 0, 0)):
    ob = bpy.data.objects.new(name, None)
    bpy.context.scene.collection.objects.link(ob)
    ob.location = loc
    ob.parent = parent
    return ob


def rbox(size, loc, mat, bevel=0.04, parent=None, seg=3, rot=(0, 0, 0)):
    """Box with rounded edges, centred at loc."""
    x, y, z = (0.5 * s for s in size)
    V = np.array([(a, b, c) for a in (-x, x) for b in (-y, y) for c in (-z, z)], float)
    F = [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]
    ob = B.static("rbox", [(V, F)], mat, smooth=False)
    if bevel:
        md = ob.modifiers.new("bevel", "BEVEL")
        md.width, md.segments, md.limit_method = min(bevel, 0.49 * min(size)), seg, "NONE"
        ob.data.shade_smooth()
        ob.modifiers.new("wn", "WEIGHTED_NORMAL").keep_sharp = False
    ob.location, ob.rotation_euler, ob.parent = loc, rot, parent
    return ob


def usb_plug(M, parent, s=1.0, cable=None):
    """USB-A plug pointing along +x with its shell mouth at x = 0. `cable`: list of points behind it."""
    L, W, H, w = 1.9 * s, 1.2 * s, 0.5 * s, 0.05 * s
    for dz in (-1, 1):
        rbox((L, W, w), (-L / 2, 0, dz * (H - w) / 2), M["shell"], 0.012 * s, parent)
    for dy in (-1, 1):
        rbox((L, w, H), (-L / 2, dy * (W - w) / 2, 0), M["shell"], 0.012 * s, parent)
    rbox((L * 0.94, W * 0.84, H * 0.36), (-L / 2 - 0.03 * s, 0, 0.1 * s), M["pale"], 0.01 * s, parent)
    for k in range(4):
        rbox((0.62 * s, 0.1 * s, 0.03 * s), (-0.45 * s, (k - 1.5) * 0.24 * s, 0.1 * s - H * 0.18 - 0.01 * s), M["gold"], 0.004 * s, parent)
    for dy in (-1, 1):  # the two latch windows
        rbox((0.24 * s, 0.24 * s, 0.02 * s), (-0.75 * s, dy * 0.27 * s, H / 2), M["hole"], 0.0, parent)
    rbox((2.3 * s, 1.56 * s, 0.84 * s), (-L - 1.1 * s, 0, 0), M["dark"], 0.16 * s, parent)
    for k in range(4):
        rbox((0.16 * s, (0.62 - 0.05 * k) * s, (0.56 - 0.05 * k) * s), (-L - (2.35 + 0.24 * k) * s, 0, 0), M["dark"], 0.05 * s, parent)
    if cable is not None:
        ob = B.static("cable", [B.tube(np.asarray(cable, float), 0.2 * s, sides=20)], M["dark"])
        ob.parent = parent


def drive(M, parent, s=1.0, led=None):
    """Portable drive lying flat, centred on its footprint, bottom at z = 0."""
    rbox((2.6 * s, 1.7 * s, 0.32 * s), (0, 0, 0.16 * s), M["dark"], 0.12 * s, parent, seg=4)
    rbox((2.2 * s, 1.3 * s, 0.02 * s), (0, 0, 0.325 * s), M["mid"], 0.008 * s, parent)
    if led is not None:
        rbox((0.22 * s, 0.09 * s, 0.03 * s), (0.85 * s, -0.5 * s, 0.34 * s), led, 0.01 * s, parent)


def laptop(M, parent, s=1.0, screen=None):
    """Open laptop, hinge along y at x = -0.7 s, keyboard towards +x, bottom at z = 0."""
    rbox((1.5 * s, 2.1 * s, 0.08 * s), (0, 0, 0.04 * s), M["mid"], 0.035 * s, parent)
    for i in range(5):
        for j in range(12):
            rbox((0.125 * s, 0.135 * s, 0.014 * s), ((-0.52 + 0.15 * i) * s, (j - 5.5) * 0.157 * s, 0.085 * s), M["key"], 0.0, parent)
    rbox((0.36 * s, 0.62 * s, 0.008 * s), (0.48 * s, 0, 0.083 * s), M["pale"], 0.0, parent)
    lid = empty("lid", parent, (-0.74 * s, 0, 0.08 * s))
    lid.rotation_euler = (0, math.radians(-18), 0)
    rbox((0.05 * s, 2.1 * s, 1.36 * s), (0, 0, 0.68 * s), M["mid"], 0.022 * s, lid)
    rbox((0.012 * s, 1.94 * s, 1.18 * s), (0.026 * s, 0, 0.69 * s), screen or M["screen"], 0.0, lid)


def mouse(M, parent, s=1.0, led=None):
    """Wireless mouse pointing along +x, bottom at z = 0."""
    u, v = np.linspace(0, np.pi / 2, 14), np.linspace(0, 2 * np.pi, 40, endpoint=False)
    X = np.zeros((14, 40, 3))
    for i, a in enumerate(u):
        rr = np.sin(a) ** 0.55
        X[i, :, 0] = 0.62 * s * rr * np.sign(np.cos(v)) * np.abs(np.cos(v)) ** 0.85
        X[i, :, 1] = 0.36 * s * rr * np.sign(np.sin(v)) * np.abs(np.sin(v)) ** 0.85
        X[i, :, 2] = 0.36 * s * np.cos(a) ** 0.6 * (1 - 0.16 * np.cos(v) * rr)
    ob = B.static("mouse", [B.grid_surface(X, closed_v=True)], M["dark"])
    ob.parent = parent
    th = np.linspace(0, 2 * np.pi, 24, endpoint=False)
    ring = np.stack([0.3 * s + 0.085 * s * np.cos(th), 0 * th, 0.3 * s + 0.085 * s * np.sin(th)], 1)
    ob = B.static("wheel", [B.tube(ring, 0.03 * s, sides=8, closed=True)], M["pale"])
    ob.parent = parent
    if led is not None:
        ob = B.static("led", [B.sphere((-0.08 * s, 0, 0.36 * s), 0.07 * s)], led)
        ob.parent = parent
