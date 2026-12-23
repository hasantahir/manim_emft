"""Soundtrack of the trailer: an original theme for Highland bagpipes and pipe-band drums over low strings.
Everything is synthesised with numpy, so there is no recording and no licence.

    python music.py out.wav            120 beats per minute, 4/4: two bars for each lecture shot
    python music.py out.wav --stems    also writes pipes.wav, drums.wav and bed.wav next to it

The chanter has its nine notes in just tuning over drones on A (470 Hz): G A B C# D E F# G A, written
g a b c d e f G A. A bagpipe cannot play louder or softer and cannot stop between two notes, so notes are
separated by gracenotes, as pipers do. The tune moves between A and G ("double tonic") and avoids the third."""

import os
import sys
import wave

import numpy as np
from scipy.signal import butter, fftconvolve, sosfilt

import timeline as T

SR = 48000
N = int(T.END * SR)
BEAT = T.BEAT
A = 470.0  # low A of the chanter; the drones are one and two octaves lower
R = {"g": 8 / 9, "a": 1.0, "b": 9 / 8, "c": 5 / 4, "d": 4 / 3, "e": 3 / 2, "f": 5 / 3, "G": 16 / 9, "A": 1.994}
rng = np.random.default_rng(7)
BUS = {k: [np.zeros((N + 8 * SR, 2)), np.zeros((N + 8 * SR, 2))] for k in ("pipes", "drums", "bed")}  # dry, to reverb


def add(bus, t, x, gain=1.0, pan=0.0, send=0.3):
    if x.ndim == 1:
        x = np.stack([x * np.sqrt(0.5 * (1 - pan)), x * np.sqrt(0.5 * (1 + pan))], 1) * 1.2
    i = int(round(t * SR))
    if i < 0:
        x, i = x[-i:], 0
    dry, wet = BUS[bus]
    n = min(len(x), len(dry) - i)
    dry[i:i + n] += gain * x[:n]
    wet[i:i + n] += gain * send * x[:n]


def tt(d):
    return np.arange(int(d * SR)) / SR


def flt(x, kind, f, order=2):
    return sosfilt(butter(order, np.asarray(f) / (SR / 2), kind, output="sos"), x, axis=0)


# ---------------------------------------------------------------------------------------- bagpipe
GRACE = 0.034  # length of a gracenote in seconds
UP = {"g": "d", "a": "d", "b": "d", "c": "d", "d": "e", "e": "f", "f": "G"}  # second gracenote of a doubling


def tune(t0, text, beat=BEAT):
    """'a1.5 b.5 d1' to [(time, note, length in beats)]."""
    out, t = [], t0
    for w in text.replace("|", " ").split():
        out.append((t, w[0], float(w[1:])))
        t += float(w[1:]) * beat
    return out


def fingering(notes, plain=False):
    """Melody notes with their gracenotes: [(time, note)], each lasting until the next."""
    out, before = [], None
    for t, n, d in notes:
        if plain or d < 0.5:
            g = "G" if n in "gabcde" and (before == n or not plain) else ""
        elif n == before == "a":
            g = "gag"  # birl
        elif n == "a" and d >= 2:
            g = "gdg"  # grip
        elif n in "gabcdef" and d >= 1:
            g = "G" + n + UP[n]  # doubling
        elif n in "gabcde":
            g = "G"
        else:
            g = "" if n != before else {"A": "G", "G": "f", "f": "e"}[n]
        for i, q in enumerate(g):
            out.append((t + i * GRACE, q))
        out.append((t + len(g) * GRACE, n))
        before = n
    return out


def tone(f):
    """Level of a partial at frequency f: conical bore with a double reed, strongest from 1 to 3.5 kHz."""
    x = np.minimum(1, (f / 1000) ** 0.8) / (1 + (f / 3300) ** 2.6)
    return x * (1 + 0.5 * np.exp(-((f - 1500) / 450) ** 2) + 0.35 * np.exp(-((f - 3000) / 600) ** 2))


