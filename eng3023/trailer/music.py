"""Soundtrack of the trailer: quiet accompaniment for the words and pictures. It has no tune and no drum kit, only
slowly changing chords on low strings, a repeating pattern of soft mallet notes and one low pulse in each bar.
Everything is synthesised with numpy, so there is no recording and no licence.

    python music.py out.wav            80 beats per minute, 4/4: one bar for each scene
    python music.py out.wav --stems    also writes strings.wav, mallets.wav, low.wav and air.wav next to it"""

import os
import sys
import wave

import numpy as np
from scipy.signal import butter, fftconvolve, sosfilt

import timeline as T

SR = 48000
N = int(round(T.END * SR))
rng = np.random.default_rng(11)
BUS = {k: [np.zeros((N + 6 * SR, 2)), np.zeros((N + 6 * SR, 2))] for k in ("strings", "mallets", "low", "air")}  # dry, to reverb


def hz(midi):
    return 440 * 2 ** ((midi - 69) / 12)


def tt(d):
    return np.arange(int(d * SR)) / SR


def flt(x, kind, f, order=2):
    return sosfilt(butter(order, np.asarray(f) / (SR / 2), kind, output="sos"), x, axis=0)


def add(bus, t, x, gain=1.0, pan=0.0, send=0.3):
    if x.ndim == 1:
        x = np.stack([x * np.sqrt(0.5 * (1 - pan)), x * np.sqrt(0.5 * (1 + pan))], 1)
    i = int(round(t * SR))
    if i < 0:
        x, i = x[-i:], 0
    n = min(len(x), N + 6 * SR - i)
    dry, wet = BUS[bus]
    dry[i:i + n] += gain * x[:n]
    wet[i:i + n] += gain * send * x[:n]


def rise_fall(n, rise, fall):
    i = np.arange(n) / SR
    u = np.clip(np.minimum(i / rise, (n / SR - i) / fall), 0, 1)
    return 0.5 - 0.5 * np.cos(np.pi * u)


def strings(notes, a, b, gain, bright=900, rise=1.4, fall=1.8):
    """Chord of several slightly different players for each note; it starts before a and ends after b, so that chords overlap."""
    a, b = max(a - 0.5 * rise, 0), b + 0.5 * fall
    n = int((b - a) * SR)
    t = np.arange(n) / SR
    out = np.zeros((n, 2))
    for m in notes:
        for p in np.linspace(-0.8, 0.8, 5):
            f = hz(m) * 2 ** (rng.normal() * 5 / 1200)
            slow = np.interp(t, np.arange(0, b - a + 1, 0.4), rng.normal(size=len(np.arange(0, b - a + 1, 0.4))))
            ph = 2 * np.pi * f * t + 0.25 * np.cumsum(slow) / SR * 2 * np.pi + rng.uniform(0, 6.3)
            x = sum(np.sin(k * ph) / k ** 1.25 / (1 + (k * f / bright) ** 2) for k in range(1, 13)) * (1 + 0.12 * slow)
            out += np.stack([x * np.sqrt(0.5 * (1 - p)), x * np.sqrt(0.5 * (1 + p))], 1)
    add("strings", a, out * rise_fall(n, rise, fall)[:, None] / (5 * len(notes) ** 0.6), gain, send=0.5)


def mallet(m, v):
    """Soft mallet on a wooden bar: the overtones of a marimba (4 and 10 times the note), which die out first."""
    f, t = hz(m), tt(1.6)
    x = np.sin(2 * np.pi * f * t) * np.exp(-t * (2.2 + f / 260))
    x += 0.32 * v * np.sin(2 * np.pi * 3.98 * f * t) * np.exp(-t * (9 + f / 120))
    x += 0.05 * v * np.sin(2 * np.pi * 9.9 * f * t) * np.exp(-t * 38) * (9.9 * f < 16000)
    x += 0.05 * flt(rng.normal(size=len(t)), "band", (250, 1600)) * np.exp(-t * 70)
    return x * np.minimum(1, t / 0.005) * v


def low(t0, m, d, gain):
    """Low note with enough second and third harmonic for the loudspeaker of a phone."""
    t = tt(d)
    x = np.sin(2 * np.pi * hz(m) * t) + 0.45 * np.sin(4 * np.pi * hz(m) * t) + 0.2 * np.sin(6 * np.pi * hz(m) * t)
    add("low", t0, x * rise_fall(len(t), 0.05, 0.6 * d) * np.exp(-t * 0.5), gain, send=0.15)


def pulse(t0, gain):
    t = tt(0.9)
    x = np.sin(2 * np.pi * np.cumsum(52 + 34 * np.exp(-t * 28)) / SR) * np.exp(-t * 5.5) * np.minimum(1, t / 0.004)
    add("low", t0, x + 0.25 * np.sin(2 * np.pi * 110 * t) * np.exp(-t * 12), gain, send=0.25)


def air(t, gain, d=0.9, peak=0.4):
    """A breath of filtered noise, loudest when the picture changes."""
    u = tt(d) / d
    e = np.where(u < peak, (u / peak) ** 2, np.clip((1 - u) / (1 - peak), 0, 1) ** 2)
    x = flt(rng.normal(size=(len(u), 2)), "band", (350, 2600), 1)
    add("air", t - peak * d, x * e[:, None], gain, send=0.5)


