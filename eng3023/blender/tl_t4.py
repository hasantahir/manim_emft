"""Timelines (s) and shared quantities for the Tutorial 4 videos, used by the Blender layers and overlays."""
import math

FPS = 30


def smooth(x):
    x = min(max(x, 0.0), 1.0)
    return x * x * x * (x * (6 * x - 15) + 10)


def prog(t, span):
    return smooth((t - span[0]) / (span[1] - span[0]))


class Spectrum:
    """T4-1: 5 Gbit/s data, its spectrum, and the spectrum as the data rate changes."""

    R_USB2, R_USB3, R_NEW = 0.48, 5.0, 10.0  # Gbit/s
    F_MAX = 10.0  # GHz
    DB_MIN = -40.0
    CAPS = (0.0, 6.0, 12.2, 17.6, 24.4, 30.0)
    PROFILE = (6.8, 10.2)  # 5 Gbit/s profile drawn from left to right
    BAND = (12.6, 13.8)
    MARK = (14.0, 15.0)
    DOWN = (18.4, 23.2)  # rate sweeps 5 -> 0.48
    UP = (25.2, 29.2)  # rate sweeps 5 -> 10
    BAND5 = (24.6, 25.6)
    FADE = (34.6, 35.8)
    END = 35.8

    @staticmethod
    def level(f, rate):
        """Spectral density in dB relative to 5 Gbit/s at f = 0, same voltage swing at every rate."""
        x = math.pi * f / rate
        s = 1.0 if abs(x) < 1e-9 else math.sin(x) / x
        return 10 * math.log10(5.0 / rate * s * s + 1e-12)


class Noise:
    """T4-2: the Wi-Fi channel standing in the noise 'sea'."""

    F0, F1, FC, HALF = 2.400, 2.475, 2.437, 0.010
    SIG, FLOOR, RISE = -60.0, -95.0, 20.0
    CAPS = (0.0, 5.4, 10.4, 17.6, 22.6, 28.0)
    SNR_IN = (5.8, 7.0)
    USB_IN = (10.2, 12.0)
    RISE_AT = (12.2, 14.8)  # at the newest edge of the waterfall
    FILTER = (18.0, 20.0)
    DRAIN = (20.0, 21.6)
    FADE = (33.0, 34.2)
    END = 34.2

    @classmethod
    def floor(cls, t):
        """Noise level at the receiver at time t (dBm in 20 MHz)."""
        return cls.FLOOR + cls.RISE * prog(t, cls.RISE_AT)


class Leak:
    """T4-3: connector bond, cable and radiated field."""

    CAPS = (0.0, 5.0, 11.4, 20.5, 27.5)
    CURRENT = (5.6, 6.8)
    PULL = (10.6, 13.2)  # camera pulls back
    FIELD = (11.6, 14.0)
    PUSH = (19.9, 21.9)  # camera returns to the connector
    BONDS = (22.5, 23.7)
    PULL2 = (24.9, 27.3)
    METER = (27.1, 28.3)
    FADE = (33.5, 34.7)
    END = 34.7
    PERIOD = 1.5  # s of video per cycle of the 2.45 GHz field

    @classmethod
    def amp(cls, t):
        """Bond voltage (and so the field) relative to the single bond."""
        return 1.0 - 0.75 * prog(t, cls.BONDS)


class Range:
    """T4-4: signal 'mountain' against the noise 'sea'."""

    P1, FLOOR, NEED = -60.0, -95.0, 15.0  # dBm at 1 m, dBm, dB
    CAPS = (0.0, 6.4, 13.0, 20.4, 26.4)
    WALK = (1.4, 5.8)  # a mouse moves out along the slope
    SEA = (6.4, 8.4)
    CAP = (8.4, 10.0)  # green region where the link works
    RISE = (13.6, 17.6)
    FIX = (21.0, 24.0)
    FADE = (31.2, 32.4)
    END = 32.4

    @classmethod
    def walker(cls, t):
        """Distance of the walking mouse in metres."""
        return 1.6 + 6.4 * prog(t, cls.WALK)

    @classmethod
    def noise(cls, t):
        return cls.FLOOR + 20.0 * prog(t, cls.RISE) - 10.0 * prog(t, cls.FIX)

    @classmethod
    def reach(cls, t):
        """Free-space range in metres."""
        return 10 ** ((cls.P1 - cls.noise(t) - cls.NEED) / 20)