def wander(n, rate, seed):
    """Slow random movement with a standard deviation of 1."""
    r = np.random.default_rng(seed)
    p = r.normal(size=int(n / SR * rate) + 4)
    x = np.interp(np.arange(n) / SR * rate, np.arange(len(p)), p)
    return x / x.std()


def chanter(phrase, end, seed, cents=0.0, late=0.0, partials=15):
    """phrase: [(time, note)]; sounds from its first note until `end`. Returns the start time and the sound."""
    r = np.random.default_rng(seed)
    t0 = phrase[0][0]
    n = int((end - t0) * SR)
    f = np.empty(n)
    edges = [0] + [max(1, int((t - t0 + late + r.normal() * 0.004) * SR)) for t, _ in phrase[1:]] + [n]
    edges = np.maximum.accumulate(np.clip(edges, 0, n))
    for (_, q), i, j in zip(phrase, edges[:-1], edges[1:]):
        f[i:j] = A * R[q]
    w = np.hanning(int(0.005 * SR))
    f = np.convolve(np.pad(f, len(w), "edge"), w / w.sum(), "same")[len(w):-len(w)]
    f *= 2 ** ((cents + 2.5 * wander(n, 5, seed + 1)) / 1200)
    ph = 2 * np.pi * np.cumsum(f) / SR
    slow = np.arange(0, n, 48)
    x = np.zeros(n)
    for k in range(1, partials + 1):
        x += np.interp(np.arange(n), slow, tone(k * f[slow])) * np.sin(k * ph + 0.35 * k * k)
    x *= 1 + 0.03 * wander(n, 9, seed + 2)
    x += 0.05 * flt(r.normal(size=n), "band", (1500, 7000))  # air
    edge = np.minimum(1, np.minimum(np.arange(n) / (0.012 * SR), (n - np.arange(n)) / (0.02 * SR)))
    return t0, 0.22 * x * edge


def band(text, end, players=5, plain=False, gain=1.0, send=0.35):
    """The same tune on several chanters, a few cents and milliseconds apart, or on one."""
    p = fingering(text, plain)
    for i in range(players):
        s = 100 + 10 * i + int(text[0][0] * 7)
        t, x = chanter(p, end, s, 0 if players == 1 else rng.normal() * 5, 0 if players == 1 else abs(rng.normal()) * 0.008)
        add("pipes", t, x, gain / players ** 0.6, 0 if players == 1 else -0.7 + 1.4 * i / (players - 1), send)


def drones(a, b, gain=1.0, start=0.9, stop=0.12):
    """Two tenor drones and a bass drone from a to b. The pitch rises while the bag fills and falls when it stops."""
    n = int((b - a) * SR)
    t = np.arange(n) / SR
    bend = 1 - 0.22 * np.exp(-t / (0.22 * start)) - 0.12 * np.clip((t - (b - a) + stop) / stop, 0, 1) ** 2
    for f0, g, pan, kmax, s in ((A / 2, 0.55, -0.35, 22, 1), (A / 2 * 1.0009, 0.55, 0.35, 22, 2), (A / 4, 0.8, 0.0, 30, 3)):
        f = f0 * bend * 2 ** (1.2 * wander(n, 2, s) / 1200)
        ph = 2 * np.pi * np.cumsum(f) / SR
        x = sum(np.sin(k * ph + 0.6 * k * k) * k ** -0.85 / (1 + (k * f0 / 2600) ** 2) for k in range(1, kmax))
        x *= np.clip(t / max(0.25 * start, 0.01), 0, 1) * np.clip((b - a - t) / (0.5 * stop), 0, 1)
        add("pipes", a, 0.1 * x, gain * g, pan, 0.35)


# ---------------------------------------------------------------------------------------- drums
def boom(d=3.5, f0=95, f1=33):
    t = tt(d)
    x = np.sin(2 * np.pi * np.cumsum(f1 + (f0 - f1) * np.exp(-t * 16)) / SR) * np.exp(-t * 1.5)
    n = flt(rng.normal(size=len(t)), "low", 900) * np.exp(-t * 9) * 0.9
    return np.tanh(1.9 * x + n) * 0.8