# (number of bars, low note, chord of the strings, the five notes of the mallets), as MIDI numbers.
# Neighbouring chords share most of their notes, so the harmony moves without a tune.
HARMONY = [
    (4, 38, (50, 53, 57, 64), (62, 65, 69, 72, 76)),   # D minor with a ninth: scenes 1 to 4
    (3, 34, (50, 53, 57, 60), (62, 65, 69, 72, 74)),   # B flat with a seventh and a ninth: 5 to 7
    (3, 31, (50, 53, 58, 62), (62, 65, 67, 70, 74)),   # G minor with a seventh: 8 to 10
    (3, 33, (52, 55, 62, 64), (64, 67, 69, 74, 76)),   # A with a fourth and a seventh: the three applications
]
FIRST = (0, 2, 4, 2, 1, 3)  # order of the notes, in eighths: six notes against the eight of a bar
SECOND = (4, 1, 3, 0, 2)  # in sixteenths, between the notes of the first


def score():
    start, step = T.STARTS[1], T.BEAT / 2
    strings((38, 50, 57), 0.4, start, 0.5, 500, rise=2.6)
    strings((57, 64), 1.8, start, 0.28, 800, rise=2.2)
    for i, (t, m) in enumerate(((1.5, 62), (2.25, 69), (3.0, 64), (3.75, 69))):
        add("mallets", t, mallet(m, 0.5 + 0.08 * i), 0.3, -0.3 + 0.2 * i, 0.6)
    bar = eighth = sixteenth = 0
    for bars, root, chord, notes in HARMONY:
        t0 = start + bar * T.BAR
        k0 = bar / 12
        strings(chord, t0, t0 + bars * T.BAR, 0.48 + 0.18 * k0, 1000 + 1100 * k0)
        if bar >= 4:
            strings([m + 12 for m in chord[1:3]], t0, t0 + bars * T.BAR, 0.16 + 0.1 * k0, 1500, rise=2.4)
        for _ in range(bars):
            t, k = start + bar * T.BAR, bar / 12
            low(t, root, T.BAR * 1.05, 0.3 + 0.1 * k)
            pulse(t, 0.55 + 0.2 * k)
            if bar >= 4:
                pulse(t + 2 * T.BEAT, 0.28 + 0.12 * k)
            for j in range(8):
                v = (1.0, 0.6, 0.75, 0.6, 0.85, 0.6, 0.75, 0.55)[j] * (0.9 + 0.1 * np.sin(0.9 * eighth))
                add("mallets", t + j * step + rng.normal() * 0.003, mallet(notes[FIRST[eighth % 6]], v), 0.34 + 0.08 * k, -0.35, 0.45)
                eighth += 1
                if bar >= 2:
                    m = notes[SECOND[sixteenth % 5]] + (12 if bar >= 7 and sixteenth % 5 == 1 else 0)
                    add("mallets", t + (j + 0.5) * step + rng.normal() * 0.003, mallet(m, 0.5 + 0.12 * np.sin(0.7 * sixteenth)), 0.16 + 0.14 * k, 0.4, 0.55)
                    sixteenth += 1
            bar += 1
    t = T.STARTS[-1]  # the closing card: D, A and E, held until the end
    low(t, 38, 4.6, 0.42)
    pulse(t, 0.75)
    strings((38, 50, 57, 64, 69), t, T.END - 1.0, 0.6, 1300, rise=0.8, fall=2.0)
    for i, m in enumerate((62, 69, 76, 81)):
        add("mallets", t + 0.1 * i, mallet(m, 0.75), 0.36, -0.3 + 0.2 * i, 0.7)
    for i, a in enumerate(T.cut_times()):
        air(a, 0.10 if i else 0.14)


LEVEL = {"strings": 0.8, "mallets": 1.1, "low": 0.62, "air": 1.0}


def mix():
    score()
    t = tt(3.2)
    ir = rng.normal(size=(len(t), 2)) * np.exp(-t * 2.3)[:, None] * np.minimum(1, t / 0.02)[:, None]
    ir = flt(flt(ir, "low", 3800), "high", 180)
    ir /= np.sqrt((ir ** 2).sum(0))
    out = {}
    for k, (dry, wet) in BUS.items():
        rev = np.stack([fftconvolve(wet[:, c], ir[:, c])[:len(wet)] for c in (0, 1)], 1)
        out[k] = LEVEL[k] * (dry + 0.6 * rev)[:N]
    return out


def master(x):
    x = flt(x, "high", 30)
    x = np.tanh(0.55 * x / np.percentile(np.abs(x), 99.7))
    end = int(1.0 * SR)
    x[-end:] *= (0.5 + 0.5 * np.cos(np.linspace(0, np.pi, end)))[:, None]
    return x * 0.6 / np.abs(x).max()


def save(path, x):
    with wave.open(path, "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((x * 32767).astype("<i2").tobytes())


if __name__ == "__main__":
    parts = mix()
    save(sys.argv[1], master(sum(parts.values())))
    if "--stems" in sys.argv:
        top = max(np.abs(x).max() for x in parts.values())  # one scale for all, so they add up to the mix
        for k, x in parts.items():
            save(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])), k + ".wav"), 0.89 * x / top)
