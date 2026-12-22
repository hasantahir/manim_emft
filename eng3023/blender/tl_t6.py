"""Timelines (s) and shared physics for the Tutorial 6 videos (satellite radio noise and radio astronomy),
used by the Blender layers and the LaTeX overlays."""
import math

import numpy as np

FPS = 30


def smooth(x):
    x = min(max(x, 0.0), 1.0)
    return x * x * x * (x * (6 * x - 15) + 10)


def prog(t, span):
    return smooth((t - span[0]) / (span[1] - span[0]))


class Cable:
    """T6-1: noise current on a half-wave cable between a satellite's body and its solar array."""

    CAPS = (0.0, 5.6, 11.6, 18.4)
    CURRENT = (6.0, 7.2)
    START = 12.0  # the field shown spreads out from this time
    PULL = (11.0, 14.6)
    FADE = (24.6, 25.8)
    END = 25.8
    PERIOD = 1.5  # s of video per cycle at 150 MHz


class Sky:
    """T6-2: 4,408 satellites on a sphere at 550 km. Each gives 0.73 Jy when overhead, falling as 1/d^2."""

    RE, H, N = 6371.0, 550.0, 4408
    ONE, LIMIT = 0.73, 1.26  # Jy
    SPEED = 25.0  # time lapse
    CAPS = (0.0, 5.6, 13.0, 19.4)
    PULL = (5.0, 11.0)
    FILL = (5.8, 12.4)
    CAP = (13.4, 15.4)
    FADE = (25.6, 26.8)
    END = 26.8

    _orb = None

    @classmethod
    def orbits(cls):
        if cls._orb is None:
            rng = np.random.default_rng(12)
            n = rng.normal(size=(cls.N, 3))  # random orbit planes: an even spread over the sphere
            n /= np.linalg.norm(n, axis=1, keepdims=True)
            a = np.cross(n, rng.normal(size=(cls.N, 3)))
            a /= np.linalg.norm(a, axis=1, keepdims=True)
            b = np.cross(n, a)
            ph = rng.uniform(0, 2 * np.pi, cls.N)
            w = 2 * math.pi / (95.6 * 60) * cls.SPEED
            # satellite 0 passes overhead at t = 2.8 s, along +x
            a[0], b[0], ph[0] = (0, 0, 1), (1, 0, 0), -w * 2.8
            cls._orb = (a, b, ph, w)
        return cls._orb

    @classmethod
    def positions(cls, t):
        """(N, 3) km, origin at the telescope, z up."""
        a, b, ph, w = cls.orbits()
        q = (ph + w * t)[:, None]
        return (cls.RE + cls.H) * (np.cos(q) * a + np.sin(q) * b) - np.array([0, 0, cls.RE])

    @classmethod
    def present(cls, t):
        """How many satellites have been added so far."""
        return int(round(cls.N ** prog(t, cls.FILL))) if t > cls.FILL[0] else 1

    @classmethod
    def seen(cls, t):
        """(positions, in view and present, flux density of each in Jy)."""
        p = cls.positions(t)
        up = (p[:, 2] > 0) & (np.arange(cls.N) < cls.present(t))
        return p, up, np.where(up, cls.ONE * cls.H ** 2 / (p ** 2).sum(1), 0.0)


class Beam:
    """T6-3: satellites crossing the beam of a 25 m dish at 151 MHz, four times faster than in reality."""

    D, LAM, G0 = 25.0, 1.98, 30.0  # m, m, dBi
    RATE = 0.79 * 4  # degrees per second of video
    S = 100.0  # Jy, one second-generation satellite
    # (time of closest approach, miss distance in degrees, direction of travel in degrees)
    PASSES = ((10.0, 0.0, 0.0), (17.6, 1.0, 35.0), (20.4, -0.8, 150.0), (22.3, 1.6, -25.0), (25.4, -0.4, 200.0),
              (27.9, 1.2, 60.0))
    CAPS = (0.0, 5.4, 11.8, 16.0, 22.6)
    TRACE = (4.6, 27.6)
    FADE = (27.6, 28.8)
    END = 28.8

    @classmethod
    def gain(cls, th):
        """Gain in dBi at th degrees off axis: tapered circular aperture plus a 0 dBi floor for the far side."""
        from scipy.special import j1, jv

        u = np.maximum(math.pi * cls.D / cls.LAM * np.sin(np.radians(np.minimum(np.abs(th), 90.0))), 1e-6)
        f = 0.35 * 2 * j1(u) / u + 0.65 * 8 * jv(2, u) / u ** 2
        return 10 * np.log10(10 ** (cls.G0 / 10) * f * f + 1.0)

    @classmethod
    def offset(cls, k, t):
        """Position of satellite k on the sky relative to the beam, (x, y) in degrees."""
        t0, miss, az = cls.PASSES[k]
        a = math.radians(az)
        s = cls.RATE * (t - t0)
        return s * math.cos(a) - miss * math.sin(a), s * math.sin(a) + miss * math.cos(a)

    @classmethod
    def present(cls, k, t):
        """0..1: satellite k is drawn and counted (the others join once the first pass is over)."""
        a = math.hypot(*cls.offset(k, t))
        return min(max((42 - a) / 8, 0.0), 1.0) * (prog(t, (4.2, 4.6)) if k == 0 else prog(t, (15.6, 17.0)))

    @classmethod
    def level(cls, t):
        """Reading of the telescope in Jy, calibrated for a source in the main beam."""
        tot = 0.0
        for k in range(len(cls.PASSES)):
            th = math.hypot(*cls.offset(k, t))
            on = cls.present(k, t)
            if on > 0:
                tot += on * cls.S * 10 ** ((float(cls.gain(th)) - cls.G0) / 10)
        return tot