def bassdrum():
    t = tt(0.7)
    x = np.sin(2 * np.pi * np.cumsum(58 + 60 * np.exp(-t * 40)) / SR) * np.exp(-t * 6.5)
    return np.tanh(1.8 * x) + 0.25 * flt(rng.normal(size=len(t)), "band", (120, 900)) * np.exp(-t * 45)


def tenor(f=132):
    t = tt(0.5)
    return (np.sin(2 * np.pi * f * t * (1 + 0.06 * np.exp(-t * 30))) + 0.45 * np.sin(2 * np.pi * 1.59 * f * t)) * np.exp(-t * 9) * np.minimum(1, t / 0.002)


def side(v=1.0):
    """Side drum: tight head and snares."""
    t = tt(0.16)
    s = flt(rng.normal(size=len(t)), "band", (1800, 9000)) * np.exp(-t * (42 - 12 * v))
    f = 350 * (1 + 0.05 * rng.normal())
    return 0.9 * s + 0.2 * (np.sin(2 * np.pi * f * t) + 0.6 * np.sin(2 * np.pi * 1.67 * f * t)) * np.exp(-t * 75)


def stroke(t, v, pan=0.1):
    add("drums", t + rng.normal() * 0.0025, side(v), 0.5 * v, pan + 0.1 * rng.normal(), 0.22)


def roll(a, b, v0, v1, rate=27):
    """Closed roll from a to b with a change of loudness."""
    n = max(2, int((b - a) * rate))
    for i in range(n):
        u = i / n
        stroke(a + (b - a) * u, (v0 + (v1 - v0) * u) * (1.0 if i % 2 == 0 else 0.86))


def bar(t0, k, end=False):
    """One bar of march beating: k from 0 to 1 is the intensity. Dotted rhythm with short rolls; `end` closes a phrase."""
    for b, v in ((0, 1.0), (0.75, .45), (1, .75), (1.75, .5), (2, .95), (2.75, .5), (3, .8), (3.75, .55)):
        stroke(t0 + BEAT * b, v * (0.5 + 0.5 * k))
    if end:
        roll(t0 + BEAT * 2.0, t0 + BEAT * 3.0, 0.3 * k + .15, 0.6 * k + .2)
        for b in (3, 3.25, 3.5, 3.75):
            stroke(t0 + BEAT * b, 0.5 + 0.45 * k)
    else:
        roll(t0 + BEAT * 1.0, t0 + BEAT * 1.7, 0.42 * k + .1, 0.2 * k + .1)
        if k > 0.5:
            roll(t0 + BEAT * 3.0, t0 + BEAT * 3.7, 0.42 * k, 0.25 * k)
    for b, v in ((0, 1.0), (2, 0.85)) + (((3.5, 0.5),) if k > 0.6 else ()):
        add("drums", t0 + BEAT * b, bassdrum(), 0.85 * v * (0.6 + 0.4 * k), 0, 0.2)
    for b, f, p in ((1, 118, -.5), (1.5, 132, .5), (3, 118, -.5), (3.5, 148, .5)):
        add("drums", t0 + BEAT * b, tenor(f), 0.26 * (0.4 + 0.6 * k), p, 0.3)


# ---------------------------------------------------------------------------------------- low strings and effects
def chord(q, o=-2):
    """Root, fifth and octave without a third."""
    return (q, o), {"a": ("e", o), "g": ("d", o), "d": ("a", o + 1), "e": ("b", o + 1)}[q], (q, o + 1)


def pad(notes, d, cut=1200, attack=1.0, release=1.0):
    """notes: chanter letters with an octave shift, e.g. ('a', -2)."""
    t = tt(d + release)
    out = np.zeros((len(t), 2))
    for q, o in notes:
        for s in (0, 1):
            for det in (-6, 0, 5):
                ph = 2 * np.pi * A * R[q] * 2.0 ** (o + (det + 1.5 * s) / 1200) * t + rng.uniform(0, 6)
                out[:, s] += sum(np.sin(k * ph) / k for k in range(1, 9))
    env = np.minimum(1, t / attack) * np.clip((d + release - t) / release, 0, 1)
    return flt(out, "low", cut) * env[:, None] / (3 * len(notes))


