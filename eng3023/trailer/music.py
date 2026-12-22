"""Original soundtrack of the trailer, synthesised with numpy (no samples, so no licence is needed).

    python music.py out.wav        120 beats per minute, D minor; the accents follow the cuts in timeline.py"""

import sys
import wave

import numpy as np
from scipy.signal import butter, fftconvolve, sosfilt

import timeline as T

SR = 48000
N = int((T.END + 0.0) * SR)
rng = np.random.default_rng(7)
dry, wet = np.zeros((N + 8 * SR, 2)), np.zeros((N + 8 * SR, 2))


def hz(m):
    return 440 * 2 ** ((m - 69) / 12)


def add(t, x, gain=1.0, pan=0.0, send=0.3):
    if x.ndim == 1:
        x = np.stack([x * np.sqrt(0.5 * (1 - pan)), x * np.sqrt(0.5 * (1 + pan))], 1) * 1.2
    i = int(round(t * SR))
    n = min(len(x), len(dry) - i)
    dry[i:i + n] += gain * x[:n]
    wet[i:i + n] += gain * send * x[:n]


def tt(d):
    return np.arange(int(d * SR)) / SR


def flt(x, kind, f, order=2):
    return sosfilt(butter(order, np.asarray(f) / (SR / 2), kind, output="sos"), x, axis=0)


def boom(d=3.5, f0=95, f1=33):
    t = tt(d)
    f = f1 + (f0 - f1) * np.exp(-t * 16)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 1.5)
    n = flt(rng.normal(size=len(t)), "low", 900) * np.exp(-t * 9) * 0.9
    return np.tanh(1.9 * x + n) * 0.8


def kick():
    t = tt(0.42)
    x = np.sin(2 * np.pi * np.cumsum(46 + 95 * np.exp(-t * 34)) / SR) * np.exp(-t * 9)
    return np.tanh(2.0 * x) + 0.12 * flt(rng.normal(size=len(t)), "high", 3000) * np.exp(-t * 220)


def snap(d=0.5):
    t = tt(d)
    x = flt(rng.normal(size=len(t)), "band", (900, 6500)) * np.exp(-t * 17)
    return x + 0.35 * np.sin(2 * np.pi * 185 * t) * np.exp(-t * 26)


def tick():
    t = tt(0.06)
    return flt(rng.normal(size=len(t)), "high", 7000) * np.exp(-t * 120)


def pluck(m, d=1.2, bright=1.0):
    t = tt(d)
    x = sum(np.sin(2 * np.pi * hz(m) * k * t + k) * np.exp(-t * (3 + 2.4 * k)) / k ** (1.6 - 0.4 * bright) for k in range(1, 9))
    return x * np.minimum(1, t / 0.002)


def bell(m, d=5.0):
    """Soft struck string for the quiet parts."""
    t = tt(d)
    x = sum(a * np.sin(2 * np.pi * hz(m) * k * (1 + 0.0004 * k * k) * t) * np.exp(-t * (0.7 + 0.75 * k)) for k, a in ((1, 1), (2, .5), (3, .28), (4, .14), (5, .08)))
    return x * np.minimum(1, t / 0.004)


def pad(notes, d, cut=1400, attack=1.0, release=1.2):
    t = tt(d + release)
    out = np.zeros((len(t), 2))
    for m in notes:
        for side in (0, 1):
            for det in (-0.07, 0.0, 0.06):
                ph = 2 * np.pi * hz(m + det + 0.02 * side) * t + rng.uniform(0, 6)
                out[:, side] += sum(np.sin(k * ph) / k for k in range(1, 9))
    env = np.minimum(1, t / attack) * np.clip((d + release - t) / release, 0, 1)
    return flt(out, "low", cut) * env[:, None] / (3 * len(notes))


def bass(m, d=0.24):
    t = tt(d)
    ph = 2 * np.pi * hz(m) * t
    x = sum(np.sin(k * ph) / k for k in range(1, 12))
    x = 0.6 * flt(x, "low", 420) + 0.7 * np.sin(ph)
    return np.tanh(1.4 * x) * np.minimum(1, t / 0.004) * np.clip((d - t) / 0.04, 0, 1)


