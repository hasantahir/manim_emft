"""Timelines (s) and shared quantities for the Tutorial 7 videos ("Reading a Weak Signal"), used by the
Blender layers and the LaTeX overlays."""
import cmath
import math

FPS = 30
MU0 = 4e-7 * math.pi


def smooth(x):
    x = min(max(x, 0.0), 1.0)
    return x * x * x * (x * (6 * x - 15) + 10)


def prog(t, span):
    return smooth((t - span[0]) / (span[1] - span[0]))


def ease(x):
    """Gentler than smooth: used for long sweeps so that the speed looks even."""
    x = min(max(x, 0.0), 1.0)
    return x * x * (3 - 2 * x)


class Shield:
    """T7-4: hollow aluminium sphere in a uniform alternating magnetic field."""

    A, WALL, SIGMA = 0.10, 1e-3, 3.5e7  # radius (m), wall (m), conductivity of the course's aluminium (S/m)
    F_MAINS, F_CAM, F_LOCK = 50.0, 40.0, 1e5  # Hz
    CAPS = (0.0, 6.4, 13.0, 19.6, 26.2)
    UP1 = (6.8, 12.4)  # 50 Hz -> 400 Hz
    UP2 = (13.4, 18.8)  # 400 Hz -> 100 kHz
    BACK = (26.6, 30.4)  # 100 kHz -> 40 Hz
    F_MID = 400.0
    FADE = (33.6, 34.8)
    END = 34.8

    @classmethod
    def freq(cls, t):
        lo, mid, hi, end = (math.log10(f) for f in (cls.F_MAINS, cls.F_MID, cls.F_LOCK, cls.F_CAM))
        u = [ease((t - a) / (b - a)) for a, b in (cls.UP1, cls.UP2, cls.BACK)]
        return 10 ** (lo + (mid - lo) * u[0] + (hi - mid) * u[1] + (end - hi) * u[2])

    @classmethod
    def skin(cls, f):
        return 1 / math.sqrt(math.pi * f * MU0 * cls.SIGMA)

    @classmethod
    def inside(cls, f):
        """Complex field inside relative to the applied field: S = 1 / (cosh(gd) + (ga/3) sinh(gd)), the
        solution for a non-magnetic spherical shell with d << a."""
        g = (1 + 1j) / cls.skin(f)
        return 1 / (cmath.cosh(g * cls.WALL) + g * cls.A / 3 * cmath.sinh(g * cls.WALL))

    @classmethod
    def se(cls, f):
        return -20 * math.log10(abs(cls.inside(f)))


class Loop:
    """T7-3: pickup of a wireless charger's field by the signal cable."""

    F, B, AREA, AREA2 = 1e5, 0.1e-6, 10e-4, 0.1e-4  # Hz, T, m^2, m^2
    CAPS = (0.0, 6.2, 13.2, 19.8, 26.6)
    TO_LOOP = (5.8, 9.0)
    AREA_IN = (7.6, 9.0)
    TWIST = (20.4, 25.2)
    FADE = (32.4, 33.6)
    END = 33.6
    PERIOD = 3.0  # s of video per cycle of the 100 kHz field

    @classmethod
    def area(cls, t):
        """Effective loop area, falling smoothly on a logarithmic scale while the pair is twisted."""
        return cls.AREA * (cls.AREA2 / cls.AREA) ** prog(t, cls.TWIST)

    @classmethod
    def volts(cls, t):
        return 2 * math.pi * cls.F * cls.B * cls.area(t)


class Tube:
    """T7-2: photomultiplier cascade, then the same bead scanned with two detectors."""

    STAGES, DELTA = 10, 10 ** 0.5  # gain = DELTA ** STAGES = 1e5
    SNR_PD, SNR_PMT = 1.1, 5.7  # 1 nW at 560 nm, 0.55 % modulation, 100 Hz bandwidth
    CAPS = (0.0, 6.2, 12.4, 19.0, 25.4)
    PHOTON = (0.8, 3.7)
    FREE = 3.8  # the first electron leaves the photocathode
    HITS = (6.0, 8.4, 10.2, 11.6, 12.6, 13.5, 14.3, 15.0, 15.6, 16.2, 17.0)  # dynodes 1 to 10, anode
    PAN = (18.2, 20.4)
    SCAN_PD, SCAN_PMT = (20.8, 24.0), (25.8, 29.0)
    FADE = (32.4, 33.6)
    END = 33.6

    @classmethod
    def count(cls, t):
        """Electrons in flight after the last dynode reached (mean values, two digits)."""
        k = sum(t >= h for h in cls.HITS[: cls.STAGES])
        n = cls.DELTA ** k
        d = 10 ** max(0, math.floor(math.log10(n) + 1e-9) - 1)
        return round(n / d) * d


class Pair:
    """T7-1: photothermal bead, hot and cold frames, difference and averaging."""

    CONTRAST, PAIRS = 0.0055, 500
    PHOTONS = 13000  # detected per resolution width and frame at the bead: SNR 10 after 500 pairs
    CAPS = (0.0, 6.4, 13.0, 19.4, 26.0)
    PAN1, PAN2 = (5.6, 7.8), (12.4, 14.4)
    SUB = (14.6, 16.6)  # the difference of one pair rises
    AVG = (19.6, 27.4)
    FADE = (32.4, 33.6)
    END = 33.6
    PULSE = 1.6  # s of video per on/off cycle of the 40 Hz infrared beam

    @classmethod
    def pairs_exact(cls, t):
        """Number of averaged pairs, growing evenly on a logarithmic scale."""
        return cls.PAIRS ** ease((t - cls.AVG[0]) / (cls.AVG[1] - cls.AVG[0]))

    @classmethod
    def pairs(cls, t):
        return int(cls.pairs_exact(t) + 1e-6)

    @classmethod
    def snr(cls, n):
        """Signal over noise of the averaged difference; each frame has noise sqrt(PHOTONS)."""
        return cls.CONTRAST * math.sqrt(cls.PHOTONS * n / 2)