def bass(q, d=0.24, o=-3):
    t = tt(d)
    ph = 2 * np.pi * A * R[q] * 2.0 ** o * t
    x = 0.6 * flt(sum(np.sin(k * ph) / k for k in range(1, 12)), "low", 420) + 0.7 * np.sin(ph)
    return np.tanh(1.4 * x) * np.minimum(1, t / 0.004) * np.clip((d - t) / 0.04, 0, 1)


def riser(d, top=7000):
    t = tt(d)
    x = rng.normal(size=(len(t), 2))
    u = (t / d)[:, None]
    return (flt(x, "band", (300, 1200)) * (1 - u) + flt(x, "band", (1500, top)) * u) * u ** 2.2 * 0.8


def whoosh(d=0.62, peak=0.45):
    """Air passing by, loudest at `peak`: one for each quick transition of the picture."""
    t = tt(d)
    u = t / d
    e = np.where(u < peak, (u / peak) ** 2.5, np.clip((1 - u) / (1 - peak), 0, 1) ** 1.8)
    x = rng.normal(size=len(t))
    y = flt(x, "band", (350, 1400)) * (1 - e) + flt(x, "band", (1200, 5200)) * e
    p = np.linspace(-0.8, 0.8, len(t)) * rng.choice([-1, 1])
    return np.stack([y * e * np.sqrt(0.5 * (1 - p)), y * e * np.sqrt(0.5 * (1 + p))], 1)