class Data:
    """T6-4: one simulated hour of telescope data. Unit: the noise of one record in one channel."""

    F0, F1, NF, NT = 140.0, 160.0, 161, 150
    LINE, LEVEL = 154.0, 0.45  # the astronomical signal: MHz, height
    RFI, WEAK = 150.0, 0.45  # narrow line from the satellites, below the noise of one record
    WIDE = 0.22  # broadband part of the weak interference
    CAPS = (0.0, 7.2, 13.4, 19.4, 25.0)
    FILL = (0.6, 6.4)
    PASS = (7.4, 11.0)
    CLEAR = (13.8, 16.6)
    RESID = (19.8, 22.4)
    FADE = (29.8, 31.0)
    END = 31.0

    SMOOTH = 1.0  # width (standard deviation) of the smoothing of the averaged spectrum, in channels

    _d = _k = None

    @classmethod
    def arrays(cls):
        """(f, noise, passes, keep): noise and strong passes on an (NF, NT) grid, records kept after deletion."""
        if cls._d is None:
            rng = np.random.default_rng(3)
            f = np.linspace(cls.F0, cls.F1, cls.NF)
            noise = rng.normal(size=(cls.NF, cls.NT))
            tt = np.arange(cls.NT)
            strong = np.zeros((cls.NF, cls.NT))
            for c, w, a in ((13, 2.0, 11), (34, 2.6, 17), (52, 1.6, 9), (71, 2.4, 14), (88, 1.8, 20), (104, 2.6, 10),
                            (121, 1.8, 15), (138, 2.2, 12)):
                g = np.exp(-0.5 * ((tt - c) / w) ** 2)
                sp = 0.55 + 0.2 * np.sin(0.9 * f + c) + 0.12 * np.sin(2.3 * f + 2 * c)
                sp = sp + 1.0 * np.exp(-0.5 * ((f - cls.RFI) / 0.16) ** 2)
                strong += a * sp[:, None] * g[None, :]
            keep = strong.max(0) < 0.5
            cls._d = (f, noise, strong, keep)
        return cls._d

    @classmethod
    def line(cls, f, f0):
        return np.exp(-0.5 * ((f - f0) / 0.22) ** 2)

    @classmethod
    def average(cls, t):
        """Averaged spectrum at time t of the video on the grid fine(), in noise units of one record."""
        f, noise, strong, keep = cls.arrays()
        n = max(6, int(round(cls.NT * prog(t, cls.FILL)))) if t < cls.PASS[0] else cls.NT
        w = np.zeros(cls.NT)
        w[:n] = 1.0
        w = w * (1 - (~keep) * prog(t, cls.CLEAR))
        s = noise + cls.LEVEL * cls.line(f, cls.LINE)[:, None] + strong * prog(t, cls.PASS)
        a = (s * w).sum(1) / w.sum()
        a = a + prog(t, cls.RESID) * (cls.WIDE + (cls.WEAK - cls.WIDE * 0.0) * cls.line(f, cls.RFI))
        return cls.kernel() @ a

    @classmethod
    def fine(cls):
        """Frequencies at which the averaged spectrum is drawn: eight points per channel."""
        return np.linspace(cls.F0, cls.F1, 8 * (cls.NF - 1) + 1)

    @classmethod
    def kernel(cls):
        """Gaussian smoothing over about two channels, from the NF channels to fine(): a smooth curve, not a polygon."""
        if cls._k is None:
            df = (cls.F1 - cls.F0) / (cls.NF - 1)
            k = np.exp(-0.5 * ((cls.fine()[:, None] - cls.arrays()[0][None, :]) / (cls.SMOOTH * df)) ** 2)
            cls._k = k / k.sum(1, keepdims=True)
        return cls._k