def riser(d, top=7000):
    t = tt(d)
    x = rng.normal(size=(len(t), 2))
    lo, hi = flt(x, "band", (300, 1200)), flt(x, "band", (1500, top))
    u = (t / d)[:, None]
    tone = np.sin(2 * np.pi * np.cumsum(110 * 2 ** (2 * (t / d) ** 1.5)) / SR)[:, None]
    return (lo * (1 - u) + hi * u) * u ** 2.2 * 0.8 + 0.22 * tone * u ** 2


def reverse_swell(d=1.0):
    t = tt(d)
    return flt(rng.normal(size=(len(t), 2)), "high", 2500) * np.exp(-(d - t) * 5)[:, None]


# ---------------------------------------------------------------- 0 to 17 s: the product, then its field
add(0.3, pad((26, 38, 45), 16.3, 500, 4.0, 0.6), 0.75, send=0.4)
for t0, m, g in ((0.5, 62, .5), (2.0, 69, .5), (3.5, 65, .45), (5.0, 74, .62), (6.5, 69, .45), (8.0, 62, .5)):
    add(t0, bell(m), 0.42 * g / 0.5, rng.uniform(-.3, .3), 0.9)
add(0.0, boom(4), 0.3)
add(4.95, tick(), 0.6, 0.3, 0.8)
for b in np.arange(4, 17, 0.5):
    add(b, tick(), 0.12 + 0.12 * (b > 8), 0.4 if int(b * 2) % 2 else -0.4, 0.3)
add(8.0, boom(), 0.6)
for b in np.arange(9.0, 16.75, 0.25):
    add(b, bass(26 if b < 13 else 22 if b < 15 else 21), 0.14 + 0.24 * (b - 9) / 8, send=0.05)
add(10.0, riser(4.0), 0.28)
add(12.0, pad((50, 57, 62, 65), 4.6, 1800, 2.0, 0.3), 0.6)
add(14.0, boom(), 0.7)
add(15.0, riser(2.0), 0.42)
# ---------------------------------------------------------------- 17 to 19 s: the question
add(17.0, boom(4.5, 120, 30), 1.05, send=0.7)
add(17.0, bell(50, 4), 0.35, send=1.0)
add(18.0, reverse_swell(), 0.5)

# ---------------------------------------------------------------- 19 to 51 s: one lecture every two bars
CH = [(38, (62, 65, 69)), (34, (62, 65, 70)), (41, (60, 65, 69)), (36, (60, 64, 67)),
      (38, (62, 65, 69)), (34, (62, 65, 70)), (43, (62, 67, 70)), (33, (61, 64, 69))]


def section(t0, root, tri, k, last=False):
    """Four seconds: k from 0 to 1 is the intensity."""
    add(t0, boom(3.0, 110, 34), 0.8, send=0.45)
    add(t0, snap(), 0.55, send=0.8)
    add(t0, pad(tuple(m - 12 for m in tri) + tri, 3.9, 900 + 2200 * k, 0.15, 0.25), 0.55 + 0.25 * k, send=0.5)
    for i in range(16):
        b = t0 + 0.25 * i
        if i % 2 == 0 and not (last and i > 11):
            add(b, kick(), 0.62 if i % 4 == 0 else 0.34 * (k > 0.3), send=0.03)
        add(b, bass(root - 12 if root > 35 else root, 0.21), 0.33, send=0.04)
        add(b, tick(), 0.16 + 0.2 * k * (i % 4 == 2), 0.35 * (-1) ** i, 0.25)
        m = tri[(0, 1, 2, 1)[i % 4]] + (12 if i % 8 > 3 else 0)
        add(b, pluck(m, 0.9, k), 0.2 + 0.26 * k, 0.5 * (-1) ** i, 0.55)
        if k > 0.45 and i % 8 == 4:
            add(b, snap(), 0.42 * k + 0.1, send=0.5)
    add(t0 + 3.0, reverse_swell(), 0.28 + 0.2 * k)


for i, (r, tri) in enumerate(CH):
    section(19 + 4 * i, r, tri, i / 7, last=i == 7)