def score():
    # 0 to 17 s: the drones start, one piper plays a slow air, the field grows
    add("bed", 0.0, boom(4), 0.35, send=0.7)
    drones(0.6, 17.0, 0.8, start=1.4)
    add("bed", 1.0, pad((("a", -3), ("a", -2), ("e", -2)), 15.6, 480, 4.0, 0.4), 0.7, send=0.4)
    band(tune(2.0, "e3 d1 b2 | d1 e1 a4"), 8.0, 1, gain=0.62, send=0.75)
    band(tune(8.0, "A4 G1 e1 | d2 e2 | G3 e1 | e2 G2"), 17.0, 1, gain=0.7, send=0.7)
    add("bed", 8.0, boom(), 0.65, send=0.6)
    for b in np.arange(9.0, 16.75, 0.25):
        add("bed", b, bass("a" if b < 13 else "g" if b < 15 else "a"), 0.12 + 0.26 * (b - 9) / 8, send=0.05)
    for b in np.arange(12.0, 15.0, 1.0):
        add("drums", b, bassdrum(), 0.45 + 0.1 * (b - 12), send=0.5)
    add("bed", 12.0, pad((("g", -2), ("d", -1), ("g", -1)), 1.9, 1500, 0.6, 0.3), 0.5)
    add("bed", 14.0, pad((("a", -2), ("e", -2), ("a", -1), ("e", -1)), 2.9, 2000, 0.8, 0.1), 0.6)
    add("bed", 14.0, boom(), 0.7)
    roll(15.0, 16.95, 0.06, 0.8)
    add("bed", 15.0, riser(2.0), 0.4)
    # 17 to 19 s: the question; then the band starts as pipe bands do, drones first, on a roll
    add("bed", 17.0, boom(4.5, 120, 30), 1.05, send=0.8)
    roll(18.0, 18.95, 0.12, 0.9)
    drones(18.35, 73.0, 1.0, start=0.8)
    # 19 to 51 s: the theme, two bars for each lecture
    first = "a1.5 b.5 d1 e1 | G1.5 f.5 e2 | d1.5 e.5 d.5 b.5 g1 | b1 d1 e2 | a1.5 b.5 d1 e1 | A1.5 G.5 e2 | G1 e.5 d.5 b1 g.5 b.5 | a2 a2"
    second = "A1.5 G.5 A1 e1 | G.75 A.25 G.5 e.5 d2 | G1.5 e.5 d1 G1 | e1 d.5 b.5 e2 | A1.5 G.5 A1 e1 | G1.5 e.5 d2 | d1 e.5 d.5 b1 g1 | a1.5 b.5 a2"
    band(tune(19.0, first), 35.0, 4, gain=0.85)
    band(tune(35.0, second), 51.0, 6, gain=0.95)
    roots = "aageaaga" + "aggeagga"
    for i, q in enumerate(roots):
        t, k = 19.0 + 2 * i, i / 15
        add("bed", t, pad(chord(q, -3 if q == "e" else -2), 1.95, 700 + 1700 * k, 0.08, 0.15), 0.5 + 0.2 * k, send=0.45)
        for j in range(8):
            add("bed", t + 0.25 * j, bass(q, 0.22), 0.24 + 0.08 * k, send=0.04)
        bar(t, 0.25 + 0.75 * k, end=i % 2 == 1)
        if i % 2 == 0:
            add("bed", t, boom(2.6, 110, 36), 0.62, send=0.4)
    # 51 to 54 s: pause on one long note
    add("bed", 51.0, boom(4.0, 110, 30), 0.95, send=0.8)
    band(tune(51.0, "e6"), 53.9, 1, gain=0.6, send=0.8)
    roll(53.0, 53.95, 0.08, 0.75)
    # 54 to 62 s: second half of the theme
    band(tune(54.0, "a1.5 b.5 d1 e1 | A1.5 G.5 e2 | G1 e.5 d.5 b1 g.5 b.5 | a2 a2"), 62.0, 6, gain=0.95)
    for i, q in enumerate("aaga"):
        t = 54.0 + 2 * i
        add("bed", t, pad(chord(q), 1.95, 2300, 0.08, 0.15), 0.7, send=0.45)
        for j in range(8):
            add("bed", t + 0.25 * j, bass(q, 0.22), 0.32, send=0.04)
        bar(t, 0.9, end=i % 2 == 1)
        if i % 2 == 0:
            add("bed", t, boom(2.6, 110, 36), 0.65, send=0.4)
    # 62 to 69 s: one satellite, one piper; then all of them
    add("bed", 62.0, boom(4, 100, 31), 0.75, send=0.8)
    add("bed", 62.0, pad((("a", -3), ("a", -2), ("e", -2), ("b", -1)), 3.6, 900, 0.8, 0.4), 0.6)
    band(tune(62.0, "e3 d1 b2 d1 e1"), 65.95, 1, gain=0.6, send=0.8)
    roll(64.5, 65.95, 0.05, 0.9)
    add("bed", 63.9, riser(2.1), 0.45)
    band(tune(66.0, "A1.5 G.5 A2 | G1 e1"), 69.0, 7, gain=1.0)
    for i, q in enumerate("ag"):
        t = 66.0 + 2 * i
        add("bed", t, boom(2.4, 120, 36), 0.8, send=0.5)
        add("bed", t, pad(chord(q), 1.95 if i == 0 else 0.95, 2600, 0.05, 0.1), 0.75, send=0.4)
        for j in range(8 if i == 0 else 4):
            add("bed", t + 0.25 * j, bass(q, 0.22), 0.34, send=0.04)
    bar(66.0, 1.0)
    roll(68.0, 68.95, 0.35, 0.9)
    # 69 to 73 s: a reel, one accent for each picture of the fast repeat
    band(tune(69.0, "a.25 e.25 d.25 e.25 b.25 e.25 d.25 e.25 d.25 G.25 e.25 G.25 e.25 A.25 G.25 A.25 "
              "a.25 e.25 d.25 e.25 b.25 e.25 d.25 e.25 d.25 G.25 e.25 G.25 A1"), 73.0, 7, plain=True, gain=1.0)
    for i in range(8):
        t = 69 + 0.5 * i
        add("bed", t, boom(1.0, 130, 42), 0.6, send=0.2)
        add("drums", t, bassdrum(), 0.8, send=0.2)
        for j in range(4):
            stroke(t + 0.125 * j, (1.0, .5, .7, .55)[j] * (0.75 + 0.035 * i))
            add("bed", t + 0.125 * j, bass("a" if i % 4 < 2 else "g" if i % 4 == 2 else "a", 0.11), 0.3, send=0.04)
    roll(72.0, 72.95, 0.5, 1.0)
    add("bed", 70.0, riser(3.0, 9000), 0.5)
    # 73 to 86 s: silence; one piper with the product; the band closes together and stops dead
    add("bed", 74.0, boom(5, 90, 36.7), 0.85, send=0.8)
    drones(74.0, 84.2, 0.8, start=0.7, stop=0.16)
    add("bed", 74.0, pad((("a", -3), ("a", -2), ("e", -2)), 6.8, 900, 1.2, 0.4), 0.6, send=0.6)
    band(tune(74.5, "a1.5 b.5 d1 e1.5 | A1.5 G.5 e2 | G1 e.5 d.5 b1"), 80.95, 1, gain=0.62, send=0.75)
    roll(79.75, 80.95, 0.05, 0.95)
    add("bed", 81.0, boom(5, 120, 36.7), 1.1, send=0.9)
    add("drums", 81.0, bassdrum(), 0.9, send=0.5)
    add("bed", 81.0, pad((("a", -3), ("a", -2), ("e", -2), ("a", -1), ("e", -1)), 3.1, 2200, 0.05, 0.3), 0.8, send=0.7)
    for q, g in (("a", 0.8), ("e", 0.6), ("A", 0.55)):
        band(tune(81.0, f"{q}6.4"), 84.2, 3, gain=g, send=0.6)
    # the air of every quick transition, loudest on the cut
    for t in T.cut_times():
        add("bed", t - 0.45 * 0.62, whoosh(), 0.5 if t < 69 or t > 73 else 0.25, send=0.3)


