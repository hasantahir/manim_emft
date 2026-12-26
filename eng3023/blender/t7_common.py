"""Shared Blender pieces for the Tutorial 7 videos: fast denoised studio settings and a photomultiplier module."""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bl_common as B  # noqa: E402

AMBER = B.REFLECTED
GREEN = B.TOTAL
ALU = "#B4BEC4"


class Studio(B.Video):
    """White studio, few samples, fast denoiser: about 2 s per frame at RES=75."""

    FPS, FOCAL, DENOISE, SAMPLES, WORLD = 30, 50.0, True, 4, 0.6

    def configure(self, samples):
        super().configure(samples)
        self.sc.cycles.denoising_quality = "BALANCED"
        self.sc.cycles.denoising_prefilter = "FAST"
        self.sc.cycles.use_adaptive_sampling = False  # pointless at 4 samples, and costs 10 % of the time
        self.sc.render.image_settings.compression = 5

    def look(self, t, keys):
        """keys: (time, (phi, theta, dist, tx, ty, tz, shift_x, shift_y))."""
        ph, th, d, tx, ty, tz, sx, sy = B.keyed(t, keys)
        self.camera(ph, th, dist=d, target=(tx, ty, tz), shift=(sx, sy))


def blue():
    """Magnetic field lines: deep enough to stay blue in bright studio light."""
    m = B.solid("H", "#0D55AC", rough=0.7, emit=0.0)
    m.node_tree.nodes["Principled BSDF"].inputs["Specular IOR Level"].default_value = 0.15
    return m


def heads(points, size, sign=1.0, at=(0.5,), sides=10):
    """Arrowheads (cones) on a polyline at the given fractions of its length."""
    seg = np.linalg.norm(np.diff(points, axis=0), axis=1)
    s = np.concatenate([[0], np.cumsum(seg)])
    out = []
    for u in at:
        q = u * s[-1]
        i = int(np.clip(np.searchsorted(s, q) - 1, 0, len(points) - 2))
        c = points[i] + (points[i + 1] - points[i]) * (q - s[i]) / (seg[i] + 1e-12)
        d = (points[i + 1] - points[i]) / (seg[i] + 1e-12) * sign
        out.append(B.arrow(c - size * d, c + size * d, r=0.3 * size, head_r=0.62 * size, head_len=1.9 * size, sides=sides))
    return out


def pmt_module(M, parent, s=1.0, window=None):
    """Side-view photomultiplier module along x, centred: dark can, window at -x, pins at +x."""
    a = np.linspace(-1.0, 0.85, 12)[:, None] * np.array([[1.0, 0, 0]]) * s
    ob = B.static("pmt_can", [B.tube(a, 0.42 * s, sides=40)], M["dark"])
    ob.parent = parent
    ob = B.static("pmt_ring", [B.tube([(-1.04 * s, 0, 0), (-0.9 * s, 0, 0)], 0.47 * s, sides=40)], M["shell"])
    ob.parent = parent
    ob = B.static("pmt_win", [B.tube([(-1.07 * s, 0, 0), (-1.03 * s, 0, 0)], 0.37 * s, sides=40)], window or M["gold"])
    ob.parent = parent
    pins = [B.tube([(0.85 * s, 0.24 * s * np.cos(q), 0.24 * s * np.sin(q)), (1.12 * s, 0.24 * s * np.cos(q), 0.24 * s * np.sin(q))],
                   0.03 * s, sides=8) for q in np.linspace(0, 2 * np.pi, 8, endpoint=False)]
    ob = B.static("pmt_pins", pins, M["gold"])
    ob.parent = parent


class Relief:
    """Scan or camera image drawn as a smooth height surface on n x n points, with a frame at zero level."""

    STOPS = [(-0.5, "#ECEFF1"), (0.15, "#CFD8DC"), (0.5, "#7CB67F"), (1.0, "#2E7D32"), (1.6, "#1B5E20")]

    def __init__(self, M, name, center, size, n, height):
        self.c, self.size, self.n, self.h = center, size, n, height
        self.sheet = B.Sheet(name, B.vertex_coloured(name, rough=0.75, emit=0.12), n, n)
        g = np.linspace(-size / 2, size / 2, n)
        self.x, self.y = np.meshgrid(g, g, indexing="ij")
        h = size / 2 + 0.12
        ring = [(center[0] + a, center[1] + b, center[2]) for a, b in ((-h, -h), (h, -h), (h, h), (-h, h))]
        edges = [B.tube([ring[i], ring[(i + 1) % 4]], 0.07, sides=10) for i in range(4)]
        B.static(name + "_frame", edges + [B.sphere(q, 0.07, 8, 12) for q in ring], M["dark"])

    def set(self, v, colour=None):
        """v: (n, n) values in units of the full signal."""
        X = np.stack([self.c[0] + self.x, self.c[1] + self.y, self.c[2] + self.h * v], -1)
        self.sheet.set(X, B.colour_ramp(np.clip(v if colour is None else colour, -0.5, 1.6), self.STOPS))


FOV = 7.0  # um, side of every image
RES_UM = 0.6  # um, full width at half maximum of the smoothing applied to the noise
NS = 200  # points per side: 17 per resolution width, so that the surfaces have no visible corners


def bead_image(fwhm=1.15):
    """Unit-height Gaussian image of the bead in the middle of the field of view."""
    g = np.linspace(-FOV / 2, FOV / 2, NS)
    x, y = np.meshgrid(g, g, indexing="ij")
    return np.exp(-4 * np.log(2) * (x ** 2 + y ** 2) / fwhm ** 2)


def smooth_noise(rng, count):
    """`count` images of Gaussian noise with unit standard deviation, smoothed to the resolution RES_UM."""
    f = np.fft.rfft2(rng.standard_normal((count, NS, NS), dtype=np.float32))
    k0, k1 = np.fft.fftfreq(NS, FOV / NS)[:, None], np.fft.rfftfreq(NS, FOV / NS)[None, :]
    sigma = RES_UM / 2.3548
    v = np.fft.irfft2(f * np.exp(-2 * (np.pi * sigma) ** 2 * (k0 ** 2 + k1 ** 2)), s=(NS, NS))
    return (v / np.sqrt(np.mean(v ** 2))).astype(np.float32)