# ---------------------------------------------------------------- 51 to 54 s: pause
add(51.0, boom(4.0, 110, 30), 0.95, send=0.7)
add(51.0, pad((38, 50, 57, 62), 2.8, 1300, 0.3, 0.3), 0.6)
add(51.5, bell(74), 0.4, send=1.0)
add(52.0, riser(2.0), 0.5)
# ---------------------------------------------------------------- 54 to 73 s: other scales
section(54, 34, (62, 65, 70), 0.8)
section(58, 36, (60, 64, 67), 0.9, last=True)
add(62.0, boom(4, 100, 31), 0.8, send=0.7)
add(62.0, pad((38, 50, 57, 62, 65), 3.9, 1200, 0.8, 0.4), 0.75)
for i, m in enumerate((74, 77, 81, 86)):
    add(62.0 + 0.5 * i, bell(m, 4), 0.26, (-0.4, 0.4)[i % 2], 1.0)
for b in np.arange(64, 66, 0.25):
    add(b, bass(26, 0.21), 0.2 + 0.2 * (b - 64) / 2)
add(63.5, riser(2.5), 0.6)
section(66, 34, (62, 65, 70), 1.0)
for i in range(8):  # one accent for each picture of the fast repeat
    b = 69 + 0.5 * i
    add(b, boom(1.0, 130, 42), 0.72, send=0.2)
    add(b, snap(0.35), 0.5 + 0.03 * i, send=0.35)
    for j in range(2 if i < 4 else 4):
        add(b + j * (0.25 if i < 4 else 0.125), snap(0.12), 0.14 + 0.03 * i, 0.3 * (-1) ** j, 0.2)
    add(b, bass(33, 0.23), 0.4)
    add(b + 0.25, bass(33, 0.23), 0.4)
add(70.0, pad((45, 57, 61, 64, 69), 2.95, 3500, 1.2, 0.05), 0.75, send=0.3)
add(69.5, riser(3.5, 9000), 0.6)
# ---------------------------------------------------------------- 73 to 86 s: silence, then the product again
add(74.0, boom(5, 90, 36.7), 0.9, send=0.8)
add(74.0, pad((38, 50, 57, 62, 66), 7.0, 1500, 1.2, 0.6), 0.75, send=0.6)
for t0, m in ((74.5, 74), (75.5, 69), (76.75, 78), (77.75, 74), (78.75, 81), (79.75, 78)):
    add(t0, bell(m), 0.42, rng.uniform(-.3, .3), 0.9)
add(79.0, riser(2.0), 0.3)
add(81.0, boom(5, 120, 36.7), 1.1, send=0.9)
add(81.0, pad((38, 45, 50, 57, 62, 66, 69), 2.2, 2200, 0.05, 2.6), 0.85, send=0.7)
add(81.0, bell(62), 0.5, send=1.0)
add(81.0, bell(74), 0.35, send=1.0)

# ---------------------------------------------------------------- reverb and level
t = tt(3.2)
ir = rng.normal(size=(len(t), 2)) * np.exp(-t * 2.3)[:, None]
ir = flt(flt(ir, "low", 5200), "high", 180)
ir /= np.sqrt((ir ** 2).sum(0))
rev = np.stack([fftconvolve(wet[:, c], ir[:, c])[:len(wet)] for c in (0, 1)], 1)
rev[int(73.0 * SR):int(74 * SR)] *= np.linspace(1, 0, SR)[:, None] ** 3  # the pause at 73 s is almost silent
mix = (dry + 0.55 * rev)[:N]
mix = flt(mix, "high", 28)
mix = mix + 0.5 * flt(mix, "band", (500, 5000), 1)  # presence, for laptop and lecture-room loudspeakers
LEVEL = ((0, 0.35), (8, 0.5), (16.9, 0.85), (17, 1), (18.9, 1), (19, 0.72), (35, 0.85), (50.9, 1), (51, 0.8), (53.9, 0.9), (54, 0.95),
         (61.9, 1), (62, 0.7), (65.9, 0.85), (66, 1.1), (72.9, 1.2), (74, 0.62), (80.9, 0.75), (81, 1), (86, 1))
mix *= np.interp(np.arange(N) / SR, *zip(*LEVEL))[:, None]
mix = np.tanh(0.5 * mix / np.percentile(np.abs(mix), 99.7)) / np.tanh(0.8)
mix[-int(1.2 * SR):] *= np.linspace(1, 0, int(1.2 * SR))[:, None]
mix *= 0.89 / np.abs(mix).max()
with wave.open(sys.argv[1], "wb") as w:
    w.setnchannels(2)
    w.setsampwidth(2)
    w.setframerate(SR)
    w.writeframes((mix * 32767).astype("<i2").tobytes())