LEVEL = {"pipes": 0.62, "drums": 0.9, "bed": 0.64}
MASTER = ((0, 0.55), (8, 0.62), (16.9, 0.9), (17, 1), (18.9, 0.95), (19, 0.8), (35, 0.9), (50.9, 1), (51, 0.8), (53.9, 0.9), (54, 0.98),
          (61.9, 1), (62, 0.75), (65.9, 0.9), (66, 1.08), (72.9, 1.12), (74, 0.7), (80.9, 0.85), (81, 1), (86, 1))


def master(x):
    x = flt(x, "high", 28)
    x = flt(x, "low", 13000, 1)
    x *= np.interp(np.arange(N) / SR, *zip(*MASTER))[:, None]
    x = np.tanh(0.5 * x / np.percentile(np.abs(x), 99.7)) / np.tanh(0.8)
    x[-int(0.5 * SR):] *= np.linspace(1, 0, int(0.5 * SR))[:, None]
    return x * 0.89 / np.abs(x).max()


def save(path, x):
    with wave.open(path, "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((x * 32767).astype("<i2").tobytes())


if __name__ == "__main__":
    score()
    t = tt(3.4)  # reverberation of a large stone hall
    ir = rng.normal(size=(len(t), 2)) * np.exp(-t * 2.1)[:, None]
    ir = flt(flt(ir, "low", 4800), "high", 180)
    ir /= np.sqrt((ir ** 2).sum(0))
    stems = {}
    for k, (dry, wet) in BUS.items():
        rev = np.stack([fftconvolve(wet[:, c], ir[:, c])[:len(wet)] for c in (0, 1)], 1)
        rev[int(73.0 * SR):int(74 * SR)] *= np.linspace(1, 0, SR)[:, None] ** 3  # the pause at 73 s is almost silent
        stems[k] = LEVEL[k] * (dry + 0.55 * rev)[:N]
    save(sys.argv[1], master(sum(stems.values())))
    if "--stems" in sys.argv:
        for k, x in stems.items():
            save(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])), k + ".wav"), 0.89 * x / np.abs(x).max())
        print({k: round(float(20 * np.log10(np.sqrt((x ** 2).mean()))), 1) for k, x in stems.items()})
